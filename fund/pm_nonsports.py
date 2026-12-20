"""Non-sports Polymarket research (Dec 20, Connor: "Research non sport trades on polymarket and see if there is edge there").

Research and backtest only: nothing here places orders.

  python -m fund.pm_nonsports us                 list what Polymarket US offers right now (public API, no keys) ->
                                                 backtests/pm_ns_us.json
  python -m fund.pm_nonsports fetch DAYS TAG     settled binary non-sports markets from the international gamma API that
                                                 closed in the last DAYS days, with hourly YES price history for the last
                                                 30 days of each -> backtests/pm_ns_hist_TAG.json.gz (runs on Actions:
                                                 needs data-api.polymarket.com)
  python -m fund.pm_nonsports analyze            calibration + strategy tests on the cached files ->
                                                 backtests/PM_NONSPORTS.md

Costs and pass bar are the Strategy Lab's (fund/lab.py): buy 1c above the last price, taker fee 0.0695*p*(1-p) per share,
settlement free, hold to resolution. PASS = 60+ bets per half (train = earlier 2/3 by close date, test = later 1/3),
+3%/bet or better in both halves, t >= 2. Because many markets share one event (e.g. 20 candidates in one race), the
t-stat here is computed on per-EVENT average returns, not per market.
"""
import gzip
import json
import math
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

GAMMA = "https://gamma-api.polymarket.com"
DATA = "https://data-api.polymarket.com"
OUT = Path("backtests")
HALF = 0.01
SPORT_WORDS = re.compile(r"\b(nba|nfl|nhl|mlb|ncaa|cbb|cfb|epl|ufc|uefa|fifa|soccer|tennis|golf|f1|nascar|wnba|mls|"
                         r"premier league|la liga|serie a|bundesliga|champions league|super bowl|world series|stanley cup|"
                         r"vs\.?|o/u|spread|esports|lol|dota|cs2|valorant|boxing|cricket|mma)\b", re.I)
# Short recurring crypto price markets ("Bitcoin up or down 3:15pm") are thousands of near-coin-flips; kept separately.
UPDOWN = re.compile(r"up-or-down|updown|-\d+m-|hourly|\d{1,2}(am|pm)-et", re.I)


def fee(p):
    return 0.0695 * p * (1 - p)


def _get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if 400 <= e.code < 500 and e.code != 429:
                _get.last_error = f"{e.code} {e.read()[:200]!r}"
                return None
            if i == tries - 1:
                print("GET failed", url[:140], e, file=sys.stderr)
                return None
            time.sleep(1 + i * 3)
        except Exception as e:  # noqa: BLE001
            if i == tries - 1:
                print("GET failed", url[:140], e, file=sys.stderr)
                return None
            time.sleep(1 + i * 3)


def _ts(s):
    if not s:
        return None
    s = s.replace(" ", "T").replace("Z", "+00:00")
    if re.search(r"[+-]\d\d$", s):
        s += ":00"
    try:
        d = datetime.fromisoformat(s)
        return d if d.tzinfo else d.replace(tzinfo=timezone.utc)
    except ValueError:
        return None


# ------------------------------------------------------------------ Polymarket US catalogue
def us():
    from polymarket_us import PolymarketUS
    c = PolymarketUS()
    evs, off = [], 0
    while off < 5000:
        r = c.events.list({"active": True, "closed": False, "limit": 100, "offset": off}) or {}
        page = r.get("events") or []
        evs += page
        if len(page) < 100:
            break
        off += 100
    rows = []
    for e in evs:
        rows.append({"slug": e.get("slug"), "title": e.get("title"), "category": e.get("category"),
                     "tags": [t.get("slug") or t.get("label") for t in (e.get("tags") or []) if isinstance(t, dict)],
                     "series": e.get("seriesSlug"),
                     "end": e.get("endDate"), "volume": e.get("volume"), "n_markets": len(e.get("markets") or []),
                     "raw": e if not rows else None})
    try:
        sports = c.sports.list()
    except Exception as ex:  # noqa: BLE001
        sports = str(ex)
    OUT.mkdir(exist_ok=True)
    (OUT / "pm_ns_us.json").write_text(json.dumps({"t": datetime.now(timezone.utc).isoformat(), "n": len(rows),
                                                   "events": rows, "sports": sports}, indent=1, default=str))
    print(len(rows), Counter(r["category"] for r in rows).most_common())


def us_books(max_per_cat=150):
    """Best bid/ask for live non-sports Polymarket US markets (all temperature markets, a sample of the rest)."""
    from polymarket_us import PolymarketUS
    c = PolymarketUS()
    evs, off = [], 0
    while off < 5000:
        page = (c.events.list({"active": True, "closed": False, "limit": 100, "offset": off}) or {}).get("events") or []
        evs += page
        if len(page) < 100:
            break
        off += 100
    per, out = Counter(), []
    for e in evs:
        cat = e.get("category")
        if cat == "sports":
            continue
        temp = bool(re.search(r"(highest|lowest) temperature", e.get("title") or "", re.I))
        for m in e.get("markets") or []:
            if not temp and per[cat] >= max_per_cat:
                break
            per[cat] += 1
            try:
                b = c.markets.bbo(m["slug"]).get("marketData", {})
            except Exception as ex:  # noqa: BLE001
                b = {"error": str(ex)[:100]}
            out.append({"cat": cat, "temp": temp, "event": e.get("title"), "q": m.get("question"), "slug": m.get("slug"),
                        "bbo": b})
            time.sleep(0.1)
    (OUT / "pm_ns_us_books.json").write_text(json.dumps(out, indent=1, default=str))
    print(len(out), "books", per)


# ------------------------------------------------------------------ fetch (international, history)
# (span, bucket) tried in order; the API rejects some long ranges with 400. The first one that works is reused.
TRIES = [(30, 3600), (14, 3600), (7, 3600), (30, 21600), (14, 900), (3, 300)]
_ok = []


def history(token, a, b):
    order = _ok[:1] + [t for t in TRIES if t not in _ok[:1]]
    for days, bucket in order:
        h = _history(token, max(a, b - timedelta(days=days)), b, bucket)
        if h:
            if not _ok or _ok[0] != (days, bucket):
                print("history ok with", days, "days @", bucket, "s", file=sys.stderr)
                _ok[:] = [(days, bucket)]
            return h
        print("history miss", days, bucket, getattr(_get, "last_error", ""), file=sys.stderr) if not _ok else None
    return []


def _history(token, a, b, bucket):
    d = _get(f"{DATA}/v2/prices-history?" + urllib.parse.urlencode({"token_id": token, "start": int(a.timestamp()),
                                                                     "end": int(b.timestamp()), "bucket_seconds": bucket}))
    pts = (d or {}).get("data") or []
    return [[int(p["timestamp"]), round(float(p["price"]), 4)] for p in pts if 0 <= float(p["price"]) <= 1]


def fetch(days, tag, max_markets=4000):
    now = datetime.now(timezone.utc)
    lo = now - timedelta(days=days)
    seen, rows, off = set(), [], 0
    while off < 20000 and len(rows) < max_markets:
        q = urllib.parse.urlencode({"tag_slug": tag, "closed": "true", "limit": 50, "offset": off, "order": "endDate", "ascending": "false",
                                    "end_date_min": (lo - timedelta(days=60)).strftime("%Y-%m-%dT%H:%M:%SZ")})
        evs = _get(f"{GAMMA}/events?{q}")
        if not isinstance(evs, list) or not evs:
            break
        off += 50
        for e in evs:
            etxt = f"{e.get('slug')} {e.get('title')}"
            if SPORT_WORDS.search(etxt) or any((t.get("slug") or "") in ("sports", "games") for t in e.get("tags") or []):
                continue
            for m in e.get("markets") or []:
                if m.get("id") in seen:
                    continue
                try:
                    prices = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
                    toks = json.loads(m.get("clobTokenIds") or "[]")
                    outs = json.loads(m.get("outcomes") or "[]")
                except (ValueError, TypeError):
                    continue
                closed = _ts(m.get("closedTime")) or _ts(m.get("endDate"))
                if len(prices) != 2 or len(toks) != 2 or sorted(prices) != [0.0, 1.0] or not closed or closed < lo:
                    continue
                vol = float(m.get("volumeNum") or 0)
                if vol < 5000:
                    continue
                seen.add(m["id"])
                start = _ts(m.get("startDate")) or closed - timedelta(days=30)
                a = max(start, closed - timedelta(days=30))
                h = history(toks[0], a, closed)
                if len(h) < 24:
                    continue
                rows.append({"tag": tag, "event": e.get("slug"), "etitle": e.get("title"), "q": m.get("question"),
                             "slug": m.get("slug"), "outcomes": outs, "yes_won": prices[0], "neg_risk": bool(m.get("negRisk")),
                             "vol": round(vol), "start": start.isoformat(), "closed": closed.isoformat(),
                             "end": m.get("endDate"), "updown": bool(UPDOWN.search(m.get("slug") or "")), "h": h})
                time.sleep(0.05)
                if len(rows) >= max_markets:
                    break
    OUT.mkdir(exist_ok=True)
    with gzip.open(OUT / f"pm_ns_hist_{tag}.json.gz", "wt") as f:
        json.dump(rows, f)
    print(tag, len(rows), "markets")


# ------------------------------------------------------------------ analysis
def load():
    rows, seen = [], set()
    for f_ in sorted(OUT.glob("pm_ns_hist_*.json.gz")):
        with gzip.open(f_, "rt") as f:
            for r in json.load(f):
                if r["slug"] in seen:
                    continue
                seen.add(r["slug"])
                r["closed_ts"] = int(_ts(r["closed"]).timestamp())
                end = _ts(r.get("end"))
                # Anchor on the SCHEDULED end date, not the close time. Using close time is look-ahead: "will X happen
                # by <date>" markets that hit YES close early and land in the sample, while their NO twins are still open.
                r["end_ts"] = int(end.timestamp()) if end else None
                rows.append(r)
    return rows


def price_before(r, hours):
    """Last YES price `hours` before the scheduled end (None if the market had already closed by then, or no print in
    the 12h before that point)."""
    if not r.get("end_ts"):
        return None
    t = r["end_ts"] - hours * 3600
    if r["closed_ts"] <= t:
        return None
    best = None
    for ts, p in r["h"]:
        if ts > t:
            break
        best = (ts, p)
    if best and t - best[0] <= 12 * 3600:
        return best[1]
    return None


def resolved_early(r, hours):
    """True if the price was already pinned at <=1c or >=99c for the 12h before entry (outcome effectively known)."""
    t = r["end_ts"] - hours * 3600
    w = [p for ts, p in r["h"] if t - 12 * 3600 <= ts <= t]
    return bool(w) and (max(w) <= 0.01 or min(w) >= 0.99)


def bet(p_side, won):
    """Return per $ staked buying one side at last price p_side + 1c, taker fee, held to settlement."""
    buy = round(p_side + HALF, 3)
    if not (0.02 <= buy <= 0.98):
        return None
    cost = buy + fee(buy)
    return (won - cost) / cost


def _stats(rets_by_event):
    ev = [sum(v) / len(v) for v in rets_by_event.values() if v]
    allr = [x for v in rets_by_event.values() for x in v]
    n, k = len(allr), len(ev)
    if not n:
        return {"n": 0, "events": 0, "ret": 0.0, "ret_ev": 0.0, "t": 0.0, "win": 0.0}
    m = sum(ev) / k
    sd = math.sqrt(sum((x - m) ** 2 for x in ev) / (k - 1)) if k > 1 else 0
    return {"n": n, "events": k, "ret": round(100 * sum(allr) / n, 2), "ret_ev": round(100 * m, 2),
            "t": round(m / (sd / math.sqrt(k)), 2) if sd else 0.0, "win": round(100 * sum(x > 0 for x in allr) / n, 1)}


def evaluate(rows, rule, hours, name):
    """rule(p_yes, r) -> 'yes' | 'no' | None. One entry per market, `hours` before close."""
    closes = sorted(r["end_ts"] for r in rows)
    if not closes:
        return None
    cut = closes[int(len(closes) * 2 / 3)]
    tr, te, al = defaultdict(list), defaultdict(list), defaultdict(list)
    for r in rows:
        p = price_before(r, hours)
        if p is None or resolved_early(r, hours):
            continue
        side = rule(p, r)
        if side is None:
            continue
        x = bet(p, r["yes_won"]) if side == "yes" else bet(1 - p, 1 - r["yes_won"])
        if x is None:
            continue
        (tr if r["end_ts"] < cut else te)[r["event"]].append(x)
        al[r["event"]].append(x)
    a, b, c = _stats(al), _stats(tr), _stats(te)
    passed = b["n"] >= 60 and c["n"] >= 60 and b["ret"] >= 3 and c["ret"] >= 3 and a["t"] >= 2
    return {"name": name, "h": hours, **{k: a[k] for k in ("n", "events", "ret", "ret_ev", "t", "win")},
            "train": b["ret"], "test": c["ret"], "train_n": b["n"], "test_n": c["n"], "PASS": passed}


BUCKETS = [(0.0, 0.05), (0.05, 0.10), (0.10, 0.20), (0.20, 0.35), (0.35, 0.50), (0.50, 0.65), (0.65, 0.80),
           (0.80, 0.90), (0.90, 0.95), (0.95, 1.0)]


def calibration(rows, hours):
    out = []
    for lo, hi in BUCKETS:
        xs = [(p, r["yes_won"]) for r in rows if (p := price_before(r, hours)) is not None and lo <= p < hi
              and not resolved_early(r, hours)]
        if xs:
            out.append({"bucket": f"{int(lo*100)}-{int(hi*100)}c", "n": len(xs),
                        "avg_price": round(100 * sum(p for p, _ in xs) / len(xs), 1),
                        "won": round(100 * sum(w for _, w in xs) / len(xs), 1)})
    return out


IDEAS = {
    "no_on_longshots_2_15": lambda p, r: "no" if 0.02 <= p < 0.15 else None,
    "no_on_longshots_5_20": lambda p, r: "no" if 0.05 <= p < 0.20 else None,
    "yes_on_longshots_5_20": lambda p, r: "yes" if 0.05 <= p < 0.20 else None,
    "yes_favorites_80_95": lambda p, r: "yes" if 0.80 <= p < 0.95 else None,
    "yes_favorites_65_80": lambda p, r: "yes" if 0.65 <= p < 0.80 else None,
    "no_nothing_happens_15_50": lambda p, r: "no" if 0.15 <= p < 0.50 else None,
    "yes_underdogs_15_50": lambda p, r: "yes" if 0.15 <= p < 0.50 else None,
    "yes_underdogs_20_35": lambda p, r: "yes" if 0.20 <= p < 0.35 else None,
    "yes_underdogs_15_50_multi": lambda p, r: "yes" if 0.15 <= p < 0.50 and r["neg_risk"] else None,
    "yes_underdogs_15_50_single": lambda p, r: "yes" if 0.15 <= p < 0.50 and not r["neg_risk"] else None,
    "no_coinflip_35_65": lambda p, r: "no" if 0.35 <= p < 0.65 else None,
}


def analyze():
    now = datetime.now(timezone.utc).timestamp()
    rows = load()
    first_fetch = min((r["closed_ts"] for r in rows), default=0)
    # only markets whose scheduled end has passed and falls inside the fetch window (both YES and NO outcomes are in)
    rows = [r for r in rows if r.get("end_ts") and first_fetch + 86400 <= r["end_ts"] <= now - 2 * 86400]
    groups = {"all non-sports (ex up/down)": [r for r in rows if not r["updown"]]}
    for tag in sorted({r["tag"] for r in rows}):
        groups[tag] = [r for r in rows if r["tag"] == tag and not r["updown"]]
    groups["crypto up/down"] = [r for r in rows if r["updown"]]
    res = {"t": datetime.now(timezone.utc).isoformat(timespec="seconds"), "markets": len(rows), "groups": {}}
    L = [f"# Non-sports Polymarket backtest ({res['t'][:10]})", "",
         f"{len(rows)} settled binary non-sports markets with $5k+ volume, scheduled to end in the window (entry times count back from the scheduled end, so early YES resolutions don't leak in). "
         "Buy at last price + 1c, taker fee 0.0695*p*(1-p), hold to settlement. t-stat on per-event averages. "
         "Markets already pinned at 1c/99c before entry are skipped.", ""]
    for g, rs in groups.items():
        if len(rs) < 30:
            continue
        gr = res["groups"][g] = {"n": len(rs), "events": len({r["event"] for r in rs}), "calibration": {}, "ideas": []}
        L += [f"## {g} ({len(rs)} markets, {gr['events']} events)", ""]
        for hrs in (168, 24):
            cal = gr["calibration"][hrs] = calibration(rs, hrs)
            L += [f"Calibration {hrs}h before close: " + "; ".join(f"{c['bucket']} priced {c['avg_price']} won {c['won']}% (n={c['n']})" for c in cal), ""]
        L += ["| Idea | Entry | Bets | Events | Avg/bet | Train | Test | t | Win% | Result |", "|---|---|---|---|---|---|---|---|---|---|"]
        for name, rule in IDEAS.items():
            for hrs in (720, 168, 24):
                e = evaluate(rs, rule, hrs, name)
                if not e or e["n"] < 20:
                    continue
                gr["ideas"].append(e)
                L.append(f"| {name} | {hrs}h | {e['n']} | {e['events']} | {e['ret']}% | {e['train']}% ({e['train_n']}) | "
                         f"{e['test']}% ({e['test_n']}) | {e['t']} | {e['win']} | {'**PASS**' if e['PASS'] else 'fail'} |")
        L.append("")
    (OUT / "PM_NONSPORTS.md").write_text("\n".join(L) + "\n")
    (OUT / "pm_nonsports.json").write_text(json.dumps(res, indent=1))
    print("\n".join(L))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "us":
        us()
        us_books()
    elif cmd == "fetch":
        fetch(int(sys.argv[2]), sys.argv[3])
    else:
        analyze()
