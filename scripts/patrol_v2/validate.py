"""驗證判讀子代理的提案。程式能檢查的一律由程式檢查，不信任模型自稱「一致」。

結果分三類：
- accepted：可進入第二次審查與寫入的卡片變更
- needsCheck：證據不足、衝突、跨帳號異動等，保留待查並列入報告
- rejected：格式或引用錯誤（例如引用的原文不在貼文內）
- expired：場次全部已過（判讀員判 expired，或程式剔除過去場次後沒剩），只計數、記為已判讀
- farFuture：場次全在 120 天以後，存進 far_future.json，進入 120 天內再自動重驗
"""
import re
import sys
from datetime import date, timedelta

from .common import ROOT, normalize_text

sys.path.insert(0, str(ROOT / "scripts"))
import add_card  # noqa: E402
from add_card import strip_pager  # noqa: E402

DECISIONS = {"new", "update", "change", "cancel", "already-listed", "out-of-scope", "not-event", "needs-check", "needs-images", "expired"}
ACTIONS = {"add", "update", "change", "cancel", "confirm"}
FAR_DAYS = 120
BLOCKED_PATH = ROOT / "scripts" / "patrol_v2" / "blocked_sources.json"


def load_blocked(path=BLOCKED_PATH):
    """審核下架的來源（非收錄劇種等），之後不再新增"""
    import json
    try:
        rows = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        rows = []
    return {"postKeys": {r.get("postKey") for r in rows if r.get("postKey")}, "urls": {r.get("url") for r in rows if r.get("url")}}


BLOCKED = load_blocked()
GENRES = {"歌仔戲", "布袋戲"}
EVENT_TYPES = {"演出", "講座", "體驗"}
KINDS = {"扮仙", "正戲", "其他"}
TIME_RE = re.compile(r"^(?:[01]?\d|2[0-3]):[0-5]\d$")


def corpus_for(item, readings):
    parts = [item.get("text", "")]
    for img in (item.get("images") or []) + (item.get("knownImageReadings") or []):
        r = readings.get(img["sha256"]) or ({"legible": True, "reading": img.get("reading")} if img.get("reading") else None)
        if r and r.get("legible") and r.get("reading"):
            parts.append(r["reading"])
    return normalize_text(" ".join(parts))


def main_location(loc):
    return re.sub(r"（[^）]*）|\([^)]*\)", "", loc or "").strip()


def norm_place(text):
    t = (text or "").replace("臺", "台").replace("巖", "岩").replace("嚴", "岩")
    return re.sub(r"[\s　()（）「」『』、，,・·\-–—:：。]", "", t)


def subseq_coverage(short, long):
    """short 的字依序出現在 long 裡的比例（容許地址、廳名、錯字等小差異）"""
    i = hit = 0
    for ch in short:
        j = long.find(ch, i)
        if j >= 0:
            hit += 1
            i = j + 1
    return hit / len(short) if short else 0.0


def place_parts(text):
    """「地址（場館）」拆成 [整串, 地址, 場館]，兩邊寫法前後顛倒也能比"""
    text = text or ""
    parts = [text, main_location(text)] + re.findall(r"[（(]([^）)]*)[）)]", text)
    return [p for p in parts if len(norm_place(p)) >= 4]


def same_place(a, b):
    na, nb = norm_place(a), norm_place(b)
    if not na or not nb:
        return False
    for pa in place_parts(a):
        for pb in place_parts(b):
            if _same(norm_place(pa), norm_place(pb)):
                return True
    return _same(na, nb)


def _same(na, nb):
    if not na or not nb:
        return False
    if na in nb or nb in na:
        return True
    short, long = (na, nb) if len(na) <= len(nb) else (nb, na)
    return subseq_coverage(short, long) >= 0.8


def card_dates(card):
    start = add_card.parse_date(card["date"])
    end = add_card.parse_date(card.get("endDate", card["date"]))
    no_show = set(card.get("noShowDates") or [])
    if card.get("sessions"):
        return sorted({s["date"] for s in card["sessions"]})
    out, d = [], start
    while d <= end:
        if d.isoformat() not in no_show:
            out.append(d.isoformat())
        d += timedelta(days=1)
    return out


def diff_against_card(event, card):
    """逐欄比對貼文所述與卡片；回傳差異清單（空＝真的一致）"""
    diffs = []
    sessions = event.get("sessions") or []
    post_dates = sorted({s["date"] for s in sessions})
    cdates = card_dates(card)
    if post_dates and not set(post_dates) <= set(cdates):
        diffs.append({"field": "date", "card": card.get("dateFormatted") or card["date"], "post": "、".join(post_dates)})
    card_time = str(card.get("time", ""))
    card_time_unknown = any(k in card_time for k in add_card.UNSPECIFIED_KEYWORDS) and not re.search(r"\d{1,2}[:：]\d{2}", card_time)
    for s in sessions:
        t = s.get("time", "未公布")
        if TIME_RE.match(t):
            if not add_card.match_time_in_quote(t, card_time.replace("：", ":")) and t not in card_time:
                diffs.append({"field": "time", "card": card_time, "post": f"{s['date']} {s.get('kind', '正戲')} {t}",
                              "fill": card_time_unknown})
    loc = event.get("location")
    if loc and not any(k in loc for k in add_card.UNSPECIFIED_KEYWORDS):
        card_loc = card.get("location") or ""
        if any(k in card_loc for k in add_card.UNSPECIFIED_KEYWORDS) or not main_location(card_loc):
            diffs.append({"field": "location", "card": card_loc, "post": loc, "fill": True})
        elif not same_place(loc, card_loc):
            diffs.append({"field": "location", "card": card_loc, "post": loc})
    return diffs


def check_sessions(event, quote, today, action, now_hm=None):
    reasons = []
    sessions = event.get("sessions")
    if not isinstance(sessions, list) or not sessions:
        return ["sessions-missing"]
    seen = set()
    q = strip_pager(quote)
    no_show = set(event.get("noShowDates") or [])
    for s in sessions:
        try:
            d = add_card.parse_date(s.get("date", ""))
        except Exception:
            reasons.append("invalid-date-format")
            continue
        if action != "cancel" and d < today:
            reasons.append("date-past")
        elif action != "cancel" and d > today + timedelta(days=FAR_DAYS):
            reasons.append("date-too-far")
        if action in ("add", "update") and now_hm and d == today and TIME_RE.match(s.get("time", "")) and s["time"].zfill(5) < now_hm:
            reasons.append("already-past")
        if not add_card.match_date_in_quote(d, q):
            reasons.append("date-not-in-quote")
        kind = s.get("kind", "正戲")
        if kind not in KINDS:
            reasons.append("session-kind-invalid")
        t = s.get("time", "未公布")
        if not (TIME_RE.match(t) or t == "未公布"):
            reasons.append("time-format")
        elif TIME_RE.match(t) and not add_card.match_time_in_quote(t, quote):
            reasons.append("time-not-in-quote")
        if (s.get("date"), kind, t) in seen:
            reasons.append("duplicate-session")
        seen.add((s.get("date"), kind, t))
        if s.get("date") in no_show:
            reasons.append("session-on-no-show-date")
    return reasons


def relax_social(event, item, corpus):
    """社群直接收：原文沒寫的時間、劇目、主演改成「未公布」，不因此退回。日期和地點仍必須在貼文裡。"""
    ev = {**event, "socialDirect": True, "quote": corpus, "evidence": []}
    ev["sessions"] = [s if not TIME_RE.match(s.get("time", "")) or add_card.match_time_in_quote(s["time"], corpus)
                      else {**s, "time": "未公布"} for s in event.get("sessions") or []]
    titles = re.findall(r"《(.*?)》", ev.get("title") or "")
    title = ev.get("title") or ""
    if not title or any(t not in corpus for t in titles) or not (title in corpus or "演出" in title or "公演" in title):
        ev["title"] = "外台演出" if item["postKey"].startswith(add_card.SOCIAL_PREFIXES) else "演出（劇目見原頁）"
    artist = ev.get("artist") or "未公布"
    if artist not in corpus and artist != ev.get("troupe"):
        ev["artist"] = "未公布"
    badge = ev.get("badgeType")
    if (badge == "free" and "免費" not in corpus) or (badge == "ticket" and not any(k in corpus for k in ("售票", "購票", "票價", "元"))):
        ev["badgeType"] = "plan"
    return ev


LUNAR_NOTE = re.compile(r"[（(]\s*(?:農曆?|農历)[^）)]*[）)]")
# 沒加括號的農曆日期與區間：「農曆12/1 ~ 12/8」「農曆12/9 、12/10」
BARE_LUNAR = re.compile(
    r"(?:農曆|农历)\s*\d{1,2}\s*[/／月]\s*\d{1,2}\s*日?"
    r"(?:\s*[~～\-–—－至到、,，]\s*(?:\d{1,2}\s*[/／月]\s*)?\d{1,2}\s*日?)*")
DOT_DATE = re.compile(r"(?<![\d.])(\d{1,2})\.(\d{1,2})" + add_card.DOT_WEEKDAY
                      + r"(?:\s*(?:[（(][^）)]{0,4}[）)]|(?:星期|週|周)\s*[一二三四五六日]))")


def plain_dates(text):
    """去掉農曆註記、把「12.19 星期六」改成 12/19，日期區間與各列日期才認得出來"""
    return DOT_DATE.sub(r"\1/\2", BARE_LUNAR.sub("", LUNAR_NOTE.sub("", text)))


DATE_TOKEN = re.compile(
    r"(?<!\d)(?:\d{2,4}\s*[/／.\-年]\s*)?\d{1,2}\s*[/／月]\s*\d{1,2}\s*日?(?:\s*[（(][^）)]{0,4}[）)])?"
    r"(?:\s*[~～\-–—－至到、,，]\s*(?:\d{1,2}\s*[/／月]\s*)?\d{1,2}\s*日?(?:\s*[（(][^）)]{0,4}[）)])?)*")


def page_venue(item):
    """官網項目頁首由程式加的「場館：…」：整頁通用的地點"""
    m = re.search(r"^場館：(.+)$", item.get("text") or "", re.M)
    return m.group(1).strip() if m else ""


def same_snippet(event, quote, item):
    """引用片段裡有每一場的日期，也有地點；引用好幾列（好幾個日期）時，地點要最靠近該場日期那一列"""
    q = plain_dates(strip_pager(quote))
    days = []
    for s in event.get("sessions") or []:
        try:
            days.append(add_card.parse_date(s["date"]))
        except Exception:
            return False
        if not add_card.social_date_ok(days[-1], q, item.get("datetime")):
            return False
    raw = event.get("location") or ""
    loc = norm_place(main_location(raw))
    if not loc or any(k in raw for k in add_card.UNSPECIFIED_KEYWORDS):
        return True
    venue = page_venue(item)
    if venue and subseq_coverage(loc, norm_place(venue)) >= 0.8:
        return True  # 官網：地點是整頁通用的場館
    if subseq_coverage(loc, norm_place(q)) < 0.8:
        return False
    tokens = [(m.start(), m.end(), m.group(0)) for m in DATE_TOKEN.finditer(q)]
    if len(tokens) <= 1 or all(any(add_card.match_date_in_quote(d, t) for d in days) for _, _, t in tokens):
        return True  # 引用裡只有這一場的日期，不會配錯
    spots = [m.start() for m in re.finditer(re.escape(main_location(raw)), q)]
    if not spots:
        return False  # 地點寫法和原文不同又有多個日期，無法確定對應哪一列，交給嚴格比對
    for d in days:
        ok = False
        for p in spots:
            nearest = min(tokens, key=lambda t: 0 if t[0] <= p < t[1] else min(abs(p - t[0]), abs(p - t[1])))
            if add_card.match_date_in_quote(d, nearest[2]):
                ok = True
                break
        if not ok:
            return False
    return True


def check_social(event, item, corpus, today, now_hm):
    reasons = check_sessions(event, corpus, today, "add", now_hm)
    if "date-not-in-quote" in reasons and all(
            add_card.social_date_ok(add_card.parse_date(s["date"]), corpus, item.get("datetime")) for s in event["sessions"]):
        reasons = [r for r in reasons if r != "date-not-in-quote"]
    loc = main_location(event.get("location"))
    specified = loc and not any(k in loc for k in add_card.UNSPECIFIED_KEYWORDS)
    if specified and loc not in corpus:
        reasons.append("location-not-in-post")
    return reasons


def validate_batch(pack, proposals, schedule, today=None, now_hm=None):
    """now_hm：本輪讀取時間（HH:MM），當天已演完的場次不新建"""
    today = today or date.today()
    cards = {c["id"]: c for c in schedule}
    readings = {r["sha256"]: r for r in proposals.get("imageReadings") or [] if r.get("sha256")}
    items = {it["postKey"]: it for it in pack["items"]}
    result = {"accepted": [], "confirmed": [], "needsCheck": [], "rejected": [], "dispositions": [], "missing": [],
              "expired": [], "farFuture": [], "imageRequests": [], "imageReadings": readings}

    # 每張送審圖片都要有判讀紀錄（看不清也要寫 legible=false）
    for it in pack["items"]:
        for img in it.get("images") or []:
            if img["sha256"] not in readings:
                result["needsCheck"].append({"postKey": it["postKey"], "reason": "image-not-read", "sha256": img["sha256"]})
            elif not readings[img["sha256"]].get("legible"):
                result["needsCheck"].append({"postKey": it["postKey"], "reason": "image-illegible", "sha256": img["sha256"],
                                             "notes": readings[img["sha256"]].get("notes", "")})

    by_key = {}
    for d in proposals.get("dispositions") or []:
        by_key.setdefault(d.get("postKey"), []).append(d)
    for key, it in items.items():
        ds = by_key.get(key) or []
        if len(ds) != 1 or ds[0].get("revision") != it["revision"]:
            result["missing"].append({"postKey": key, "reason": "missing-or-duplicate-disposition" if len(ds) != 1 else "revision-mismatch"})
            continue
        d = ds[0]
        if d.get("decision") not in DECISIONS:
            result["rejected"].append({"postKey": key, "reason": "decision-invalid", "decision": d.get("decision")})
            continue
        if d["decision"] == "needs-images":
            if it.get("imageCount") or it.get("images"):
                result["imageRequests"].append(key)
            else:
                result["rejected"].append({"postKey": key, "reason": "needs-images-but-no-images"})
            continue
        result["dispositions"].append(d)
        corpus = corpus_for(it, readings)
        social = key.startswith(("threads:", "facebook:"))
        if d["decision"] == "expired":
            result["expired"].append({"postKey": key, "url": it.get("url"), "reason": "judge-expired"})
        if d["decision"] == "needs-check":
            result["needsCheck"].append({"postKey": key, "url": it.get("url"), "reason": "judge-needs-check", "detail": d.get("reason")})
        for n, ev in enumerate(d.get("events") or []):
            ref = {"postKey": key, "url": it.get("url"), "event": n, "revision": it["revision"]}
            action = ev.get("action")
            if action not in ACTIONS:
                result["rejected"].append({**ref, "reason": "action-invalid"})
                continue
            if action != "cancel" and isinstance(ev.get("sessions"), list) and ev["sessions"]:
                # 已演完的場次直接剔除；全部演完就只計數，不列待查
                upcoming = [s for s in ev["sessions"] if not _is_past(s, today)]
                if not upcoming:
                    result["expired"].append({**ref, "reason": "all-sessions-past"})
                    continue
                if len(upcoming) < len(ev["sessions"]):
                    ev = {**ev, "sessions": upcoming, "droppedPastSessions": len(ev["sessions"]) - len(upcoming)}
            # 判讀員引的原文仍必須真的在貼文裡（防編造）；通過才用整篇貼文放寬比對
            said = [ev.get("quote", "")] + [e.get("quote", "") for e in ev.get("evidence") or []]
            direct = key.startswith(add_card.DIRECT_PREFIXES) and action == "add" and normalize_text(said[0]) != "" \
                and all(normalize_text(q) in corpus for q in said) and same_snippet(ev, normalize_text(said[0]), it)
            if direct:
                ev = relax_social(ev, it, corpus)
            quote = normalize_text(ev.get("quote", ""))
            reasons = []
            if not quote or quote not in corpus:
                reasons.append("quote-not-in-post")
            for evid in ev.get("evidence") or []:
                if normalize_text(evid.get("quote", "")) not in corpus:
                    reasons.append(f"evidence-not-in-post:{evid.get('field')}")
            if ev.get("genre") not in GENRES:
                reasons.append("genre-out-of-scope")
            if ev.get("eventType", "演出") not in EVENT_TYPES:
                reasons.append("eventType-invalid")
            if ev.get("genre") == "布袋戲" and re.search(r"偶", corpus) and not re.search(r"布袋|掌中|金光", corpus):
                reasons.append("puppet-not-budaixi")
            if action in ("update", "change", "cancel", "confirm"):
                if ev.get("targetCardId") not in cards:
                    reasons.append("target-card-not-found")
            if direct and ev.get("sessions"):
                reasons.extend(check_social(ev, it, corpus, today, now_hm))
            elif action != "cancel" or ev.get("sessions"):
                reasons.extend(check_sessions(ev, quote, today, action, now_hm))
                loc = norm_place(main_location(ev.get("location")))
                if action == "add" and loc and not any(k in (ev.get("location") or "") for k in add_card.UNSPECIFIED_KEYWORDS) \
                        and subseq_coverage(loc, norm_place(quote)) < 0.8:
                    reasons.append("location-not-in-quote")  # 地點要在引用的那段原文裡（add_card 也會擋，提早攔）
            if set(reasons) == {"date-too-far"}:
                # 遠期場次：只差在太遠，先存著，進入 120 天內再用同一份原文重驗
                used = {img["sha256"]: readings[img["sha256"]] for img in it.get("images") or [] if img["sha256"] in readings}
                result["farFuture"].append({**ref, "reason": "date-too-far", "proposed": ev, "item": it,
                                            "disposition": {**d, "events": [ev]}, "imageReadings": list(used.values())})
                continue
            if reasons:
                bucket = "rejected" if any(r.startswith(("quote-not", "evidence-not", "action", "time-format", "invalid-date")) for r in reasons) else "needsCheck"
                result[bucket].append({**ref, "reason": ",".join(dict.fromkeys(reasons)), "proposed": ev})
                continue
            if action == "confirm":
                diffs = diff_against_card(ev, cards[ev["targetCardId"]])
                if diffs:
                    # 程式比對出差異：不得當成一致；只是補未公布欄位→update，否則→change，都交第二次審查
                    new_action = "update" if all(x.get("fill") for x in diffs) else "change"
                    blocked = change_blockers(ev, cards[ev["targetCardId"]], it, quote) if new_action == "change" else []
                    if blocked:
                        # add_card 一定會擋的（跨帳號、原文沒有異動字眼）：先送查證找第二來源
                        result["needsCheck"].append({**ref, "reason": ",".join(blocked), "proposed": {**ev, "action": "change"},
                                                     "targetCardId": ev["targetCardId"], "diffs": diffs})
                        continue
                    result["accepted"].append({**ref, "action": new_action, "event": ev, "diffs": diffs, "convertedFrom": "confirm"})
                else:
                    result["confirmed"].append({**ref, "targetCardId": ev["targetCardId"]})
                continue
            if action == "add" and (key in BLOCKED["postKeys"] or (it.get("url") or "") in BLOCKED["urls"]):
                result["rejected"].append({**ref, "reason": "blocked-source", "proposed": ev})
                continue
            if action == "add":
                dup = find_duplicate(ev, schedule)
                if dup:
                    result["needsCheck"].append({**ref, "reason": f"possible-duplicate:{dup}", "proposed": ev})
                    continue
            if action in ("change", "cancel") and social:
                target = cards[ev["targetCardId"]]
                if add_card.extract_account_id(target.get("sourceUrl") or target.get("link", "")) != add_card.extract_account_id(it.get("url", "")):
                    result["needsCheck"].append({**ref, "reason": "different-account-change", "proposed": ev, "targetCardId": ev["targetCardId"]})
                    continue
            diffs = diff_against_card(ev, cards[ev["targetCardId"]]) if action in ("update", "change") else []
            result["accepted"].append({**ref, "action": action, "event": ev, "diffs": diffs})
    dedupe_within_run(result)
    return result


def change_blockers(event, card, item, quote):
    """add_card --change 的硬規則：同帳號、quote 含異動字眼。佐證來源（verify）不比"""
    if item.get("source") == "verify":
        return []
    reasons = []
    if item["postKey"].startswith(("threads:", "facebook:")) and \
            add_card.extract_account_id(card.get("sourceUrl") or card.get("link", "")) != add_card.extract_account_id(item.get("url", "")):
        reasons.append("different-account-change")
    if not any(k in quote for k in add_card.CHANGE_KEYWORDS):
        reasons.append("no-change-keyword")
    return reasons


def _is_past(session, today):
    try:
        return add_card.parse_date(session.get("date", "")) < today
    except Exception:
        return False  # 格式錯誤交給 check_sessions 退回


def find_duplicate(event, schedule):
    """同日＋同地＋同劇團才算同場；同日同地不同劇團不合併"""
    dates = {s["date"] for s in event.get("sessions") or []}
    for card in schedule:
        if not (dates & set(card_dates(card))):
            continue
        place = same_place(event.get("location"), card.get("location"))
        same_troupe = norm_place(event.get("troupe")) == norm_place(card.get("troupe")) or same_place(event.get("troupe"), card.get("troupe"))
        titles = re.findall(r"《(.*?)》", event.get("title", "")) or [event.get("title", "")]
        same_title = any(t and norm_place(t) and norm_place(t) in norm_place(card.get("title", "")) for t in titles)
        # 同日＋同地＋（同團或同劇目）；或同日＋同團＋同劇目（地點寫法差很多時，例如「演藝廳戶外廣場大舞台」對「薪瀛舞台」）
        if (place and (same_troupe or same_title)) or (same_troupe and same_title):
            return card["id"]
    return None


def dedupe_within_run(result):
    """同一輪兩個帳號轉貼同一場：保留第一個，其餘轉為補充來源"""
    seen = {}
    kept = []
    for change in result["accepted"]:
        ev = change["event"]
        if change["action"] != "add":
            key = (change["action"], ev.get("targetCardId"))
            if key in seen:
                seen[key].setdefault("alsoSources", []).append(change["url"])
                continue
            seen[key] = change
            kept.append(change)
            continue
        key = (ev.get("troupe"), main_location(ev.get("location")), tuple(sorted(s["date"] for s in ev.get("sessions") or [])))
        if key in seen:
            seen[key].setdefault("alsoSources", []).append(change["url"])
            continue
        seen[key] = change
        kept.append(change)
    result["accepted"] = kept
