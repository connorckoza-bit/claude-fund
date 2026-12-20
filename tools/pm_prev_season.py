"""Polymarket game markets from LAST season, out-of-sample for the underdog rule (Dec 20, Connor: "other samples that
prove the edge"). Polymarket only serves 5-minute prices for ~60 days; older markets have DAILY points only, and the
last pregame one sits ~24h before the start. So this records each side's daily points and the test buys at the
last point 12h+ before the start ("day-before price"), not 4h out like the live rule.
Writes backtests/pmprev_<tag>.json.gz (not pm_hist*, so fund/pm_analyze.py doesn't read it).
Usage: PYTHONPATH=. python3 tools/pm_prev_season.py <tag> <from YYYY-MM-DD> <to YYYY-MM-DD>"""
import gzip, json, sys, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

import fund.pm_backtest as pb

tag, a, b = sys.argv[1], *[datetime.fromisoformat(x).replace(tzinfo=timezone.utc) for x in sys.argv[2:4]]
pb.TAGS = [tag]
ms, seen, t = [], set(), a
while t < b:   # 10-day windows: gamma stops paging at offset ~2000
    for m in pb.markets(10, now=t + timedelta(days=10, hours=6), max_pages=40):
        if m["slug"] + m["q"] not in seen and m["vol"] >= 5000:
            seen.add(m["slug"] + m["q"]); ms.append(m)
    t += timedelta(days=10)
print(tag, len(ms), "markets", file=sys.stderr)


def daily(tok, start):
    q = {"token_id": tok, "start": int((start - timedelta(days=4)).timestamp()), "end": int(start.timestamp()), "bucket_seconds": 86400}
    d = pb._get(f"{pb.DATA}/v2/prices-history?" + urllib.parse.urlencode(q)) or {}
    return [[int(p["timestamp"] // 60), round(float(p["price"]), 4)] for p in d.get("data") or []]


def one(m):
    return {"slug": m["slug"], "q": m["q"], "tag": tag, "start": m["start"].isoformat(), "won": m["won"], "vol": m["vol"],
            "d": [daily(tok, m["start"]) for tok in m["tokens"]]}


with ThreadPoolExecutor(8) as ex:
    rows = [r for r in ex.map(one, ms) if r["d"][0]]
with gzip.open(pb.OUT / f"pmprev_{tag}.json.gz", "wt") as f:
    json.dump(rows, f)
print(tag, "saved", len(rows), file=sys.stderr)
