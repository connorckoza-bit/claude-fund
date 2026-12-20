import json, numpy as np
from fund import forecast as F
bt = F.backtest_bets()
st = json.load(open('state/pm_live/state.json')); live = F.live_bets(st)
m = float(np.mean([r for _, r in bt])); half = [(p, r - m/2) for p, r in bt]
eq0 = 123.66; per_day = 11.6
plans = {
 "current 1/2/3% by price": lambda p: F.base_frac(p),
 "half of current": lambda p: F.base_frac(p)/2,
 "flat 1%": lambda p: 0.01,
 "flat 0.5%": lambda p: 0.005,
 "double current": lambda p: F.base_frac(p)*2,
}
def sim(pool, frac, days, paths=2000, seed=3):
    rng = np.random.default_rng(seed); P = np.array([x[0] for x in pool]); R = np.array([x[1] for x in pool])
    lp = np.array([x[0] for x in live]); lr = np.array([x[1] for x in live]); w = len(live)/(len(live)+50)
    fr = np.vectorize(frac)
    out, dips = [], []
    for _ in range(paths):
        eq = peak = eq0; dip = 0
        for _ in range(days):
            n = rng.poisson(per_day)
            if not n: continue
            useL = rng.random(n) < w
            i = rng.integers(0, len(R), n); j = rng.integers(0, len(lr), n)
            p = np.where(useL, lp[j], P[i]); r = np.where(useL, lr[j], R[i])
            stake = np.minimum(6.0, fr(p) * eq)
            eq = max(eq + float((stake * r).sum()), 0); peak = max(peak, eq); dip = max(dip, (peak-eq)/peak)
        out.append(eq/eq0-1); dips.append(dip)
    out = np.array(out); dips = np.array(dips)
    return dict(median=np.median(out), p10=np.percentile(out,10), up=(out>0).mean(), dip=np.median(dips))
res = {}
for case, pool in (("edge holds", bt), ("cautious", half)):
    for days in (30, 90):
        for name, f in plans.items():
            r = sim(pool, f, days); res[f"{case}|{days}|{name}"] = {k: round(float(v),3) for k,v in r.items()}
            print(f"{case:10} {days:3}d {name:24} median {r['median']:+.0%}  bad(p10) {r['p10']:+.0%}  up {r['up']:.0%}  dip {r['dip']:.0%}")
json.dump(res, open('/tmp/sizing.json','w'), indent=1)
