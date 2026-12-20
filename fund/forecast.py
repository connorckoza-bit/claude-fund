"""30-day forecast for the real-money strategy (Dec 20, Connor: "what's the expected return over the next month,
add forecasting to the site").

How it works:
  1. Replay the Lab-PASSED underdog rule on the cached 60-day backtest (backtests/pm_hist_*.json.gz): 25-35c sides (20-35c before Dec 20)
     bought 12h before the game, NHL/NFL/tennis skipped, real fee and a 1c half-spread. The extra live filters
     (college to 45c, cheap-dog skips) were picked on this same data, so they are left out to avoid flattering it.
     Two cases: "backtest" (the edge holds) and "cautious" (the edge per bet is half as big), the headline.
  2. Blend in the real bets as they settle: each simulated bet is drawn from the real results with weight
     n_real / (n_real + 50), otherwise from the backtest. So the forecast starts from the backtest and moves toward
     reality as live bets pile up.
  3. Simulate 30 days 4,000 times from today's account value: bets per day from the real bot's own pace, stake =
     the live sizing (1/2/3% of the account by price band, max $6). Report the spread of outcomes, the chance of
     ending up, and the typical worst dip.
Writes state/forecast.json. Run: python -m fund.forecast
"""
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "state" / "forecast.json"
LIVE = ROOT / "state" / "pm_live" / "state.json"
PRIOR_WEIGHT = 50          # the backtest counts like 50 real bets
DAYS, PATHS = 30, 4000
SKIP = {"nhl", "nfl", "tennis", "epl"}
STRATEGY_START = "2026-12-19T22:30:00+00:00"


def base_frac(p):
    # live sizing since Dec 20 4:53 PM ET: regular dogs 1%, college 35-45c sides 3% (only college dogs reach 35c+)
    return 0.005 if p < 0.25 else 0.01 if p < 0.35 else 0.03 if p <= 0.45 else 0.01


def backtest_bets():
    """(buy price, return per $1) for every bet the live underdog rules would have made."""
    from . import pm_analyze as A
    out = []
    for s in A.load():
        tag = s["tag"]
        if tag in SKIP:
            continue
        i = A.snapshot_entry(s, 240, 0.25, 0.35)   # live rules since Dec 20 2:24 PM ET
        if i is None or i >= len(s["P"]) - 1:
            continue
        buy = round(float(s["P"][i]) + A.HALF, 2)
        q = int(A.STAKE // buy)
        if q < 1:
            continue
        cost = buy * q + A.fee(buy, q)
        out.append((buy, (s["won"] * q - cost) / cost))
    return out


def fits_current_rules(c):
    """Dec 20: the forecast is for TODAY's rules, so only real bets those rules would also have made count (winners and
    losers alike). Bets from looser earlier rules (20-25c dogs, 60c book-gap favorites) are left out."""
    from . import pm_live as L
    if c.get("rule") == "crash bid":
        return True
    p = float(c.get("price") or (c["cost"] / c["qty"] if c.get("qty") else 0.3))
    slug = c.get("slug") or ""
    sp = L.sport_of(slug) if slug else c.get("sport")
    if sp in L.DOG_RULES and L.DOG_RULES[sp] is None:
        return False
    return L.DOG_MIN <= p <= L.DOG_MAX_BY_SPORT.get(sp, L.DOG_MAX)


def live_bets(st, current_only=True):
    out = []
    for c in st.get("closed", []):
        if c.get("pnl") is None or not c.get("cost") or c.get("rule") not in ("underdog", "book gap", "crash bid"):
            continue
        if current_only and not fits_current_rules(c):
            continue
        out.append((float(c.get("price") or 0.3), c["pnl"] / c["cost"]))
    return out


def bets_per_day(st, now, fallback):
    t = [b.get("t") for b in list(st.get("bets", {}).values()) + st.get("closed", [])
         if b.get("t") and b["t"] >= STRATEGY_START and b.get("rule") in ("underdog", "book gap", "crash bid")]
    days = (now - datetime.fromisoformat(STRATEGY_START)).total_seconds() / 86400
    if len(t) >= 5 and days >= 1:
        return len(t) / days
    return fallback


def simulate(equity, bt, live, per_day, rng, days=DAYS, paths=PATHS, scale=1.0, cap=25.0, path_out=None):
    """Vectorised over paths. Bets each day are sized from the morning's balance (fraction by price band x scale,
    never over the $25 cap). Returns final balances, worst dips and the live weight."""
    bt_p = np.array([b[0] for b in bt]); bt_r = np.array([b[1] for b in bt])
    lv_p = np.array([b[0] for b in live]) if live else bt_p[:0]; lv_r = np.array([b[1] for b in live]) if live else bt_r[:0]
    w = len(live) / (len(live) + PRIOR_WEIGHT) if len(lv_r) else 0.0
    bt_f = np.array([base_frac(x) for x in bt_p]) * scale; lv_f = np.array([base_frac(x) for x in lv_p]) * scale
    eq = np.full(paths, float(equity)); peak = eq.copy(); dip = np.zeros(paths)
    for _ in range(days):
        n = rng.poisson(per_day, paths); m = int(n.max()) if paths else 0
        if not m:
            continue
        mask = np.arange(m)[None, :] < n[:, None]
        ib = rng.integers(0, len(bt_r), (paths, m)); f, r = bt_f[ib], bt_r[ib]
        if len(lv_r) and w:
            use = rng.random((paths, m)) < w; il = rng.integers(0, len(lv_r), (paths, m))
            f = np.where(use, lv_f[il], f); r = np.where(use, lv_r[il], r)
        stake = np.minimum(cap, f * eq[:, None]) * mask
        eq = np.maximum(eq + (stake * r).sum(1), 0.0)
        peak = np.maximum(peak, eq); dip = np.maximum(dip, np.where(peak > 0, (peak - eq) / peak, 0))
        if path_out is not None:
            path_out.append([round(float(x), 2) for x in np.percentile(eq, (10, 50, 90))])
    return eq, dip, w


def run(now=None, seed=7):
    now = now or datetime.now(timezone.utc)
    st = json.loads(LIVE.read_text())
    b = st.get("breakdown", {})
    equity = float(b.get("cash") or 0) + float(b.get("positions_value") or 0)
    bt = backtest_bets()
    live = live_bets(st)
    from . import pm_analyze as A
    span_days = (max(s["start"] for s in A.load()) - min(s["start"] for s in A.load())) / 1440
    per_day = bets_per_day(st, now, len(bt) / span_days)
    bt_mean = float(np.mean([x[1] for x in bt]))
    half = [(p, r - bt_mean / 2) for p, r in bt]
    per_day = min(per_day, len(bt) / span_days)          # never assume more bets than the backtest found
    def summ(f, d):
        r = f / equity - 1
        return {"median": round(float(np.median(r)), 4), "p10": round(float(np.percentile(r, 10)), 4),
                "p90": round(float(np.percentile(r, 90)), 4), "chance_up": round(float((r > 0).mean()), 3),
                "dip_median": round(float(np.median(d)), 4), "equity_median": round(float(np.median(f)), 2),
                "equity_p10": round(float(np.percentile(f, 10)), 2), "equity_p90": round(float(np.percentile(f, 90)), 2)}
    # Dec 20 (Connor: week and year forecasts too, all updating with prices and bankroll every run)
    horizons = {}
    for label, days, paths in (("week", 7, 4000), ("month", 30, 4000), ("year", 365, 2000)):
        horizons[label] = {"days": days}
        for name, pool in (("cautious", half), ("backtest", bt)):
            daily = [[round(equity, 2)] * 3]
            f, d, _ = simulate(equity, pool, live, per_day, np.random.default_rng(seed), days, paths, path_out=daily)
            horizons[label][name] = {**summ(f, d), "path": daily}   # [p10, median, p90] balance at the end of each day
    cases = {}
    for name, pool in (("cautious", half), ("backtest", bt)):
        f, d, w = simulate(equity, pool, live, per_day, np.random.default_rng(seed))
        r = f / equity - 1
        cases[name] = {"median": round(float(np.median(r)), 4), "p10": round(float(np.percentile(r, 10)), 4),
                       "p90": round(float(np.percentile(r, 90)), 4), "chance_up": round(float((r > 0).mean()), 3),
                       "dip_median": round(float(np.median(d)), 4)}
    finals, dips, w = simulate(equity, half, live, per_day, np.random.default_rng(seed))   # headline = cautious
    ret = finals / equity - 1
    pct = lambda a, q: round(float(np.percentile(a, q)), 4)
    bt_r = np.array([x[1] for x in bt]); lv_r = np.array([x[1] for x in live]) if live else np.array([])
    out = {
        "t": now.isoformat(timespec="seconds"), "days": DAYS, "paths": PATHS, "start_equity": round(equity, 2),
        "bets_per_day": round(per_day, 1), "expected_bets": round(per_day * DAYS),
        "per_bet": {"backtest": round(float(bt_r.mean()), 4), "backtest_n": len(bt),
                    "live": round(float(lv_r.mean()), 4) if len(lv_r) else None, "live_n": len(live), "live_all_n": len(live_bets(st, False)),
                    "live_weight": round(w, 3), "cautious": round(float(bt_r.mean() / 2), 4),
                    "blended": round(float((1 - w) * bt_r.mean() / 2 + (w * lv_r.mean() if len(lv_r) else 0)), 4)},
        "return": {"p10": pct(ret, 10), "p25": pct(ret, 25), "median": pct(ret, 50), "mean": round(float(ret.mean()), 4),
                   "p75": pct(ret, 75), "p90": pct(ret, 90)},
        "equity": {"p10": round(equity * (1 + pct(ret, 10)), 2), "median": round(equity * (1 + pct(ret, 50)), 2),
                   "p90": round(equity * (1 + pct(ret, 90)), 2)},
        "chance_up": round(float((ret > 0).mean()), 3),
        "worst_dip": {"median": pct(dips, 50), "p90": pct(dips, 90)},
        "hist": np.histogram(ret, bins=24)[0].tolist(), "hist_edges": [round(float(x), 4) for x in np.histogram(ret, bins=24)[1]],
        "cases": cases, "horizons": horizons, "headline": "cautious",
        "note": "Simulation, not a promise. Built from 60 days of past games plus our settled real bets; "
                "the real results count for more as they pile up. Past edges can shrink or vanish.",
    }
    OUT.write_text(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    o = run()
    print(json.dumps({k: o[k] for k in ("start_equity", "bets_per_day", "per_bet", "return", "chance_up", "worst_dip")}))
