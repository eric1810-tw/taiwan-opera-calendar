"""2026-12-13 全面重審後的修正：判讀快取延到寫入後、遠期回歸、空表防護、類型不退件、同段比對、新來源。"""
import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT))

import patrol  # noqa: E402
import updater  # noqa: E402
from patrol_v2 import evidence as ev_mod, sources  # noqa: E402
from patrol_v2.state import RunState  # noqa: E402
from patrol_v2.validate import validate_batch  # noqa: E402


class SettleAfterApply(unittest.TestCase):
    """審查或 add_card 擋下的貼文不能記成「已判讀」，下一輪要重送；試滿 3 輪列卡關"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store_dir = Path(self.tmp.name) / "state"
        self.store_dir.mkdir()
        self.st = RunState.create("dry-run", state_dir=self.tmp.name)
        self.st.data["workRoot"] = str(Path(self.tmp.name) / "work")
        self.patch = mock.patch.object(ev_mod, "STATE_DIR", self.store_dir)
        self.patch.start()
        self.orig_init = ev_mod.EvidenceStore.__init__.__defaults__
        ev_mod.EvidenceStore.__init__.__defaults__ = (self.store_dir,)
        patrol.write_json(self.st.dir / "items.json", [{"postKey": "threads:x:1", "revision": "r1", "url": "u1"}])
        self.st.data["pendingJudgments"] = {"threads:x:1": {"revision": "r1", "url": "u1", "disposition": {"decision": "new"}}}
        self.check = {"accepted": [{"changeId": "chg-001", "postKey": "threads:x:1", "event": {}}]}

    def tearDown(self):
        ev_mod.EvidenceStore.__init__.__defaults__ = self.orig_init
        self.patch.stop()
        self.tmp.cleanup()

    def judged(self):
        return patrol.store_for(self.st).judged("r1")

    def test_dry_run_never_touches_production_cache(self):
        patrol.settle_judgments(self.st, self.check, [{"changeId": "chg-001", "exit": 0}], {})
        self.assertTrue(self.judged())
        self.assertFalse((self.store_dir / ev_mod.JUDGMENTS).exists(), "試跑不得寫正式判讀快取")

    def test_mixed_post_with_unsettled_event_is_not_settled(self):
        self.st.data["unsettledKeys"] = {"threads:x:1": 1}
        patrol.settle_judgments(self.st, self.check, [{"changeId": "chg-001", "exit": 0}], {})
        self.assertFalse(self.judged(), "同一篇還有場次待查，不能整篇記成定案")

    def test_verified_change_without_revision_in_items_does_not_crash(self):
        """P0-1：items.json 沒有 revision 欄位時要從原文重算，不能 KeyError"""
        patrol.write_json(self.st.dir / "items.json", [{"postKey": "threads:x:2", "url": "u2", "text": "12/20 保安宮"}])
        check = {"accepted": [{"changeId": "chg-002", "postKey": "verify:abc", "event": {},
                               "verifiedFrom": {"postKey": "threads:x:2"}}]}
        self.st.data["pendingJudgments"] = {}
        patrol.settle_judgments(self.st, check, [{"changeId": "chg-002", "exit": 0}], {})
        rev = ev_mod.EvidenceStore.revision_of({"text": "12/20 保安宮"})
        self.assertTrue(patrol.store_for(self.st).judged(rev))

    def test_written_change_settles(self):
        patrol.settle_judgments(self.st, self.check, [{"changeId": "chg-001", "exit": 0}], {})
        self.assertTrue(self.judged())

    def test_held_change_is_retried_then_stuck(self):
        for n in range(3):
            self.st.run_id = f"run-{n}"
            patrol.settle_judgments(self.st, self.check, [{"changeId": "chg-001", "result": "held", "verdict": "needs-check"}], {})
            if n < 2:
                self.assertFalse(self.judged(), "還沒試滿 3 輪就不能當作已判讀")
        self.assertTrue(self.judged())
        self.assertEqual(self.st.data["stuck"][0]["postKey"], "threads:x:1")

    def test_duplicate_counts_as_done(self):
        patrol.settle_judgments(self.st, self.check, [{"changeId": "chg-001", "exit": 1, "reasons": ["duplicate"]}], {})
        self.assertTrue(self.judged())


class SameSnippet(unittest.TestCase):
    """社群直接收：引用那一段要同時有日期和地點，不能日期在 A 列、地點在 B 列"""

    TEXT = "戲路表 第1列 12/20 保安宮 第2列 12/22 慈濟宮 秀琴歌劇團"

    def run_ev(self, quote, location, day="2026-12-20"):
        it = {"postKey": "threads:x:9", "revision": "r", "url": "u", "text": self.TEXT, "datetime": "2026-12-13T10:00:00+08:00", "images": []}
        ev = {"action": "add", "genre": "歌仔戲", "troupe": "秀琴歌劇團", "title": "外台演出", "location": location,
              "sessions": [{"date": day, "kind": "正戲", "time": "未公布"}], "quote": quote}
        return validate_batch({"items": [it]}, {"dispositions": [{"postKey": it["postKey"], "revision": "r", "decision": "new", "events": [ev]}]},
                              [], date(2026, 12, 13))

    def test_same_row_accepted(self):
        self.assertEqual(len(self.run_ev("第1列 12/20 保安宮", "保安宮")["accepted"]), 1)

    def test_date_and_place_from_different_rows_not_direct(self):
        res = self.run_ev("12/20 保安宮", "慈濟宮")
        self.assertEqual(res["accepted"], [])


class GuardSchedule(unittest.TestCase):
    def test_emptied_schedule_is_restored_before_judging(self):
        st = mock.Mock(mode="production")
        calls = []
        good, empty = json.dumps([{"id": str(n)} for n in range(20)]), "[]"

        def git(args, cwd=None, check=True):
            # 清空的版本已經被提交（HEAD 是空的），前一版有 20 張
            calls.append(args)
            if args[0] == "log":
                return "emptysha\ngoodsha"
            if args[0] == "show":
                return empty if args[1].startswith("emptysha") else good
            return ""
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "data").mkdir()
            (Path(tmp) / "data/schedule.json").write_text("[]")
            with mock.patch.object(patrol, "ROOT", Path(tmp)), mock.patch.object(patrol.preflight, "git", git):
                patrol.guard_schedule(st)
        self.assertIn(["checkout", "goodsha", "--", "data/schedule.json"], calls)
        st.self_handled.assert_called_once()

    def test_normal_shrink_is_left_alone(self):
        st = mock.Mock(mode="production")
        head = json.dumps([{"id": str(n)} for n in range(20)])
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "data").mkdir()
            (Path(tmp) / "data/schedule.json").write_text(json.dumps([{"id": str(n)} for n in range(17)]))
            with mock.patch.object(patrol, "ROOT", Path(tmp)), \
                    mock.patch.object(patrol.preflight, "git", lambda a, cwd=None, check=True: "headsha" if a[0] == "log" else head):
                patrol.guard_schedule(st)
        st.self_handled.assert_not_called()


class NewSources(unittest.TestCase):
    def test_kktix_feed_keeps_only_opera(self):
        feed = b"""<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom">
        <entry><title>\xe6\x9f\x90\xe6\xad\x8c\xe4\xbb\x94\xe6\x88\xb2\xe5\x9c\x98\xe5\x85\xac\xe6\xbc\x94</title><link href="https://a.kktix.cc/events/1"/>
        <published>2027-01-01T19:00:00+08:00</published><content>2027/01/01 19:00 X</content><author><name>A</name></author></entry>
        <entry><title>Rock Night</title><link href="https://b.kktix.cc/events/2"/><content>concert</content></entry></feed>"""
        items, stats = sources.collect_kktix(fetch=lambda url: feed)
        self.assertEqual((len(items), stats["feedEntries"]), (1, 2))
        self.assertTrue(items[0]["postKey"].startswith("kktix:"))

    def test_menu_word_xiqu_alone_is_not_related(self):
        site = {"name": "t", "label": "T", "venue": ""}
        pages = [{"url": "https://x/1", "title": "國光劇團 京劇", "text": "選單 戲曲 展演節目 " + "京劇 " * 40 + "2027/03/01"},
                 {"url": "https://x/2", "title": "明華園戲劇總團", "text": "歌仔戲 2027/03/02 臺灣戲曲中心 " + "介紹 " * 40}]
        with tempfile.TemporaryDirectory() as tmp:
            items, stats = sources.collect_web([site], Path(tmp) / "c.json", Path(tmp),
                                               "2026-12-13", capture=lambda cfg, wd: [{"name": "t", "links": ["https://x/1", "https://x/2"], "pages": pages, "errors": []}])
        self.assertEqual([i["url"] for i in items], ["https://x/2"])


class Region(unittest.TestCase):
    def test_venue_or_district_without_city(self):
        self.assertEqual(updater.infer_region("大稻埕戲苑曲藝場"), "北部")
        self.assertEqual(updater.infer_region("南化區"), "南部")
        self.assertEqual(updater.infer_region("灣裡五行代天宮"), "南部")
        self.assertEqual(updater.infer_region("某某宮"), "未分類")
        self.assertEqual(updater.infer_region("保安宮庭園"), "北部")
        self.assertEqual(updater.infer_region("台南市保安宮庭園"), "南部")

    def test_verify_source_card_wording(self):
        """查證頁面建的卡片，網站文字不能出現內部代號 verify"""
        import subprocess
        quote = "2027-04-27 3/21 二 昇平五州園 穆桂英之降龍木 19:00~21:30 保安宮庭園"
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "ev").mkdir()
            (d / "ev" / "verify.json").write_text(json.dumps({"posts": [{"postKey": "verify:1", "url": "https://x/1", "text": quote}]}, ensure_ascii=False))
            (d / "s.json").write_text("[]")
            prop = {"source": "verify", "postKey": "verify:1", "postUrl": "https://x/1", "social": True, "quote": quote,
                    "troupe": "昇平五州園", "title": "穆桂英之降龍木", "location": "保安宮庭園", "genre": "布袋戲", "artist": "未公布",
                    "badgeType": "temple", "sessions": [{"date": "2027-04-27", "kind": "正戲", "time": "19:00"}]}
            (d / "p.json").write_text(json.dumps(prop, ensure_ascii=False))
            res = subprocess.run([sys.executable, str(ROOT / "scripts/add_card.py"), "--proposal", str(d / "p.json"),
                                  "--evidence-dir", str(d / "ev"), "--schedule", str(d / "s.json"), "--review-queue", str(d / "q.json"),
                                  "--cancelled", str(d / "c.jsonl"), "--facebook-accounts", str(d / "fb.json"), "--today", "2026-12-29"],
                                 capture_output=True, text=True)
            cards = json.loads((d / "s.json").read_text())
            self.assertTrue(cards, res.stdout)
            self.assertEqual(cards[0]["region"], "北部")
            self.assertTrue(cards[0]["description"].startswith("依查證頁面公告："), cards[0]["description"])
            self.assertNotIn("verify ", cards[0]["description"])


class SecondReviewFixes(unittest.TestCase):
    """程式重審（docs/audit_261213_code.md）重現過的案例"""

    def run_ev(self, key, text, quote, location, day, troupe="秀琴歌劇團", title="外台演出"):
        it = {"postKey": key, "revision": "r", "url": "u", "text": text, "datetime": "2026-12-13T10:00:00+08:00", "images": []}
        ev = {"action": "add", "genre": "歌仔戲", "troupe": troupe, "title": title, "location": location,
              "sessions": [{"date": day, "kind": "正戲", "time": "未公布"}], "quote": quote}
        return validate_batch({"items": [it]}, {"dispositions": [{"postKey": key, "revision": "r", "decision": "new", "events": [ev]}]},
                              [], date(2026, 12, 13))

    ROWS = "第1列 12/20 保安宮 第2列 12/22 慈濟宮 秀琴歌劇團"

    def test_whole_table_quote_cannot_pair_wrong_row(self):
        """P1-2：引用整張表，12/22 配保安宮（其實是 12/20 那列）不能直接收"""
        res = self.run_ev("threads:x:1", self.ROWS, self.ROWS, "保安宮", "2026-12-22")
        self.assertFalse(any(c["event"].get("socialDirect") for c in res["accepted"]))

    def test_whole_table_quote_pairs_right_row(self):
        res = self.run_ev("threads:x:1", self.ROWS, self.ROWS, "慈濟宮", "2026-12-22")
        self.assertTrue(res["accepted"][0]["event"]["socialDirect"])

    def test_web_page_venue_line_counts_as_location(self):
        """P1-7：官網地點在頁首「場館：」那一行，引文只有日期也要能收"""
        text = "官方網站／售票頁：T\n頁面標題：唐美雲歌仔戲團\n場館：臺灣戲曲中心大表演廳\n2027/03/06 14:30 唐美雲歌仔戲團 歌仔戲"
        res = self.run_ev("web:tttc:1", text, "2027/03/06 14:30 唐美雲歌仔戲團", "臺灣戲曲中心大表演廳", "2027-03-06", "唐美雲歌仔戲團", "《頁面上沒有的劇名》")
        self.assertEqual(len(res["accepted"]), 1, res)
        self.assertEqual(res["accepted"][0]["event"]["title"], "演出（劇目見原頁）")

    def test_blocked_source_is_not_added_again(self):
        """P1-9：審核下架的來源，判讀再提新增也擋"""
        from patrol_v2 import validate
        with mock.patch.object(validate, "BLOCKED", {"postKeys": {"opentix:9"}, "urls": set()}):
            res = self.run_ev("opentix:9", "售票：OPENTIX 12/20 保安宮 秀琴歌劇團", "12/20 保安宮 秀琴歌劇團", "保安宮", "2026-12-20")
        self.assertEqual((res["accepted"], res["rejected"][0]["reason"]), ([], "blocked-source"))

    def test_publish_date_is_not_show_date(self):
        """P1-6：頁面上的發布日期不能讓節目被當成過期"""
        site = {"name": "t", "label": "T", "venue": ""}
        page = {"url": "https://x/1", "title": "歌仔戲演出", "text": "發布日期：2026-11-20 " + "歌仔戲 12月20日（六）14:30 " * 10}
        with tempfile.TemporaryDirectory() as tmp:
            items, _ = sources.collect_web([site], Path(tmp) / "c.json", Path(tmp), "2026-12-13",
                                           capture=lambda cfg, wd: [{"name": "t", "links": ["https://x/1"], "pages": [page], "errors": []}])
        self.assertEqual(len(items), 1)

    def test_web_card_must_match_troupe_on_page_and_is_not_verified(self):
        """P1-3：官網頁面劇團亂填、京劇頁面，不能以「已驗證」建卡"""
        import subprocess
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "ev").mkdir()
            (d / "ev" / "web_tttc.json").write_text(json.dumps({"posts": [{"postKey": "web:tttc:1", "url": "https://x/1",
                "text": "國光劇團 京劇《X》 2026/12/20 14:30 臺灣戲曲中心"}]}, ensure_ascii=False))
            (d / "s.json").write_text("[]")
            prop = {"source": "web:tttc", "postKey": "web:tttc:1", "postUrl": "https://x/1", "social": True,
                    "quote": "國光劇團 京劇《X》 2026/12/20 14:30 臺灣戲曲中心", "troupe": "唐美雲歌仔戲團", "title": "《X》",
                    "location": "臺灣戲曲中心", "genre": "歌仔戲", "artist": "未公布", "badgeType": "ticket",
                    "sessions": [{"date": "2026-12-20", "kind": "正戲", "time": "14:30"}]}
            (d / "p.json").write_text(json.dumps(prop, ensure_ascii=False))
            res = subprocess.run([sys.executable, str(ROOT / "scripts/add_card.py"), "--proposal", str(d / "p.json"),
                                  "--evidence-dir", str(d / "ev"), "--schedule", str(d / "s.json"), "--review-queue", str(d / "q.json"),
                                  "--cancelled", str(d / "c.jsonl"), "--facebook-accounts", str(d / "fb.json"), "--today", "2026-12-13"],
                                 capture_output=True, text=True)
            out = json.loads(res.stdout.strip().splitlines()[-1])
            self.assertEqual(out["result"], "rejected", out)
            self.assertIn("troupe-not-in-quote", out["reasons"])
            prop["troupe"] = "國光劇團"
            (d / "p.json").write_text(json.dumps(prop, ensure_ascii=False))
            subprocess.run([sys.executable, str(ROOT / "scripts/add_card.py"), "--proposal", str(d / "p.json"),
                            "--evidence-dir", str(d / "ev"), "--schedule", str(d / "s.json"), "--review-queue", str(d / "q.json"),
                            "--cancelled", str(d / "c.jsonl"), "--facebook-accounts", str(d / "fb.json"), "--today", "2026-12-13"],
                           capture_output=True, text=True)
            card = json.loads((d / "s.json").read_text())[0]
            self.assertEqual(card["verifyStatus"], "community")

    def test_opentix_refetched_but_unchanged_is_not_rejudged(self):
        """P2-2：OPENTIX 頁面這輪重抓但內容沒變，不再當成「有變」"""
        info = {"name": "歌仔戲《X》", "description": "歌仔戲", "organizers": [], "sessions": [{"start": "2027-01-01T19:00", "place": "P"}]}
        with tempfile.TemporaryDirectory() as tmp:
            cache = Path(tmp) / "c.json"
            cache.write_text(json.dumps({"1": {"lastmod": "old", "related": True, "info": info, "rules": sources.OPENTIX_RULES}}))
            sitemap = b'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://www.opentix.life/event/1</loc><lastmod>new</lastmod></url></urlset>'
            with mock.patch.object(sources, "parse_event_page", lambda html: info):
                items, _ = sources.collect_opentix(cache, fetch=lambda url: sitemap if "Sitemap" in url else b"x", delay=0, today="2026-12-13")
        self.assertEqual([i["changedThisRun"] for i in items], [False])


class DuplicateRule(unittest.TestCase):
    """同團同一天不同地點是兩場；同地點同團才是重複"""

    def check(self, location):
        import add_card
        card = {"id": "c", "date": "2026-12-12", "endDate": "2026-12-18", "troupe": "明華園天字戲劇團",
                "title": "塩埕天后宮普渡場外台演出", "location": "台南市南區金華路一段358號(天后宮普渡場)"}
        prop = {"quote": "x", "date": "2026-12-14", "troupe": "明華園天字戲劇團", "title": "外台演出", "location": location,
                "time": "未公布", "badgeType": "temple", "artist": "未公布",
                "sessions": [{"date": "2026-12-14", "kind": "正戲", "time": "未公布"}]}
        reasons = add_card.validate_proposal_common(prop, {"text": "x"}, [card], date(2026, 12, 13), [])
        return "duplicate" in reasons

    def test_same_troupe_other_place_is_not_duplicate(self):
        self.assertFalse(self.check("澎湖縣湖西鄉南寮村15-2號【南寮保安宮】"))

    def test_same_troupe_same_place_is_duplicate(self):
        self.assertTrue(self.check("臺南市南區金華路一段358號"))


class LunarRangeWithoutParentheses(unittest.TestCase):
    """戲路表的農曆日期沒加括號（農曆12/1 ~ 12/8）不能當成另一列日期；「晚場6:30」是 18:30"""

    def test_same_snippet_ignores_bare_lunar_range(self):
        from patrol_v2.validate import same_snippet
        quote = "國曆1/8 ~ 1/15（116年） 農曆12/1 ~ 12/8 台北士林前港公園 只演晚場6：30辦仙"
        event = {"location": "台北士林前港公園", "sessions": [{"date": "2027-01-08"}, {"date": "2027-01-15"}]}
        self.assertTrue(same_snippet(event, quote, {"datetime": "2026-12-30T18:00:00+08:00", "text": quote}))

    def test_bare_lunar_date_list_is_removed(self):
        from patrol_v2.validate import plain_dates
        self.assertNotIn("12/", plain_dates("國曆1/16 、1/17 農曆12/9 、12/10 茄萣九星壇"))
        self.assertIn("1/17", plain_dates("國曆1/16 、1/17 農曆12/9 、12/10 茄萣九星壇"))

    def test_evening_session_word(self):
        import add_card
        self.assertTrue(add_card.match_time_in_quote("18:30", "只演晚場6：30辦仙、7:00演出"))


if __name__ == "__main__":
    unittest.main()
