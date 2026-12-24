"""patrol-v2 回歸案例（設計稿 §10 的 21 個案例，取自 2026-10-19～10-24 真實錯誤）。

案例 1、2、7 的讀取器部分在 tests/test_social_capture.mjs（含動態列表的 Edge 實測）；
這裡測 Python 端的判定、驗證、寫入、狀態機與發布防呆。
"""
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import date, datetime, timedelta
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT))

import add_card  # noqa: E402
import patrol  # noqa: E402
import patrol_progress  # noqa: E402
from patrol_v2 import apply as apply_mod  # noqa: E402
from patrol_v2 import sources  # noqa: E402
from patrol_v2 import evidence, preflight, publish, state  # noqa: E402
from patrol_v2.common import TPE, text_revision  # noqa: E402
from patrol_v2.validate import validate_batch  # noqa: E402

TODAY = date(2026, 10, 23)

SHUIMEN_TEXT = (" 演出時間異動公告 因薔琵來勢洶洶 演出時間調整如下 今天10/23 下午 3:30 開始扮仙 接著連續演出至下午 6:30 左右 "
                "另外，因戲台遭受毀損 演出地點改至廟內進行 請大家留意唷！ 南廠水門宫 時間：10/23-10/24 地點：台南市南區仁南街86號 "
                "10/24 演出時間下午5:00開始扮仙接著演出 顯示較少")
SHUIMEN_URL = "https://www.facebook.com/photo/?fbid=1650076190464636"
SHUIMEN_CARD = {
    "id": "mhy-tian-2026-10-23-shuimen", "date": "2026-10-23", "endDate": "2026-10-24",
    "dateFormatted": "國曆：2026/10/23（五）–2026/10/24（六）", "daysAway": 0,
    "time": "未公布；請洽劇團或廟方", "troupe": "明華園天字戲劇團", "genre": "歌仔戲", "artist": "未公布",
    "title": "水門宮外台｜劇目未公布", "category": "廟口外台", "badgeType": "temple", "verifyStatus": "community",
    "verifyLabel": "📣", "location": "臺南市南區文南里仁南街86號（水門宮）", "region": "南部", "status": "x",
    "description": "x", "link": SHUIMEN_URL, "sourceUrl": SHUIMEN_URL, "tags": ["明華園天字戲劇團"],
}
XINYING_OLD_TEXT = ("yuzhongluo 羅裕誴歌劇團 2026-10-14 南瀛藝術節 10月24日（六）下午3點~薪瀛舞台展演 新營文化中心演藝廳前 "
                    "八方傳統藝陣創新藝團 八家將+聖王再現 44 2 1")
XINYING_CARD = {
    "id": "auto-20261024-84da22bc", "date": "2026-10-24", "dateFormatted": "2026/10/24", "daysAway": 1, "time": "16:30",
    "troupe": "羅裕誴歌劇團", "genre": "歌仔戲", "artist": "未公布", "title": "府城有神・人間有情", "category": "戶外公演",
    "badgeType": "outdoor", "verifyStatus": "community", "verifyLabel": "📣", "location": "新營文化中心演藝廳前「薪瀛舞台」",
    "region": "南部", "status": "x", "description": "x", "link": "https://www.threads.com/@yuzhongluo/post/De1UV_Ikxkl",
    "sourceUrl": "https://www.threads.com/@yuzhongluo/post/De1UV_Ikxkl", "tags": ["羅裕誴歌劇團"],
}
SUNHOPE_TEXT = (" 尚和秋冬開演啦！！！ 外部公演 9/20（日）《紅塵觀音－戶外版》 10/11（日）《正庄・千波之神》 11/29（日）《西遊記之芭蕉密碼》 "
                "田和越・茶劇場 10/24（六）《茶靈系列》下午沉浸式茶戲體驗 11/7（六）－11/8（日）《寒窯之外》 "
                "詳細時間、地點及購票／報名方式，請依圖片資訊為準 #尚和歌仔戲劇團 #歌仔戲")


def item(post_key, text, url="", dt=None, images=None, source=None):
    it = {"postKey": post_key, "source": source or ":".join(post_key.split(":")[:2]), "url": url, "datetime": dt,
          "text": text, "images": images or [], "knownImageReadings": []}
    it["revision"] = text_revision(text, [i["sha256"] for i in images or []])
    return it


def pack_of(*items):
    return {"batch": 1, "items": list(items), "cards": []}


def disp(it, decision, events=(), reason="測試"):
    return {"postKey": it["postKey"], "revision": it["revision"], "decision": decision, "reason": reason, "events": list(events)}


def shuimen_event(action="confirm", sessions=None, location="台南市南區仁南街86號（水門宮廟內）"):
    return {
        "action": action, "targetCardId": SHUIMEN_CARD["id"], "genre": "歌仔戲", "eventType": "演出",
        "troupe": "明華園天字戲劇團", "title": "水門宮外台演出", "location": location,
        "sessions": sessions or [{"date": "2026-10-23", "kind": "扮仙", "time": "15:30"},
                                 {"date": "2026-10-24", "kind": "扮仙", "time": "17:00"}],
        "quote": SHUIMEN_TEXT.strip(), "evidence": [{"field": "sessions[1].time", "quote": "10/24 演出時間下午5:00開始扮仙"}],
    }


class CaseReader(unittest.TestCase):
    def test_01_02_21_social_state_failed_on_invariant_or_zero(self):
        # 案例1／2：守門帳號已知貼文不在輸出 → failed（不得回報成功）
        self.assertEqual(patrol.social_state({"posts": 9, "problems": ["known-post-missing"]}), "failed")
        self.assertEqual(patrol.social_state({"posts": 9, "problems": ["first-screen-lost"]}), "failed")
        # 案例21：1013.yr_ 0 篇 → failed
        self.assertEqual(patrol.social_state({"posts": 0, "problems": []}), "failed")
        self.assertEqual(patrol.social_state({"posts": 9, "problems": []}), "partial")

    def test_01_old_evidence_lacks_known_posts(self):
        data = json.loads((ROOT / "tests/fixtures/patrol_v2/threads_yuzhongluo_2026-10-24_0304.json").read_text(encoding="utf-8"))
        keys = {p["postKey"] for p in data["posts"]}
        watch = json.loads((ROOT / "scripts/patrol_v2/watch.json").read_text(encoding="utf-8"))
        self.assertIn("threads:yuzhongluo:De1UV_Ikxkl", {p["postKey"] for p in watch["threads:yuzhongluo"]})
        self.assertNotIn("threads:yuzhongluo:De1UV_Ikxkl", keys)


class CaseJudgment(unittest.TestCase):
    def test_03_shuimen_two_days_two_times_moved_inside(self):
        it = item("facebook:100063868113954:1650076190464636", SHUIMEN_TEXT, SHUIMEN_URL)
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "already-listed", [shuimen_event()])]}, [SHUIMEN_CARD], TODAY)
        self.assertEqual(res["confirmed"], [], "有差異不得列為一致")
        self.assertEqual(len(res["accepted"]), 1)
        change = res["accepted"][0]
        self.assertEqual(change["convertedFrom"], "confirm")
        self.assertIn("time", {d["field"] for d in change["diffs"]})
        # 經 add_card 寫入：兩天各自時間、扮仙標示
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "data").mkdir()
            (root / "docs/patrols").mkdir(parents=True)
            (root / "data/schedule.json").write_text(json.dumps([SHUIMEN_CARD], ensure_ascii=False), encoding="utf-8")
            (root / "data/facebook_accounts.json").write_text("[]", encoding="utf-8")
            edir = root / "ev"
            edir.mkdir()
            (edir / "facebook_100063868113954.json").write_text(json.dumps({"posts": [{"postKey": it["postKey"], "url": SHUIMEN_URL, "text": SHUIMEN_TEXT}]}, ensure_ascii=False), encoding="utf-8")
            change["changeId"] = "chg-001"
            out = apply_mod.apply_changes([change], {"chg-001": {"verdict": "approve"}}, root, edir, "2026-10-23",
                                          {it["postKey"]: "facebook:100063868113954"})
            self.assertEqual(out[0].get("exit"), 0, out)
            card = json.loads((root / "data/schedule.json").read_text(encoding="utf-8"))[0]
            self.assertEqual(card["time"], "10/23 15:30 扮仙、10/24 17:00 扮仙")
            self.assertEqual([s["time"] for s in card["sessions"]], ["15:30", "17:00"])

    def test_04_xinying_old_post_15_vs_card_1630(self):
        it = item("threads:yuzhongluo:DeeXP_umU6t", XINYING_OLD_TEXT, "https://www.threads.com/@yuzhongluo/post/DeeXP_umU6t",
                  "2026-10-14T20:16:54+08:00")
        ev = {"action": "confirm", "targetCardId": XINYING_CARD["id"], "genre": "歌仔戲", "eventType": "演出",
              "troupe": "羅裕誴歌劇團", "title": "南瀛藝術節演出", "location": "新營文化中心演藝廳前",
              "sessions": [{"date": "2026-10-24", "kind": "正戲", "time": "15:00"}], "quote": XINYING_OLD_TEXT}
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "already-listed", [ev])]}, [XINYING_CARD], TODAY)
        self.assertEqual(res["confirmed"], [])
        # 原文沒有異動字眼，add_card 一定擋 → 先送查證（11/03 起），不直接成為變更提案
        self.assertEqual(res["accepted"], [])
        self.assertIn("no-change-keyword", res["needsCheck"][0]["reason"])
        self.assertEqual(res["needsCheck"][0]["diffs"][0]["field"], "time")

    def test_05_wangfu_no_show_date(self):
        fields = add_card.format_sessions(
            [{"date": d, "kind": "正戲", "time": "未公布"} for d in ("2026-11-06", "2026-11-08", "2026-11-09", "2026-11-10")],
            ["2026-11-07"])
        self.assertEqual(fields["dateFormatted"], "2026/11/06、2026/11/08–2026/11/10（11/7 無演出）")
        self.assertEqual((fields["date"], fields["endDate"]), ("2026-11-06", "2026-11-10"))
        text = "王福宮 11/6–11/10 演出，11/7 休息無演出 地點：基隆市安樂區湖海路二段192號"
        it = item("facebook:x:1", text)
        ev = {"action": "add", "genre": "歌仔戲", "eventType": "演出", "troupe": "某劇團", "title": "王福宮演出",
              "location": "基隆市安樂區湖海路二段192號", "sessions": [{"date": "2026-11-07", "kind": "正戲", "time": "未公布"}],
              "noShowDates": ["2026-11-07"], "quote": text}
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "new", [ev])]}, [], TODAY)
        self.assertEqual(res["accepted"], [])
        self.assertIn("session-on-no-show-date", res["needsCheck"][0]["reason"])

    def test_06_little_fox_is_not_budaixi(self):
        text = "節目：偶偶偶劇團《小狐狸買手套》 場次：2026-12-04 19:30｜地點：文山劇場 簡介：親子 多元偶戲"
        it = item("opentix:2088104133013299200", text, "https://www.opentix.life/event/2088104133013299200", source="opentix:2088104133013299200")
        ev = {"action": "add", "genre": "布袋戲", "eventType": "演出", "troupe": "偶偶偶劇團", "title": "《小狐狸買手套》",
              "location": "文山劇場", "sessions": [{"date": "2026-12-04", "kind": "正戲", "time": "19:30"}], "quote": text}
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "new", [ev])]}, [], TODAY)
        self.assertEqual(res["accepted"], [])
        self.assertIn("puppet-not-budaixi", res["needsCheck"][0]["reason"])

    def test_13_14_sunhope_each_show_and_tea_experience(self):
        it = item("facebook:sunhope.fans:1716331140498595", SUNHOPE_TEXT, "https://www.facebook.com/photo/?fbid=1716331140498595")
        q1 = "11/29（日）《西遊記之芭蕉密碼》"
        q2 = "田和越・茶劇場 10/24（六）《茶靈系列》下午沉浸式茶戲體驗"
        base = {"genre": "歌仔戲", "troupe": "尚和歌仔戲劇團", "badgeType": "plan"}
        events = [
            {**base, "action": "add", "eventType": "演出", "title": "《西遊記之芭蕉密碼》", "location": "未公布",
             "sessions": [{"date": "2026-11-29", "kind": "正戲", "time": "未公布"}], "quote": q1},
            {**base, "action": "add", "eventType": "體驗", "title": "《茶靈系列》", "location": "田和越・茶劇場",
             "sessions": [{"date": "2026-10-24", "kind": "其他", "time": "未公布"}], "quote": q2},
        ]
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "new", events)]}, [], TODAY)
        self.assertEqual(len(res["accepted"]), 2, res)
        self.assertEqual(res["accepted"][1]["event"]["eventType"], "體驗")
        # 沒交代這篇 → 漏處置
        res2 = validate_batch(pack_of(it), {"dispositions": []}, [], TODAY)
        self.assertEqual(res2["missing"][0]["postKey"], it["postKey"])

    def test_15_threads_pager_is_not_a_date(self):
        text = "歡迎大家先記下時間🙌 我們戲台下相見！ 1 / 2 478 18 25 9"
        it = item("threads:the_rin.lpm:DdvZekJE9Mm", text)
        ev = {"action": "add", "genre": "歌仔戲", "eventType": "演出", "troupe": "x", "title": "戲台演出", "location": "戲台",
              "sessions": [{"date": "2027-01-02", "kind": "正戲", "time": "未公布"}], "quote": text}
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "new", [ev])]}, [], date(2026, 12, 20))
        self.assertEqual(res["accepted"], [])
        self.assertIn("date-not-in-quote", res["needsCheck"][0]["reason"])

    def test_16_same_show_two_accounts_one_card(self):
        t = "10/30 19:00 某某宮 尚和歌仔戲劇團 演出"
        a, b = item("threads:a:1", t, "https://a"), item("threads:b:2", t, "https://b")
        ev = {"action": "add", "genre": "歌仔戲", "eventType": "演出", "troupe": "尚和歌仔戲劇團", "title": "某某宮演出",
              "location": "某某宮", "sessions": [{"date": "2026-10-30", "kind": "正戲", "time": "19:00"}], "quote": t}
        res = validate_batch(pack_of(a, b), {"dispositions": [disp(a, "new", [ev]), disp(b, "new", [ev])]}, [], TODAY)
        self.assertEqual(len(res["accepted"]), 1)
        self.assertEqual(res["accepted"][0]["alsoSources"], ["https://b"])

    def test_17_same_day_same_place_different_troupe_not_merged(self):
        t = "10/30 19:00 某某宮 新劇團 演出"
        it = item("threads:a:1", t)
        card = {**SHUIMEN_CARD, "id": "c1", "date": "2026-10-30", "troupe": "別的劇團", "location": "某某宮"}
        card.pop("endDate")
        ev = {"action": "add", "genre": "歌仔戲", "eventType": "演出", "troupe": "新劇團", "title": "某某宮演出",
              "location": "某某宮", "sessions": [{"date": "2026-10-30", "kind": "正戲", "time": "19:00"}], "quote": t}
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "new", [ev])]}, [card], TODAY)
        self.assertEqual(len(res["accepted"]), 1)

    def test_18_fabricated_quote_rejected(self):
        it = item("threads:a:1", "今天天氣很好")
        ev = {"action": "add", "genre": "歌仔戲", "eventType": "演出", "troupe": "x", "title": "x演出", "location": "x",
              "sessions": [{"date": "2026-10-30", "kind": "正戲", "time": "19:00"}], "quote": "10/30 19:00 x 演出"}
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "new", [ev])]}, [], TODAY)
        self.assertIn("quote-not-in-post", res["rejected"][0]["reason"])

    def test_poster_reading_must_exist_for_image_facts(self):
        img = {"sha256": "a" * 64, "file": "/tmp/x.jpg"}
        it = item("facebook:x:9", "秋季戲路表如圖", images=[img])
        q = "11/2 19:30 某宮 某劇團"
        ev = {"action": "add", "genre": "歌仔戲", "eventType": "演出", "troupe": "某劇團", "title": "某宮演出", "location": "某宮",
              "sessions": [{"date": "2026-11-02", "kind": "正戲", "time": "19:30"}], "quote": q}
        no_reading = validate_batch(pack_of(it), {"dispositions": [disp(it, "new", [ev])]}, [], TODAY)
        self.assertIn("quote-not-in-post", no_reading["rejected"][0]["reason"])
        self.assertEqual(no_reading["needsCheck"][0]["reason"], "image-not-read")
        with_reading = validate_batch(pack_of(it), {"imageReadings": [{"sha256": "a" * 64, "legible": True, "reading": "第1列 " + q}],
                                                    "dispositions": [disp(it, "new", [ev])]}, [], TODAY)
        self.assertEqual(len(with_reading["accepted"]), 1)


class CaseCache(unittest.TestCase):
    def test_19_unchanged_post_not_resent_edit_resent(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = evidence.EvidenceStore(tmp)
            now_dt = datetime(2026, 10, 24, 5, tzinfo=TPE)
            post = {"postKey": "threads:a:1", "text": "10/30 演出", "datetime": "2026-10-23T10:00:00+08:00", "media": []}
            sel, _ = evidence.select_for_judgment([dict(post)], store, now_dt, "r1")
            self.assertEqual(len(sel), 1)
            store.remember_judgment(sel[0]["revision"], post["postKey"], {"decision": "not-event"}, "r1")
            sel2, skipped = evidence.select_for_judgment([dict(post)], store, now_dt, "r2")
            self.assertEqual(sel2, [])
            self.assertEqual(skipped["unchanged-judged"], 1)
            sel3, _ = evidence.select_for_judgment([{**post, "text": "10/30 演出 改至廟內"}], store, now_dt, "r3")
            self.assertEqual(len(sel3), 1)
            self.assertEqual(sel3[0]["changeStatus"], "changed")


class CaseRunControl(unittest.TestCase):
    def test_08_same_day_second_trigger_is_done(self):
        with tempfile.TemporaryDirectory() as tmp:
            st = state.RunState.create("dry-run", tmp)
            state.acquire_lock(st.run_id, tmp)
            st.finish("ok")
            again = state.find_today("dry-run", tmp)
            self.assertTrue(again.data["finished"])
            with self.assertRaises(FileExistsError):
                state.RunState.create("dry-run", tmp, at=datetime.fromisoformat(st.data["startedAt"]))

    def test_09_live_lock_blocks_stale_lock_taken_over(self):
        with tempfile.TemporaryDirectory() as tmp:
            state.acquire_lock("run-a", tmp)
            with self.assertRaises(state.LockBusy):
                state.acquire_lock("run-b", tmp)
            later = datetime.now(TPE) + timedelta(minutes=30)
            previous = state.acquire_lock("run-b", tmp, at=later)
            self.assertEqual(previous["runId"], "run-a")

    def test_10_network_failure_bounded_retry(self):
        calls = []

        def runner(args, cwd=None, check=True):
            calls.append(args)
            raise preflight.PreflightError("Could not resolve host: github.com")
        with self.assertRaises(preflight.PreflightError) as ctx:
            preflight.fetch_with_retry(runner=runner, wait=0)
        self.assertEqual(len(calls), 3)
        self.assertIn("連續失敗", str(ctx.exception))

    def test_20_not_on_main_stops(self):
        def runner(args, cwd=None, check=True):
            return {"rev-parse": "wip/011"}.get(args[0], "")
        with self.assertRaises(preflight.PreflightError) as ctx:
            preflight.check_production(runner=runner)
        self.assertIn("不在 main", str(ctx.exception))

    def test_20_ff_failure_stops(self):
        def runner(args, cwd=None, check=True):
            if args[0] == "merge":
                raise preflight.PreflightError("fatal: Not possible to fast-forward, aborting.")
            return "main" if args[0] == "rev-parse" else ""
        with self.assertRaises(preflight.PreflightError):
            preflight.check_production(runner=runner)


class CasePublish(unittest.TestCase):
    def test_11_actions_other_sha_not_accepted(self):
        api = lambda path: {"workflow_runs": [{"id": 1, "head_sha": "other", "path": publish.WORKFLOW_PATH,  # noqa: E731
                                               "status": "completed", "conclusion": "success"}]}
        with self.assertRaises(publish.PublishError):
            publish.wait_for_actions("abc123", api=api, timeout=0, interval=1, sleep=lambda s: None)

    def test_11_failed_actions_raises(self):
        api = lambda path: {"workflow_runs": [{"id": 2, "head_sha": "abc", "path": publish.WORKFLOW_PATH,  # noqa: E731
                                               "status": "completed", "conclusion": "failure"}]}
        with self.assertRaises(publish.PublishError):
            publish.wait_for_actions("abc", api=api, timeout=0, interval=1, sleep=lambda s: None)

    def test_12_public_files_stale_not_match(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for rel in patrol_progress.PUBLIC_FILES:
                (root / rel).parent.mkdir(parents=True, exist_ok=True)
                (root / rel).write_text("new", encoding="utf-8")
            res = patrol_progress.compare_public(root=root, fetcher=lambda url: b"old")
            self.assertFalse(res["allMatch"])

    def test_forbidden_git_and_exact_staging(self):
        with self.assertRaises(publish.PublishError):
            publish.git(["add", "."])
        with self.assertRaises(publish.PublishError):
            publish.git(["push", "--force", "origin", "main"])
        with self.assertRaises(publish.PublishError):
            publish.stage_exact(["ISSUES_REVIEW.md"], runner=lambda *a, **k: "")
        outputs = {"add": "", "diff": "data/schedule.json\nsomething_else.md"}
        with self.assertRaises(publish.PublishError):
            publish.stage_exact(["data/schedule.json"], runner=lambda args, cwd=None: outputs[args[0]])


class CaseSessionsFormat(unittest.TestCase):
    def test_banxian_and_main_separate(self):
        f = add_card.format_sessions([{"date": "2026-10-30", "kind": "正戲", "time": "19:30"},
                                      {"date": "2026-10-30", "kind": "扮仙", "time": "19:00"}])
        self.assertEqual(f["time"], "10/30 19:00 扮仙、10/30 19:30 正戲")
        self.assertIsNone(f["endDate"])


if __name__ == "__main__":
    unittest.main()


class CaseOpentix(unittest.TestCase):
    def test_sitemap_and_jsonld(self):
        from patrol_v2 import sources
        xml = (b'<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
               b'<url><loc>https://www.opentix.life/event/2088104133013299200</loc><lastmod>2026-10-24T01:00:00.000Z</lastmod></url>'
               b'<url><loc>https://www.opentix.life/article/1</loc></url></urlset>')
        self.assertEqual(sources.parse_sitemap(xml), {"2088104133013299200": "2026-10-24T01:00:00.000Z"})
        page = ('<script type="application/ld+json">{"@type":"BreadcrumbList"}</script>'
                '<script data-n-head="ssr" type="application/ld+json">{"@context":"http://schema.org","@type":"Event",'
                '"name":"某歌仔戲團《測試》","description":"歌仔戲&amp;nbsp;新編","organizer":[{"@type":"Organization","name":"某主辦"}],'
                '"startDate":"2026-12-04T19:30:00","location":{"@type":"Place","name":"文山劇場","address":{"addressLocality":"臺北市","streetAddress":"景文街32號"}}}</script>')
        info = sources.parse_event_page(page)
        self.assertEqual(info["name"], "某歌仔戲團《測試》")
        self.assertTrue(sources.is_opera_related(info))
        self.assertIn("場次：2026-12-04 19:30｜地點：文山劇場（臺北市 景文街32號）", sources.opentix_text(info))
        self.assertFalse(sources.is_opera_related({"name": "偶偶偶劇團《小狐狸買手套》", "description": "多元偶戲", "organizers": []}))


class CaseTwoRoundImages(unittest.TestCase):
    def test_needs_images_requested_not_judged(self):
        it = item("facebook:x:7", "十一月戲路如圖")
        it["imageCount"] = 2
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "needs-images")]}, [], TODAY)
        self.assertEqual(res["imageRequests"], ["facebook:x:7"])
        self.assertEqual(res["dispositions"], [])
        it2 = item("facebook:x:8", "沒有圖的貼文")
        res2 = validate_batch(pack_of(it2), {"dispositions": [disp(it2, "needs-images")]}, [], TODAY)
        self.assertEqual(res2["rejected"][0]["reason"], "needs-images-but-no-images")


class CaseDuplicate(unittest.TestCase):
    def test_same_troupe_same_title_different_place_wording(self):
        from patrol_v2.validate import find_duplicate
        ev = {"troupe": "羅裕誴歌劇團", "title": "《府城有神・人間有情》（歌仔戲與藝陣）", "location": "演藝廳戶外廣場大舞台（新營）",
              "sessions": [{"date": "2026-10-24"}]}
        card = {**XINYING_CARD, "title": "《府城有神・人間有情》"}
        self.assertEqual(find_duplicate(ev, [card]), XINYING_CARD["id"])


class CaseAlreadyPast(unittest.TestCase):
    def test_same_day_show_already_over_not_added(self):
        t = "10/24（六）16:30 新營文化中心 羅裕誴歌劇團 演出"
        it = item("threads:yuzhongluo:x", t)
        ev = {"action": "add", "genre": "歌仔戲", "eventType": "演出", "troupe": "羅裕誴歌劇團", "title": "新營演出",
              "location": "新營文化中心", "sessions": [{"date": "2026-10-24", "kind": "正戲", "time": "16:30"}], "quote": t}
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "new", [ev])]}, [], date(2026, 10, 24), "23:41")
        self.assertIn("already-past", res["needsCheck"][0]["reason"])


class CaseRevisionStable(unittest.TestCase):
    def test_relative_time_and_counts_do_not_change_revision(self):
        a = text_revision("yuzhongluo 陳昭瑋 5天 小琉球朋友們看過來 31 4", ["x"])
        b = text_revision("yuzhongluo 陳昭瑋 6天 小琉球朋友們看過來 31 5", ["x"])
        self.assertEqual(a, b)
        self.assertNotEqual(a, text_revision("yuzhongluo 陳昭瑋 6天 小琉球朋友們看過來 改至廟內 31 5", ["x"]))
        # 日期與時間不可被當成相對時間刪掉
        self.assertNotEqual(text_revision("10/24 16:30 演出"), text_revision("10/24 17:30 演出"))

    def test_moc_duplicate_uid_collapsed(self):
        from patrol_v2 import sources
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "moc.json"
            rec = {"UID": "u1", "title": "掌藝薪傳", "masterUnit": ["陳錫煌傳統掌中劇團"], "showInfo": []}
            path.write_text(json.dumps({"fetchedAt": "2026-10-25T09:00:00+08:00", "total": 1500, "records": [rec, rec, rec]}), encoding="utf-8")
            items, _ = sources.collect_moc(path, datetime(2026, 10, 25, 10, tzinfo=TPE))
            self.assertEqual(len(items), 1)
            self.assertIn("主辦：陳錫煌傳統掌中劇團", items[0]["text"])

    def test_moc_threshold_matches_updater(self):
        import updater
        from patrol_v2 import sources
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "moc.json"
            for total, flagged in ((updater.MIN_CULTURE_RECORDS, False), (updater.MIN_CULTURE_RECORDS - 1, True)):
                path.write_text(json.dumps({"fetchedAt": "2026-10-25T09:00:00+08:00", "total": total, "records": []}), encoding="utf-8")
                _, info = sources.collect_moc(path, datetime(2026, 10, 25, 10, tzinfo=TPE))
                self.assertEqual("低於" in json.dumps(info, ensure_ascii=False), flagged, info)


class CaseMissedRun(unittest.TestCase):
    def test_missed_previous_day_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            d1 = datetime(2026, 10, 25, 5, 10, tzinfo=TPE)
            st = state.RunState.create("shadow", tmp, at=d1)
            st.finish("ok")
            # 10/26 沒跑；10/27 開始時要抓到
            self.assertEqual(state.missed_days("shadow", tmp, at=datetime(2026, 10, 27, 5, 10, tzinfo=TPE)),
                             ["2026-10-26：沒有執行紀錄（漏跑）"])
            # 第一次執行之前的日子不算漏跑
            self.assertEqual(state.missed_days("shadow", tmp, at=datetime(2026, 10, 26, 5, 10, tzinfo=TPE)), [])


class CaseTriage(unittest.TestCase):
    """11/03：過期貼文、遠期場次不該混在待查裡"""

    TEXT = "某劇團 11/1（日）、11/20（五）19:00 某某宮廣場 演出《戲名》；2027/6/5 14:30 臺灣戲曲中心《遠期戲》"

    def ev(self, dates, title="《戲名》", location="某某宮廣場", time="19:00"):
        return {"action": "add", "genre": "歌仔戲", "eventType": "演出", "troupe": "某劇團", "title": title, "location": location,
                "sessions": [{"date": d, "kind": "正戲", "time": time} for d in dates], "quote": self.TEXT}

    def test_all_past_is_expired_not_needs_check(self):
        it = item("threads:x:1", self.TEXT)
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "new", [self.ev(["2026-11-01"])])]}, [], date(2026, 11, 3))
        self.assertEqual((len(res["expired"]), res["needsCheck"], res["accepted"]), (1, [], []))

    def test_judge_expired_decision_is_settled(self):
        it = item("threads:x:1", self.TEXT)
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "expired")]}, [], date(2026, 11, 3))
        self.assertEqual(res["expired"][0]["reason"], "judge-expired")
        self.assertEqual(len(res["dispositions"]), 1)
        self.assertEqual(res["needsCheck"], [])

    def test_past_sessions_dropped_upcoming_kept(self):
        it = item("threads:x:1", self.TEXT)
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "new", [self.ev(["2026-11-01", "2026-11-20"])])]}, [], date(2026, 11, 3))
        self.assertEqual(len(res["accepted"]), 1, res)
        self.assertEqual([s["date"] for s in res["accepted"][0]["event"]["sessions"]], ["2026-11-20"])

    def test_far_future_held_then_revalidated(self):
        it = item("threads:x:2", self.TEXT)
        far = self.ev(["2027-06-05"], "《遠期戲》", "臺灣戲曲中心", "14:30")
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "new", [far])]}, [], date(2026, 11, 3))
        self.assertEqual((len(res["farFuture"]), res["needsCheck"]), (1, []))
        with tempfile.TemporaryDirectory() as tmp:
            st = mock.Mock(mode="production", dir=Path(tmp), run_id="r1")
            path = Path(tmp) / "far_future.json"
            with mock.patch.object(patrol, "FAR_FUTURE", path), mock.patch.object(patrol, "EVIDENCE_DIR", Path(tmp) / "ev"):
                merged = {"accepted": [], "confirmed": [], "needsCheck": [], "rejected": [], "expired": [], "farFuture": res["farFuture"]}
                patrol.far_future_pass(st, merged, [], date(2026, 11, 3))
                self.assertEqual(len(json.loads(path.read_text())), 1)
                self.assertNotIn("item", merged["farFuture"][0])
                # 隔年 2 月：進入 120 天內，用當時原文重驗、併入本輪變更
                merged = {"accepted": [], "confirmed": [], "needsCheck": [], "rejected": [], "expired": [], "farFuture": []}
                patrol.far_future_pass(st, merged, [], date(2027, 2, 10))
                self.assertEqual(len(merged["accepted"]), 1)
                self.assertTrue(merged["accepted"][0]["fromFarFuture"])
                # 寫入前：暫存保留，原文併進本輪（審查包、add_card 才找得到）
                kept = json.loads(path.read_text())
                self.assertEqual((len(kept), kept[0]["returned"]), (1, True))
                self.assertEqual([i["postKey"] for i in json.loads((Path(tmp) / "items.json").read_text())], ["threads:x:2"])
                self.assertTrue((Path(tmp) / "ev" / "r1" / "threads_x.json").exists())
                # 寫入成功才移出
                change = {**merged["accepted"][0], "changeId": "chg-001"}
                patrol.settle_far_future(st, {"accepted": [change]}, [{"changeId": "chg-001", "exit": 0}], {})
                self.assertEqual(json.loads(path.read_text()), [])

    def test_far_future_returns_with_poster_reading(self):
        sha = "a" * 64
        e = {"item": {"postKey": "threads:x:9", "url": "u", "text": "節目表", "source": "threads:x",
                      "images": [{"sha256": sha, "file": "/tmp/p.webp"}], "knownImageReadings": []},
             "imageReadings": [{"sha256": sha, "legible": True, "reading": "4/15 某劇團"}]}
        with tempfile.TemporaryDirectory() as tmp:
            st = mock.Mock(mode="production", dir=Path(tmp), run_id="r1")
            with mock.patch.object(patrol, "EVIDENCE_DIR", Path(tmp) / "ev"):
                patrol.add_items_to_run(st, [patrol.with_stored_images(e)])
            post = json.loads((Path(tmp) / "ev" / "r1" / "threads_x.json").read_text())["posts"][0]
            self.assertEqual(post["imageReadings"], [{"sha256": sha, "reading": "4/15 某劇團"}])
            self.assertEqual(json.loads((Path(tmp) / "items.json").read_text())[0]["media"][0]["sha256"], sha)

    def test_dot_date_needs_weekday(self):
        day = date(2026, 12, 21)
        self.assertTrue(patrol.add_card.match_date_in_quote(day, "鴻明歌劇團 12.21 (一) 17:00"))
        self.assertTrue(patrol.add_card.match_date_in_quote(day, "12.21 星期一"))
        self.assertFalse(patrol.add_card.match_date_in_quote(day, "版本 12.21 更新"))

    def test_afternoon_show_time(self):
        self.assertTrue(patrol.add_card.match_time_in_quote("15:00", "午戲 3:00 開演"))

    def test_poster_header_venue_covers_listed_days(self):
        from patrol_v2.validate import same_snippet
        quote = "12.19 星期六（農11/11）－12.26 星期六（農11/18） 歸綏戲曲公園 第1格 12.19(六) 甲團 第2格 12.20(日) 乙團"
        for day in ("2026-12-19", "2026-12-20"):
            self.assertTrue(same_snippet({"location": "歸綏戲曲公園", "sessions": [{"date": day}]}, quote, {}))
        self.assertFalse(same_snippet({"location": "歸綏戲曲公園", "sessions": [{"date": "2026-12-28"}]}, quote, {}))

    def test_far_but_quote_missing_date_stays_needs_check(self):
        it = item("threads:x:3", "某劇團 明年大戲 臺灣戲曲中心")
        far = {**self.ev(["2027-06-05"]), "quote": "某劇團 明年大戲 臺灣戲曲中心"}
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "new", [far])]}, [], date(2026, 11, 3))
        self.assertEqual(res["farFuture"], [])
        self.assertIn("date-too-far", res["needsCheck"][0]["reason"])


class CaseVerify(unittest.TestCase):
    """11/03：待查不等 Eric，質疑者找第二來源；程式重抓佐證頁面再驗，查不到就不收"""

    PAGE = "最新消息 秀琴歌劇團《玉石變》 演出日期：2026年11月7日 18:30 扮仙 19:00 正戲 地點：新莊首醮總醮壇 歡迎觀賞"
    QUOTE = "秀琴歌劇團《玉石變》 演出日期：2026年11月7日 18:30 扮仙 19:00 正戲 地點：新莊首醮總醮壇"
    CARD = {**XINYING_CARD, "id": "sc-2026-11-07-yushibian", "date": "2026-11-07", "time": "19:00", "troupe": "秀琴歌劇團",
            "title": "《玉石變》", "location": "新北市新莊區中正路143號（保元宮）",
            "link": "https://www.threads.com/@other/post/X", "sourceUrl": "https://www.threads.com/@other/post/X"}

    def cand(self):
        return {"v-001": {"verifyId": "v-001", "postKey": "threads:the_rin.lpm:DfMv3UpE52E",
                          "url": "https://www.threads.com/@the_rin.lpm/post/DfMv3UpE52E", "whyUnsure": "different-account-change"}}

    def verdict(self, url="https://example.org/news/1", quote=None, action="change"):
        return {"verifyId": "v-001", "result": "confirmed", "reason": "官網公告",
                "corroboration": {"url": url, "quote": quote or self.QUOTE},
                "event": {"action": action, "targetCardId": self.CARD["id"], "genre": "歌仔戲", "eventType": "演出",
                          "troupe": "秀琴歌劇團", "title": "《玉石變》", "location": "新莊首醮總醮壇",
                          "sessions": [{"date": "2026-11-07", "kind": "扮仙", "time": "18:30"},
                                       {"date": "2026-11-07", "kind": "正戲", "time": "19:00"}]}}

    def run_process(self, verdicts, page=None):
        from patrol_v2 import verify as verify_mod
        fetch = (lambda url: page if page is not None else self.PAGE)
        return verify_mod.process(verdicts, self.cand(), [self.CARD], date(2026, 11, 3), fetch=fetch)

    def test_confirmed_with_page_becomes_change(self):
        res = self.run_process([self.verdict()])
        self.assertEqual(len(res["accepted"]), 1, res)
        change = res["accepted"][0]
        self.assertEqual((change["action"], change["verifiedFrom"]["verifyId"]), ("change", "v-001"))
        self.assertTrue(change["postKey"].startswith("verify:"))
        self.assertEqual(res["unverified"], [])

    def test_social_url_not_accepted(self):
        res = self.run_process([self.verdict(url="https://www.facebook.com/photo/?fbid=1")])
        self.assertEqual((res["accepted"], res["unverified"][0]["reason"]), ([], "corroboration-url-not-fetchable"))

    def test_quote_not_on_page_is_unverified(self):
        res = self.run_process([self.verdict()], page="這個頁面沒有那段文字 秀琴歌劇團")
        self.assertEqual(res["accepted"], [])
        self.assertEqual(res["unverified"][0]["reason"], "corroboration-failed-check")

    def test_confirmed_but_far_future_is_held_not_counted_unverified(self):
        """2026-12-24《放羊記》：查證成立但超過 120 天，被記成查無佐證、沒進暫存，試滿 3 輪就永遠漏收"""
        page = "《遠期戲》秀琴歌劇團 演出日期：2027年6月5日 14:30 地點：臺灣戲曲中心"
        verdict = {"verifyId": "v-001", "result": "confirmed", "reason": "官網公告",
                   "corroboration": {"url": "https://example.org/far", "quote": page},
                   "event": {"action": "add", "targetCardId": None, "genre": "歌仔戲", "eventType": "演出",
                             "troupe": "秀琴歌劇團", "title": "《遠期戲》", "location": "臺灣戲曲中心",
                             "sessions": [{"date": "2027-06-05", "kind": "正戲", "time": "14:30"}]}}
        res = self.run_process([verdict], page=page)
        self.assertEqual((res["accepted"], res["unverified"], len(res["farFuture"])), ([], [], 1), res)
        cand = self.cand()["v-001"]
        with tempfile.TemporaryDirectory() as tmp:
            st = mock.Mock(mode="production", dir=Path(tmp), run_id="r1",
                           data={"unsettledKeys": {cand["postKey"]: 1}})
            (Path(tmp) / "items.json").write_text(json.dumps([item(cand["postKey"], "原貼文")], ensure_ascii=False), encoding="utf-8")
            store = mock.Mock()
            path = Path(tmp) / "far_future.json"
            with mock.patch.object(patrol, "FAR_FUTURE", path), mock.patch.object(patrol, "store_for", return_value=store):
                check = {"farFuture": []}
                patrol.hold_verified_far_future(st, check, res)
                patrol.hold_verified_far_future(st, check, res)
            held = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual((len(held), len(check["farFuture"])), (1, 1))
            self.assertNotIn("item", check["farFuture"][0])
            self.assertEqual(store.remember_judgment.call_args[0][1], cand["postKey"])
            # 進入 120 天內用佐證頁原文重驗，成為變更
            again = validate_batch({"items": [held[0]["item"]]}, {"dispositions": [held[0]["disposition"]]}, [], date(2027, 3, 1))
            self.assertEqual(len(again["accepted"]), 1, again)

    def test_fetch_error_and_no_answer(self):
        from patrol_v2 import verify as verify_mod

        def boom(url):
            raise OSError("timeout")
        res = verify_mod.process([self.verdict()], self.cand(), [self.CARD], date(2026, 11, 3), fetch=boom)
        self.assertEqual(res["unverified"][0]["reason"], "corroboration-fetch-failed")
        res = verify_mod.process([], self.cand(), [self.CARD], date(2026, 11, 3), fetch=boom)
        self.assertEqual(res["unverified"][0]["reason"], "verifier-no-answer")

    def test_unconfirmed_is_counted_only(self):
        res = self.run_process([{"verifyId": "v-001", "result": "unconfirmed", "reason": "查無"}])
        self.assertEqual((res["accepted"], res["unverified"][0]["reason"]), ([], "no-corroboration"))

    def test_html_to_text(self):
        from patrol_v2 import verify as verify_mod
        raw = "<html><script>x=1</script><p>秀琴&nbsp;歌劇團</p><div>11月7日</div></html>"
        self.assertEqual(verify_mod.html_to_text(raw), "秀琴 歌劇團 11月7日")

    def test_add_card_accepts_corroborated_change_from_other_account(self):
        res = self.run_process([self.verdict()])
        change = {**res["accepted"][0], "changeId": "chg-001"}
        item = res["items"][0]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "data").mkdir()
            (root / "docs/patrols").mkdir(parents=True)
            (root / "data/schedule.json").write_text(json.dumps([self.CARD], ensure_ascii=False), encoding="utf-8")
            (root / "data/facebook_accounts.json").write_text("[]", encoding="utf-8")
            edir = root / "ev"
            edir.mkdir()
            (edir / "verify.json").write_text(json.dumps({"posts": [item]}, ensure_ascii=False), encoding="utf-8")
            out = apply_mod.apply_changes([change], {"chg-001": {"verdict": "approve"}}, root, edir, "2026-11-03",
                                          {item["postKey"]: "verify"})
            self.assertEqual(out[0].get("exit"), 0, out)
            card = json.loads((root / "data/schedule.json").read_text(encoding="utf-8"))[0]
            self.assertIn("首醮總醮壇", card["location"])

    def test_converted_change_from_other_account_goes_to_verify(self):
        text = self.QUOTE
        it = item("threads:the_rin.lpm:DfMv3UpE52E", text, "https://www.threads.com/@the_rin.lpm/post/DfMv3UpE52E")
        ev = {**self.verdict()["event"], "action": "confirm", "quote": text}
        res = validate_batch(pack_of(it), {"dispositions": [disp(it, "already-listed", [ev])]}, [self.CARD], date(2026, 11, 3))
        self.assertEqual(res["accepted"], [])
        self.assertIn("different-account-change", res["needsCheck"][0]["reason"])

    def test_step_verify_end_to_end(self):
        from patrol_v2 import verify as verify_mod
        with tempfile.TemporaryDirectory() as tmp:
            st = state.RunState.create("dry-run", tmp)
            work = Path(tmp) / "work"
            (work / "data").mkdir(parents=True)
            (work / "data/schedule.json").write_text(json.dumps([self.CARD], ensure_ascii=False), encoding="utf-8")
            st.data.update({"workRoot": str(work), "day": "2026-11-03", "stats": {}})
            st.save()
            c = self.cand()["v-001"]
            (st.dir / "items.json").write_text(json.dumps([{"postKey": c["postKey"], "url": c["url"], "text": self.QUOTE}], ensure_ascii=False))
            (st.dir / "check.json").write_text(json.dumps({"accepted": [], "needsCheck": [
                {"postKey": c["postKey"], "url": c["url"], "reason": "different-account-change"},
                {"postKey": c["postKey"], "url": c["url"], "reason": "judge-needs-check"}]}, ensure_ascii=False))
            with mock.patch.object(patrol, "EVIDENCE_DIR", Path(tmp) / "ev"), \
                    mock.patch.object(verify_mod, "fetch_page_text", lambda url: self.PAGE):
                ask = patrol.step_verify(st)
                self.assertEqual((ask["action"], len(ask["batches"])), ("verify", 1))
                verdict = {**self.verdict(), "verifyId": "v-001"}
                Path(ask["batches"][0]["output"]).write_text(json.dumps({"verdicts": [verdict]}, ensure_ascii=False))
                self.assertIsNone(patrol.step_verify(st))
            check = json.loads((st.dir / "check.json").read_text())
            self.assertEqual([c["changeId"] for c in check["accepted"]], ["chg-001"])
            self.assertEqual((check["needsCheck"], check["sentToVerify"], len(check["unverified"])), ([], 2, 1))
            self.assertEqual(check["unverified"][0]["reason"], "verifier-no-answer")
            self.assertTrue((Path(tmp) / "ev" / st.run_id / "verify.json").exists())
            self.assertEqual(st.data["steps"]["verify"]["status"], "done")

    def test_step_verify_gives_up_after_two_asks(self):
        with tempfile.TemporaryDirectory() as tmp:
            st = state.RunState.create("dry-run", tmp)
            st.data.update({"workRoot": tmp, "day": "2026-11-03", "stats": {}})
            st.save()
            (st.dir / "items.json").write_text("[]")
            (st.dir / "check.json").write_text(json.dumps({"accepted": [], "needsCheck": [{"postKey": "threads:a:1", "reason": "x"}]}))
            with mock.patch.object(patrol, "EVIDENCE_DIR", Path(tmp) / "ev"):
                self.assertEqual(patrol.step_verify(st)["action"], "verify")
                self.assertEqual(patrol.step_verify(st)["action"], "verify")
                self.assertIsNone(patrol.step_verify(st))
            check = json.loads((st.dir / "check.json").read_text())
            self.assertEqual(check["unverified"][0]["reason"], "verifier-no-answer")

    def test_two_corroborations_same_card_applied_once(self):
        from patrol_v2 import verify as verify_mod
        cands = {**self.cand(), "v-002": {**self.cand()["v-001"], "verifyId": "v-002", "postKey": "threads:jing__1017:DfFOKfrCWgq"}}
        res = verify_mod.process([self.verdict(), {**self.verdict(), "verifyId": "v-002"}], cands, [self.CARD], date(2026, 11, 3),
                                 fetch=lambda url: self.PAGE)
        self.assertEqual(len(res["accepted"]), 1)
        self.assertEqual(len(res["accepted"][0]["alsoSources"]), 1)

    def test_one_page_many_events(self):
        from patrol_v2 import verify as verify_mod
        page = "節目表 11/06（五）19:30 小舞台 民權歌劇團《鐵弓緣》 11/14（六）14:30 小舞台 薪傳歌仔戲劇團《蒼原孤雁》 京劇不收"
        def ev(troupe, title, d, t, q):
            return {"action": "add", "genre": "歌仔戲", "eventType": "演出", "troupe": troupe, "title": title, "location": "小舞台",
                    "sessions": [{"date": d, "kind": "正戲", "time": t}], "quote": q}
        v = {"verifyId": "v-001", "result": "confirmed", "corroboration": {"url": "https://example.org/p"},
             "events": [ev("民權歌劇團", "《鐵弓緣》", "2026-11-06", "19:30", "11/06（五）19:30 小舞台 民權歌劇團《鐵弓緣》"),
                        ev("薪傳歌仔戲劇團", "《蒼原孤雁》", "2026-11-14", "14:30", "11/14（六）14:30 小舞台 薪傳歌仔戲劇團《蒼原孤雁》"),
                        ev("某團", "《不存在》", "2026-11-20", "19:30", "11/20 不存在的引文")]}
        res = verify_mod.process([v], self.cand(), [], date(2026, 11, 3), fetch=lambda url: page)
        self.assertEqual(len(res["accepted"]), 2, res)
        self.assertIn("1 場未過", res["unverified"][0]["detail"])


class CaseOpentixTroupeKeyword(unittest.TestCase):
    """2026-12-15：簡介截在「演出團」，劇團名只在頁面關鍵字，卡片因 troupe-not-in-quote 被拒"""

    def test_troupe_from_keywords_added_next_to_sessions(self):
        page = ('<meta data-n-head="ssr" data-hid="keywords" name="keywords" content="全樂閣木偶劇團,俠虎征途,布袋戲">'
                '<script type="application/ld+json">{"@type":"Event","name":"《俠虎征途》","description":"布袋戲盛宴。演出團",'
                '"organizer":[{"@type":"Organization","name":"屏東縣政府"}],"startDate":"2027-01-23T19:30:00",'
                '"location":{"@type":"Place","name":"恆春文化中心","address":{"addressLocality":"屏東縣"}}}</script>')
        lines = sources.opentix_text(sources.parse_event_page(page)).split("\n")
        i = next(n for n, line in enumerate(lines) if line.startswith("場次："))
        self.assertEqual(lines[i - 1], "頁面關鍵字（演出團隊）：全樂閣木偶劇團")

    def test_no_extra_line_when_troupe_already_in_text(self):
        info = {"name": "元泰劇坊《濁世金蓮》", "description": "", "organizers": [], "sessions": [], "keywords": ["元泰劇坊", "戲曲"]}
        self.assertNotIn("頁面關鍵字", sources.opentix_text(info))
