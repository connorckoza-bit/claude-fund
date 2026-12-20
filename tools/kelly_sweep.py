"""Sizing sweep (Dec 20): how big can each kind of underdog bet get before the bad months get too bad?
Bets are drawn from the live rule's backtest games (tools/timing_study.py set): regular 25-35c dogs and college bb
35-45c sides, ~11.6 bets/day from $124, $25 per-bet cap. 'cautious' halves every group's average edge.
Run: PYTHONPATH=. python3 tools/kelly_sweep.py"""
import numpy as np
from fund import pm_analyze as A
SKIP = {"nhl", "nfl", "tennis", "epl"}
reg, nc = [], []
for s in A.load():
    if s["tag"] in SKIP: continue
    i = A.snapshot_entry(s, 240, 0.25, 0.45 if s["tag"] == "ncaa-basketball" else 0.35)
    if i is None or i >= len(s["P"]) - 1: continue
    b = round(s["P"][i] + A.HALF, 2); c = b + A.fee(b, 1); r = (s["won"] - c) / c
    (nc if b >= 0.35 else reg).append(r)
reg, nc = np.array(reg), np.array(nc)
share = len(nc) / (len(nc) + len(reg))
print(f"regular n{len(reg)} avg {reg.mean():+.1%}, ncaab 35-45 n{len(nc)} avg {nc.mean():+.1%}")
def sim(fr, fn, pools, days=90, paths=3000, seed=7, eq0=123.66, per_day=11.6):
    rng = np.random.default_rng(seed); R0, R1 = pools; out, dips = [], []
    for _ in range(paths):
        eq = peak = eq0; dip = 0
        for _ in range(days):
            n = rng.poisson(per_day)
            if not n: continue
            isn = rng.random(n) < share
            r = np.where(isn, R1[rng.integers(0, len(R1), n)], R0[rng.integers(0, len(R0), n)])
            stake = np.minimum(25.0, np.where(isn, fn, fr) * eq)
            eq = max(eq + float((stake * r).sum()), 0); peak = max(peak, eq); dip = max(dip, (peak - eq) / peak)
        out.append(eq / eq0 - 1); dips.append(dip)
    o, d = np.array(out), np.array(dips)
    return np.median(o), np.percentile(o, 10), (o > 0).mean(), np.median(d), (d > 0.4).mean()
plans = [("current ~1.25% / 1.5%", 0.0125, 0.015), ("1% / 2%", 0.01, 0.02), ("1% / 3%", 0.01, 0.03),
         ("1.5% / 3%", 0.015, 0.03), ("1% / 4%", 0.01, 0.04), ("2% / 4%", 0.02, 0.04), ("0.5% / 3%", 0.005, 0.03)]
for case, pools in (("edge holds", (reg, nc)), ("cautious (half edge)", (reg - reg.mean() / 2, nc - nc.mean() / 2))):
    print(f"\n{case}, 90 days: plan (regular dog / college 35-45c) -> median, bad (p10), chance up, typical worst dip, chance of a 40%+ dip")
    for name, fr, fn in plans:
        m, p10, up, dip, big = sim(fr, fn, pools)
        print(f"  {name:22} median {m:+6.0%}  p10 {p10:+5.0%}  up {up:4.0%}  dip {dip:4.0%}  40%+dip {big:4.0%}")
