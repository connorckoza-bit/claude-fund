"""Strategies. Each is a pure function:
    (closes, held, signals) -> (weights summing to 1, reasons)
closes: symbol -> daily closes oldest first; held: symbols currently owned;
signals: optional extra data, e.g. {"insider_buys": {"NVDA": "3 insiders bought $4.1M"}}."""
from . import config as C


def _sma(px, n):
    return sum(px[-n:]) / n


def trend_etf(closes, held=(), signals=None):
    """Dual-momentum ETF rotation: top 2 of 8 ETFs above their 200d avg, else T-bills."""
    scored, reasons = [], {}
    for sym in C.RISK_ASSETS:
        px = closes.get(sym) or []
        if len(px) < max(C.TREND_SMA_DAYS, C.MOMENTUM_DAYS + 1):
            reasons[sym] = "not enough history"
            continue
        sma = _sma(px, C.TREND_SMA_DAYS)
        mom = px[-1] / px[-C.MOMENTUM_DAYS - 1] - 1
        if px[-1] > sma and mom > 0:
            scored.append((mom, sym))
            reasons[sym] = f"uptrend: 6m {mom:+.1%}, price above 200d avg"
        else:
            reasons[sym] = f"no trend: 6m {mom:+.1%}, {'above' if px[-1] > sma else 'below'} 200d avg"
    picks = [s for _, s in sorted(scored, reverse=True)[: C.TOP_N]]
    return _fill(picks, C.TOP_N, reasons)


def aggressive(closes, held=(), signals=None):
    """Concentrated stock momentum with a market-regime switch and an insider-buying boost."""
    reasons = {}
    spy = closes.get(C.REGIME_SYMBOL) or []
    risk_off = len(spy) >= C.REGIME_SMA and spy[-1] < _sma(spy, C.REGIME_SMA)
    if risk_off and C.RISKOFF_EXPOSURE <= 0:
        reasons[C.SAFE_ASSET] = "risk-off: SPY below its 200-day average, sitting in T-bills"
        return {C.SAFE_ASSET: 1.0}, reasons
    insiders = (signals or {}).get("insider_buys", {})
    need = C.AGGR_LOOKBACK + C.AGGR_SKIP + 1
    scored = []
    for sym in C.AGGR_UNIVERSE:
        px = closes.get(sym) or []
        if len(px) < max(need, C.AGGR_SMA):
            continue
        mom = px[-1 - C.AGGR_SKIP] / px[-need] - 1
        if px[-1] <= _sma(px, C.AGGR_SMA) or mom <= 0:
            continue
        if C.TRAIL_STOP_PCT and px[-1] < (1 - C.TRAIL_STOP_PCT) * max(px[-C.TRAIL_LOOKBACK:]):
            reasons[sym] = f"cut: more than {C.TRAIL_STOP_PCT:.0%} below its 20-day high"
            continue
        score = mom + (C.INSIDER_BONUS if sym in insiders else 0)
        why = f"3m momentum {mom:+.1%}, above 50d avg"
        if sym in insiders:
            why += f"; insider cluster buy: {insiders[sym]}"
        scored.append((score, sym, why))
    scored.sort(reverse=True)
    ranked = [s for _, s, _ in scored]
    for _, s, why in scored[: C.AGGR_KEEP_RANK]:
        reasons[s] = f"#{ranked.index(s) + 1}: {why}"
    keep = [s for s in held if s in ranked[: C.AGGR_KEEP_RANK]]
    picks = (keep + [s for s in ranked if s not in keep])[: C.AGGR_TOP_N]
    weights, reasons = _fill(picks, C.AGGR_TOP_N, reasons)
    if risk_off:
        weights = {k: v * C.RISKOFF_EXPOSURE for k, v in weights.items()}
        weights[C.SAFE_ASSET] = weights.get(C.SAFE_ASSET, 0) + 1 - C.RISKOFF_EXPOSURE
        reasons[C.SAFE_ASSET] = f"SPY below its 200-day average: {1 - C.RISKOFF_EXPOSURE:.0%} in T-bills, still buying the leaders"
    vol = _vol(spy, C.VOL_LOOKBACK)
    if C.VOL_BRAKE and vol and vol > C.VOL_BRAKE:
        weights = {s: w / 2 for s, w in weights.items()}
        weights[C.SAFE_ASSET] = weights.get(C.SAFE_ASSET, 0) + 0.5
        reasons[C.SAFE_ASSET] = f"volatility brake: SPY 20-day volatility {vol:.0%} > {C.VOL_BRAKE:.0%}, half in T-bills"
    return weights, reasons


def _vol(px, n):
    if len(px) < n + 1:
        return None
    r = [px[i] / px[i - 1] - 1 for i in range(len(px) - n, len(px))]
    m = sum(r) / n
    return (sum((x - m) ** 2 for x in r) / (n - 1)) ** 0.5 * 252 ** 0.5


def _fill(picks, n, reasons):
    slot = 1.0 / n
    weights = {s: slot for s in picks}
    if len(picks) < n:
        weights[C.SAFE_ASSET] = round(slot * (n - len(picks)), 10)
        reasons[C.SAFE_ASSET] = "parking unused slots in T-bills"
    total = sum(weights.values())
    return {s: w / total for s, w in weights.items()}, reasons


def lev_trend(closes, held=(), signals=None):
    """Leveraged Nasdaq trend: 50% TQQQ + 50% QQQ while QQQ is above its 200d avg, else T-bills."""
    q = closes.get("QQQ") or []
    if len(q) >= C.REGIME_SMA and q[-1] > _sma(q, C.REGIME_SMA):
        r = f"QQQ {q[-1] / _sma(q, C.REGIME_SMA) - 1:+.1%} above its 200d avg"
        return {"TQQQ": 0.5, "QQQ": 0.5}, {"TQQQ": r, "QQQ": r}
    return {C.SAFE_ASSET: 1.0}, {C.SAFE_ASSET: "risk-off: QQQ below its 200d avg"}


def lev_rotation(closes, held=(), signals=None):
    """Hold the single strongest 3x ETF (3-month momentum, above its 50d avg) while SPY is above its 200d avg."""
    spy = closes.get(C.REGIME_SYMBOL) or []
    if len(spy) >= C.REGIME_SMA and spy[-1] < _sma(spy, C.REGIME_SMA):
        return {C.SAFE_ASSET: 1.0}, {C.SAFE_ASSET: "risk-off: SPY below its 200-day average"}
    cands = {}
    for sym in C.LEV_ROTATION:
        px = closes.get(sym) or []
        if len(px) >= 64 and px[-1] > _sma(px, 50) and px[-1] / px[-64] > 1:
            cands[sym] = px[-1] / px[-64] - 1
    best = max(((m, s) for s, m in cands.items()), default=None)
    kept = [s for s in held if s in cands and cands[s] >= 0.8 * best[0]] if best else []
    if kept:
        best = (cands[kept[0]], kept[0])
    if not best:
        return {C.SAFE_ASSET: 1.0}, {C.SAFE_ASSET: "no 3x ETF is trending"}
    return {best[1]: 1.0}, {best[1]: f"strongest 3x ETF: 3m {best[0]:+.1%}"}


def with_config(fn, **cfg):
    """Run a strategy with some config values temporarily overridden (for variants)."""
    def wrapped(closes, held=(), signals=None):
        old = {k: getattr(C, k) for k in cfg}
        for k, v in cfg.items():
            setattr(C, k, v)
        try:
            return fn(closes, held, signals)
        finally:
            for k, v in old.items():
                setattr(C, k, v)
    return wrapped


STRATEGIES = {"trend_etf": trend_etf, "aggressive": aggressive, "lev_trend": lev_trend, "lev_rotation": lev_rotation,
              "concentrated": with_config(aggressive, AGGR_TOP_N=1, AGGR_KEEP_RANK=2),
              "aggressive_5": with_config(aggressive, AGGR_TOP_N=5, AGGR_KEEP_RANK=10)}


def target_weights(closes, held=(), signals=None, name=None):
    return STRATEGIES[name or C.STRATEGY](closes, held, signals)


# Ghost-only strategies run in the tournament but are never promoted to a real account.
# Ghost day traders, run by tournament.day_trade with these profiles (fake money only, never promoted)
GHOSTS = {
    # v2 (Dec 18): cut losers faster, let winners run. 2-8% movers only, only when SPY is green today,
    # -1.2% stop, dead money out after 2 checks, no profit cap: once +2% a trailing stop follows 1% behind the peak.
    "day_trader": {"min_move": 0.02, "stop": 0.012, "max_minutes": 120, "target": None, "trail_start": 0.02, "trail": 0.01,
                   "need_tailwind": True},
    # A/B control: same entries and stop as v2, but a hard +3% profit cap instead of the trailing stop.
    "day_trader_fixed": {"min_move": 0.02, "stop": 0.012, "max_minutes": 120, "target": 0.03, "need_tailwind": True},
}


def _ret(px, n):
    return px[-1] / px[-1 - n] - 1 if len(px) > n else None


def dip_buyer(closes, held=(), signals=None):
    """Mean reversion: buy the 5 large caps that fell hardest over 5 days (no market filter);
    keep a holding until it is back above its 10-day average."""
    drops, reasons = [], {}
    for sym in C.AGGR_UNIVERSE:
        px = closes.get(sym) or []
        r5 = _ret(px, 5)
        if r5 is None or len(px) < 10:
            continue
        if sym in held and px[-1] < _sma(px, 10):
            drops.append((-1.0, sym)); reasons[sym] = f"holding until it recovers its 10-day avg (5d {r5:+.1%})"
        elif r5 < -0.03:
            drops.append((r5, sym)); reasons[sym] = f"dip: down {r5:.1%} in 5 days"
    picks = [s for _, s in sorted(drops)[:5]]
    return _fill(picks, 5, reasons)


def low_vol_defensive(closes, held=(), signals=None):
    """Defensive: the 5 least volatile names among staples, utilities, health care, gold and bonds."""
    vols, reasons = [], {}
    for sym in C.DEFENSIVE:
        v = _vol(closes.get(sym) or [], 60)
        if v is not None:
            vols.append((v, sym)); reasons[sym] = f"low volatility: {v:.0%} a year"
    picks = [s for _, s in sorted(vols)[:5]]
    return _fill(picks, 5, reasons)


def sector_rotation(closes, held=(), signals=None):
    """Hold the 3 strongest S&P sectors over the last month, whatever the market is doing."""
    scored, reasons = [], {}
    for sym in C.SECTORS:
        r = _ret(closes.get(sym) or [], 21)
        if r is not None:
            scored.append((r, sym)); reasons[sym] = f"sector 1-month {r:+.1%}"
    ranked = [s for _, s in sorted(scored, reverse=True)]
    keep = [s for s in held if s in ranked[:5]]
    picks = (keep + [s for s in ranked if s not in keep])[:3]
    return _fill(picks, 3, reasons)


def breakout(closes, held=(), signals=None):
    """Buy stocks at a new 20-day high (strongest month first); sell when they fall below the 10-day low."""
    cands, reasons = [], {}
    for sym in sorted(set(C.AGGR_UNIVERSE) | set(C.VOLATILE)):
        px = closes.get(sym) or []
        if len(px) < 22:
            continue
        if sym in held and px[-1] >= min(px[-11:-1]):
            cands.append((9.0, sym)); reasons[sym] = "holding: still above its 10-day low"
        elif px[-1] >= max(px[-21:-1]):
            r = _ret(px, 21); cands.append((r, sym)); reasons[sym] = f"breakout: new 20-day high, 1-month {r:+.1%}"
    picks = [s for _, s in sorted(cands, reverse=True)[:4]]
    return _fill(picks, 4, reasons)


def lev_rotation_free(closes, held=(), signals=None):
    """3x ETF rotation with no market filter: the strongest trending 3x ETF, else T-bills."""
    return with_config(lev_rotation, REGIME_SMA=10**6)(closes, held, signals)


STRATEGIES.update({"dip_buyer": dip_buyer, "low_vol_defensive": low_vol_defensive, "sector_rotation": sector_rotation,
                   "breakout": breakout, "lev_rotation_free": lev_rotation_free})
# The live tournament roster: each a different style
TOURNAMENT = ["aggressive_5", "trend_etf", "dip_buyer", "low_vol_defensive", "sector_rotation", "breakout", "lev_rotation_free"]


def core_satellite(closes, held=(), signals=None):
    """70% core in the S&P 500 and Nasdaq (35% each, always held) + 30% in the momentum top-5 sleeve."""
    w, reasons = aggressive_5(closes, held, signals)
    out = {"SPY": 0.35, "QQQ": 0.35}
    for s, x in w.items():
        out[s] = out.get(s, 0) + 0.30 * x
    reasons["SPY"] = reasons["QQQ"] = "core: always held"
    return out, reasons


def dual_momentum(closes, held=(), signals=None):
    """Antonacci-style dual momentum: own US stocks (SPY) or international (EFA), whichever had the better
    12-month return, but only if it beat T-bills; otherwise hold bonds (AGG)."""
    r = {s: _ret(closes.get(s) or [], 252) for s in ("SPY", "EFA", "BIL")}
    if None in (r["SPY"], r["EFA"]):
        return {C.SAFE_ASSET: 1.0}, {C.SAFE_ASSET: "not enough history"}
    best = "SPY" if r["SPY"] >= r["EFA"] else "EFA"
    if r[best] > (r["BIL"] or 0):
        return {best: 1.0}, {best: f"12-month {r[best]:+.1%}, beats T-bills"}
    return {"AGG": 1.0}, {"AGG": f"stocks lag T-bills over 12 months ({r[best]:+.1%}), holding bonds"}


def all_weather(closes, held=(), signals=None):
    """Risk-parity style all-weather mix, bought once and left alone: stocks, long and mid bonds, gold, commodities."""
    w = {"VTI": 0.30, "TLT": 0.40, "IEF": 0.15, "GLD": 0.075, "DBC": 0.075}
    return w, {s: "all-weather fixed mix" for s in w}


def qqq_hold(closes, held=(), signals=None):
    """Benchmark: just hold the Nasdaq 100."""
    return {"QQQ": 1.0}, {"QQQ": "buy and hold benchmark"}


aggressive_5 = STRATEGIES["aggressive_5"]
STRATEGIES.update({"core_satellite": core_satellite, "dual_momentum": dual_momentum, "all_weather": all_weather, "qqq_hold": qqq_hold})
TOURNAMENT += ["core_satellite", "dual_momentum", "all_weather", "qqq_hold"]
# Trimmed Dec 18: cut the bots with little chance of winning (weak backtests or extreme drawdowns)
CUT = {"trend_etf", "all_weather", "dual_momentum", "low_vol_defensive", "lev_rotation_free"}
TOURNAMENT = [s for s in TOURNAMENT if s not in CUT]


def _blend(*parts):
    out, reasons = {}, {}
    for share, (w, r) in parts:
        for s, x in w.items():
            out[s] = out.get(s, 0) + share * x
        reasons.update({k: v for k, v in r.items() if k in w})
    return out, reasons


def regime_switcher(closes, held=(), signals=None):
    """Hybrid: reads the market's mood each run and hands the money to the style that suits it.
    Calm uptrend -> breakout + momentum; choppy -> dip buying; downtrend -> strongest sectors + T-bills;
    panic (very high volatility) -> sit out in T-bills."""
    spy = closes.get("SPY") or []
    if len(spy) < 200:
        return {C.SAFE_ASSET: 1.0}, {C.SAFE_ASSET: "not enough history"}
    vol = _vol(spy, 20) or 0
    above200, above50 = spy[-1] > _sma(spy, 200), spy[-1] > _sma(spy, 50)
    if vol > 0.35:
        regime, (w, r) = "panic", ({C.SAFE_ASSET: 1.0}, {C.SAFE_ASSET: "sitting out"})
    elif above200 and above50 and vol < 0.20:
        regime, (w, r) = "calm uptrend", _blend((0.5, breakout(closes, held, signals)), (0.5, aggressive_5(closes, held, signals)))
    elif above200:
        regime, (w, r) = "choppy", dip_buyer(closes, held, signals)
    else:
        regime, (w, r) = "downtrend", _blend((0.5, sector_rotation(closes, held, signals)), (0.5, ({C.SAFE_ASSET: 1.0}, {C.SAFE_ASSET: "half in T-bills"})))
    r = {k: f"[{regime}, SPY vol {vol:.0%}] {v}" for k, v in r.items()}
    return w, r


STRATEGIES["regime_switcher"] = regime_switcher
TOURNAMENT.append("regime_switcher")

CUT_REASONS = {"mega_day_trader": "cut by Connor: heavy trading lost money to costs (143 trades, -1.1% on day 1)"}

# Dec 18 (Connor): the final five. Only these compete; everything else is retired.
TOURNAMENT = ["aggressive_5", "regime_switcher"]
GHOSTS = {"day_trader": GHOSTS["day_trader"]}
CUT_REASONS.update({k: "retired Dec 18: tournament cut to the final five" for k in
                    ["breakout", "dip_buyer", "sector_rotation", "core_satellite", "qqq_hold", "day_trader_fixed",
                     "polymarket", "pm_sure_thing", "pm_underdog"]})
