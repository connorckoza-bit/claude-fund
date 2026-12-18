"""Virtual strategy tournament. Every strategy gets its own fake $100 and is marked to real
prices on every run. No orders are sent. Results go to state/tournament/."""
import json, os, sys
from datetime import datetime, timezone
from pathlib import Path
from . import config as C, strategy

DIR = Path(__file__).resolve().parent.parent / "state" / "tournament"
COST = 0.0005
START = 100.0


def _log(b, now, sold, bought, value, why):
    b.setdefault("log", []).append({"t": now, "sold": sorted(sold), "bought": sorted(bought),
                                    "value": round(value, 2), "why": why})
    b["log"] = b["log"][-500:]


def step(closes: dict, books: dict, now: str, signals=None) -> dict:
    """Mark every book to the latest prices, then rebalance any whose target set changed."""
    for b in books.values():   # backfill logs for books created before per-bot logs existed
        if "log" not in b and b.get("last_trade"):
            lt = b["last_trade"]
            b["log"] = [{"t": lt["t"], "sold": [], "bought": sorted(lt["into"]), "value": b.get("value", START),
                         "why": "; ".join(f"{k}: {v}" for k, v in lt.get("why", {}).items())}]
    last = {s: px[-1] for s, px in closes.items() if px}
    last["CASH"] = 1.0
    from datetime import datetime as _dt
    from zoneinfo import ZoneInfo
    try:
        hour_et = _dt.fromisoformat(now).astimezone(ZoneInfo("America/New_York")).hour
    except ValueError:
        hour_et = 12
    for name, g in strategy.GHOSTS.items():
        b = books.setdefault(name, {"cash": START, "shares": {}, "history": [], "trades": 0, "started": now, "ghost": True})
        value = b["cash"] + sum(q * last.get(s, 0) for s, q in b["shares"].items())
        if b["shares"]:                       # strict rule: close everything every run
            value -= value * COST
            _log(b, now, b["shares"], [], value, "1-hour rule: closing all positions")
            b["shares"], b["cash"] = {}, value
            b["trades"] += 1
        if hour_et < g["last_entry_hour_et"]:  # no new positions in the last hour (nothing held overnight)
            weights, reasons = g["fn"](closes, (), signals)
            weights = {s: w for s, w in weights.items() if s != "CASH"}
            if weights:
                value -= value * COST * sum(weights.values())
                b["shares"] = {s: w * value / last[s] for s, w in weights.items() if last.get(s)}
                b["cash"] = value - sum(q * last[s] for s, q in b["shares"].items())
                b["trades"] += 1
                b["last_trade"] = {"t": now, "into": weights, "why": reasons}
                _log(b, now, [], weights, value, "; ".join(f"{k}: {v}" for k, v in reasons.items() if k in weights))
        b["value"] = round(value, 2)
        b["history"] = (b["history"] + [{"t": now, "value": round(value, 2)}])[-3000:]
    for name, fn in strategy.STRATEGIES.items():
        b = books.setdefault(name, {"cash": START, "shares": {}, "history": [], "trades": 0, "started": now})
        value = b["cash"] + sum(q * last.get(s, 0) for s, q in b["shares"].items())
        weights, reasons = fn(closes, set(b["shares"]), signals)
        if set(weights) != set(b["shares"]) and value > 0:
            current = {s: q * last.get(s, 0) for s, q in b["shares"].items()}
            turnover = sum(abs(weights.get(s, 0) * value - current.get(s, 0)) for s in set(weights) | set(current))
            value -= turnover * COST
            b["shares"] = {s: w * value / last[s] for s, w in weights.items() if last.get(s)}
            b["cash"] = value - sum(q * last[s] for s, q in b["shares"].items())
            b["trades"] += 1
            b["last_trade"] = {"t": now, "into": weights, "why": {s: reasons.get(s, "") for s in weights}}
            _log(b, now, set(current) - set(weights), set(weights) - set(current), value,
                 "; ".join(f"{k}: {reasons.get(k, '')}" for k in weights))
        b["value"] = round(value, 2)
        b["history"] = (b["history"] + [{"t": now, "value": round(value, 2)}])[-3000:]
    return books


def leaderboard(books: dict) -> list[dict]:
    rows = []
    for name, b in books.items():
        h = b["history"]
        peak, dd = START, 0.0
        for p in h:
            peak = max(peak, p["value"]); dd = min(dd, p["value"] / peak - 1)
        rows.append({"strategy": name, "value": b.get("value", START), "return": b.get("value", START) / START - 1,
                     "worst_drop": dd, "trades": b["trades"], "holding": sorted(b["shares"]), "since": b["started"]})
    return sorted(rows, key=lambda r: r["value"], reverse=True)


MIN_DAYS = 20          # trading days of results before anything gets promoted
MIN_LEAD = 0.03        # leader must beat the current paper strategy by 3 points


def promotion(books: dict, current: str) -> dict:
    """Paper-only auto-promotion: after MIN_DAYS, switch paper to the leader if it leads by MIN_LEAD."""
    lb = [r for r in leaderboard(books) if not books[r["strategy"]].get("ghost")]
    days = len({p["t"][:10] for p in books.get(current, {}).get("history", [])})
    cur = next((r for r in lb if r["strategy"] == current), None)
    lead = lb[0] if lb else None
    if lead and cur and days >= MIN_DAYS and lead["strategy"] != current and lead["return"] - cur["return"] >= MIN_LEAD:
        return {"paper_strategy": lead["strategy"], "why": f"{lead['strategy']} {lead['return']:+.1%} vs {current} {cur['return']:+.1%} over {days} days"}
    return {"paper_strategy": current, "why": f"keeping {current} ({days}/{MIN_DAYS} days of results)"}


def main():
    if not (os.environ.get("ALPACA_KEY_ID") and os.environ.get("ALPACA_SECRET_KEY")):
        print("No keys; skipping tournament."); return 0
    from .broker import AlpacaBroker
    br = AlpacaBroker()
    if not br.market_open() and not os.environ.get("TOURNAMENT_FORCE"):
        print("Market closed; tournament not updated."); return 0
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    DIR.mkdir(parents=True, exist_ok=True)
    p = DIR / "books.json"
    books = json.loads(p.read_text()) if p.exists() else {}
    books = step(br.closes(C.ALLOWLIST), books, now)
    p.write_text(json.dumps(books, indent=1))
    lb = leaderboard(books)
    prom_p = DIR / "promotion.json"
    current = json.loads(prom_p.read_text())["paper_strategy"] if prom_p.exists() else os.environ.get("PAPER_DEFAULT", "aggressive")
    prom = promotion(books, current)
    prom_p.write_text(json.dumps({"t": now, **prom}, indent=2))
    (DIR / "leaderboard.json").write_text(json.dumps({"t": now, "rows": lb}, indent=2))
    for r in lb:
        print(f"{r['strategy']:15s} ${r['value']:8.2f}  {r['return']:+.1%}  holding {','.join(r['holding'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
