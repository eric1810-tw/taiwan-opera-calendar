"""非社群來源：OPENTIX（sitemap＋活動頁 JSON-LD）、文化部（moc_records.json）、GitHub Issues。

都不開瀏覽器、不需登入。回傳的 item 會寫成與社群相同格式的證據檔（posts[]），
讓 add_card 能用同一套「原文必須在證據內」的規則驗證。
"""
import hashlib
import html
import json
import re
import subprocess
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta

from .common import ROOT, normalize_text, read_json, sha256_bytes, write_json

UA = "TaiwanOperaCalendar-patrol/2.0 (+https://eric1810-tw.github.io/taiwan-opera-calendar/)"
OPENTIX_SITEMAP = "https://www.opentix.life/otWebSitemap.xml"
OPERA_KEYWORDS = ("歌仔戲", "歌仔", "歌劇團", "布袋戲", "布袋", "掌中", "金光", "野台戲", "外台戲", "薪傳獎", "戲曲")
OPENTIX_RULES = 2  # 關鍵字或解析規則改了就加一，舊快取整批重抓
REPO = "eric1810-tw/taiwan-opera-calendar"


def http_get(url, timeout=30, retries=2):
    last = None
    for attempt in range(retries + 1):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.read()
        except Exception as error:  # 網路錯誤一律重試，最後拋出
            last = error
            if attempt < retries:
                time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"讀取失敗 {url}：{last}")


# --- OPENTIX ---

def parse_sitemap(xml_bytes):
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    root = ET.fromstring(xml_bytes)
    result = {}
    for url in root.findall("s:url", ns):
        loc = (url.findtext("s:loc", default="", namespaces=ns) or "").strip()
        m = re.match(r"https://www\.opentix\.life/event/(\d+)$", loc)
        if m:
            result[m.group(1)] = (url.findtext("s:lastmod", default="", namespaces=ns) or "").strip()
    return result


def parse_event_page(page_html):
    """取活動頁所有 schema.org Event；回傳 {name, description, organizers, sessions:[{start,end,place,address}]}"""
    events = []
    for block in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', page_html, re.S):
        try:
            data = json.loads(block)
        except Exception:
            continue
        for item in data if isinstance(data, list) else [data]:
            if isinstance(item, dict) and item.get("@type") == "Event":
                events.append(item)
    if not events:
        return None
    first = events[0]
    sessions = []
    for ev in events:
        loc = ev.get("location") or {}
        addr = loc.get("address") or {}
        sessions.append({
            "start": ev.get("startDate"),
            "end": ev.get("endDate"),
            "place": loc.get("name"),
            "address": " ".join(x for x in (addr.get("addressLocality"), addr.get("streetAddress")) if x),
            "status": ev.get("eventStatus"),
        })
    organizers = [o.get("name") for o in (first.get("organizer") or []) if isinstance(o, dict) and o.get("name")]
    offers = first.get("offers") or {}
    prices = [offers.get(k) for k in ("lowPrice", "highPrice", "price") if isinstance(offers, dict) and offers.get(k) not in (None, "")]
    meta = re.search(r'<meta[^>]*name="keywords"[^>]*content="([^"]*)"', page_html)
    keywords = [k.strip() for k in html.unescape(meta.group(1)).split(",") if k.strip()] if meta else []
    return {
        "keywords": keywords,
        "prices": prices,
        "name": html.unescape(first.get("name") or ""),
        "description": html.unescape(re.sub(r"&nbsp;|\s+", " ", first.get("description") or "")).strip(),
        "organizers": organizers,
        "sessions": sessions,
    }


TROUPE_WORDS = re.compile(r"(劇團|戲團|歌劇|掌中|劇坊|戲劇|戲班)")


def opentix_text(info):
    """把 JSON-LD 攤平成可引用的正文（add_card 以此比對原文）"""
    lines = [f"節目：{info['name']}", f"主辦：{'、'.join(info['organizers']) or '未列'}", "售票：OPENTIX 售票頁"]
    if info.get("prices"):
        lines.append("票價：" + "～".join(f"{p}元" for p in dict.fromkeys(info["prices"])))
    # OPENTIX 的簡介會截斷，劇團名常只留在頁面關鍵字；正文沒有才補，緊貼場次列讓引文能連續引用
    body = " ".join([info["name"], info["description"], *info["organizers"]])
    troupes = [k for k in info.get("keywords") or [] if TROUPE_WORDS.search(k) and k not in body]
    if troupes:
        lines.append(f"頁面關鍵字（演出團隊）：{'、'.join(troupes)}")
    for s in info["sessions"]:
        start = (s.get("start") or "").replace("T", " ")[:16]
        lines.append(f"場次：{start}｜地點：{s.get('place') or '未列'}（{s.get('address') or '未列'}）")
    lines.append(f"簡介：{info['description']}")
    return "\n".join(lines)


def is_opera_related(info):
    text = f"{info.get('name', '')} {info.get('description', '')} {' '.join(info.get('organizers', []))}"
    return any(k in text for k in OPERA_KEYWORDS)


def collect_opentix(cache_path, fetch=http_get, max_pages=800, delay=0.4, today=None):
    """只抓 lastmod 有變的活動頁；回傳 (items, stats)。cache：{eventId: {lastmod, related, info}}"""
    cache = read_json(cache_path, {}) or {}
    sitemap = parse_sitemap(fetch(OPENTIX_SITEMAP))
    changed = [eid for eid, lastmod in sitemap.items()
               if cache.get(eid, {}).get("lastmod") != lastmod or cache[eid].get("rules") != OPENTIX_RULES
               # 戲曲節目的舊快取沒存關鍵字的要重抓一次
               or (cache[eid].get("info") and "keywords" not in cache[eid]["info"])]
    # 沒抓過的先抓，其次抓最久沒更新的；照 sitemap 順序取會讓排在後面的永遠輪不到（2026-12-13 有 184 個從沒抓過）
    changed.sort(key=lambda e: (e in cache, cache.get(e, {}).get("fetchedAt", "")))
    stats = {"sitemapEvents": len(sitemap), "changed": len(changed), "fetched": 0, "errors": 0, "related": 0, "deferred": 0}
    fetched_now, before = set(), {e: opentix_text(c["info"]) if c.get("info") else None for e, c in cache.items()}
    for eid in changed[:max_pages]:
        try:
            info = parse_event_page(fetch(f"https://www.opentix.life/event/{eid}").decode("utf-8", "replace"))
            stats["fetched"] += 1
            fetched_now.add(eid)
        except Exception:
            stats["errors"] += 1
            continue
        cache[eid] = {"lastmod": sitemap[eid], "related": bool(info and is_opera_related(info)), "info": info if info and is_opera_related(info) else None,
                      "rules": OPENTIX_RULES, "fetchedAt": datetime.now().isoformat(timespec="seconds")}
        if stats["fetched"] % 50 == 0:
            write_json(cache_path, cache)  # 中途存檔，中斷後不必重抓
        time.sleep(delay)
    stats["deferred"] = max(0, len(changed) - max_pages)
    write_json(cache_path, cache)
    today = today or datetime.now().date().isoformat()
    items = []
    for eid, entry in cache.items():
        info = entry.get("info")
        if not entry.get("related") or not info:
            continue
        if not any((s.get("start") or "")[:10] >= today for s in info["sessions"]):
            continue
        stats["related"] += 1
        text = opentix_text(info)
        items.append({
            "source": f"opentix:{eid}",
            "postKey": f"opentix:{eid}",
            "url": f"https://www.opentix.life/event/{eid}",
            "datetime": entry.get("lastmod"),
            "text": text,
            "images": [],
            "changedThisRun": eid in fetched_now and before.get(eid) != text,
        })
    return items, stats


# --- KKTIX（公開 Atom 訂閱；JSON 介面會擋自動讀取） ---

KKTIX_FEED = "https://kktix.com/events.atom"
ATOM = {"a": "http://www.w3.org/2005/Atom"}


def collect_kktix(fetch=http_get):
    """KKTIX 最新上架的 100 個活動；本機篩出歌仔戲／布袋戲相關的"""
    root = ET.fromstring(fetch(KKTIX_FEED))
    entries = root.findall("a:entry", ATOM)
    items = []
    for e in entries:
        link = e.find("a:link", ATOM)
        url = link.get("href") if link is not None else ""
        title = e.findtext("a:title", "", ATOM)
        body = normalize_text(html.unescape(re.sub(r"<[^>]+>", " ", e.findtext("a:content", "", ATOM) or "")))
        summary = normalize_text(e.findtext("a:summary", "", ATOM))
        text = "\n".join(["售票：KKTIX 活動頁", f"活動：{title}", f"主辦：{e.findtext('a:author/a:name', '未列', ATOM)}", body, summary])
        if not url or not any(k in text for k in WEB_KEYWORDS):
            continue
        items.append({"source": "kktix:feed", "postKey": "kktix:" + hashlib.sha1(url.encode()).hexdigest()[:10],
                      "url": url, "datetime": e.findtext("a:published", None, ATOM), "text": text, "images": []})
    return items, {"found": len(items), "feedEntries": len(entries)}


# --- 官網與售票網站（瀏覽器讀取） ---

WEB_COUNTERS = re.compile(r"(到訪人數|瀏覽人次|點閱數|瀏覽次數|觀看次數|資料更新|資料檢視|更新日期|發布日期|發佈日期|公告日期|上稿日期|"
                          r"刊登日期|發布時間|發佈時間|上架日期)[：:]?\s*[\d\-/:. ]+")
FULL_DATE = re.compile(r"(?<!\d)(20\d\d|1[12]\d)\s*[年/.\-]\s*(\d{1,2})\s*[月/.\-]\s*(\d{1,2})")
WEB_KEEP_DAYS = 3  # 節目頁幾天內不重讀
# 官網選單常有「戲曲」二字，不能拿來判斷；要有劇種或劇團字樣
WEB_KEYWORDS = ("歌仔", "布袋", "掌中", "金光", "歌劇團", "戲劇團", "戲劇總團", "偶戲", "木偶")


def all_past(text, today):
    """頁面上寫得出完整日期、而且全部早於今天才算過期；讀不出日期交給判讀員"""
    found = []
    for y, m, d in FULL_DATE.findall(text):
        year = int(y) + (1911 if len(y) == 3 else 0)
        try:
            found.append(date(year, int(m), int(d)).isoformat())
        except ValueError:
            continue
    return bool(found) and max(found) < today


def web_text(site, page):
    body = WEB_COUNTERS.sub("", page.get("text") or "")
    body = re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", body)).strip()
    head = [f"官方網站／售票頁：{site['label']}", f"頁面標題：{page.get('title', '')}"]
    if site.get("venue"):
        head.append(f"場館：{site['venue']}")
    return "\n".join(head + [body[:4000]])


WEB_BUDGET_MS = 20 * 60 * 1000  # 讀取器自己的時間上限；超過就停、交出已讀的部分
WEB_MAX_PAGES = 80  # 每輪最多讀幾個節目頁（3 天內讀過的不算），其餘下一輪接著讀


def run_web_capture(config, work_dir, timeout=1500):
    work_dir.mkdir(parents=True, exist_ok=True)
    cfg, out = work_dir / "web_config.json", work_dir / "web_pages.json"
    write_json(cfg, {"budgetMs": WEB_BUDGET_MS, "maxPages": WEB_MAX_PAGES, **config})
    out.unlink(missing_ok=True)
    script = ROOT / "scripts" / "patrol_v2" / "web_capture.mjs"
    try:
        res = subprocess.run(["node", str(script), "--config", str(cfg), "--out", str(out)],
                             capture_output=True, text=True, timeout=timeout)
        code, err = res.returncode, res.stderr
    except subprocess.TimeoutExpired as error:
        code, err = "逾時", str(error.stderr or "")
    partial = read_json(out, None) if out.exists() else None
    if partial is None:
        raise RuntimeError(f"官網讀取器失敗（結束碼 {code}）：{str(err).strip()[-300:]}")
    return partial


def collect_web(sites, cache_path, work_dir, today, capture=run_web_capture):
    cache = read_json(cache_path, {}) or {}
    fresh_after = (date.fromisoformat(today) - timedelta(days=WEB_KEEP_DAYS)).isoformat()
    skip = [url for url, e in cache.items() if e.get("fetched", "") > fresh_after]
    results = {r["name"]: r for r in capture({"sites": sites, "skip": skip}, work_dir)}
    items, stats = [], {}
    for site in sites:
        r = results.get(site["name"]) or {"links": [], "pages": [], "errors": ["讀取器沒有回報"]}
        for page in r["pages"]:
            if len(page.get("text") or "") > 100:
                cache[page["url"]] = {"fetched": today, "text": web_text(site, page)}
        related = []
        for url in r["links"]:
            entry = cache.get(url)
            if not entry or not any(k in entry["text"] for k in WEB_KEYWORDS) or all_past(entry["text"], today):
                continue
            related.append(url)
            items.append({"source": f"web:{site['name']}", "postKey": f"web:{site['name']}:{hashlib.sha1(url.encode()).hexdigest()[:10]}",
                          "url": url, "datetime": None, "text": entry["text"], "images": []})
        stats[site["name"]] = {"label": site["label"], "links": len(r["links"]), "read": len(r["pages"]),
                               "related": len(related), "errors": r["errors"][:3]}
    write_json(cache_path, cache)
    return items, stats


# --- 文化部 ---

def collect_moc(records_path, now_dt, keyword_filter=None):
    data = read_json(records_path, {}) or {}
    records = data.get("records", []) if isinstance(data, dict) else []
    fetched_at = data.get("fetchedAt") if isinstance(data, dict) else None
    problems = []
    try:
        age = now_dt - datetime.fromisoformat(fetched_at)
        if age > timedelta(hours=36):
            problems.append(f"moc_records 已 {int(age.total_seconds() // 3600)} 小時未更新")
    except Exception:
        problems.append("moc_records 沒有有效 fetchedAt")
    total = data.get("total") if isinstance(data, dict) else None
    # 門檻與 updater.MIN_CULTURE_RECORDS 一致：只擋空回應或嚴重截斷
    if not isinstance(total, int) or total < 200:
        problems.append(f"文化部總筆數 {total} 低於 200 門檻")
    items = []
    seen = set()

    def unit(value):
        if isinstance(value, list):
            return "、".join(str(v) for v in value if v)
        return str(value or "")
    for r in records:
        if keyword_filter and not keyword_filter(r):
            continue
        uid = r.get("UID") or sha256_bytes(r.get("title", "").encode())[:16]
        if uid in seen:  # 文化部資料偶有同一 UID 重複多筆
            continue
        seen.add(uid)
        shows = r.get("showInfo") or []
        lines = [f"活動：{r.get('title', '')}", f"主辦：{unit(r.get('masterUnit')) or unit(r.get('showUnit')) or '未列'}"]
        for s in shows[:20]:
            lines.append(f"場次：{s.get('time', '')}｜{s.get('locationName', '')}（{s.get('location', '')}）")
        lines.append(f"說明：{normalize_text(r.get('descriptionFilterHtml'))[:1500]}")
        text = "\n".join(lines)
        items.append({
            "source": "culture",
            "postKey": f"culture:{uid}",
            "url": r.get("sourceWebPromote") or r.get("webSales") or "https://cloud.culture.tw/",
            "datetime": r.get("editModifyDate"),
            "text": text,
            "images": [],
            "mocTitle": r.get("title", ""),
        })
    return items, {"fetchedAt": fetched_at, "total": total, "records": len(records), "problems": problems}


# --- GitHub Issues ---

def gh_json(args):
    result = subprocess.run(["gh", "api", *args], capture_output=True, text=True, timeout=60)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "gh api 失敗")
    return json.loads(result.stdout or "null")


def collect_issues(runner=gh_json):
    issues = runner([f"repos/{REPO}/issues?state=all&per_page=100&sort=updated&direction=desc"])
    items = []
    for issue in issues or []:
        if "pull_request" in issue:
            continue
        comments = []
        if issue.get("comments"):
            comments = runner([f"repos/{REPO}/issues/{issue['number']}/comments?per_page=100"]) or []
        body = [f"Issue #{issue['number']}（{issue.get('state')}）：{issue.get('title', '')}", normalize_text(issue.get("body"))]
        for c in comments:
            body.append(f"留言 {c.get('created_at', '')}：{normalize_text(c.get('body'))}")
        items.append({
            "source": "issues",
            "postKey": f"issues:{issue['number']}",
            "url": issue.get("html_url"),
            "datetime": issue.get("updated_at"),
            "text": "\n".join(body)[:6000],
            "images": [],
        })
    return items, {"issues": len(items)}
