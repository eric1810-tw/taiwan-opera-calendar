#!/usr/bin/env python3
"""依審核結果修正或下架卡片（附證據、可追溯）。

用途：卡片內容錯了、但不是「改期」「取消」（add_card.py --change／--cancel 的情境），
例如劇團欄是佔位字、類型標錯、地區未分類、混進非收錄劇種。

  python3 scripts/fix_cards.py --schedule data/schedule.json --corrections <修正.json> [--dry-run]

修正檔格式：{"corrections": [{"id": "卡片id", "action": "fix|remove", "fields": {...},
                              "evidenceUrl": "https://…", "quote": "原文片段", "reason": "為什麼"}]}

規則：
- 每筆都要有 evidenceUrl（http/https）與 reason；fix 只能改白名單欄位。
- 改 sessions 時，date／endDate／time／dateFormatted 由場次重新產生。
- 寫入前備份 <schedule>.bak-YYMMDD-HHMMSS，寫入後跑 updater.validate_schedule；
  每筆修正附加到 docs/patrols/card_corrections.jsonl。
"""
import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from updater import infer_region, update_days_away, validate_schedule  # noqa: E402
import add_card  # noqa: E402

FIELDS = {"title", "troupe", "artist", "time", "sessions", "noShowDates", "location", "region", "badgeType",
          "genre", "link", "linkLabel", "sourceUrl", "description", "status", "category"}
BADGES = {"ticket", "free", "temple", "plan", "outdoor", "broadcast", "lecture"}
GENRES = {"歌仔戲", "布袋戲", "其他歌仔戲", "其他布袋戲"}  # 只准改成收錄範圍內的劇種
MAX_REMOVE = 5  # 一次最多下架幾張；更多代表規則有問題，要先查原因
LOCK = ROOT / "patrol_state" / "lock.json"
BLOCKED = ROOT / "scripts" / "patrol_v2" / "blocked_sources.json"


def check(c, cards):
    errors = []
    if c.get("id") not in cards:
        errors.append("找不到卡片")
    if c.get("action") not in ("fix", "remove"):
        errors.append("action 只能是 fix 或 remove")
    if not str(c.get("evidenceUrl", "")).startswith(("http://", "https://")):
        errors.append("缺 evidenceUrl")
    if not str(c.get("reason", "")).strip():
        errors.append("缺 reason")
    fields = c.get("fields") or {}
    if c.get("action") == "fix":
        if not fields:
            errors.append("fix 沒有要改的欄位")
        bad = set(fields) - FIELDS
        if bad:
            errors.append(f"不能改的欄位：{sorted(bad)}")
        if "badgeType" in fields and fields["badgeType"] not in BADGES:
            errors.append("badgeType 無效")
        if "genre" in fields and fields["genre"] not in GENRES:
            errors.append("genre 只能是歌仔戲、布袋戲類")
    return errors


def apply_fix(card, fields):
    card.update({k: v for k, v in fields.items() if k != "sessions"})
    if "sessions" in fields:
        card["sessions"] = fields["sessions"]
        formatted = add_card.format_sessions(fields["sessions"], fields.get("noShowDates") or card.get("noShowDates"))
        card.update({k: v for k, v in formatted.items() if k != "endDate"})
        if formatted["endDate"]:
            card["endDate"] = formatted["endDate"]
        else:
            card.pop("endDate", None)
    if "location" in fields and "region" not in fields:
        card["region"] = infer_region(fields["location"])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--schedule", required=True)
    p.add_argument("--corrections", required=True)
    p.add_argument("--log", default=None, help="預設：卡片表是正式檔時寫 docs/patrols/card_corrections.jsonl，否則寫在卡片表旁邊")
    p.add_argument("--blocked", default=None, help="下架來源封鎖清單；預設：卡片表是正式檔時寫 scripts/patrol_v2/blocked_sources.json，否則寫在卡片表旁邊")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args(argv)

    path = Path(args.schedule)
    live = path.resolve() == (ROOT / "data/schedule.json").resolve()
    log_path = Path(args.log) if args.log else (ROOT / "docs/patrols/card_corrections.jsonl" if live else path.with_name("card_corrections.jsonl"))
    blocked_path = Path(args.blocked) if args.blocked else (BLOCKED if live else path.with_name("blocked_sources.json"))
    if live and LOCK.exists():
        print(json.dumps({"result": "rejected", "problems": {"lock": "巡檢正在進行（patrol_state/lock.json），稍後再改"}}, ensure_ascii=False))
        return 1
    schedule = json.loads(path.read_text(encoding="utf-8"))
    cards = {c["id"]: c for c in schedule}
    corrections = json.loads(Path(args.corrections).read_text(encoding="utf-8"))["corrections"]
    problems = {c.get("id"): e for c in corrections if (e := check(c, cards))}
    if sum(c.get("action") == "remove" for c in corrections) > MAX_REMOVE:
        problems["*"] = [f"一次最多下架 {MAX_REMOVE} 張"]
    if problems:
        print(json.dumps({"result": "rejected", "problems": problems}, ensure_ascii=False))
        return 1

    removed = {c["id"] for c in corrections if c["action"] == "remove"}
    for c in corrections:
        if c["action"] == "fix":
            apply_fix(cards[c["id"]], c["fields"])
    result = update_days_away([c for c in schedule if c["id"] not in removed])
    validate_schedule(result)
    summary = {"result": "dry-run" if args.dry_run else "applied", "fixed": sum(c["action"] == "fix" for c in corrections),
               "removed": len(removed), "cards": len(result)}
    if args.dry_run:
        print(json.dumps(summary, ensure_ascii=False))
        return 0

    stamp = datetime.now().strftime("%y%m%d-%H%M%S")
    backup = path.with_name(f"{path.name}.bak-{stamp}")
    backup.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
    add_card.atomic_save_json(path, result)
    at = datetime.now().astimezone().isoformat(timespec="seconds")
    with open(log_path, "a", encoding="utf-8") as log:
        for c in corrections:
            log.write(json.dumps({"at": at, **c}, ensure_ascii=False) + "\n")
    if removed:
        # 下架的來源寫進封鎖清單，巡檢之後不會再把它建回來
        rows = json.loads(blocked_path.read_text(encoding="utf-8")) if blocked_path.exists() else []
        for c in corrections:
            if c["action"] == "remove":
                card = cards[c["id"]]
                rows.append({"url": card.get("sourceUrl") or card.get("link"), "cardId": c["id"], "reason": c["reason"], "at": at[:10]})
        blocked_path.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({**summary, "backup": str(backup)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
