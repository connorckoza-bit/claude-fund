"""Strategy Lab (Dec 19, Connor: "constantly try and find new strategies").

A strategy is a function entry(s) -> index into s["P"] (or None) plus an exit (tp, sl in price points, None = hold).
`evaluate` replays it on the cached game histories (backtests/pm_hist_*.json.gz) with the real bot's costs and applies
the PASS bar every lab idea must clear before it goes near real money:
  - 60+ trades in EACH half (train = earlier 2/3 of games by date, test = later 1/3),
  - average return per bet >= +3% in BOTH halves, and t-stat >= 2 on all trades,
  - not a data glitch: fewer than 30% of trades may exit within 10 minutes of entry (brief price spikes in 5-minute
    data can't really be traded; the crash-bid rule failed this).
Usage from a team run:  python -m fund.lab <module>:<function> [tp] [sl]   (the function lives in fund/lab_ideas.py)
Results are appended to backtests/LAB.md.
"""
import importlib
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

from . import pm_analyze as A

LAB_MD = Path("backtests/LAB.md")
_S = None


def series():
    global _S
    if _S is None:
        _S = A.load()
    return _S


def evaluate(entry, tp=None, sl=None, name="idea", max_price=0.95, min_price=0.05):
    S = series()
    starts = sorted(s["start"] for s in S)
    cut = starts[int(len(starts) * 2 / 3)]
    tr, te, quick = [], [], 0
    for s in S:
        i = entry(s)
        if i is None or i >= len(s["P"]) - 1:
            continue
        T, P = s["T"], s["P"]
        buy = round(float(P[i]) + A.HALF, 2)
        if not (min_price <= buy <= max_price):
            continue
        q = int(A.STAKE // buy)
        if q < 1:
            continue
        cost = buy * q + A.fee(buy, q)
        pnl, t_out = None, None
        if tp or sl:
            bid = np.round(P[i + 1:] - A.HALF, 2)
            hit = np.nonzero(((bid >= buy + tp) if tp else False) | ((bid <= buy - sl) if sl else False))[0]
            if len(hit):
                b = max(float(bid[hit[0]]), 0.0)
                pnl, t_out = b * q - A.fee(b, q) - cost, T[i + 1 + hit[0]]
        if pnl is None:
            pnl, t_out = s["won"] * q - cost, s["start"] + 180
        quick += (t_out - T[i]) <= 10
        (tr if s["start"] < cut else te).append(pnl)
    a, b, c = A.stats(tr + te), A.stats(tr), A.stats(te)
    n = len(tr) + len(te)
    glitchy = n and quick / n >= 0.30
    passed = b["n"] >= 60 and c["n"] >= 60 and b["ret"] >= 3 and c["ret"] >= 3 and a["t"] >= 2 and not glitchy
    res = {"name": name, "n": n, "avg": a["ret"], "t": a["t"], "train": b["ret"], "test": c["ret"], "train_n": b["n"],
           "test_n": c["n"], "win": a["win"], "quick_exit_share": float(round(quick / n, 2)) if n else 0.0, "PASS": bool(passed)}
    return res


def log(res, note=""):
    LAB_MD.parent.mkdir(exist_ok=True)
    if not LAB_MD.exists():
        LAB_MD.write_text("# Strategy Lab results\n\nPASS = 60+ bets per half, +3% or better per bet in both halves, t >= 2, "
                          "under 30% of exits within 10 min.\n\n| Date | Idea | Bets | Avg/bet | Train | Test | t | Quick exits | Result | Note |\n"
                          "|---|---|---|---|---|---|---|---|---|---|\n")
    with LAB_MD.open("a") as f:
        f.write(f"| {datetime.now(timezone.utc):%Y-%m-%d} | {res['name']} | {res['n']} | {res['avg']}% | {res['train']}% | "
                f"{res['test']}% | {res['t']} | {int(res['quick_exit_share']*100)}% | {'**PASS**' if res['PASS'] else 'fail'} | {note} |\n")


def main():
    spec = sys.argv[1]
    mod, fn = spec.split(":") if ":" in spec else ("fund.lab_ideas", spec)
    entry = getattr(importlib.import_module(mod if "." in mod else f"fund.{mod}"), fn)
    tp = float(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != "hold" else None
    sl = float(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] != "hold" else None
    res = evaluate(entry, tp, sl, name=fn + (f" tp{tp}" if tp else "") + (f" sl{sl}" if sl else ""))
    log(res, (entry.__doc__ or "").strip().split("\n")[0][:80])
    print(res)


if __name__ == "__main__":
    main()
