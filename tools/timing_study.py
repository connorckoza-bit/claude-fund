"""Entry timing, trigger filters and edge sizing study for the live underdog rule (Dec 20, Connor: "when should we
buy ... it might not be every time ... biggest comfortable bet that will induce the most profit").
Fixed set of games = sides that qualify under the live rule at T-4h (25-35c, college bb to 45c, NHL/NFL/tennis/EPL
skipped). Same costs as the Lab: buy at mid+1c, taker fee 0.0695*p*(1-p), hold to settlement.
Split: train = earlier 2/3 of games by start date, test = later 1/3. Run: PYTHONPATH=. python3 tools/timing_study.py
"""
import numpy as np
from fund import pm_analyze as A

SKIP = {"nhl", "nfl", "tennis", "epl"}
S = [s for s in A.load() if s["tag"] not in SKIP]
cut = sorted(s["start"] for s in S)[int(len(S) * 2 / 3)]


def idx_at(s, mins):
    i = int(np.searchsorted(s["T"], s["start"] - mins, side="right") - 1)
    return None if i < 0 or s["start"] - mins - s["T"][i] > 30 else i


def ret(s, price):
    buy = round(price + A.HALF, 2)
    return (s["won"] - buy - A.fee(buy, 1)) / (buy + A.fee(buy, 1)), buy


def qualifies(s, i):
    hi = 0.45 if s["tag"] == "ncaa-basketball" else 0.35
    return i is not None and 0.25 <= s["P"][i] + A.HALF < hi


def summ(rows, label):
    def st(x):
        x = np.array(x)
        return (len(x), 100 * x.mean() if len(x) else 0, x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else 0)
    a, tr, te = st([r for r, _ in rows]), st([r for r, t in rows if t]), st([r for r, t in rows if not t])
    ok = "BOTH+" if tr[1] > 0 and te[1] > 0 else ""
    print(f"  {label:34} n{a[0]:4} avg {a[1]:+6.1f}% t{a[2]:+5.2f} | train n{tr[0]:4} {tr[1]:+6.1f}% | test n{te[0]:4} {te[1]:+6.1f}% {ok}")
    return a


base = []   # (series, idx at T-4h)
for s in S:
    i = idx_at(s, 240)
    if qualifies(s, i) and i < len(s["P"]) - 1:
        base.append((s, i))
print(f"Qualifying sides at T-4h: {len(base)}")

print("\n## A. Same games, different entry time (hold to the end)")
for m in (720, 480, 360, 240, 180, 120, 60, 30, 10):
    rows = []
    for s, _ in base:
        j = idx_at(s, m)
        if j is not None:
            rows.append((ret(s, s["P"][j])[0], s["start"] < cut))
    summ(rows, f"buy at T-{m}m")

print("\n## A2. Where does the price go from T-4h to the start? (closing line value)")
mv = np.array([s["P"][idx_at(s, 0) if idx_at(s, 0) is not None else i] - s["P"][i] for s, i in base])
print(f"  avg move {100*mv.mean():+.2f} pts, median {100*np.median(mv):+.2f}, rose {np.mean(mv>0.005):.0%}, fell {np.mean(mv<-0.005):.0%}")

print("\n## A3. Patient limit order: at T-4h rest a bid X below the price; if it fills before T-15m buy there (no fee, maker), else buy at T-15m")
for x in (0.0, 0.01, 0.02, 0.03):
    rows, fills = [], 0
    for s, i in base:
        p0 = s["P"][i]; j_end = idx_at(s, 15) or i
        seg = s["P"][i + 1:j_end + 1]
        hit = np.nonzero(seg <= p0 - x)[0] if x > 0 else []
        if len(hit):
            fills += 1; b = round(p0 - x, 2); r = (s["won"] - b) / b
        else:
            r = ret(s, s["P"][j_end])[0]
        rows.append((r, s["start"] < cut))
    summ(rows, f"bid {int(x*100)}c under (fill {fills/len(base):.0%})")

print("\n## B. Trigger filters at T-4h (which edges to skip)")
def feat_rows(fn):
    g = {}
    for s, i in base:
        k = fn(s, i)
        if k is None: continue
        g.setdefault(k, []).append((ret(s, s["P"][i])[0], s["start"] < cut))
    for k in sorted(g): summ(g[k], str(k))
print(" price band"); feat_rows(lambda s, i: f"{int((s['P'][i]+A.HALF)*100)//3*3:02d}-{int((s['P'][i]+A.HALF)*100)//3*3+2}c" if s["P"][i]+A.HALF < .35 else "35-45c (ncaab)")
print(" sport"); feat_rows(lambda s, i: s["tag"])
def drift(s, i, m):
    b = A.at(s["T"], s["P"], m)[i]
    if np.isnan(b): return None
    d = s["P"][i] - b
    return "fell 2+" if d <= -0.02 else ("rose 2+" if d >= 0.02 else "flat")
print(" 8h drift into entry"); feat_rows(lambda s, i: drift(s, i, 480))
print(" 2h drift into entry"); feat_rows(lambda s, i: drift(s, i, 120))
def vol(s, i):
    w = s["P"][max(0, i - 36):i + 1]
    return None if len(w) < 6 else ("calm (range<3c)" if np.ptp(w) < 0.03 else "choppy (range 3c+)")
print(" price range over prior 3h"); feat_rows(vol)
def prints(s, i):
    n = np.sum(s["T"][:i + 1] >= s["T"][i] - 360)
    return "thin (<30 prints/6h)" if n < 30 else "active (30+ prints/6h)"
print(" activity"); feat_rows(prints)
print(" start hour (UTC)"); feat_rows(lambda s, i: "day (<22 UTC)" if (s["start"] // 60) % 24 < 22 and (s["start"] // 60) % 24 >= 12 else "evening/night")

print("\n## C. Edge by band, Kelly and the biggest comfortable bet")
from collections import defaultdict
g = defaultdict(list)
for s, i in base:
    p = s["P"][i] + A.HALF
    k = "25-30c" if p < .30 else ("30-35c" if p < .35 else "35-45c ncaab")
    g[k].append((s["won"], round(p, 2), s["start"] < cut))
for k in sorted(g):
    w = np.array([x[0] for x in g[k]]); c = np.array([x[1] + A.fee(x[1], 1) for x in g[k]])
    q, cbar, n = w.mean(), c.mean(), len(w)
    se = np.sqrt(q * (1 - q) / n)
    def kelly(qq): return max(0.0, (qq - cbar) / (1 - cbar))
    trq = np.mean([x[0] for x in g[k] if x[2]]); teq = np.mean([x[0] for x in g[k] if not x[2]])
    print(f"  {k}: n{n} win {q:.1%} (train {trq:.1%}, test {teq:.1%}) vs cost {cbar:.3f} | edge {100*(q-cbar):+.1f} pts +-{100*se:.1f}"
          f" | full Kelly {kelly(q):.1%}, Kelly at -1 SE {kelly(q-se):.1%}, half-edge Kelly {kelly(cbar+(q-cbar)/2):.1%}")
