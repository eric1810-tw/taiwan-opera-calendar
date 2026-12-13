"""2026-10-27／28 兩輪卡住的回歸測試：失敗即停、檔名解析、殘留 index.lock、背景程序、Python 3.11 相容。"""
import io
import os
import sys
import json
import tempfile
from types import SimpleNamespace
from datetime import datetime, timedelta, timezone
import threading
import time
import tokenize
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT))

import patrol  # noqa: E402
from patrol_v2 import preflight, publish, state  # noqa: E402
from patrol_v2.common import read_json, write_json  # noqa: E402
from patrol_v2.state import RunState  # noqa: E402


class StepFailureStops(unittest.TestCase):
    """10/27、10/28：發布失敗後 advance 一直重跑同一步，空轉 4～5 小時"""

    def test_failed_step_returns_stopped(self):
        with tempfile.TemporaryDirectory() as tmp:
            st = RunState.create("dry-run", state_dir=tmp)
            calls = []

            def failing(state):
                calls.append(1)
                state.set_step("preflight", "failed", "Actions 123 結論 failure")
                return None

            original = patrol.STEP_FUNCS["preflight"]
            patrol.STEP_FUNCS["preflight"] = failing
            try:
                result = patrol.advance(st)
            finally:
                patrol.STEP_FUNCS["preflight"] = original
            self.assertEqual(result["action"], "stopped")
            self.assertEqual(result["step"], "preflight")
            self.assertEqual(len(calls), 1)


class ChangedPaths(unittest.TestCase):
    """10/28：git status 輸出整段 strip，第一行 " M data/..." 被削成 "M data/..."，檔名少一個字而漏提交"""

    def test_first_entry_with_leading_space(self):
        out = " M data/patrol_status.json\0 M data/schedule.json\0?? patrol_runs/2026-10-28_0311.json\0"
        runner = lambda args, cwd=None, strip=True: out  # noqa: E731
        paths = ["data/schedule.json", "data/patrol_status.json", "patrol_runs/2026-10-28_0311.json", "data/review_queue.json"]
        self.assertEqual(publish.changed_paths(paths, runner=runner),
                         ["data/schedule.json", "data/patrol_status.json", "patrol_runs/2026-10-28_0311.json"])

    def test_git_keeps_leading_space_when_asked(self):
        with tempfile.TemporaryDirectory() as tmp:
            publish.git(["init", "-q"], cwd=tmp)
            Path(tmp, "a.txt").write_text("1")
            publish.git(["add", "a.txt"], cwd=tmp)
            publish.git(["-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "x"], cwd=tmp)
            Path(tmp, "a.txt").write_text("2")
            self.assertEqual(publish.changed_paths(["a.txt", "b.txt"], cwd=tmp), ["a.txt"])


class StaleIndexLock(unittest.TestCase):
    """10/28：上一輪被中斷留下 .git/index.lock，git add 失敗後空轉"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / ".git").mkdir()
        self.lock = self.root / ".git" / "index.lock"
        self.runner = lambda args, cwd=None, check=True: ".git/index.lock"  # noqa: E731

    def tearDown(self):
        self.tmp.cleanup()

    def test_no_lock(self):
        self.assertIsNone(preflight.clear_stale_index_lock(self.root, self.runner, git_running=lambda: False))

    def test_old_lock_without_git_is_removed(self):
        self.lock.write_text("")
        note = preflight.clear_stale_index_lock(self.root, self.runner, git_running=lambda: False, at=time.time() + 3600)
        self.assertFalse(self.lock.exists())
        self.assertIn("已刪除殘留", note)

    def test_recent_lock_stops(self):
        self.lock.write_text("")
        with self.assertRaises(preflight.PreflightError):
            preflight.clear_stale_index_lock(self.root, self.runner, git_running=lambda: False)
        self.assertTrue(self.lock.exists())

    def test_lock_with_running_git_stops(self):
        self.lock.write_text("")
        with self.assertRaises(preflight.PreflightError):
            preflight.clear_stale_index_lock(self.root, self.runner, git_running=lambda: True, at=time.time() + 3600)
        self.assertTrue(self.lock.exists())


class BackgroundWorker(unittest.TestCase):
    """10/28：讀社群要 20 分鐘，主流程 10 分鐘逾時就把程序砍掉，留下 Edge 與 git 鎖。
    現在耗時步驟交給背景程序，start／next 在時限內一定回來。"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.st = RunState.create("dry-run", state_dir=self.tmp.name)
        self.pids = {}

    def tearDown(self):
        self.tmp.cleanup()

    def fake_spawn(self, delay, result):
        def spawn(st):
            pid = 100000 + len(self.pids)
            self.pids[pid] = True

            def work():
                time.sleep(delay)
                info = read_json(patrol.worker_path(st), {}) or {}
                info.update({"status": "finished", "pid": pid, "result": result, "consumed": False})
                write_json(patrol.worker_path(st), info)
                self.pids[pid] = False

            threading.Thread(target=work, daemon=True).start()
            return pid
        return spawn

    def alive(self, pid):
        return self.pids.get(pid, False)

    def test_returns_result_when_worker_finishes_in_time(self):
        result = patrol.drive(self.st, budget=5, spawn=self.fake_spawn(0.1, {"action": "judge"}), alive=self.alive, sleep=lambda s: time.sleep(0.05))
        self.assertEqual(result["action"], "judge")

    def test_slow_worker_returns_continue_within_budget(self):
        spawn = self.fake_spawn(1.0, {"action": "done"})
        started = time.monotonic()
        first = patrol.drive(self.st, budget=0.2, spawn=spawn, alive=self.alive, sleep=lambda s: time.sleep(0.05))
        self.assertLess(time.monotonic() - started, 0.8)
        self.assertEqual(first["action"], "continue")
        self.assertEqual(len(self.pids), 1)
        second = patrol.drive(self.st, budget=5, spawn=spawn, alive=self.alive, sleep=lambda s: time.sleep(0.05))
        self.assertEqual(second["action"], "done")
        self.assertEqual(len(self.pids), 1, "還在跑的背景程序不能重開第二個")

    def test_result_is_consumed_once(self):
        spawn = self.fake_spawn(0.05, {"action": "review"})
        patrol.drive(self.st, budget=5, spawn=spawn, alive=self.alive, sleep=lambda s: time.sleep(0.02))
        nxt = patrol.drive(self.st, budget=0.3, spawn=self.fake_spawn(0.05, {"action": "done"}), alive=self.alive, sleep=lambda s: time.sleep(0.02))
        self.assertEqual(nxt["action"], "done", "用過的結果不能再回傳一次，要開新的背景程序往下做")

    def test_worker_finishing_between_read_and_alive_check(self):
        """10/29：背景程序在「讀狀態檔」與「查程序還在不在」之間寫完結果並結束，主流程誤回 continue"""
        def alive(pid):
            info = read_json(patrol.worker_path(self.st), {}) or {}
            if info.get("status") == "running":
                info.update({"status": "finished", "result": {"action": "judge"}, "consumed": False})
                write_json(patrol.worker_path(self.st), info)
            return False

        result = patrol.drive(self.st, budget=5, spawn=lambda st: 123456, alive=alive, sleep=lambda s: None)
        self.assertEqual(result["action"], "judge")

    def test_dead_worker_is_restarted(self):
        write_json(patrol.worker_path(self.st), {"status": "running", "pid": 999999, "restarts": 0})
        result = patrol.drive(self.st, budget=5, spawn=self.fake_spawn(0.05, {"action": "done"}), alive=self.alive, sleep=lambda s: time.sleep(0.02))
        self.assertEqual(result["action"], "done")
        self.assertEqual((read_json(patrol.worker_path(self.st)) or {}).get("restarts"), 1)


class Redeploy(unittest.TestCase):
    """10/29：Actions 失敗後要人工補發；現在自動用 main 最新重新部署一次"""

    def api_for(self, runs):
        calls = []

        def api(path):
            calls.append(path)
            return {"workflow_runs": runs}
        return api, calls

    def test_success_same_head(self):
        api, calls = self.api_for([{"id": 9, "status": "completed", "conclusion": "success",
                                    "head_sha": "abc", "created_at": "2099-01-01T00:00:00Z"}])
        git_calls = []
        run, head = publish.redeploy("abc", runner=lambda a, cwd=None: git_calls.append(a), api=api,
                                     dispatch=lambda: None, sleep=lambda s: None)
        self.assertEqual((run["id"], head), (9, "abc"))
        self.assertIn("event=workflow_dispatch", calls[0])
        self.assertEqual(git_calls, [], "main 沒前進就不動本機")

    def test_ignores_runs_created_before_dispatch(self):
        api, _ = self.api_for([{"id": 1, "status": "completed", "conclusion": "success",
                                "head_sha": "abc", "created_at": "2000-01-01T00:00:00Z"}])
        with self.assertRaises(publish.PublishError):
            publish.redeploy("abc", runner=lambda a, cwd=None: "", api=api, dispatch=lambda: None,
                             sleep=lambda s: None, timeout=60, interval=30)

    def test_main_moved_fast_forwards_local(self):
        api, _ = self.api_for([{"id": 9, "status": "completed", "conclusion": "success",
                                "head_sha": "def", "created_at": "2099-01-01T00:00:00Z"}])
        git_calls = []
        _, head = publish.redeploy("abc", runner=lambda a, cwd=None: git_calls.append(a), api=api,
                                   dispatch=lambda: None, sleep=lambda s: None)
        self.assertEqual(head, "def")
        self.assertEqual(git_calls[-2:], [["merge-base", "--is-ancestor", "abc", "def"], ["merge", "--ff-only", "def"]])

    def test_failed_redeploy_raises(self):
        api, _ = self.api_for([{"id": 9, "status": "completed", "conclusion": "failure",
                                "head_sha": "abc", "created_at": "2099-01-01T00:00:00Z"}])
        with self.assertRaises(publish.PublishError):
            publish.redeploy("abc", runner=lambda a, cwd=None: "", api=api, dispatch=lambda: None, sleep=lambda s: None)


class PublishSelfHeal(unittest.TestCase):
    """發布第一次失敗 → 自動重新部署 → 成功就不列「需要 Eric 決定」"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.st = RunState.create("production", state_dir=self.tmp.name)
        self.saved = {k: getattr(publish, k) for k in ("changed_paths", "commit_and_push", "wait_for_actions", "redeploy")}
        self.saved_verify = patrol.verify_publication
        publish.changed_paths = lambda paths, **kw: ["data/schedule.json"]
        publish.commit_and_push = lambda paths, msg, **kw: "abc"

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(publish, k, v)
        patrol.verify_publication = self.saved_verify
        self.tmp.cleanup()

    def fail_actions(self, sha, **kw):
        raise publish.PublishError("Actions 1 結論 failure")

    def test_recovers_and_clears_for_eric(self):
        publish.wait_for_actions = self.fail_actions
        publish.redeploy = lambda sha, **kw: ({"id": 2}, "def")
        verified = []
        patrol.verify_publication = lambda st, sha, action: verified.append((sha, action["id"]))
        self.st.ask_eric("發布未完成：Actions 1 結論 failure")  # 前一次 next 留下的
        patrol.step_publish(self.st)
        self.assertEqual(self.st.data["steps"]["publish"]["status"], "done")
        self.assertEqual(self.st.data["publication"]["state"], "verified")
        self.assertEqual(verified, [("def", 2)])
        self.assertEqual(self.st.data["forEric"], [])
        self.assertTrue(self.st.data["autoRecovered"])

    def test_recovery_failure_stops_with_reason(self):
        publish.wait_for_actions = self.fail_actions

        def bad(sha, **kw):
            raise publish.PublishError("重新部署 Actions 2 結論 failure")
        publish.redeploy = bad
        patrol.step_publish(self.st)
        self.assertEqual(self.st.data["steps"]["publish"]["status"], "failed")
        self.assertEqual(self.st.data["forEric"], [], "單次失敗由下一輪補發")
        self.assertIn("重新部署 Actions 2", self.st.data["willRetry"][0])

    def test_two_failed_rounds_tell_eric(self):
        publish.wait_for_actions = self.fail_actions

        def bad(sha, **kw):
            raise publish.PublishError("重新部署 Actions 2 結論 failure")
        publish.redeploy = bad
        earlier = self.st.dir.parent / "0000-00-00_0000" / "state.json"
        earlier.parent.mkdir(parents=True)
        earlier.write_text(json.dumps({"mode": self.st.mode, "publication": {"state": "blocked"}}))
        patrol.step_publish(self.st)
        self.assertIn("連續兩輪", self.st.data["forEric"][0])


def py311_violations(source):
    """Python 3.12 才允許的 f-string：大括號內再用同一種引號（Actions 用 3.11 會 SyntaxError）"""
    if not hasattr(tokenize, "FSTRING_START"):
        return []
    found = []
    stack = []
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        if tok.type == tokenize.FSTRING_START:
            quote = tok.string.lstrip("fFrRbBuU")
            if stack and (quote == stack[-1] or quote[0] == stack[-1][0] and len(stack[-1]) == 1):
                found.append(tok.start[0])
            stack.append(quote)
        elif tok.type == tokenize.FSTRING_END:
            stack.pop()
        elif tok.type == tokenize.STRING and stack:
            quote = tok.string.lstrip("fFrRbBuU")[:3]
            quote = quote if quote in ('"""', "'''") else quote[0]
            outer = stack[-1]
            if quote == outer or (len(outer) == 1 and quote[0] == outer):
                found.append(tok.start[0])
    return found


@unittest.skipUnless(hasattr(tokenize, "FSTRING_START"), "需 Python 3.12 以上的 tokenize 才能檢查")
class Python311Compat(unittest.TestCase):
    """10/27：report.py 的 f"{len(agy["commits"])}" 在本機 3.14 正常、Actions 3.11 語法錯誤"""

    def test_detector_catches_the_incident(self):
        self.assertEqual(py311_violations('x = f"agy {len(agy["commits"])} 筆"\n'), [1])
        self.assertEqual(py311_violations("x = f\"agy {len(agy['commits'])} 筆\"\n"), [])

    def test_all_python_files(self):
        problems = []
        for path in sorted(list((ROOT / "scripts").rglob("*.py")) + list((ROOT / "tests").glob("*.py"))):
            if ".bak" in path.name:
                continue
            for line in py311_violations(path.read_text(encoding="utf-8")):
                problems.append(f"{path.relative_to(ROOT)}:{line}")
        self.assertEqual(problems, [], "這些 f-string 在 GitHub Actions 的 Python 3.11 會語法錯誤")



class DivergedMain(unittest.TestCase):
    """10/30：commit 在 main 以外 rebase 後推上去，本機 main 留舊版，ff-only 連 4 天失敗"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.origin, self.local, self.other = base / "origin.git", base / "local", base / "other"
        preflight.git(["init", "-q", "--bare", "-b", "main", str(self.origin)], cwd=base)
        preflight.git(["clone", "-q", str(self.origin), str(self.local)], cwd=base)
        preflight.git(["config", "user.email", "t@t"], cwd=self.local)
        preflight.git(["config", "user.name", "t"], cwd=self.local)
        self.commit(self.local, "data.txt", "1", "base")
        preflight.git(["push", "-q", "origin", "HEAD:main"], cwd=self.local)
        preflight.git(["clone", "-q", str(self.origin), str(self.other)], cwd=base)

    def tearDown(self):
        self.tmp.cleanup()

    def commit(self, repo, name, text, msg):
        Path(repo, name).write_text(text)
        preflight.git(["add", name], cwd=repo)
        preflight.git(["-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", msg], cwd=repo)

    def remote_moves_on(self):
        """Actions 在遠端推資料 commit"""
        self.commit(self.other, "data.txt", "2", "actions")
        preflight.git(["push", "-q", "origin", "HEAD:main"], cwd=self.other)

    def test_fast_forward_unchanged(self):
        self.remote_moves_on()
        preflight.git(["fetch", "-q", "origin"], cwd=self.local)
        self.assertIsNone(preflight.sync_main(self.local))
        self.assertEqual(Path(self.local, "data.txt").read_text(), "2")

    def test_equivalent_commit_is_realigned_with_backup(self):
        self.commit(self.local, "accounts.txt", "x", "remove source")
        old = preflight.git(["rev-parse", "--short", "HEAD"], cwd=self.local)
        self.remote_moves_on()
        # 同一筆修改在別處 rebase 後推上去
        preflight.git(["pull", "-q", "--rebase", "origin", "main"], cwd=self.other)
        self.commit(self.other, "accounts.txt", "x", "remove source")
        preflight.git(["push", "-q", "origin", "HEAD:main"], cwd=self.other)
        Path(self.local, "notes.md").write_text("未提交")
        preflight.git(["fetch", "-q", "origin"], cwd=self.local)
        note = preflight.sync_main(self.local, today="261103")
        self.assertIn("已自動對齊", note)
        self.assertEqual(preflight.git(["rev-parse", "HEAD"], cwd=self.local),
                         preflight.git(["rev-parse", "origin/main"], cwd=self.local))
        self.assertEqual(preflight.git(["rev-parse", "--short", f"backup/main-{old}-261103"], cwd=self.local), old)
        self.assertEqual(Path(self.local, "notes.md").read_text(), "未提交")

    def test_unique_local_commit_is_merged(self):
        self.commit(self.local, "only-here.txt", "y", "local only")
        self.remote_moves_on()
        preflight.git(["fetch", "-q", "origin"], cwd=self.local)
        note = preflight.sync_main(self.local, today="261213")
        self.assertIn("已和 origin/main 合併", note)
        self.assertEqual(Path(self.local, "data.txt").read_text(), "2")
        self.assertEqual(Path(self.local, "only-here.txt").read_text(), "y")

    def test_code_conflict_still_stops_and_leaves_tree_clean(self):
        self.commit(self.local, "data.txt", "local", "local edit")
        head = preflight.git(["rev-parse", "HEAD"], cwd=self.local)
        self.remote_moves_on()
        preflight.git(["fetch", "-q", "origin"], cwd=self.local)
        with self.assertRaises(preflight.PreflightError) as ctx:
            preflight.sync_main(self.local)
        self.assertIn("互相衝突", str(ctx.exception))
        self.assertEqual(preflight.git(["rev-parse", "HEAD"], cwd=self.local), head)
        self.assertEqual(preflight.git(["status", "--porcelain"], cwd=self.local), "")

    def test_schedule_conflict_is_merged_by_card(self):
        def cards(*rows):
            return json.dumps([{"id": i, "date": "2026-12-20", "n": n} for i, n in rows], indent=2)
        (Path(self.local, "data")).mkdir()
        self.commit(self.local, "data/schedule.json", cards(("a", 1), ("old", 1)), "cards")
        preflight.git(["push", "-q", "origin", "HEAD:main"], cwd=self.local)
        preflight.git(["pull", "-q", "origin", "main"], cwd=self.other)
        self.commit(self.other, "data/schedule.json", cards(("a", 2)), "updater removes old")
        preflight.git(["push", "-q", "origin", "HEAD:main"], cwd=self.other)
        self.commit(self.local, "data/schedule.json", cards(("a", 1), ("old", 1), ("new", 1)), "patrol adds")
        preflight.git(["fetch", "-q", "origin"], cwd=self.local)
        self.assertIn("資料檔衝突已自動處理", preflight.sync_main(self.local, today="261213"))
        merged = {c["id"]: c["n"] for c in json.loads(Path(self.local, "data/schedule.json").read_text())}
        self.assertEqual(merged, {"a": 2, "new": 1})



class SelfHandling(unittest.TestCase):
    def test_transient_error_is_retried(self):
        calls, waits = [], []

        def flaky():
            calls.append(1)
            if len(calls) < 3:
                raise publish.PublishError("error connecting to api.github.com")
            return "ok"
        self.assertEqual(publish.retry(flaky, sleep=waits.append), "ok")
        self.assertEqual(waits, [30, 90])

    def test_real_failure_is_not_retried(self):
        def bad():
            raise publish.PublishError("Actions 1 結論 failure")
        with self.assertRaises(publish.PublishError):
            publish.retry(bad, sleep=lambda s: self.fail("不該等待"))

    def test_open_gap_stops_at_last_finished_day(self):
        with tempfile.TemporaryDirectory() as tmp:
            days = Path(tmp) / "days"
            days.mkdir()
            for day, done in (("2026-12-08", True), ("2026-12-09", False), ("2026-12-10", True), ("2026-12-12", False)):
                (days / f"{day}_shadow.json").write_text(json.dumps({"runId": day, "finished": done}))
            gap = state.open_gap("shadow", tmp, at=datetime(2026, 12, 13, 3, 0, tzinfo=timezone(timedelta(hours=8))))
            self.assertEqual(gap, ["2026-12-12", "2026-12-11"])

    def test_expired_cards_are_pruned_and_counted(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "data").mkdir()
            cards = [{"id": "gone", "date": "2026-12-12"}, {"id": "stay", "date": "2026-12-12", "endDate": "2026-12-20"}]
            (root / "data/schedule.json").write_text(json.dumps(cards))
            st = SimpleNamespace(data={"stats": {}, "day": "2026-12-13", "startedAt": "2026-12-13T03:00:00+08:00"})
            patrol.prune_expired(st, root)
            self.assertEqual([c["id"] for c in json.loads((root / "data/schedule.json").read_text())], ["stay"])
            self.assertEqual(st.data["stats"]["expiredRemoved"], 1)


class RetryAndRequeue(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.st = RunState.create("dry-run", state_dir=self.tmp.name)
        # 沒設 workRoot 時 patrol 會寫到正式資料夾（2026-12-13 把 schedule.json 寫成空表並部署出去）
        self.st.data["workRoot"] = str(Path(self.tmp.name) / "work")
        self.assertNotEqual(patrol.work_root(self.st), patrol.ROOT)
        self.saved = (patrol.ev_mod.EvidenceStore, patrol.FAR_FUTURE, patrol.REQUEUE, patrol.upgrade_coverage)
        patrol.upgrade_coverage = lambda *a: None

        class Store:
            images = {}
            def __init__(self, *a): pass
            def image_done(self, sha): return True
            def remember_image(self, *a): pass
            def remember_judgment(self, *a): pass
            def remember_retry(self, *a): return 1
            def save(self): pass
        patrol.ev_mod.EvidenceStore = Store
        patrol.FAR_FUTURE = Path(self.tmp.name) / "far.json"
        patrol.REQUEUE = Path(self.tmp.name) / "requeue.json"

    def tearDown(self):
        patrol.ev_mod.EvidenceStore, patrol.FAR_FUTURE, patrol.REQUEUE, patrol.upgrade_coverage = self.saved
        self.tmp.cleanup()

    def test_missing_post_is_resent_once_then_left_for_next_run(self):
        write_json(patrol.work_root(self.st) / "data/schedule.json", [])
        item = {"postKey": "threads:x:1", "revision": "r", "url": "u", "text": "心得", "datetime": None, "images": []}
        pack, out = self.st.dir / "judge/batch_01.json", self.st.dir / "judge/proposals_01.json"
        write_json(pack, {"batch": 1, "round": 1, "items": [item]})
        write_json(out, {"dispositions": []})
        write_json(self.st.dir / "selected.json", [item])
        write_json(self.st.dir / "items.json", [item])
        self.st.data["judgeBatches"] = [{"batch": 1, "round": 1, "pack": str(pack), "output": str(out)}]
        self.st.data["stats"]["pack"] = {}
        self.assertIsNone(patrol.step_check(self.st))
        batches = self.st.data["judgeBatches"]
        self.assertEqual(len(batches), 2)
        self.assertEqual([i["postKey"] for i in read_json(batches[1]["pack"])["items"]], ["threads:x:1"])
        write_json(batches[1]["output"], {"dispositions": []})
        patrol.step_check(self.st)
        self.assertEqual(len(self.st.data["judgeBatches"]), 2, "只重送一次")
        self.assertEqual(len(read_json(self.st.dir / "check.json")["missing"]), 1)
        self.assertEqual(self.st.data["forEric"], [])
        self.assertTrue(self.st.data["willRetry"])

    def test_requeued_post_joins_the_round_until_expiry(self):
        row = {"source": "threads:x", "postKey": "threads:x:9", "url": "u", "datetime": None, "text": "12/20 保安宮"}
        write_json(patrol.REQUEUE, [{**row, "until": "9999-01-01"}, {**row, "postKey": "threads:x:8", "until": "2000-01-01"}])
        edir = Path(self.tmp.name) / "ev"
        write_json(edir / "threads_x.json", {"posts": [{"postKey": "threads:x:1"}]})
        added = patrol.load_requeue(self.st, edir, set())
        self.assertEqual([i["postKey"] for i in added], ["threads:x:9"])
        self.assertEqual([p["postKey"] for p in read_json(edir / "threads_x.json")["posts"]], ["threads:x:1", "threads:x:9"])

class WipedScheduleGuard(unittest.TestCase):
    def test_refuses_to_publish_an_emptied_card_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "data").mkdir()
            old = json.dumps([{"id": str(n)} for n in range(33)])
            path = Path(tmp) / "data/schedule.json"
            path.write_text("[]")
            with self.assertRaises(publish.PublishError):
                publish.check_not_wiped(tmp, lambda args, cwd=None: old)
            path.write_text(json.dumps([{"id": str(n)} for n in range(30)]))
            publish.check_not_wiped(tmp, lambda args, cwd=None: old)


class WeeklyRange(unittest.TestCase):
    def test_weekday_inside_range(self):
        quote = "魚美人 2026/12/09～2026/12/26 每週三、五、六晚間八點"
        match = patrol.add_card.match_date_in_quote
        from datetime import date
        self.assertTrue(match(date(2026, 12, 16), quote))   # 週三
        self.assertTrue(match(date(2026, 12, 26), quote))   # 週六
        self.assertFalse(match(date(2026, 12, 17), quote))  # 週四
        self.assertFalse(match(date(2026, 12, 30), quote))  # 期間外


if __name__ == "__main__":
    unittest.main()
