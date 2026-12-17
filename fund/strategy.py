"""Dual-momentum trend rotation: hold the TOP_N strongest assets that are above their
200-day average; any unfilled slot goes to the T-bill ETF. Pure function, easy to test."""
from . import config as C


def target_weights(closes: dict[str, list[float]]) -> tuple[dict[str, float], dict[str, str]]:
    """closes: symbol -> daily closes, oldest first. Returns (weights summing to 1, reasons)."""
    scored, reasons = [], {}
    for sym in C.RISK_ASSETS:
        px = closes.get(sym) or []
        if len(px) < max(C.TREND_SMA_DAYS, C.MOMENTUM_DAYS + 1):
            reasons[sym] = "not enough history"
            continue
        sma = sum(px[-C.TREND_SMA_DAYS:]) / C.TREND_SMA_DAYS
        mom = px[-1] / px[-C.MOMENTUM_DAYS - 1] - 1
        if px[-1] > sma and mom > 0:
            scored.append((mom, sym))
            reasons[sym] = f"uptrend: 6m {mom:+.1%}, price above 200d avg"
        else:
            reasons[sym] = f"no trend: 6m {mom:+.1%}, {'above' if px[-1] > sma else 'below'} 200d avg"
    picks = [s for _, s in sorted(scored, reverse=True)[: C.TOP_N]]
    slot = 1.0 / C.TOP_N
    weights = {s: slot for s in picks}
    if len(picks) < C.TOP_N:
        weights[C.SAFE_ASSET] = slot * (C.TOP_N - len(picks))
        reasons[C.SAFE_ASSET] = "parking unused slots in T-bills"
    return weights, reasons
