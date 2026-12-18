"""One trading run. Designed to be called once per trading day by a scheduler.
Exit code 2 = halted (the scheduler turns that into an alert)."""
import json, os, sys
from datetime import datetime, timezone
from pathlib import Path
from . import config as C, risk, strategy

ACCOUNT = __import__("os").environ.get("FUND_ACCOUNT", "live")  # "live" or "paper" (mirror)
STATE = Path(__file__).resolve().parent.parent / "state" / ("" if ACCOUNT == "live" else ACCOUNT)


def _load(name, default):
    p = STATE / name
    return json.loads(p.read_text()) if p.exists() else default


def _save(name, data):
    STATE.mkdir(parents=True, exist_ok=True)
    (STATE / name).write_text(json.dumps(data, indent=2))


class _Skip(Exception):
    pass


def run(broker, now=None) -> int:
    now = now or datetime.now(timezone.utc)
    stamp = now.isoformat(timespec="seconds")
    halt = _load("halt.json", {"halted": False})
    journal = _load("journal.json", [])
    equity_log = _load("equity.json", [])
    equity = broker.equity()
    positions = broker.positions()
    entry = {"t": stamp, "mode": "paper" if C.PAPER else "LIVE", "equity": round(equity, 2), "orders": [], "reasons": {}}
    code = 0
    # The kill switch arms only once the account has been seen funded above the floor,
    # so an empty, not-yet-funded account doesn't latch a halt.
    armed = _load("armed.json", {"armed": False})
    if not armed["armed"] and equity > C.EQUITY_FLOOR:
        armed = {"armed": True, "since": stamp, "equity": round(equity, 2)}
        _save("armed.json", armed)
    try:
        if not armed["armed"] and not halt.get("halted"):
            entry["note"] = f"account not funded yet (${equity:.2f}); kill switch not armed, no trades"
            raise _Skip()
        risk.check_floor(equity, halt.get("halted", False))
        if not broker.market_open():
            entry["note"] = "market closed, no trades"
        else:
            if ACCOUNT == "paper" and os.environ.get("AUTO_PROMOTE") == "true":
                prom = STATE.parent / "tournament" / "promotion.json"
                if prom.exists():
                    C.STRATEGY = json.loads(prom.read_text()).get("paper_strategy", C.STRATEGY)
            signals = {}
            if C.STRATEGY == "aggressive":
                from .signals import insider_cluster_buys
                signals["insider_buys"] = insider_cluster_buys(set(C.AGGR_UNIVERSE))
                entry["insider_buys"] = signals["insider_buys"]
            weights, reasons = strategy.target_weights(broker.closes(C.ALLOWLIST), set(positions), signals)
            entry["strategy"] = C.STRATEGY
            entry["targets"], entry["reasons"] = weights, reasons
            for o in risk.plan_orders(equity, positions, weights):
                o["order_id"] = broker.submit(o)
                entry["orders"].append(o)
            entry["note"] = f"{len(entry['orders'])} orders placed" if entry["orders"] else "on target, no trades"
    except _Skip:
        pass
    except risk.Halted as e:
        if not halt.get("halted"):
            broker.liquidate()
            halt = {"halted": True, "since": stamp, "reason": str(e)}
            _save("halt.json", halt)
        entry["note"] = f"HALTED: {halt['reason']}"
        code = 2 if halt["since"] == stamp else 0  # alert once, not every hour
    except Exception as e:  # any surprise: trade nothing, alert
        entry["note"] = f"ERROR (no trades): {type(e).__name__}: {e}"
        code = 1
    if armed["armed"]:
        equity_log.append({"t": stamp, "equity": round(equity, 2)})
    journal.append(entry)
    _save("journal.json", journal[-1000:])
    _save("equity.json", equity_log[-5000:])
    from .signals import post_trades_to_sheet, headlines
    post_trades_to_sheet(entry, ACCOUNT)
    if ACCOUNT == "live" and not getattr(broker, "offline", False):
        (STATE / "news.json").write_text(json.dumps({"t": stamp, "items": headlines()}, indent=2))
    print(json.dumps(entry, indent=2))
    return code


if __name__ == "__main__":
    import os
    if not (os.environ.get("ALPACA_KEY_ID") and os.environ.get("ALPACA_SECRET_KEY")):
        print("No Alpaca keys configured yet; skipping run.")
        sys.exit(0)
    from .broker import AlpacaBroker
    from . import dashboard
    if os.environ.get("LIQUIDATE_ONLY") == "true":
        AlpacaBroker().liquidate()
        print("Closed all positions and cancelled open orders."); sys.exit(0)
    rc = run(AlpacaBroker())
    dashboard.build()
    sys.exit(rc)
