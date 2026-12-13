"""發布：逐檔 stage → commit → push → 等「該 SHA」的 Actions 成功 → compare-public 三檔一致。

禁用：git add . / -A、reset --hard、stash、push --force、clean。
"""
import json
import subprocess
import time
from pathlib import Path

from .common import PROTECTED_FILES, ROOT

REPO = "eric1810-tw/taiwan-opera-calendar"
WORKFLOW_PATH = ".github/workflows/daily-update.yml"
FORBIDDEN = ({"add", "."}, {"add", "-A"}, {"reset", "--hard"}, {"stash"}, {"push", "--force"}, {"clean"})


class PublishError(Exception):
    pass


TRANSIENT = ("could not resolve host", "unable to access", "connection", "timed out", "ssl", "error connecting",
             "nodename nor servname", "urlopen error", "network", "http 502", "http 503", "http 504",
             "公開網站巡檢狀態與本輪不符", "公開三檔與本機不一致")
WAITS = (30, 90, 180)


def is_transient(error):
    text = str(error).lower()
    return isinstance(error, (OSError, subprocess.TimeoutExpired)) or any(k in text for k in TRANSIENT)


def retry(fn, sleep=None, waits=WAITS):
    """暫時性錯誤（斷網、CDN 還沒更新）等一下再試；其他錯誤直接丟出"""
    for wait in (*waits, None):
        try:
            return fn()
        except (PublishError, ValueError, OSError, subprocess.TimeoutExpired) as error:
            if wait is None or not is_transient(error):
                raise
            (sleep or time.sleep)(wait)


def git(args, cwd=ROOT, check=True, strip=True):
    lowered = set(args)
    for bad in FORBIDDEN:
        if bad <= lowered:
            raise PublishError(f"禁用的 git 指令：{' '.join(args)}")
    for wait in (*WAITS, None):
        res = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
        remote = args[0] in ("push", "fetch") and res.returncode != 0 and is_transient(res.stderr)
        if not (remote and wait is not None):
            break
        time.sleep(wait)
    if check and res.returncode != 0:
        raise PublishError(f"git {' '.join(args)} 失敗：{(res.stderr or res.stdout).strip()}")
    return res.stdout.strip() if strip else res.stdout


def changed_paths(paths, cwd=ROOT, runner=git):
    """paths 中有變動（含未追蹤）的檔案。用 -z 且不去頭尾空白：狀態碼開頭的空白（" M"）不能被削掉"""
    out = runner(["status", "--porcelain", "-z", "--untracked-files=all", "--", *paths], cwd=cwd, strip=False)
    found = [entry[3:] for entry in out.split("\0") if len(entry) > 3]
    return [p for p in paths if p in found]


def recent_card_counts(root=ROOT, runner=git, n=8):
    """最近 n 個改到卡片表的提交，各有幾張卡：[(sha, 張數)]。清空的版本被提交或推上去之後，HEAD 也會是空的，所以要看好幾版"""
    shas = runner(["log", f"-{n}", "--format=%H", "--", "data/schedule.json"], cwd=root).split()
    out = []
    for sha in shas:
        try:
            out.append((sha, len(json.loads(runner(["show", f"{sha}:data/schedule.json"], cwd=root)))))
        except (PublishError, ValueError):
            continue
    return out


def check_not_wiped(root=ROOT, runner=git):
    """卡片表比最近幾版的最多張數少一半以上就不發布（正常的過期下架一天只有幾張）"""
    path = Path(root) / "data/schedule.json"
    try:
        counts = recent_card_counts(root, runner)
        after = len(json.loads(path.read_text(encoding="utf-8")))
    except (PublishError, ValueError, OSError) as error:
        raise PublishError(f"無法核對卡片表，不發布：{error}")
    best = max((c for _, c in counts), default=0)
    if best >= 10 and after < best / 2:
        raise PublishError(f"卡片表剩 {after} 張，最近幾版最多有 {best} 張，疑似被清空，不發布")


def stage_exact(paths, cwd=ROOT, runner=git):
    for rel in paths:
        if rel in PROTECTED_FILES:
            raise PublishError(f"不得提交保留檔：{rel}")
    runner(["add", "--", *paths], cwd=cwd)
    staged = set(filter(None, runner(["diff", "--cached", "--name-only"], cwd=cwd).splitlines()))
    extra = staged - set(paths)
    if extra:
        raise PublishError(f"暫存區有本輪以外的檔案：{sorted(extra)}")
    return sorted(staged)


def commit_and_push(paths, message, cwd=ROOT, runner=git):
    staged = stage_exact(paths, cwd, runner)
    if not staged:
        return None
    runner(["commit", "-m", message], cwd=cwd)
    sha = runner(["rev-parse", "HEAD"], cwd=cwd)
    try:
        runner(["push", "origin", "HEAD:main"], cwd=cwd)
    except PublishError as first:
        # 遠端前進：fetch 後 merge 一次（正式資料夾有既存未提交的保留檔，rebase 會被擋）；衝突就放棄並停止
        runner(["fetch", "origin", "main"], cwd=cwd)
        try:
            runner(["merge", "--no-edit", "origin/main"], cwd=cwd)
        except PublishError as conflict:
            runner(["merge", "--abort"], cwd=cwd, check=False)
            raise PublishError(f"push 被拒且與遠端合併衝突，已放棄合併：{conflict}")
        sha = runner(["rev-parse", "HEAD"], cwd=cwd)
        try:
            runner(["push", "origin", "HEAD:main"], cwd=cwd)
        except PublishError as second:
            raise PublishError(f"push 兩次失敗：{first}；{second}")
    return sha


def gh_api(path):
    return retry(lambda: _gh_api(path))


def _gh_api(path):
    res = subprocess.run(["gh", "api", path], capture_output=True, text=True, timeout=60)
    if res.returncode != 0:
        raise PublishError(res.stderr.strip() or "gh api 失敗")
    return json.loads(res.stdout)


def find_actions_run(sha, api=gh_api):
    data = api(f"repos/{REPO}/actions/runs?head_sha={sha}&per_page=20")
    runs = [r for r in data.get("workflow_runs", []) if r.get("head_sha") == sha and r.get("path") == WORKFLOW_PATH]
    return runs[0] if runs else None


def wait_for_actions(sha, api=gh_api, timeout=1200, interval=30, sleep=time.sleep):
    """只接受 head_sha＝本次 SHA 的 run；其他 SHA 的成功一律不算"""
    waited = 0
    last = None
    while waited <= timeout:
        try:
            run = find_actions_run(sha, api)
        except (PublishError, ValueError, OSError, subprocess.TimeoutExpired) as error:
            run, last = None, error  # 查詢失敗不代表部署失敗，繼續等
        if run and run.get("status") == "completed":
            if run.get("conclusion") != "success":
                raise PublishError(f"Actions {run.get('id')} 結論 {run.get('conclusion')}")
            return run
        sleep(interval)
        waited += interval
    raise PublishError(f"等待 {timeout} 秒仍沒有 SHA {sha[:12]} 的完成紀錄" + (f"（最後錯誤：{last}）" if last else ""))


def dispatch_deploy():
    res = subprocess.run(["gh", "workflow", "run", Path(WORKFLOW_PATH).name, "--repo", REPO, "--ref", "main",
                          "-f", "deploy_only=true"], capture_output=True, text=True, timeout=60)
    if res.returncode != 0:
        raise PublishError(f"觸發重新部署失敗：{(res.stderr or res.stdout).strip()}")


def redeploy(sha, cwd=ROOT, runner=git, api=gh_api, dispatch=dispatch_deploy,
             timeout=1500, interval=30, sleep=time.sleep, clock=time.time):
    """發布失敗時用 main 最新重新部署一次（只部署、不跑更新器）。
    不 rerun 舊 run：舊 run 部署的是舊提交，會蓋掉之後已上線的新資料（2026-10-29 踩過）。
    回傳 (run, head)：main 若已前進，本機快轉到 head，公開比對才會一致。"""
    since = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(clock() - 5))
    retry(dispatch, sleep=sleep)
    waited = 0
    while True:
        sleep(interval)
        waited += interval
        data = api(f"repos/{REPO}/actions/workflows/{Path(WORKFLOW_PATH).name}/runs?event=workflow_dispatch&per_page=10")
        runs = [r for r in data.get("workflow_runs", []) if r.get("created_at", "") >= since]
        run = runs[0] if runs else None
        if run and run.get("status") == "completed":
            break
        if waited >= timeout:
            raise PublishError(f"重新部署等待 {timeout} 秒仍未完成")
    if run.get("conclusion") != "success":
        raise PublishError(f"重新部署 Actions {run.get('id')} 結論 {run.get('conclusion')}")
    head = run["head_sha"]
    if head != sha:
        runner(["fetch", "origin", "main"], cwd=cwd)
        try:
            runner(["merge-base", "--is-ancestor", sha, head], cwd=cwd)
        except PublishError:
            raise PublishError(f"重新部署的版本 {head[:12]} 不包含本輪提交 {sha[:12]}")
        runner(["merge", "--ff-only", head], cwd=cwd)
    return run, head
