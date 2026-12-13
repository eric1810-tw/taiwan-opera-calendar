"""Persist patrol coverage; never fetch social posts or infer event facts."""
import argparse
import copy
import hashlib
import json
import subprocess
import sys
import tempfile
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
REPO = "eric1810-tw/taiwan-opera-calendar"
PUBLIC = f"https://eric1810-tw.github.io/taiwan-opera-calendar/data/patrol_status.json"
PUBLIC_BASE = "https://eric1810-tw.github.io/taiwan-opera-calendar"
PUBLIC_FILES = ("data/schedule.json", "data/patrol_status.json", "data/metadata.json")


def now():
    return datetime.now(ZoneInfo("Asia/Taipei")).isoformat(timespec="seconds")


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                     delete=False) as stream:
        temporary = Path(stream.name)
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    temporary.replace(path)


def targets(root=ROOT):
    result = {}
    for account in read(root / "data/threads_accounts.json"):
        handle = account["username"]
        result[f"threads:{handle}"] = f"https://www.threads.com/@{handle}"
    for account in read(root / "data/facebook_accounts.json"):
        result[f"facebook:{account['handle']}"] = account["url"]
    result["culture"] = "data/moc_candidates.json"
    result["issues"] = f"https://github.com/{REPO}/issues?q=is%3Aissue+sort%3Aupdated-desc"
    return result


def sync(run, current):
    run["activeTargets"] = list(current)
    for key, url in current.items():
        run["sources"].setdefault(key, {"url": url, "state": "pending", "attempts": []})


def get_last_attempt_at(run):
    ats = []
    for source in run.get("sources", {}).values():
        for attempt in source.get("attempts", []):
            if "at" in attempt and attempt["at"]:
                ats.append(attempt["at"])
    return max(ats) if ats else run.get("startedAt")


def get_counts(run, current=None):
    if current is None:
        current = targets()
    targets_list = list(current)
    counts = {"complete": 0, "partial": 0, "failed": 0, "pending": 0, "total": len(targets_list)}
    for key in targets_list:
        state = run.get("sources", {}).get(key, {}).get("state", "pending")
        if state in ("complete", "partial", "failed"):
            counts[state] += 1
        else:
            counts["pending"] += 1
    return counts


def coverage(run, current=None):
    counts = get_counts(run, current)
    if counts["total"] == 0:
        return "failed"
    if counts["pending"] > 0 or counts["failed"] > 0:
        return "failed"
    if counts["partial"] > 0:
        return "partial"
    return "complete"


def record(run, key, state, method, url, scope, media, detail):
    if key not in run["activeTargets"]:
        raise ValueError("來源不在本輪清單；先 resume 同步監看清單")
    if not detail.strip():
        raise ValueError("必須記錄可讀範圍或失敗原因")
    if state == "complete" and (not scope.strip() or media not in ("complete", "not_applicable")):
        raise ValueError("complete 必須提供讀取範圍，且媒體已核對或有理由不適用")
    source = run["sources"][key]
    source["attempts"].append({"at": now(), "method": method, "url": url,
                               "state": state, "scope": scope, "media": media,
                               "detail": detail})
    source["state"] = state
    # Any new reading invalidates the previously published coverage receipt.
    pub = run.get("publication")
    has_content = isinstance(pub, dict) and bool(pub) and pub != {"state": "pending"}
    if has_content:
        entry = {
            "publication": copy.deepcopy(pub),
            "reason": "record 新增嘗試使原發布失效",
            "at": now()
        }
        run.setdefault("publicationHistory", []).append(entry)
    run["finalizedAt"] = None
    run["publication"] = {"state": "pending"}


def resume(run, reason=None, current=None):
    if current is None:
        current = targets()
    sync(run, current)

    pub = run.get("publication")
    is_verified = isinstance(pub, dict) and pub.get("state") == "verified"
    if is_verified:
        if not reason or not str(reason).strip():
            raise ValueError("已 verified 之巡檢輪若要 resume，必須提供 --reason，不得直接重設 publication")
        entry = {
            "publication": copy.deepcopy(pub),
            "reason": str(reason).strip(),
            "at": now()
        }
        run.setdefault("publicationHistory", []).append(entry)
    else:
        has_content = isinstance(pub, dict) and bool(pub) and pub != {"state": "pending"}
        if has_content or (reason and str(reason).strip()):
            entry = {
                "publication": copy.deepcopy(pub) if pub else {"state": "pending"},
                "at": now()
            }
            if reason and str(reason).strip():
                entry["reason"] = str(reason).strip()
            run.setdefault("publicationHistory", []).append(entry)

    run.setdefault("resumedAt", []).append(now())
    run["finalizedAt"] = None
    run["publication"] = {"state": "pending"}
    return run


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "opera-patrol-verifier"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)


def fetch_bytes(url):
    request = urllib.request.Request(url, headers={"User-Agent": "opera-patrol-verifier"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.read()


def compare_public(root=ROOT, fetcher=fetch_bytes, public_base=PUBLIC_BASE):
    file_results = {}
    for rel_path in PUBLIC_FILES:
        local_path = root / rel_path
        if not local_path.exists():
            file_results[rel_path] = {
                "match": False,
                "error": f"本地檔案不存在: {local_path}"
            }
            continue
        local_bytes = local_path.read_bytes()
        local_sha = hashlib.sha256(local_bytes).hexdigest()

        url = f"{public_base}/{rel_path}?t={datetime.now().timestamp()}"
        try:
            remote_bytes = fetcher(url)
            remote_sha = hashlib.sha256(remote_bytes).hexdigest()
            matched = (local_sha == remote_sha)
            file_results[rel_path] = {
                "match": matched,
                "localSha": local_sha,
                "remoteSha": remote_sha
            }
        except Exception as e:
            file_results[rel_path] = {
                "match": False,
                "error": str(e),
                "localSha": local_sha
            }

    all_match = all(res.get("match", False) for res in file_results.values())
    return {
        "allMatch": all_match,
        "files": file_results
    }


def read_git_file(sha, relative_path, root=ROOT):
    cmd = ["git", "show", f"{sha}:{relative_path}"]
    res = subprocess.run(cmd, cwd=root, capture_output=True, text=True, check=True)
    return json.loads(res.stdout)


def card_changes(run, schedule_path, root=ROOT):
    """今天新增／移除的卡片數：現在的 schedule.json 對照「巡檢當天 00:00 之前最後一次提交」的版本。
    含 GitHub 每日更新剔除的過期卡；同一天跑多輪也是累計當天。取不到基準就回傳 None。"""
    def ids(text):
        return {c["id"] for c in json.loads(text)}

    day = str(run["startedAt"])[:10]
    try:
        base = subprocess.run(["git", "rev-list", "-1", f"--before={day}T00:00:00+08:00", "HEAD"],
                              cwd=root, capture_output=True, text=True, check=True).stdout.strip()
        if not base:
            return None
        old = ids(subprocess.run(["git", "show", f"{base}:data/schedule.json"],
                                 cwd=root, capture_output=True, text=True, check=True).stdout)
        new = ids(Path(schedule_path).read_text(encoding="utf-8"))
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError):
        return None
    return {"cardsAdded": len(new - old), "cardsRemoved": len(old - new)}


def finalize(run, status_path=None, model=None, model_evidence=None, refinalize_reason=None, current=None):
    if status_path is None:
        status_path = ROOT / "data/patrol_status.json"
    if current is None:
        current = targets()

    if run.get("publication", {}).get("state") == "verified":
        if not refinalize_reason or not str(refinalize_reason).strip():
            raise ValueError("本輪已通過發布驗證；再次 finalize 必須提供 --refinalize-reason 說明原因")
        run.setdefault("publicationHistory", []).append({
            "publication": run["publication"],
            "reason": str(refinalize_reason).strip(),
            "at": now()
        })
        run["publication"] = {"state": "pending"}

    last_attempt = get_last_attempt_at(run)
    counts = get_counts(run, current)
    status = coverage(run, current)

    status_data = {
        "startedAt": run["startedAt"],
        "lastAttemptAt": last_attempt,
        "status": status,
        "counts": counts
    }
    changes = card_changes(run, Path(status_path).parent / "schedule.json")
    run.pop("cardChanges", None)
    if changes:
        run["cardChanges"] = changes
        status_data.update(changes)

    if model and model_evidence and str(model_evidence).strip():
        model_str = str(model).strip()
        evidence_str = str(model_evidence).strip()
        status_data["model"] = model_str
        status_data["modelEvidence"] = evidence_str
        run["model"] = model_str
        run["modelEvidence"] = evidence_str
    elif model:
        run["modelClaimed"] = str(model).strip()
        sys.stderr.write(f"警告：提供 --model '{model}' 但未提供 --model-evidence，模型標示未經驗證，不寫入狀態檔。\n")
        run.pop("model", None)
        run.pop("modelEvidence", None)
    else:
        run.pop("model", None)
        run.pop("modelEvidence", None)

    run["finalizedAt"] = now()
    run.pop("completedAt", None)

    write(status_path, status_data)
    run["publication"] = {"state": "pending"}
    return status_data


def verify(run, sha, actions_run, status_path, fetcher=fetch, git_reader=read_git_file, current=None):
    if current is None:
        current = targets()

    expected = {
        "startedAt": run["startedAt"],
        "lastAttemptAt": get_last_attempt_at(run),
        "status": coverage(run, current),
        "counts": get_counts(run, current),
        **run.get("cardChanges", {})
    }
    if "model" in run and "modelEvidence" in run:
        expected["model"] = run["model"]
        expected["modelEvidence"] = run["modelEvidence"]

    current_status = read(status_path)
    if not run.get("finalizedAt") or current_status != expected:
        raise ValueError("請先 finalize；本輪狀態必須與狀態檔一致")

    try:
        git_status = git_reader(sha, "data/patrol_status.json")
    except Exception as e:
        raise ValueError(f"無法從提交 {sha} 讀取 data/patrol_status.json: {e}")
    if git_status != expected:
        raise ValueError(f"提交 {sha} 內的 data/patrol_status.json 與本輪期望值不符")

    action = fetcher(f"https://api.github.com/repos/{REPO}/actions/runs/{actions_run}")
    if not isinstance(action, dict):
        raise ValueError("Actions 回應格式無法核對")
    if (action.get("path") != ".github/workflows/daily-update.yml"
            or action.get("head_sha") != sha or action.get("status") != "completed"
            or action.get("conclusion") != "success"):
        raise ValueError("Actions 尚未 completed/success 或 SHA 不符")
    live = fetcher(f"{PUBLIC}?patrol={datetime.now().timestamp()}")
    if live != expected:
        raise ValueError("公開網站巡檢狀態與本輪不符")
    run["publication"] = {"state": "verified", "sha": sha, "actionsRun": actions_run,
                          "actionsUrl": action.get("html_url"), "publicUrl": PUBLIC,
                          "verifiedAt": now(), "publicStatus": live}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("init", "resume", "record", "summary", "finalize", "verify"):
        child = sub.add_parser(command)
        child.add_argument("--run", type=Path, required=True)
        if command == "resume":
            child.add_argument("--reason", default=None)
        if command == "record":
            child.add_argument("--source", required=True)
            child.add_argument("--state", choices=("complete", "partial", "failed"), required=True)
            child.add_argument("--method", required=True)
            child.add_argument("--url", required=True)
            child.add_argument("--scope", default="")
            child.add_argument("--media", choices=("complete", "partial", "unread", "not_applicable"), required=True)
            child.add_argument("--detail", required=True)
        if command == "finalize":
            child.add_argument("--model", default=None)
            child.add_argument("--model-evidence", default=None)
            child.add_argument("--refinalize-reason", default=None)
        if command == "verify":
            child.add_argument("--sha", required=True)
            child.add_argument("--actions-run", required=True)
    cp_child = sub.add_parser("compare-public")
    cp_child.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()

    if args.command == "compare-public":
        res = compare_public(root=args.root)
        print(json.dumps(res, ensure_ascii=False, indent=2))
        sys.exit(0 if res["allMatch"] else 1)

    if args.command == "init":
        if args.run.exists():
            parser.error("本輪檔案已存在；使用 resume，不覆蓋證據")
        run = {"version": 1, "startedAt": now(), "resumedAt": [], "sources": {},
               "finalizedAt": None, "publication": {"state": "pending"}}
        sync(run, targets())
    else:
        run = read(args.run)
    if args.command == "resume":
        try:
            resume(run, reason=args.reason, current=targets())
        except ValueError as error:
            parser.error(str(error))
    if args.command == "record":
        record(run, args.source, args.state, args.method, args.url, args.scope, args.media, args.detail)
    if args.command == "finalize":
        try:
            finalize(run, ROOT / "data/patrol_status.json",
                     model=args.model,
                     model_evidence=args.model_evidence,
                     refinalize_reason=args.refinalize_reason)
        except ValueError as error:
            parser.error(str(error))
    if args.command == "verify":
        try:
            verify(run, args.sha, args.actions_run, ROOT / "data/patrol_status.json")
        except (ValueError, OSError) as error:
            run["publication"] = {"state": "blocked", "sha": args.sha,
                                  "actionsRun": args.actions_run, "at": now(), "reason": str(error)}
            write(args.run, run)
            parser.exit(1, f"發布未驗證：{error}\n")
    if args.command != "summary":
        write(args.run, run)
    current = targets()
    print(json.dumps({"startedAt": run["startedAt"], "status": coverage(run, current),
                      "sources": {key: run["sources"].get(key, {}).get("state", "pending") for key in current},
                      "publication": run["publication"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
