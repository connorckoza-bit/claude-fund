"""Polymarket game backtester (Dec 19, Connor: "dive deep and locate our opportunity").

Pulls settled moneyline game markets (NBA, NFL, NHL, college basketball and football) from Polymarket's public
gamma API, then 5-minute price history for both sides from the CLOB, and replays each strategy with the REAL bot's
rules: entries 30-80c, buy 1c above the mid (ask), sell 1c below (bid), API taker fee 0.0695*p*(1-p) per share on
every buy and early sale, settlement free, one entry per side per market. Runs on GitHub Actions (needs
clob.polymarket.com). Writes backtests/PM_BACKTEST.md and backtests/pm_backtest.json.
"""
import json
import re
import math
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

GAMMA = "https://gamma-api.polymarket.com"
TAGS = ["nba", "nfl", "nhl", "cfb", "ncaa-basketball", "epl", "soccer", "tennis", "ufc"]
HALF_SPREAD = 0.01
PMIN, PMAX = 0.30, 0.80
OUT = Path("backtests")


def fee(p, shares):
    return 0.0695 * p * (1 - p) * shares


def _get(url, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read())
        except Exception as e:  # noqa: BLE001
            if i == tries - 1:
                print("GET failed", url[:120], e, file=sys.stderr)
                return None
            time.sleep(1 + i * 2)


GAME_SLUG = re.compile(r"^[a-z0-9]+-[a-z0-9]+-[a-z0-9]+-\d{4}-\d{2}-\d{2}$")


def markets(days=35, now=None, max_pages=80):
    """Settled moneyline game markets whose event ended in the last `days` days. Gamma serves pages of 50."""
    now = now or datetime.now(timezone.utc)
    lo = (now - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    hi = (now - timedelta(hours=6)).strftime("%Y-%m-%dT%H:%M:%SZ")
    seen, out = set(), []
    for tag in TAGS:
        for page in range(max_pages):
            q = urllib.parse.urlencode({"tag_slug": tag, "closed": "true", "limit": 50, "offset": page * 50,
                                        "end_date_min": lo, "end_date_max": hi})
            evs = _get(f"{GAMMA}/events?{q}") or []
            if not isinstance(evs, list) or not evs:
                break
            for e in evs:
                if not GAME_SLUG.match(e.get("slug") or ""):
                    continue
                for m in e.get("markets", []):
                    if m.get("sportsMarketType") != "moneyline" or m.get("id") in seen:
                        continue
                    try:
                        prices = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
                        toks = json.loads(m.get("clobTokenIds") or "[]")
                        start = datetime.fromisoformat((m.get("gameStartTime") or "").replace(" ", "T").replace("+00", "+00:00"))
                    except (ValueError, TypeError):
                        continue
                    if len(prices) != 2 or len(toks) != 2 or sorted(prices) != [0.0, 1.0]:
                        continue
                    seen.add(m["id"])
                    out.append({"slug": e.get("slug"), "q": m.get("question"), "tag": tag, "start": start,
                                "tokens": toks, "won": prices, "vol": float(m.get("volumeNum") or 0)})
    return out


DATA = "https://data-api.polymarket.com"


def history(token, start):
    """5-minute price history from 24h before start to 4h after (data-api v2; the old CLOB route returns 410)."""
    a = int((start - timedelta(hours=24)).timestamp())
    b = int((start + timedelta(hours=4)).timestamp())
    d = _get(f"{DATA}/v2/prices-history?" + urllib.parse.urlencode({"token_id": token, "start": a, "end": b,
                                                                     "bucket_seconds": 300}))
    pts = (d or {}).get("data") or []
    return [(datetime.fromtimestamp(p["timestamp"], timezone.utc), float(p["price"])) for p in pts
            if 0 < float(p["price"]) < 1]


def _at(h, t):
    """Last price at or before t (None if none within 30 min)."""
    best = None
    for ts, p in h:
        if ts > t:
            break
        best = (ts, p)
    if best and t - best[0] <= timedelta(minutes=30):
        return best[1]
    return None


# ---- strategies: each returns the index of the entry point in h (or None) ----
def momentum(move, lo_h, hi_h, pregame_only=False):
    def f(h, start):
        for i, (t, p) in enumerate(h):
            if pregame_only and t >= start - timedelta(minutes=5):
                return None
            if not (PMIN <= p + HALF_SPREAD <= PMAX):
                continue
            base = [_at(h, t - timedelta(hours=x)) for x in (lo_h, (lo_h + hi_h) / 2, hi_h)]
            base = [b for b in base if b is not None]
            recent = _at(h, t - timedelta(minutes=30))
            if base and recent is not None and p - min(base) >= move and p >= recent:
                return i
        return None
    return f


def fade(move, hours):
    """Buy this side after it DROPPED `move` (i.e. fade the other side's spike)."""
    def f(h, start):
        for i, (t, p) in enumerate(h):
            if not (PMIN <= p + HALF_SPREAD <= PMAX):
                continue
            b = _at(h, t - timedelta(hours=hours))
            if b is not None and b - p >= move:
                return i
        return None
    return f


def pregame_fav(mins=30):
    """Baseline: buy the favorite ~30 min before start (tests whether simply backing favorites pays)."""
    def f(h, start):
        t0 = start - timedelta(minutes=mins)
        for i, (t, p) in enumerate(h):
            if t >= t0:
                return i if 0.5 <= p + HALF_SPREAD <= PMAX else None
        return None
    return f


def pregame_dog(mins=30):
    def f(h, start):
        t0 = start - timedelta(minutes=mins)
        for i, (t, p) in enumerate(h):
            if t >= t0:
                return i if PMIN <= p + HALF_SPREAD < 0.5 else None
        return None
    return f


STRATS = {
    "momentum_max (3pt, 2-6h)": (momentum(0.03, 2, 6), 0.10, 0.15),
    "momentum (5pt, 2-6h)": (momentum(0.05, 2, 6), 0.10, 0.15),
    "momentum strict (8pt, 2-6h)": (momentum(0.08, 2, 6), 0.10, 0.15),
    "momentum fast (3pt, 0.5-1h)": (momentum(0.03, 0.5, 1), 0.10, 0.15),
    "quick take-profit (3pt, tp6/sl10)": (momentum(0.03, 2, 6), 0.06, 0.10),
    "momentum, hold to settle": (momentum(0.05, 2, 6), 9, 9),
    "pre-game momentum only (3pt)": (momentum(0.03, 2, 6, pregame_only=True), 0.10, 0.15),
    "fade a 10pt drop (2h)": (fade(0.10, 2), 0.10, 0.15),
    "fade a 10pt drop, hold": (fade(0.10, 2), 9, 9),
    "baseline: favorite 30m pre-game, hold": (pregame_fav(), 9, 9),
    "baseline: underdog 30m pre-game, hold": (pregame_dog(), 9, 9),
}


def simulate(h, won, i, tp, sl, stake=3.0):
    t, p = h[i]
    buy = round(p + HALF_SPREAD, 2)
    qty = int(stake // buy)
    if qty < 1:
        return None
    cost = buy * qty + fee(buy, qty)
    for t2, p2 in h[i + 1:]:
        bid = round(p2 - HALF_SPREAD, 2)
        if bid >= buy + tp or bid >= 0.95 or bid <= buy - sl:
            if bid <= 0:
                break
            got = bid * qty - fee(bid, qty)
            return got - cost, "tp" if bid > buy else "sl"
    return won * qty - cost, "settled"


def run(days=35, max_markets=600):
    global TAGS
    if tags:
        TAGS = tags
    ms = sorted(markets(days, max_pages=40), key=lambda m: -m["vol"])[:max_markets]
    print(f"{len(ms)} settled game markets", file=sys.stderr)
    res = {k: [] for k in STRATS}
    used = 0
    for n, m in enumerate(ms):
        for side in (0, 1):
            h = history(m["tokens"][side], m["start"])
            if len(h) < 40:
                continue
            used += side == 0
            for k, (f, tp, sl) in STRATS.items():
                i = f(h, m["start"])
                if i is None:
                    continue
                r = simulate(h, m["won"][side], i, tp, sl)
                if r:
                    res[k].append({"slug": m["slug"], "tag": m["tag"], "side": side, "pnl": round(r[0], 4), "exit": r[1]})
        if n % 50 == 0:
            print(n, file=sys.stderr)
    return res, len(ms), used


def summarize(res):
    rows = []
    for k, xs in res.items():
        n = len(xs)
        if not n:
            rows.append((k, 0, 0, 0, 0, 0, {}))
            continue
        pnl = [x["pnl"] for x in xs]
        mean = sum(pnl) / n
        sd = math.sqrt(sum((v - mean) ** 2 for v in pnl) / (n - 1)) if n > 1 else 0
        t = mean / (sd / math.sqrt(n)) if sd else 0
        wins = sum(v > 0 for v in pnl) / n
        exits = {}
        for x in xs:
            exits[x["exit"]] = exits.get(x["exit"], 0) + 1
        rows.append((k, n, round(sum(pnl), 2), round(mean / 3 * 100, 2), round(wins * 100), round(t, 2), exits))
    return sorted(rows, key=lambda r: -r[5])


def fetch(days=60, max_markets=2500, path=OUT / "pm_hist.json.gz", tags=None):
    """Download settled game markets and both sides' 5-min price histories once; analysis runs offline on the cache."""
    import gzip
    from concurrent.futures import ThreadPoolExecutor
    global TAGS
    if tags:
        TAGS = tags
    ms = sorted(markets(days, max_pages=40), key=lambda m: -m["vol"])
    ms = [m for m in ms if m["vol"] >= 5000][:max_markets]
    print(f"{len(ms)} markets", file=sys.stderr)

    def one(m):
        sides = []
        for tok in m["tokens"]:
            h = history(tok, m["start"])
            sides.append([[int(t.timestamp() // 60), round(p, 4)] for t, p in h])
        return {"slug": m["slug"], "q": m["q"], "tag": m["tag"], "start": m["start"].isoformat(), "won": m["won"],
                "vol": m["vol"], "h": sides}

    with ThreadPoolExecutor(8) as ex:
        rows = [r for r in ex.map(one, ms) if r["h"][0] and len(r["h"][0]) >= 40]
    OUT.mkdir(exist_ok=True)
    with gzip.open(path, "wt") as f:
        json.dump(rows, f)
    print(f"saved {len(rows)} markets with history to {path}", file=sys.stderr)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "fetch":
        tag = sys.argv[3] if len(sys.argv) > 3 else None
        return fetch(int(sys.argv[2]) if len(sys.argv) > 2 else 60, max_markets=400 if tag else 2500,
                     path=OUT / (f"pm_hist_{tag}.json.gz" if tag else "pm_hist.json.gz"), tags=[tag] if tag else None)
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 35
    res, nm, used = run(days)
    rows = summarize(res)
    OUT.mkdir(exist_ok=True)
    (OUT / "pm_backtest.json").write_text(json.dumps({"t": datetime.now(timezone.utc).isoformat(), "markets": nm,
                                                       "with_history": used, "trades": res}, indent=0))
    lines = [f"# Polymarket game backtest ({datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC)", "",
             f"{nm} settled moneyline games from the last {days} days ({used} with price history). $3 bets, real fees, "
             "buy at mid+1c, sell at mid-1c, 30-80c entries. t-stat above ~2 = unlikely to be luck.", "",
             "| Strategy | Trades | Total P&L | Avg return/trade | Win % | t-stat | Exits |", "|---|---|---|---|---|---|---|"]
    for k, n, tot, avg, w, t, ex in rows:
        lines.append(f"| {k} | {n} | ${tot} | {avg}% | {w}% | {t} | {ex} |")
    (OUT / "PM_BACKTEST.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
