"""scripts/fix_cards.py：審核修正卡片必須附證據、只能改白名單欄位、會備份與留紀錄。全部用暫存檔。"""
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "fix_cards.py"
sys.path.insert(0, str(ROOT))
from updater import taiwan_today  # noqa: E402

# 日期一律相對今天：寫死的日期一過，卡片會被當成過期清掉（2026-12-21 起擋住每日更新器）
FIRST = taiwan_today() + timedelta(days=7)
SECOND = FIRST + timedelta(days=2)
CARD = {"id": "a", "date": FIRST.isoformat(), "dateFormatted": FIRST.strftime("%Y/%m/%d"), "daysAway": 7, "time": "未公布", "troupe": "文化部演出團隊",
        "genre": "歌仔戲", "artist": "未公布", "title": "外台演出", "category": "預定演出", "badgeType": "plan",
        "verifyStatus": "community", "verifyLabel": "x", "location": "某宮", "region": "未分類", "status": "x",
        "description": "x", "link": "https://x", "sourceUrl": "https://x", "tags": []}


class FixCards(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.schedule = self.dir / "schedule.json"
        self.schedule.write_text(json.dumps([CARD, {**CARD, "id": "b"}], ensure_ascii=False))

    def tearDown(self):
        self.tmp.cleanup()

    def run_fix(self, corrections):
        path = self.dir / "c.json"
        path.write_text(json.dumps({"corrections": corrections}, ensure_ascii=False))
        res = subprocess.run([sys.executable, str(SCRIPT), "--schedule", str(self.schedule), "--corrections", str(path)],
                             capture_output=True, text=True)
        return res.returncode, json.loads(res.stdout.strip().splitlines()[-1])

    def test_fix_and_remove_with_evidence(self):
        code, out = self.run_fix([
            {"id": "a", "action": "fix", "fields": {"troupe": "秀琴歌劇團", "location": "台南市某宮"}, "evidenceUrl": "https://e", "reason": "r"},
            {"id": "b", "action": "remove", "evidenceUrl": "https://e", "reason": "非收錄劇種"}])
        self.assertEqual((code, out["fixed"], out["removed"]), (0, 1, 1), out)
        cards = json.loads(self.schedule.read_text())
        self.assertEqual([(c["id"], c["troupe"], c["region"]) for c in cards], [("a", "秀琴歌劇團", "南部")])
        self.assertTrue(Path(out["backup"]).exists())
        self.assertEqual(len((self.dir / "card_corrections.jsonl").read_text().splitlines()), 2, "暫存卡片表的紀錄寫在旁邊")
        self.assertEqual(json.loads((self.dir / "blocked_sources.json").read_text())[0]["cardId"], "b")

    def test_sessions_regenerate_dates_and_time(self):
        code, out = self.run_fix([{"id": "a", "action": "fix", "evidenceUrl": "https://e", "reason": "r",
                                   "fields": {"sessions": [{"date": FIRST.isoformat(), "kind": "正戲", "time": "19:30"},
                                                           {"date": SECOND.isoformat(), "kind": "正戲", "time": "14:30"}]}}])
        card = json.loads(self.schedule.read_text())[0]
        self.assertEqual((card["endDate"], card["time"]), (SECOND.isoformat(), f"{FIRST.month}/{FIRST.day} 19:30 正戲、{SECOND.month}/{SECOND.day} 14:30 正戲"))

    def test_missing_evidence_or_bad_field_is_rejected_without_writing(self):
        before = self.schedule.read_text()
        code, out = self.run_fix([{"id": "a", "action": "fix", "fields": {"id": "z"}, "reason": "r"}])
        self.assertEqual((code, out["result"]), (1, "rejected"))
        self.assertEqual(self.schedule.read_text(), before)


if __name__ == "__main__":
    unittest.main()
