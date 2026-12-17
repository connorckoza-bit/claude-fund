"""The risk layer has the final say over every order."""
from . import config as C


class Halted(Exception):
    pass


def check_floor(equity: float, halted: bool) -> None:
    if halted:
        raise Halted("fund is halted; a human must clear state/halt.json")
    if equity <= C.EQUITY_FLOOR:
        raise Halted(f"equity ${equity:.2f} is at or below the ${C.EQUITY_FLOOR:.2f} floor")


def plan_orders(equity: float, positions: dict[str, float], weights: dict[str, float]) -> list[dict]:
    """positions: symbol -> market value. Returns sells first, then buys, all in dollars."""
    if abs(sum(weights.values()) - 1) > 1e-6:
        raise ValueError("weights must sum to 1")
    investable = equity * (1 - C.CASH_BUFFER_PCT)
    orders = []
    for sym in set(positions) | set(weights):
        w = weights.get(sym, 0.0) if sym == C.SAFE_ASSET else min(weights.get(sym, 0.0), C.MAX_POSITION_PCT)
        if w > 0 and sym not in C.ALLOWLIST:
            raise ValueError(f"{sym} not on allowlist")
        diff = investable * w - positions.get(sym, 0.0)
        if w == 0 and positions.get(sym, 0.0) > 0:
            orders.append({"symbol": sym, "side": "sell", "close": True, "usd": positions[sym]})
        elif abs(diff) >= max(C.MIN_ORDER_USD, 0.03 * investable * max(w, 0.01)):
            orders.append({"symbol": sym, "side": "buy" if diff > 0 else "sell", "close": False, "usd": round(abs(diff), 2)})
    orders.sort(key=lambda o: o["side"] != "sell")
    if len(orders) > C.MAX_ORDERS_PER_RUN:
        raise ValueError(f"{len(orders)} orders exceeds per-run cap")
    return orders
