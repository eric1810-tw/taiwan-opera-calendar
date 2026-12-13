"""前置檢查：正式模式必須在 main 且 fetch＋ff-only 成功；其他模式建立沙盒資料。"""
import json
import subprocess
import time
from pathlib import Path

from .common import PROTECTED_FILES, ROOT, sha256_file

SANDBOX_FILES = (
    "data/schedule.json",
    "data/metadata.json",
    "data/patrol_status.json",
    "data/threads_accounts.json",
    "data/facebook_accounts.json",
    "data/moc_records.json",
    "data/review_queue.json",
)


class PreflightError(Exception):
    pass


def git(args, cwd=ROOT, check=True):
    result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if check and result.returncode != 0:
        raise PreflightError(f"git {' '.join(args)} 失敗：{(result.stderr or result.stdout).strip()}")
    return result.stdout.strip()


def fetch_with_retry(cwd=ROOT, runner=git, attempts=3, wait=20):
    errors = []
    for i in range(attempts):
        try:
            runner(["fetch", "origin", "main"], cwd=cwd)
            return errors
        except PreflightError as error:
            errors.append(str(error))
            if i < attempts - 1:
                time.sleep(wait * (i + 1) ** 2)
    raise PreflightError("fetch 連續失敗：" + "；".join(errors))


def protected_hashes(root=ROOT):
    result = {}
    for rel in PROTECTED_FILES:
        path = Path(root) / rel
        result[rel] = sha256_file(path)[:16] if path.exists() else None
    return result


def clear_stale_index_lock(root=ROOT, runner=git, git_running=None, at=None, min_age=600):
    """上一輪被中斷時留下的 .git/index.lock：超過 min_age 秒且沒有 git 程序在跑才刪，否則停止。"""
    lock = Path(root) / runner(["rev-parse", "--git-path", "index.lock"], cwd=root)
    if not lock.exists():
        return None
    age = (at or time.time()) - lock.stat().st_mtime
    running = git_running() if git_running else _git_running()
    if running or age < min_age:
        raise PreflightError(f"{lock} 存在（{int(age)} 秒前建立；git 程序 {'有' if running else '無'}），可能有人在操作 git，停止巡檢")
    lock.unlink()
    return f"已刪除殘留的 {lock}（{int(age // 60)} 分鐘前建立，沒有 git 程序在跑）"


def _git_running():
    res = subprocess.run(["pgrep", "-x", "git"], capture_output=True, text=True)
    return bool(res.stdout.strip())


def sync_main(root=ROOT, runner=git, today=None):
    """ff-only 對齊 origin/main。本機有遠端沒有的 commit（上一輪推送失敗）就自動合併，見 merge_unique。
    10/30：commit 在 main 以外 rebase 後推上去，本機 main 留著內容相同的舊版，
    之後每天 ff-only 失敗、連停 4 天。本機多出來的 commit 若都已在遠端（git cherry 全為 -），
    留備份分支後 reset --keep 對齊；只要有一筆本機獨有就照舊停止。回傳說明文字或 None。"""
    try:
        runner(["merge", "--ff-only", "origin/main"], cwd=root)
        return None
    except PreflightError as error:
        ff_error = error
    lines = [line.split() for line in runner(["cherry", "origin/main", "HEAD"], cwd=root).splitlines() if line.strip()]
    unique = [sha for mark, sha in lines if mark == "+"]
    if unique:
        return merge_unique(root, runner, unique, today)
    if not lines:
        raise ff_error
    head = runner(["rev-parse", "--short", "HEAD"], cwd=root)
    backup = f"backup/main-{head}-{(today or time.strftime('%y%m%d'))}"
    if not runner(["branch", "--list", backup], cwd=root):
        runner(["branch", backup, "HEAD"], cwd=root)
    runner(["reset", "--keep", "origin/main"], cwd=root)
    return (f"本機 main 與 origin/main 分岔，但本機多出的 {len(lines)} 筆 commit 內容遠端都已有，"
            f"已自動對齊 origin/main（舊版備份在分支 {backup}）")


# 合併衝突時可以由程式決定取哪邊的資料檔
THEIRS_WINS = ("data/metadata.json", "data/moc_records.json", "data/moc_candidates.json", "data/threads_candidates.json")
OURS_WINS = ("data/patrol_status.json",)


def merge_cards(base, ours, theirs):
    """schedule.json 三方合併（以卡片 id）：任一邊刪掉的就刪；同一張卡，本機有改就取本機，否則取遠端。"""
    b, o, t = ({c["id"]: c for c in cards} for cards in (base, ours, theirs))
    for side, cards in (("本機", o), ("遠端", t)):
        lost = len(set(b) - set(cards))
        if len(b) >= 10 and lost > len(b) / 3:
            raise ValueError(f"{side}版本刪掉 {lost}／{len(b)} 張卡，疑似被清空，不自動合併")
    merged = []
    for cid in {**o, **t}:
        if cid in b and (cid not in o or cid not in t):
            continue
        merged.append(o[cid] if cid in o and o[cid] != b.get(cid) else t.get(cid, o.get(cid)))
    return sorted(merged, key=lambda c: (str(c.get("date", "")), c["id"]))


def check_merged_schedule(root, runner):
    """合併後卡片表必須讀得懂，而且不能比合併前本機少一半以上；不行就退回合併前"""
    path = Path(root) / "data/schedule.json"
    if not path.exists():
        return
    try:
        after = len(json.loads(path.read_text(encoding="utf-8")))
        before = len(json.loads(runner(["show", "HEAD~1:data/schedule.json"], cwd=root)))
    except (PreflightError, ValueError) as error:
        runner(["reset", "--keep", "HEAD~1"], cwd=root)
        raise PreflightError(f"合併後卡片表讀不懂，已退回合併前：{error}")
    if before >= 10 and after < before / 2:
        runner(["reset", "--keep", "HEAD~1"], cwd=root)
        raise PreflightError(f"合併後卡片表從 {before} 張剩 {after} 張，已退回合併前")


def merge_unique(root, runner, unique, today=None):
    """本機多出的 commit（多半是上一輪推送失敗）與遠端合併；資料檔衝突由程式解，其他衝突才停。"""
    head = runner(["rev-parse", "--short", "HEAD"], cwd=root)
    backup = f"backup/main-{head}-{(today or time.strftime('%y%m%d'))}"
    if not runner(["branch", "--list", backup], cwd=root):
        runner(["branch", backup, "HEAD"], cwd=root)
    note = f"本機有 {len(unique)} 筆沒推出去的 commit，已和 origin/main 合併（合併前備份在分支 {backup}）"
    try:
        runner(["merge", "--no-edit", "origin/main"], cwd=root)
        check_merged_schedule(root, runner)
        return note
    except PreflightError as error:
        conflicted = runner(["diff", "--name-only", "--diff-filter=U"], cwd=root, check=False).splitlines()
        solvable = {"data/schedule.json", *THEIRS_WINS, *OURS_WINS}
        if not conflicted or not set(conflicted) <= solvable:
            runner(["merge", "--abort"], cwd=root, check=False)
            raise PreflightError(f"本機與遠端的 commit 互相衝突，不能自動合併（{', '.join(conflicted) or '原因見訊息'}）：{error}")
    try:
        for rel in conflicted:
            if rel == "data/schedule.json":
                base, ours, theirs = (json.loads(runner(["show", f":{n}:{rel}"], cwd=root)) for n in (1, 2, 3))
                text = json.dumps(merge_cards(base, ours, theirs), ensure_ascii=False, indent=2)
                (Path(root) / rel).write_text(text + "\n", encoding="utf-8")
            else:
                runner(["checkout", "--ours" if rel in OURS_WINS else "--theirs", "--", rel], cwd=root)
            runner(["add", "--", rel], cwd=root)
        runner(["commit", "--no-edit"], cwd=root)
        check_merged_schedule(root, runner)
    except (PreflightError, ValueError, KeyError) as error:
        runner(["merge", "--abort"], cwd=root, check=False)
        raise PreflightError(f"資料檔自動合併失敗：{error}")
    return note + f"；資料檔衝突已自動處理：{', '.join(conflicted)}"


def check_production(root=ROOT, runner=git):
    lock_note = clear_stale_index_lock(root, runner)
    branch = runner(["rev-parse", "--abbrev-ref", "HEAD"], cwd=root)
    if branch != "main":
        raise PreflightError(f"正式資料夾不在 main（目前 {branch}），停止巡檢")
    staged = runner(["diff", "--cached", "--name-only"], cwd=root)
    if staged:
        raise PreflightError(f"正式資料夾已有 staged 檔案，停止以免混入提交：{staged}")
    retries = fetch_with_retry(root, runner)
    sync_note = sync_main(root, runner)
    head = runner(["rev-parse", "HEAD"], cwd=root)
    return {"branch": branch, "head": head, "fetchRetries": retries, "protected": protected_hashes(root),
            "indexLock": lock_note, "syncNote": sync_note}


def build_sandbox(sandbox, root=ROOT, runner=git):
    """非正式模式：從 origin/main 取出當天真實資料，所有寫入只到沙盒。"""
    retries = fetch_with_retry(root, runner)
    head = runner(["rev-parse", "origin/main"], cwd=root)
    sandbox = Path(sandbox)
    for rel in SANDBOX_FILES:
        target = sandbox / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        content = runner(["show", f"origin/main:{rel}"], cwd=root, check=False)
        target.write_text((content + "\n") if content else "[]\n", encoding="utf-8")
    (sandbox / "patrol_runs").mkdir(exist_ok=True)
    (sandbox / "docs" / "patrols").mkdir(parents=True, exist_ok=True)
    return {"originMain": head, "fetchRetries": retries, "sandbox": str(sandbox), "protected": protected_hashes(root)}
