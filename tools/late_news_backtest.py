"""Backtest (Dec 20, Connor): does Polymarket lag late injury news (a key player ruled out near tip-off)?

No feed has timestamped injury reports for past games, so the news is found two ways:
- who sat: from the box score, the share of a team's scoring (hockey: ice time) from regulars who didn't play
  (fund/winprob.py); a big absence = 15%+ of the team's points
- when: the sharpest 30-minute price move in the last 6 hours before the start (5-minute Polymarket prints)
Trades: follow the jump (buy the side that rose, 5 minutes after the move, at mid + 1c plus the taker fee) and hold
to settlement, or exit at the start price (does the move keep going?). Also: for the live underdog buys (4h out),
sell at the bid (mid - 1c, fee) after a 4+ point drop against us vs holding.
Usage: PYTHONPATH=. python3 tools/late_news_backtest.py"""
import gzip, json, warnings
from datetime import datetime
from pathlib import Path

import numpy as np

from fund.winprob import features
from tools.winprob_backtest import match, BANDS

warnings.filterwarnings("ignore")
BT = Path(__file__).resolve().parent.parent / "backtests"
FEE = lambda p: 0.0695 * p * (1 - p)


def price_at(h, t):
    best = None
    for tt, p in h:
        if tt <= t:
            best = (tt, p)
        else:
            break
    return best[1] if best and t - best[0] <= 30 else None


def main():
    jumps, dogs = [], []
    for lg in BANDS:
        rows = features(lg)
        fmap = {g["id"]: (g, f) for g, f, _ in rows if g["date"] >= "2026-10-01"}
        games = [g for g, _ in fmap.values()]
        for g in games:
            g["_d"] = datetime.fromisoformat(g["date"].replace("Z", "+00:00"))
        for r in json.load(gzip.open(BT / f"pm_hist_{lg}.json.gz")):
            start = datetime.fromisoformat(r["start"])
            g, t1_home = match(lg, r["slug"], start, games)
            if not g:
                continue
            f = fmap[g["id"]][1]
            s = int(start.timestamp() // 60)
            h0 = [(t, p) for t, p in r["h"][0] if s - 400 <= t <= s]
            if len(h0) < 40:
                continue
            # missing (home minus away) from side 0's view: >0 means side 0 is missing more
            miss0 = f["missing"] if t1_home else -f["missing"]
            # sharpest 30-min move in the last 6h
            best = (0, None)
            for t, p in h0:
                if t < s - 360 or t + 35 > s:
                    continue
                q = price_at(h0, t + 30)
                if q is not None and abs(q - p) > abs(best[0]):
                    best = (q - p, t + 30)
            mv, tj = best
            if tj is not None and abs(mv) >= 0.04:
                side = 0 if mv > 0 else 1
                h = r["h"][side]
                pe, pt = price_at(h, tj + 5), price_at(h, s)
                if pe is not None and pt is not None and 0.05 < pe < 0.95:
                    ask = pe + 0.01
                    news = (miss0 <= -0.15 and side == 0) or (miss0 >= 0.15 and side == 1)   # the other team lost a key player
                    jumps.append({"lg": lg, "date": r["start"][:10], "move": abs(mv), "mins_before": s - tj, "news": news,
                                  "settle": r["won"][side] / (ask + FEE(ask)) - 1,
                                  "to_tip": (pt - 0.01 - FEE(pt - 0.01)) / (ask + FEE(ask)) - 1,
                                  "drift": pt - pe})
            # live underdog rule: buy 4h out, then a 4+ point drop before the start
            lo, hi = BANDS[lg]
            for side in (0, 1):
                h = r["h"][side]
                ent = next(((t, p + 0.01) for t, p in h if s - 240 <= t < s and lo <= p + 0.01 < hi), None)
                if not ent:
                    continue
                te, ask = ent
                cost = ask + FEE(ask)
                drop = next(((t, p) for t, p in h if te < t <= s and p <= ask - 0.01 - 0.04), None)
                hold = r["won"][side] / cost - 1
                if drop:
                    bid = drop[1] - 0.01
                    sell = (bid - FEE(bid)) / cost - 1
                    mine = (miss0 >= 0.15 and side == 0) or (miss0 <= -0.15 and side == 1)
                    dogs.append({"lg": lg, "date": r["start"][:10], "hold": hold, "sell": sell, "news": mine, "dropped": True})
                else:
                    dogs.append({"lg": lg, "date": r["start"][:10], "hold": hold, "sell": hold, "news": False, "dropped": False})
    dates = sorted(j["date"] for j in jumps)
    mid = dates[len(dates) // 2]

    def st(xs, k):
        if not xs:
            return "0 | - | -"
        x = np.array([j[k] for j in xs])
        t = x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else float("nan")
        return f"{len(xs)} | {x.mean():+.1%} (t {t:+.1f})"

    L = ["# Late injury news: does Polymarket lag it? (Dec 20)", "",
         "A jump = the sharpest 30-minute move of 4+ points in the last 6 hours before the start. 'Key player out' = the "
         "team the jump went against was missing regulars worth 15%+ of its scoring (hockey: ice time), per the box score.",
         "", "## Buy the side that jumped, 5 minutes after the move", "",
         "| Group | half | bets | hold to settlement, avg/bet | sell at the start, avg/bet | avg further drift to start |",
         "|---|---|---|---|---|---|"]
    for name, f in (("All late jumps", lambda j: True), ("Key player out on the other side", lambda j: j["news"]),
                    ("No key absence", lambda j: not j["news"]), ("Jump of 8+ points", lambda j: j["move"] >= 0.08),
                    ("Jump within 90 min of the start", lambda j: j["mins_before"] <= 90),
                    ("Key player out, within 90 min", lambda j: j["news"] and j["mins_before"] <= 90)):
        for half, hk in (("all", lambda j: True), ("1st", lambda j: j["date"] < mid), ("2nd", lambda j: j["date"] >= mid)):
            xs = [j for j in jumps if f(j) and hk(j)]
            d = f"{np.mean([j['drift'] for j in xs]) * 100:+.1f} pts" if xs else "-"
            L.append(f"| {name} | {half} | {st(xs, 'settle')} | {st(xs, 'to_tip').split(' | ')[-1]} | {d} |")
    L += ["", "By sport (all late jumps, hold to settlement):", ""]
    for lg in BANDS:
        L.append(f"- {lg}: {st([j for j in jumps if j['lg'] == lg], 'settle')}")
    dd = [d for d in dogs if d["dropped"]]
    L += ["", "## Our underdog buys: sell after a 4+ point drop before the start, or hold?", "",
          f"Underdog buys: {len(dogs)}; {len(dd)} dropped 4+ points before the start.", "",
          "| Group | bets | hold avg/bet | sell avg/bet |", "|---|---|---|---|"]
    for name, f in (("All that dropped", lambda d: True), ("Dropped, our key player out", lambda d: d["news"]),
                    ("Dropped, no key absence", lambda d: not d["news"])):
        xs = [d for d in dd if f(d)]
        L.append(f"| {name} | {st(xs, 'hold')} | {st(xs, 'sell').split(' | ')[-1]} |")
    L += ["", f"Halves split at {mid}. Limits: no injury-report timestamps exist in free data, so the timing comes "
          "from the price itself, and 'who sat' is only known after the game."]
    (BT / "LATE_NEWS.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
