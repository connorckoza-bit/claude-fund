"""Offline analysis of the cached Polymarket game price histories (backtests/pm_hist.json.gz).

Every simulated trade uses the real bot's rules: $3 bets in whole shares, entries 30-80c, buy at mid+1c, sell at
mid-1c, API taker fee 0.0695*p*(1-p) per share on buys and early sales, settlement free, one entry per side per
market. Data is split by game date: the first 2/3 picks settings ("train"), the last 1/3 checks them ("test").
Writes backtests/PM_ANALYSIS.md.
"""
import gzip
import json
import math
import sys
from datetime import datetime, timezone
from itertools import product
from pathlib import Path

import numpy as np
import warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)

CACHE = Path("backtests/pm_hist.json.gz")
HALF = 0.01
PMIN, PMAX = 0.30, 0.80
STAKE = 3.0


def fee(p, q):
    return 0.0695 * p * (1 - p) * q


def load(path=CACHE):
    rows = []
    for f_ in sorted(path.parent.glob("pm_hist*.json.gz")):
        with gzip.open(f_, "rt") as f:
            rows += json.load(f)
    seen = set()
    rows = [r for r in rows if not (r["slug"] + r["q"] in seen or seen.add(r["slug"] + r["q"]))]
    out = []
    for r in rows:
        start = int(datetime.fromisoformat(r["start"]).timestamp() // 60)
        for side in (0, 1):
            h = r["h"][side]
            if len(h) < 40:
                continue
            T = np.array([x[0] for x in h], dtype=np.int64)
            P = np.array([x[1] for x in h], dtype=float)
            out.append({"slug": r["slug"], "tag": r["tag"], "start": start, "won": float(r["won"][side]),
                        "T": T, "P": P, "side": side})
    return out


def at(T, P, minutes_ago):
    """Price `minutes_ago` before each point (NaN if no print within 30 min before that time)."""
    tgt = T - minutes_ago
    idx = np.searchsorted(T, tgt, side="right") - 1
    ok = (idx >= 0)
    idx2 = np.clip(idx, 0, len(T) - 1)
    ok &= (tgt - T[idx2]) <= 30
    return np.where(ok, P[idx2], np.nan)


def trade(s, i, tp, sl):
    P = s["P"]
    buy = round(P[i] + HALF, 2)
    q = int(STAKE // buy)
    if q < 1:
        return None
    cost = buy * q + fee(buy, q)
    if tp < 1:
        bid = np.round(P[i + 1:] - HALF, 2)
        hit = np.nonzero((bid >= buy + tp) | (bid >= 0.95) | (bid <= buy - sl))[0]
        if len(hit):
            b = max(float(bid[hit[0]]), 0.0)
            return b * q - fee(b, q) - cost
    return s["won"] * q - cost


def phase_mask(s, phase):
    if phase == "pre":
        return s["T"] < s["start"] - 5
    if phase == "in":
        return s["T"] >= s["start"]
    return np.ones(len(s["T"]), bool)


def momentum_entry(s, move, lo_h, hi_h, phase):
    T, P = s["T"], s["P"]
    bases = [at(T, P, int(x * 60)) for x in (lo_h, (lo_h + hi_h) / 2, hi_h)]
    base = np.nanmin(np.vstack(bases), axis=0) if not np.all(np.isnan(np.vstack(bases))) else np.full(len(T), np.nan)
    rec = at(T, P, 30)
    ask = P + HALF
    sig = (P - base >= move) & (P >= rec) & (ask >= PMIN) & (ask <= PMAX) & phase_mask(s, phase)
    sig &= ~np.isnan(base) & ~np.isnan(rec)
    w = np.nonzero(sig)[0]
    return int(w[0]) if len(w) and w[0] < len(T) - 1 else None


def fade_entry(s, move, hrs, phase):
    T, P = s["T"], s["P"]
    b = at(T, P, int(hrs * 60))
    ask = P + HALF
    sig = (b - P >= move) & (ask >= PMIN) & (ask <= PMAX) & phase_mask(s, phase) & ~np.isnan(b)
    w = np.nonzero(sig)[0]
    return int(w[0]) if len(w) and w[0] < len(T) - 1 else None


def snapshot_entry(s, mins_before, lo, hi):
    T, P = s["T"], s["P"]
    i = int(np.searchsorted(T, s["start"] - mins_before, side="right") - 1)
    if i < 0 or s["start"] - mins_before - T[i] > 30:
        return None
    a = P[i] + HALF
    return i if lo <= a < hi else None


def stink_bid(s, d, phase, tp, sl):
    """Maker 'stink bid': keep a resting bid d below the last hour's median price; fills (no fee) if a print reaches it.
    Returns pnl or None. Only fills at prices inside 30-80c, one fill per side."""
    T, P = s["T"], s["P"]
    pm = phase_mask(s, phase)
    for i in range(12, len(P) - 1):
        ref = float(np.median(P[i - 12:i]))
        bid = round(ref - d, 2)
        if not pm[i] or not (PMIN <= bid <= PMAX) or np.ptp(P[i - 12:i]) > 0.06:
            continue
        if P[i] <= bid:
            q = int(STAKE // bid)
            cost = bid * q
            if tp < 1:
                b = np.round(P[i + 1:] - HALF, 2)
                hit = np.nonzero((b >= bid + tp) | (b >= 0.95) | (b <= bid - sl))[0]
                if len(hit):
                    x = max(float(b[hit[0]]), 0.0)
                    return x * q - fee(x, q) - cost, i
            return s["won"] * q - cost, i
    return None


def stats(pnls):
    n = len(pnls)
    if n < 2:
        return {"n": n, "tot": round(sum(pnls), 2), "ret": 0, "win": 0, "t": 0}
    m = sum(pnls) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in pnls) / (n - 1)) or 1e-9
    return {"n": n, "tot": round(sum(pnls), 2), "ret": round(m / STAKE * 100, 2),
            "win": round(100 * sum(x > 0 for x in pnls) / n), "t": round(m / (sd / math.sqrt(n)), 2)}


def run_family(series, entry_fn, params, exits):
    res = {}
    for p in params:
        for tp, sl in exits:
            pn = []
            for s in series:
                i = entry_fn(s, *p)
                if i is None:
                    continue
                r = trade(s, i, tp, sl)
                if r is not None:
                    pn.append(r)
            res[(p, (tp, sl))] = pn
    return res


EXITS = [(0.06, 0.10), (0.10, 0.15), (0.15, 0.20), (9, 9)]


def main():
    series = load()
    starts = sorted(s["start"] for s in series)
    cut = starts[int(len(starts) * 2 / 3)]
    train = [s for s in series if s["start"] < cut]
    test = [s for s in series if s["start"] >= cut]
    tags = {}
    for s in series:
        tags[s["tag"]] = tags.get(s["tag"], 0) + (s["side"] == 0)
    L = [f"# Polymarket backtest analysis ({datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC)", "",
         f"{len(series)//2} markets ({tags}); train = games before {datetime.fromtimestamp(cut*60, timezone.utc):%b %d}, "
         f"test = after. Real-bot rules and fees. Avg return is per $3 bet. t above ~2 on BOTH halves = likely real.", ""]

    families = {
        "momentum": (momentum_entry, list(product([0.03, 0.05, 0.08, 0.12], [(0.5, 1), (1, 2), (2, 6), (6, 12)],
                                                  ["any", "pre", "in"])), lambda p: (p[0], p[1][0], p[1][1], p[2])),
        "fade a drop": (fade_entry, list(product([0.08, 0.12, 0.20], [0.25, 1, 2], ["any", "pre", "in"])), lambda p: p),
        "pre-game price bucket (hold)": (snapshot_entry, [(30, a, a + 0.1) for a in (0.3, 0.4, 0.5, 0.6, 0.7)]
                                          + [(240, a, a + 0.1) for a in (0.3, 0.4, 0.5, 0.6, 0.7)], lambda p: p),
    }
    best_rows = []
    for fam, (fn, params, flat) in families.items():
        exits = [(9, 9)] if "bucket" in fam else EXITS
        tr = run_family(train, lambda s, *a: fn(s, *flat(a) if fam == "momentum" else a), params, exits)
        rows = []
        for k, pn in tr.items():
            st = stats(pn)
            if st["n"] >= 30:
                rows.append((st["t"], k, st))
        rows.sort(key=lambda r: -r[0])
        L += [f"## {fam}: top settings on train, then checked on test", "",
              "| Settings | Exit (tp/sl) | Train n | Train avg | Train t | Test n | Test avg | Test win % | Test t |",
              "|---|---|---|---|---|---|---|---|---|"]
        for t, k, st in rows[:6]:
            p, ex = k
            te = run_family(test, lambda s, *a: fn(s, *flat(a) if fam == "momentum" else a), [p], [ex])[k]
            ts = stats(te)
            L.append(f"| {p} | {'hold' if ex[0] > 1 else ex} | {st['n']} | {st['ret']}% | {st['t']} | {ts['n']} | "
                     f"{ts['ret']}% | {ts['win']}% | {ts['t']} |")
            best_rows.append((fam, p, ex, st, ts))
        worst = rows[-3:] if len(rows) > 6 else []
        if worst:
            L.append("")
            L.append("Worst on train: " + "; ".join(f"{k[0]} {k[1]} avg {st['ret']}% (t {t})" for t, k, st in worst))
        L.append("")

    # maker stink bids
    L += ["## Resting 'stink' bids below a calm price (maker, no fee on the buy)", "",
          "| Bid below calm price | Phase | Exit | Train n | Train avg | Train t | Test n | Test avg | Test t | Fills by sport | Fills by month |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for d, ph, ex in product([0.10, 0.15, 0.20, 0.25], ["pre", "in", "any"], [(0.10, 0.15), (9, 9)]):
        res = {"tr": [], "te": []}
        by_tag, by_mon = {}, {}
        for part, ser in (("tr", train), ("te", test)):
            for s_ in ser:
                r = stink_bid(s_, d, ph, *ex)
                if r:
                    res[part].append(r[0])
                    by_tag[s_["tag"]] = by_tag.get(s_["tag"], 0) + 1
                    m = datetime.fromtimestamp(s_["T"][r[1]] * 60, timezone.utc).strftime("%b")
                    by_mon[m] = by_mon.get(m, 0) + 1
        a, b = stats(res["tr"]), stats(res["te"])
        L.append(f"| {d} | {ph} | {'hold' if ex[0] > 1 else ex} | {a['n']} | {a['ret']}% | {a['t']} | {b['n']} | {b['ret']}% | {b['t']} | {by_tag} | {by_mon} |")
    L.append("")

    # per-sport view of the simplest bets
    L += ["## By sport: momentum (5pt, 2-6h, any phase, tp10/sl15) and favorite 30m pre-game (hold), all dates", "",
          "| Sport | Momentum n | Momentum avg | Momentum t | Favorite n | Favorite avg | Favorite t |", "|---|---|---|---|---|---|---|"]
    for tag in sorted({s_["tag"] for s_ in series}):
        ss = [s_ for s_ in series if s_["tag"] == tag]
        mo = [r for r in (trade(s_, i, 0.10, 0.15) for s_ in ss for i in [momentum_entry(s_, 0.05, 2, 6, "any")] if i is not None) if r is not None]
        fa = [r for r in (trade(s_, i, 9, 9) for s_ in ss for i in [snapshot_entry(s_, 30, 0.5, 0.8)] if i is not None) if r is not None]
        a, b = stats(mo), stats(fa)
        L.append(f"| {tag} | {a['n']} | {a['ret']}% | {a['t']} | {b['n']} | {b['ret']}% | {b['t']} |")
    L.append("")

    # calibration: is the price 30 min before start a fair probability?
    L += ["## Calibration 30 min before start (all prices, no fees)", "", "| Price bucket | Sides | Avg price | Won % |", "|---|---|---|---|"]
    for a in np.arange(0.05, 1.0, 0.1):
        xs = []
        for s in series:
            i = int(np.searchsorted(s["T"], s["start"] - 30, side="right") - 1)
            if i >= 0 and s["start"] - 30 - s["T"][i] <= 30 and a <= s["P"][i] < a + 0.1:
                xs.append((s["P"][i], s["won"]))
        if xs:
            L.append(f"| {a:.2f}-{a+0.1:.2f} | {len(xs)} | {np.mean([x[0] for x in xs]):.3f} | {100*np.mean([x[1] for x in xs]):.1f}% |")
    Path("backtests/PM_ANALYSIS.md").write_text("\n".join(L) + "\n")
    json.dump([[f, str(p), str(e), a, b] for f, p, e, a, b in best_rows], open("backtests/pm_analysis.json", "w"))
    print("\n".join(L))


if __name__ == "__main__":
    sys.exit(main())
