"""Kalshi settled game markets + hourly prices before each game (Dec 20, Connor: "other samples that prove the edge").

One market per game (the other side's ask = 1 - this side's bid). Start times come from the ESPN history
(tools/espn_history.py). Writes backtests/kalshi_<league>.json.gz. Usage: python tools/kalshi_history.py [league ...]"""
import gzip, json, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta
from pathlib import Path

API = "https://api.elections.kalshi.com/trade-api/v2"
SERIES = {"nba": "KXNBAGAME", "ncaa-basketball": "KXNCAAMBGAME", "cfb": "KXNCAAFGAME", "nhl": "KXNHLGAME", "nfl": "KXNFLGAME"}
OUT = Path(__file__).resolve().parent.parent / "backtests"


def get(path, **q):
    url = f"{API}{path}?{urllib.parse.urlencode(q)}"
    for i in range(8):
        try:
            time.sleep(0.15)
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
                return json.loads(r.read())
        except Exception as e:  # noqa: BLE001
            time.sleep(2 + 3 * i)
            if i == 7:
                print("failed", url[-100:], e, file=sys.stderr)
    return {}


def settled(series):
    out, cur = [], None
    while True:
        q = {"series_ticker": series, "status": "settled", "limit": 1000}
        if cur:
            q["cursor"] = cur
        js = get("/markets", **q)
        out += js.get("markets", [])
        cur = js.get("cursor")
        if not cur or not js.get("markets"):
            return out


def fetch(league):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from fund.winprob import load
    from fund.game_match import _team_ok
    espn = load(league)
    for g in espn:
        g["_d"] = datetime.fromisoformat(g["date"].replace("Z", "+00:00"))
    ms = [m for m in settled(SERIES[league]) if m.get("result") in ("yes", "no")]
    ev = {}
    for m in ms:
        ev.setdefault(m["event_ticker"], []).append(m)
    print(league, len(ms), "markets", len(ev), "games", file=sys.stderr)
    rows = []
    for et, mk in ev.items():
        if len(mk) != 2:
            continue
        a, b = sorted(mk, key=lambda m: m["ticker"])
        ca, cb = a["ticker"].rsplit("-", 1)[1], b["ticker"].rsplit("-", 1)[1]
        try:
            day = datetime.strptime(et.split("-")[1][:7], "%y%b%d")
        except ValueError:
            continue
        hits = []
        for g in espn:
            if abs((g["_d"].replace(tzinfo=None) - day).total_seconds()) > 36 * 3600:
                continue
            for x, y in (("home", "away"), ("away", "home")):
                if _team_ok(ca, g[f"{x}_abbr"], g[f"{x}_name"]) and _team_ok(cb, g[f"{y}_abbr"], g[f"{y}_name"]):
                    hits.append((g, x == "home"))
        if len(hits) != 1:
            continue
        g, a_home = hits[0]
        st = int(g["_d"].timestamp())
        js = get(f"/series/{SERIES[league]}/markets/{a['ticker']}/candlesticks",
                 start_ts=st - 6 * 3600, end_ts=st, period_interval=60)
        c = [(k["end_period_ts"], (k.get("yes_ask") or {}).get("close_dollars"), (k.get("yes_bid") or {}).get("close_dollars"))
             for k in js.get("candlesticks", [])]
        rows.append({"event": et, "espn": g["id"], "start": st, "a_home": a_home, "a_won": a["result"] == "yes",
                     "vol": float(a.get("volume_fp") or 0), "c": c})
    with gzip.open(OUT / f"kalshi_{league}.json.gz", "wt") as f:
        json.dump(rows, f)
    print(league, "saved", len(rows), "matched games", file=sys.stderr)


if __name__ == "__main__":
    for lg in sys.argv[1:] or SERIES:
        fetch(lg)
