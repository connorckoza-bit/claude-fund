"""Backtest (Dec 20, Connor): the live underdog rule with the sportsbook comparison vs the same rule with our own
win-probability model (fund/winprob.py) in its place. Writes backtests/WINPROB.md.

Entry is the live rule: the first 5-minute print from 4h before the start whose ask (mid + 1c) is in the sport's dog
band; taker fee 0.0695*p*(1-p); hold to settlement. "Gap" = fair probability minus the ask.
Fair probabilities: sportsbook = no-vig DraftKings line ESPN shows for the game (its last pregame line, so a bit
sharper than what the bot sees 4h out); model = walk-forward fit, earlier games only.
Usage: PYTHONPATH=. python3 tools/winprob_backtest.py"""
import gzip, json, warnings
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np

from fund.winprob import walk_forward, load
from fund.game_match import _team_ok

warnings.filterwarnings("ignore")
BT = Path(__file__).resolve().parent.parent / "backtests"
BANDS = {"nba": (0.25, 0.35), "cfb": (0.25, 0.35), "ncaa-basketball": (0.25, 0.45), "nhl": (0.25, 0.35), "nfl": (0.25, 0.35)}
LIVE = {"nba", "cfb", "ncaa-basketball"}   # sports the live bot trades dogs in (NHL/NFL are skipped today)
HOURS = 4


def implied(ml):
    ml = float(ml)
    return 100 / (ml + 100) if ml > 0 else -ml / (-ml + 100)


def match(lg, slug, start, games):
    parts = slug.split("-")
    t1, t2 = parts[-5], parts[-4]
    hits = []
    for g in games:
        if abs((g["_d"] - start).total_seconds()) > 6 * 3600:
            continue
        for home_first in (True, False):
            a, b = ("home", "away") if home_first else ("away", "home")
            if _team_ok(t1, g[f"{a}_abbr"], g[f"{a}_name"]) and _team_ok(t2, g[f"{b}_abbr"], g[f"{b}_name"]):
                hits.append((g, home_first))
    return hits[0] if len(hits) == 1 else (None, None)


def entry(h, start_min, lo, hi):
    for t, p in h:
        if start_min - HOURS * 60 <= t < start_min and lo <= p + 0.01 < hi:
            return p + 0.01
    return None


def rows():
    out, diag = [], {}
    for lg, (lo, hi) in BANDS.items():
        model, *_ = walk_forward(lg)
        games = load(lg)
        for g in games:
            g["_d"] = datetime.fromisoformat(g["date"].replace("Z", "+00:00"))
        games = [g for g in games if g["date"] >= "2026-10-01"]
        pm = json.load(gzip.open(BT / f"pm_hist_{lg}.json.gz"))
        n = ok = agree = 0
        for r in pm:
            start = datetime.fromisoformat(r["start"])
            g, t1_home = match(lg, r["slug"], start, games)
            n += 1
            if not g or g["id"] not in model:
                continue
            ok += 1
            ph = model[g["id"]]
            bh = None
            if g.get("ml_home") and g.get("ml_away"):
                a, b = implied(g["ml_home"]), implied(g["ml_away"])
                bh = a / (a + b)
            home_won = g["home_score"] > g["away_score"]
            agree += (r["won"][0] == 1.0) == (home_won == t1_home)
            smin = int(start.timestamp() // 60)
            for side in (0, 1):
                is_home = t1_home if side == 0 else not t1_home
                ask = entry(r["h"][side], smin, lo, hi)
                if ask is None:
                    continue
                out.append({"lg": lg, "slug": r["slug"], "date": r["start"][:10], "ask": ask, "won": r["won"][side],
                            "model": ph if is_home else 1 - ph,
                            "book": None if bh is None else (bh if is_home else 1 - bh)})
        diag[lg] = (n, ok, agree)
    return out, diag


def ret(r):
    fee = 0.0695 * r["ask"] * (1 - r["ask"])
    return r["won"] / (r["ask"] + fee) - 1


def summ(rs, size=None):
    if not rs:
        return "0 | - | - | -"
    x = np.array([ret(r) for r in rs])
    w = np.array([size(r) for r in rs]) if size else np.ones(len(rs))
    roi = (w * x).sum() / w.sum()
    se = x.std(ddof=1) / np.sqrt(len(x)) if len(x) > 1 else float("nan")
    return f"{len(rs)} | {np.mean([r['won'] for r in rs]):.0%} | {np.mean(x):+.1%} (t {np.mean(x) / se:+.1f}) | {roi:+.1%}"


def base(p):
    return 0.01 if p < 0.30 else 0.015


def sizer(key):
    return lambda r: min(0.04, base(r["ask"]) + 0.5 * max(0.0, (r[key] if r[key] is not None else 0) - r["ask"]))


def main():
    rs, diag = rows()
    dates = sorted(r["date"] for r in rs)
    mid = dates[len(dates) // 2]
    L = ["# Own win-probability model vs the sportsbook, as the underdog rule's yardstick (Dec 20)", "",
         "Matched Polymarket game markets to ESPN games (markets / matched / outcome agrees):",
         *[f"- {k}: {a} / {b} / {c}" for k, (a, b, c) in diag.items()], "",
         "Columns: bets | win rate | average return per bet (t-stat) | return with the live sizing "
         "(1-1.5% base + 0.5% per point of gap, max 4%).", ""]
    for scope, keep in (("Live sports (NBA, college basketball, college football)", lambda r: r["lg"] in LIVE),
                        ("All five sports", lambda r: True), *[(f"{k}", (lambda k: lambda r: r["lg"] == k)(k)) for k in BANDS]):
        sub = [r for r in rs if keep(r)]
        both = [r for r in sub if r["book"] is not None]
        L += [f"## {scope}", "", "| Rule | half | bets | win | avg/bet | sized |", "|---|---|---|---|---|---|"]
        rules = [("All dogs, sized by book gap (live today)", lambda r: True, sizer("book")),
                 ("All dogs, sized by model gap", lambda r: True, sizer("model")),
                 ("Only when book > price", lambda r: r["book"] > r["ask"], sizer("book")),
                 ("Only when model > price", lambda r: r["model"] > r["ask"], sizer("model")),
                 ("Only when model > price + 5", lambda r: r["model"] > r["ask"] + 0.05, sizer("model")),
                 ("Only when book AND model > price", lambda r: r["book"] > r["ask"] and r["model"] > r["ask"], sizer("book")),
                 ("Model > price but book <= price", lambda r: r["model"] > r["ask"] >= r["book"], sizer("model")),
                 ("Book > price but model <= price", lambda r: r["book"] > r["ask"] >= r["model"], sizer("book"))]
        for name, f, sz in rules:
            for half, hk in (("all", lambda r: True), ("1st", lambda r: r["date"] < mid), ("2nd", lambda r: r["date"] >= mid)):
                L.append(f"| {name} | {half} | {summ([r for r in both if f(r) and hk(r)], sz).replace(' | ', ' | ')} |")
        L.append("")
    # calibration on the dogs: what each source said vs what happened
    both = [r for r in rs if r["book"] is not None]
    L += ["## How well each source predicts these underdogs", "",
          "| Source | avg probability | actual win rate | log loss |", "|---|---|---|---|"]
    y = np.array([r["won"] for r in both])
    for k in ("ask", "book", "model"):
        p = np.clip(np.array([r[k] for r in both]), 0.01, 0.99)
        L.append(f"| {k} | {p.mean():.1%} | {y.mean():.1%} | {-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)):.4f} |")
    L += ["", f"Halves split at {mid}. Bets: {len(rs)} ({len(both)} with a sportsbook line)."]
    (BT / "WINPROB.md").write_text("\n".join(L) + "\n")
    json.dump(rs, open(BT / "winprob_bets.json", "w"))
    print("\n".join(L))


if __name__ == "__main__":
    main()
