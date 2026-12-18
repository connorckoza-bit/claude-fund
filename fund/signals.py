"""External 'smart money' signals. Every fetch is best-effort: a failure returns nothing
and the strategy simply runs without the boost."""
import html
import re
import urllib.request
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

UA = {"User-Agent": "Mozilla/5.0 (claude-fund research bot)"}


def insider_cluster_buys(universe) -> dict[str, str]:
    """Recent open-market insider cluster buys (2+ insiders, Form 4) from OpenInsider."""
    url = "http://openinsider.com/latest-cluster-buys"
    try:
        html = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20).read().decode("utf-8", "ignore")
    except Exception:
        return {}
    out = {}
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", html, re.S):
        cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)]
        tick = next((c for c in cells if c in universe), None)
        if tick and tick not in out:
            value = next((c for c in cells if c.startswith("+$")), "")
            out[tick] = f"insiders bought {value}".strip()
    return out


def post_trades_to_sheet(entry, account) -> None:
    """Append this run's orders to the Google Sheet via its Apps Script webhook. Best-effort."""
    import json, os
    from datetime import datetime
    from zoneinfo import ZoneInfo
    url = os.environ.get("SHEETS_WEBHOOK_URL")
    if not url or not entry.get("orders"):
        return
    t = datetime.fromisoformat(entry["t"]).astimezone(ZoneInfo("America/New_York")).strftime("%Y-%m-%d %H:%M")
    rows = [[t, "Real money" if account == "live" else "Paper", o["side"].title(), o["symbol"], o["usd"],
             entry["equity"], entry.get("strategy", ""), entry.get("reasons", {}).get(o["symbol"], "sold: no longer a pick")
             if o["side"] == "sell" and o["symbol"] not in entry.get("targets", {}) else entry.get("reasons", {}).get(o["symbol"], ""),
             o.get("order_id", "")] for o in entry["orders"]]
    try:
        req = urllib.request.Request(url, data=json.dumps({"rows": rows}).encode(),
                                     headers={"Content-Type": "application/json"}, method="POST")
        urllib.request.urlopen(req, timeout=20).read()
    except Exception as e:
        print(f"sheet sync failed (ignored): {e}")


FEEDS = ["https://feeds.a.dj.com/rss/RSSMarketsMain.xml", "https://feeds.a.dj.com/rss/WSJcomUSBusiness.xml",
         "https://news.google.com/rss/search?q=stock+market+when:1d&hl=en-US&gl=US&ceid=US:en"]


def headlines(limit=8, max_age_days=3) -> list[dict]:
    """Free WSJ and Google News RSS headlines, for context on the dashboard only. They don't drive trades."""
    out = []
    for url in FEEDS:
        try:
            xml = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=15).read().decode("utf-8", "ignore")
        except Exception:
            continue
        for item in re.findall(r"<item>(.*?)</item>", xml, re.S):
            t = re.search(r"<title>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</title>", item, re.S)
            l = re.search(r"<link>(.*?)</link>", item, re.S)
            d = re.search(r"<pubDate>(.*?)</pubDate>", item, re.S)
            if not (t and l and d):
                continue
            try:
                when = parsedate_to_datetime(d.group(1).strip())
            except (TypeError, ValueError):
                continue
            if when.tzinfo and datetime.now(timezone.utc) - when < timedelta(days=max_age_days):
                out.append({"title": html.unescape(t.group(1).strip()), "link": l.group(1).strip(), "published": when.isoformat()})
    seen, uniq = set(), []
    for h in out:
        if h["title"] not in seen:
            seen.add(h["title"]); uniq.append(h)
    return uniq[:limit]


def earnings_soon(symbols, days=2) -> set:
    """Symbols reporting earnings today or within `days` (free Nasdaq calendar). Best-effort."""
    import json
    from datetime import date, timedelta as _td
    out = set()
    for i in range(days):
        d = (date.today() + _td(days=i)).isoformat()
        try:
            req = urllib.request.Request(f"https://api.nasdaq.com/api/calendar/earnings?date={d}",
                                         headers={**UA, "Accept": "application/json"})
            rows = (json.loads(urllib.request.urlopen(req, timeout=15).read()).get("data") or {}).get("rows") or []
            out |= {r.get("symbol") for r in rows if r.get("symbol") in symbols}
        except Exception:
            pass
    return out
