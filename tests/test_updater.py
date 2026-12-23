"""updater.py 的核心資料規則測試；僅使用 Python 標準函式庫。"""

import copy
import json
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

import updater


class UpdaterTests(unittest.TestCase):
    sample = {
        "id": "fixture-event-2026-10-01",
        "date": "2026-10-01",
        "endDate": "2026-10-02",
        "dateFormatted": "2026/10/01–10/02",
        "daysAway": 1,
        "time": "19:00",
        "troupe": "測試劇團",
        "genre": "歌仔戲",
        "artist": "測試演員",
        "title": "固定測試戲",
        "category": "fixture",
        "badgeType": "free",
        "verifyStatus": "community",
        "verifyLabel": "社群公告",
        "location": "高雄市測試場",
        "region": "南部",
        "status": "confirmed",
        "description": "僅供自動化測試，不代表真實演出。",
        "link": "https://example.org/event",
        "tags": ["測試"],
    }

    def test_validate_schedule_accepts_optional_end_date(self):
        event = copy.deepcopy(self.sample)
        event["endDate"] = event["date"]
        self.assertEqual(updater.validate_schedule([event]), [event])

    def test_validate_schedule_accepts_outdoor_badge(self):
        event = copy.deepcopy(self.sample)
        event["badgeType"] = "outdoor"
        self.assertEqual(updater.validate_schedule([event]), [event])

    def test_validate_schedule_accepts_lecture_badge(self):
        event = copy.deepcopy(self.sample)
        event["badgeType"] = "lecture"
        self.assertEqual(updater.validate_schedule([event]), [event])

    def test_validate_schedule_rejects_end_date_before_start(self):
        event = copy.deepcopy(self.sample)
        event["endDate"] = "2020-01-01"
        with self.assertRaisesRegex(ValueError, "endDate must not precede date"):
            updater.validate_schedule([event])

    def test_validate_schedule_rejects_invalid_calendar_date(self):
        event = copy.deepcopy(self.sample)
        event["endDate"] = "2026-02-30"
        with self.assertRaisesRegex(ValueError, "endDate is not a valid calendar date"):
            updater.validate_schedule([event])

    def test_update_days_away_removes_expired_and_keeps_ongoing(self):
        expired = copy.deepcopy(self.sample)
        expired.update(id="expired-test", date="2026-09-27", endDate="2026-09-29")
        ongoing = copy.deepcopy(self.sample)
        ongoing.update(id="ongoing-test", date="2026-09-29", endDate="2026-10-02", daysAway=99)
        with patch("builtins.print"):
            result = updater.update_days_away([expired, ongoing], base_date=date(2026, 9, 30))
        self.assertEqual([event["id"] for event in result], ["ongoing-test"])
        self.assertEqual(result[0]["daysAway"], 0)

    def test_infer_region(self):
        self.assertEqual(updater.infer_region("高雄市茄萣區"), "南部")
        self.assertEqual(updater.infer_region("花蓮縣壽豐鄉"), "東部")
        self.assertEqual(updater.infer_region("海外"), "未分類")

    def test_culture_candidates_from_mock_records(self):
        records = [{
            "title": "傳統歌仔戲《測試戲》", "masterUnit": "測試劇團", "category": "戲劇",
            "showInfo": [{"time": "2026/10/11 19:00", "locationName": "高雄市茄萣區金鑾宮"}],
        }]
        candidates = updater.culture_candidates(records, today=date(2026, 9, 30))
        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0]["verifyStatus"], "pending")
        self.assertEqual(candidates[0]["region"], "南部")
        self.assertEqual(candidates[0]["date"], "2026-10-11")

    def test_opentix_program_id(self):
        self.assertEqual(updater.opentix_program_id({"link": "https://www.opentix.life/event/123456"}), "123456")
        self.assertEqual(updater.opentix_program_id({"sourceUrl": "https://www.opentix.life/program/98765"}), "98765")
        self.assertIsNone(updater.opentix_program_id({"link": "https://example.com/event/123"}))

    def test_fetch_latest_updates_succeeds_after_fixture_expiration(self):
        for today in (date(2026, 10, 7), date(2027, 1, 1)):
            with self.subTest(today=today), tempfile.TemporaryDirectory() as temp_dir:
                schedule_path = Path(temp_dir) / "schedule.json"
                metadata_path = Path(temp_dir) / "metadata.json"
                schedule_path.write_text(json.dumps([copy.deepcopy(self.sample)], ensure_ascii=False), encoding="utf-8")
                with patch.object(updater, "DATA_PATH", str(schedule_path)), \
                        patch.object(updater, "METADATA_PATH", str(metadata_path)), \
                        patch.object(updater, "MOC_CANDIDATES_PATH", str(Path(temp_dir) / "moc.json")), \
                        patch.object(updater, "fetch_culture_events", return_value=[]), \
                        patch.object(updater, "taiwan_today", return_value=today), \
                        patch.dict("os.environ", {}, clear=True), \
                        patch("builtins.print"):
                    updater.fetch_latest_updates()
                written = json.loads(schedule_path.read_text(encoding="utf-8"))
                self.assertEqual(written, [])
                self.assertTrue(metadata_path.exists())

    def test_fetch_latest_updates_retains_fixture_on_event_date(self):
        today = date(2026, 10, 1)
        with tempfile.TemporaryDirectory() as temp_dir:
            schedule_path = Path(temp_dir) / "schedule.json"
            metadata_path = Path(temp_dir) / "metadata.json"
            schedule_path.write_text(json.dumps([copy.deepcopy(self.sample)], ensure_ascii=False), encoding="utf-8")
            with patch.object(updater, "DATA_PATH", str(schedule_path)), \
                    patch.object(updater, "METADATA_PATH", str(metadata_path)), \
                    patch.object(updater, "MOC_CANDIDATES_PATH", str(Path(temp_dir) / "moc.json")), \
                    patch.object(updater, "fetch_culture_events", return_value=[]), \
                    patch.object(updater, "taiwan_today", return_value=today), \
                    patch.dict("os.environ", {}, clear=True), \
                    patch("builtins.print"):
                updater.fetch_latest_updates()
            written = json.loads(schedule_path.read_text(encoding="utf-8"))
            self.assertEqual(len(written), 1)
            self.assertEqual(written[0]["id"], self.sample["id"])
            self.assertEqual(written[0]["daysAway"], 0)

    def test_culture_candidates_matches_zhangzhong_troupe_as_puppet(self):
        records = [{
            "title": "長義閣掌中劇團《測試偶戲》", "masterUnit": "長義閣", "category": "戲劇",
            "showInfo": [{"time": "2026/11/01 15:00", "locationName": "嘉義"}],
        }]
        candidates = updater.culture_candidates(records, today=date(2026, 10, 19))
        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0]["genre"], "布袋戲")
        self.assertEqual(candidates[0]["matchedIn"], "title/unit")

    def test_culture_candidates_matches_gezai_short_as_taiwanese_opera(self):
        records = [{
            "title": "《歌仔寶玉講唱》", "masterUnit": "李淸照劇團", "category": "戲劇",
            "showInfo": [{"time": "2026/11/14 15:00", "locationName": "臺南"}],
        }]
        candidates = updater.culture_candidates(records, today=date(2026, 10, 19))
        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0]["genre"], "歌仔戲")
        self.assertEqual(candidates[0]["matchedIn"], "title/unit")

    def test_culture_candidates_matches_description_only_sets_matched_in(self):
        records = [{
            "title": "特別跨界專題展演", "masterUnit": "藝文中心", "category": "展演",
            "descriptionFilterHtml": "本節目邀請布袋戲大師親臨現場示範掌中乾坤。",
            "showInfo": [{"time": "2026/11/20 14:00", "locationName": "台北"}],
        }]
        candidates = updater.culture_candidates(records, today=date(2026, 10, 19))
        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0]["matchedIn"], "description")
        self.assertEqual(candidates[0]["genre"], "布袋戲")

    def test_culture_candidates_excludes_actor_in_title(self):
        records = [{
            "title": "歌仔戲優秀演員甄選評審活動", "masterUnit": "劇團", "category": "戲劇",
            "showInfo": [{"time": "2026/11/01 10:00", "locationName": "台北"}],
        }]
        candidates = updater.culture_candidates(records, today=date(2026, 10, 19))
        self.assertEqual(len(candidates), 0)

    def test_fetch_latest_updates_guards_low_culture_records(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            schedule_path = Path(temp_dir) / "schedule.json"
            metadata_path = Path(temp_dir) / "metadata.json"
            moc_path = Path(temp_dir) / "moc.json"
            moc_records_path = Path(temp_dir) / "moc_records.json"
            initial_moc = [{"id": "pre-existing-candidate"}]
            initial_records = {"fetchedAt": "2026-10-18T10:00:00+08:00", "total": 1400, "records": []}
            moc_path.write_text(json.dumps(initial_moc, ensure_ascii=False), encoding="utf-8")
            moc_records_path.write_text(json.dumps(initial_records, ensure_ascii=False), encoding="utf-8")
            schedule_path.write_text(json.dumps([copy.deepcopy(self.sample)], ensure_ascii=False), encoding="utf-8")
            few_records = [{"title": "歌仔戲短劇", "showInfo": []}]
            with patch.object(updater, "DATA_PATH", str(schedule_path)), \
                    patch.object(updater, "METADATA_PATH", str(metadata_path)), \
                    patch.object(updater, "MOC_CANDIDATES_PATH", str(moc_path)), \
                    patch.object(updater, "MOC_RECORDS_PATH", str(moc_records_path)), \
                    patch.object(updater, "fetch_culture_events", return_value=few_records), \
                    patch.object(updater, "taiwan_today", return_value=date(2026, 10, 19)), \
                    patch.dict("os.environ", {}, clear=True), \
                    patch("builtins.print"), \
                    patch("sys.stderr.write"):
                updater.fetch_latest_updates()
            retained_moc = json.loads(moc_path.read_text(encoding="utf-8"))
            retained_records = json.loads(moc_records_path.read_text(encoding="utf-8"))
            self.assertEqual(retained_moc, initial_moc)
            self.assertEqual(retained_records, initial_records)
            self.assertTrue(schedule_path.exists())
            self.assertTrue(metadata_path.exists())

    def test_fetch_latest_updates_writes_moc_records_when_records_sufficient(self):
        """當文化部回傳筆數達門檻時，原子寫入 data/moc_records.json，含 fetchedAt、total 與符合關鍵字的 records"""
        with tempfile.TemporaryDirectory() as temp_dir:
            schedule_path = Path(temp_dir) / "schedule.json"
            metadata_path = Path(temp_dir) / "metadata.json"
            moc_path = Path(temp_dir) / "moc.json"
            moc_records_path = Path(temp_dir) / "moc_records.json"
            schedule_path.write_text(json.dumps([copy.deepcopy(self.sample)], ensure_ascii=False), encoding="utf-8")
            records = [
                {"title": "歌仔戲大戲", "masterUnit": "劇團A", "showInfo": []},
                {"title": "普通舞蹈表演", "masterUnit": "舞團B", "showInfo": []}
            ] * 260  # 共 520 筆
            with patch.object(updater, "DATA_PATH", str(schedule_path)), \
                    patch.object(updater, "METADATA_PATH", str(metadata_path)), \
                    patch.object(updater, "MOC_CANDIDATES_PATH", str(moc_path)), \
                    patch.object(updater, "MOC_RECORDS_PATH", str(moc_records_path)), \
                    patch.object(updater, "fetch_culture_events", return_value=records), \
                    patch.object(updater, "taiwan_today", return_value=date(2026, 10, 19)), \
                    patch.dict("os.environ", {}, clear=True), \
                    patch("builtins.print"):
                updater.fetch_latest_updates()
            self.assertTrue(moc_records_path.exists())
            written = json.loads(moc_records_path.read_text(encoding="utf-8"))
            self.assertEqual(written["total"], 520)
            self.assertTrue("fetchedAt" in written)
            # 只有符合關鍵字的歌仔戲大戲進入 records
            self.assertEqual(len(written["records"]), 260)
            self.assertEqual(written["records"][0]["title"], "歌仔戲大戲")

    def test_fetch_latest_updates_accepts_year_end_feed_size(self):
        """2026-12 文化部全量資料只剩約 438 筆（逐分類加總相符），仍要更新紀錄檔"""
        with tempfile.TemporaryDirectory() as temp_dir:
            tmp = Path(temp_dir)
            schedule_path = tmp / "schedule.json"
            schedule_path.write_text(json.dumps([copy.deepcopy(self.sample)], ensure_ascii=False), encoding="utf-8")
            records = [{"title": "歌仔戲大戲", "masterUnit": "劇團A", "showInfo": []}] * 438
            with patch.object(updater, "DATA_PATH", str(schedule_path)), \
                    patch.object(updater, "METADATA_PATH", str(tmp / "metadata.json")), \
                    patch.object(updater, "MOC_CANDIDATES_PATH", str(tmp / "moc.json")), \
                    patch.object(updater, "MOC_RECORDS_PATH", str(tmp / "moc_records.json")), \
                    patch.object(updater, "fetch_culture_events", return_value=records), \
                    patch.object(updater, "taiwan_today", return_value=date(2026, 10, 19)), \
                    patch.dict("os.environ", {}, clear=True), \
                    patch("builtins.print"), patch("sys.stderr.write"):
                updater.fetch_latest_updates()
            self.assertEqual(json.loads((tmp / "moc_records.json").read_text(encoding="utf-8"))["total"], 438)

    def test_fetch_latest_updates_excludes_candidate_matching_curated_opentix_id(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            schedule_path = Path(temp_dir) / "schedule.json"
            metadata_path = Path(temp_dir) / "metadata.json"
            moc_path = Path(temp_dir) / "moc.json"
            curated_event = copy.deepcopy(self.sample)
            curated_event.update(link="https://www.opentix.life/program/2054095506013016065", verifyStatus="verified")
            schedule_path.write_text(json.dumps([curated_event], ensure_ascii=False), encoding="utf-8")
            raw_records = [
                {"title": "長義閣掌中劇團《我,哪吒》", "masterUnit": "長義閣", "webSales": "https://www.opentix.life/program/2054095506013016065",
                 "showInfo": [{"time": "2026/12/05 15:00", "locationName": "華山"}], "startDate": "2026/12/05"}
            ] * 501
            with patch.object(updater, "DATA_PATH", str(schedule_path)), \
                    patch.object(updater, "METADATA_PATH", str(metadata_path)), \
                    patch.object(updater, "MOC_CANDIDATES_PATH", str(moc_path)), \
                    patch.object(updater, "MOC_RECORDS_PATH", str(Path(temp_dir) / "moc_records.json")), \
                    patch.object(updater, "fetch_culture_events", return_value=raw_records), \
                    patch.object(updater, "taiwan_today", return_value=date(2026, 10, 19)), \
                    patch.dict("os.environ", {}, clear=True), \
                    patch("builtins.print"):
                updater.fetch_latest_updates()
            candidates = json.loads(moc_path.read_text(encoding="utf-8"))
            self.assertEqual(candidates, [])


if __name__ == "__main__":
    unittest.main()

