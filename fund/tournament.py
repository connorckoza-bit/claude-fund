"""Virtual strategy tournament. Every strategy gets its own fake $100 and is marked to real
prices on every run. No orders are sent. Results go to state/tournament/."""
import json, os, re, sys
from datetime import datetime, timezone
from pathlib import Path
from . import kalshi, config as C, strategy

DIR = Path(__file__).resolve().parent.parent / "state" / "tournament"
COST = 0.0005
START = 100.0


def _log(b, now, sold, bought, value, why):
    b.setdefault("log", []).append({"t": now, "sold": sorted(sold), "bought": sorted(bought),
                                    "value": round(value, 2), "why": why})
    b["log"] = b["log"][-500:]


def step(closes: dict, books: dict, now: str, signals=None) -> dict:
    signals = signals or {}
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
        _t = _dt.fromisoformat(now).astimezone(ZoneInfo("America/New_York"))
        hour_et = _t.hour + _t.minute / 60
    except ValueError:
        hour_et = 12
    for name in [k for k in books if k not in strategy.TOURNAMENT and k not in strategy.GHOSTS
                 and not k.startswith(("polymarket", "pm_")) and not books[k].get("eliminated")]:
        books[name]["eliminated"] = {"t": now, "why": strategy.CUT_REASONS.get(name, "cut by Claude: unlikely to win")}
        books[name]["shares"] = {}
    for gname, prof in strategy.GHOSTS.items():
        if books.get(gname, {}).get("eliminated"):
            continue
        day_trade(books.setdefault(gname, {"cash": START, "shares": {}, "history": [], "trades": 0, "started": now,
                                           "ghost": True, "pos": {}}), closes, last, now, hour_et, prof, signals)
    for name in strategy.TOURNAMENT:
        if books.get(name, {}).get("eliminated"):
            continue
        fn = strategy.STRATEGIES[name]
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


def _age_min(info, now):
    try:
        return (datetime.fromisoformat(now) - datetime.fromisoformat(info["t"])).total_seconds() / 60
    except (KeyError, ValueError, TypeError):
        return info.get("runs", 0) * 60


def day_trade(b, closes, last, now, hour_et, prof=None, signals=None):
    """Day trader ghost: up to DAY_MAX_POS volatile stocks that are up 1-8% today. Each position exits at
    +DAY_TARGET (profit), -DAY_STOP (stop loss), after DAY_MAX_RUNS checks, or at the last check of the day."""
    P = {"max_pos": C.DAY_MAX_POS, "target": C.DAY_TARGET, "stop": C.DAY_STOP, "max_runs": C.DAY_MAX_RUNS,
         "min_move": 0.01, "max_move": 0.08, "rebuy": False, "universe": C.VOLATILE, "max_minutes": 180,
         "overnight_min_gain": 0.01}   # winners up 1%+ at the last check may be held overnight
    P.update(prof or {})
    b.setdefault("pos", {})
    value = b["cash"] + sum(q * last.get(s, 0) for s, q in b["shares"].items())
    closing_time = hour_et >= C.DAY_LAST_ENTRY_HOUR
    for sym in list(b["shares"]):
        p, info = last.get(sym), b["pos"].get(sym, {"entry": last.get(sym), "runs": 0})
        info["runs"] += 1
        chg = p / info["entry"] - 1 if p and info["entry"] else 0
        info["peak"] = max(info.get("peak", 0.0), chg)
        trailing = P.get("trail") and info["peak"] >= P["trail_start"]
        why = (f"profit target hit ({chg:+.1%})" if P.get("target") and chg >= P["target"]
               else f"trailing stop: gave back from a +{info['peak']:.1%} peak, locked in {chg:+.1%}" if trailing and chg <= info["peak"] - P["trail"]
               else f"stop loss hit ({chg:+.1%})" if chg <= -P["stop"]
               else "flat before the close (not strong enough to hold overnight)" if closing_time and chg < P["overnight_min_gain"]
               else None if closing_time
               else None if trailing                                   # let winners run under the trailing stop
               else f"time limit ({chg:+.1%})" if _age_min(info, now) >= P["max_minutes"] else None)
        if closing_time and not why and not info.get("overnight"):
            info["overnight"] = True
            _log(b, now, [], [], value, f"{sym}: holding overnight, up {chg:+.1%} and still working")
        if why:
            proceeds = b["shares"].pop(sym) * p * (1 - COST)
            b["cash"] += proceeds
            b["pos"].pop(sym, None)
            b["trades"] += 1
            _log(b, now, [sym], [], value, f"{sym}: {why}")
        else:
            b["pos"][sym] = info
    sold_now = {e["sold"][0] for e in b.get("log", []) if e["t"] == now and e["sold"]}
    spy = closes.get("SPY") or []
    tailwind = len(spy) < 2 or not P.get("need_tailwind") or spy[-1] >= spy[-2]
    if not closing_time and tailwind:
        today = now[:10]
        traded_today = set() if P["rebuy"] else {s for e in b.get("log", []) if e["t"][:10] == today for s in e["bought"]}
        cands = []
        for sym in P["universe"]:
            px = closes.get(sym) or []
            if len(px) >= 2 and sym not in b["shares"] and sym not in traded_today and sym not in sold_now:
                move = px[-1] / px[-2] - 1
                if not (P["min_move"] <= move <= P["max_move"]):
                    continue
                if sym in (signals or {}).get("earnings", set()):
                    continue                                            # no earnings gambles
                bars = (signals or {}).get("intraday", {}).get(sym)
                if bars is not None and (len(bars) < 4 or bars[-1] / bars[-4] - 1 < P.get("min_recent", 0.002)):
                    continue                                            # must still be rising over the last ~15 min
                cands.append((move, sym))
        slots = P["max_pos"] - len(b["shares"])
        for move, sym in sorted(cands, reverse=True)[:max(slots, 0)]:
            stake = min(b["cash"], value / P["max_pos"])
            if stake < 1:
                break
            b["shares"][sym] = stake * (1 - COST) / last[sym]
            b["cash"] -= stake
            b["pos"][sym] = {"entry": last[sym], "runs": 0, "t": now}
            b["trades"] += 1
            _log(b, now, [], [sym], value, f"{sym}: up {move:+.1%} today, " + (f"target +{P['target']:.0%}" if P.get("target") else
                 f"no cap, trailing stop once +{P['trail_start']:.0%}") + f" / stop -{P['stop']:.1%}")
    value = b["cash"] + sum(q * last.get(s, 0) for s, q in b["shares"].items())
    b["value"] = round(value, 2)
    b["history"] = (b["history"] + [{"t": now, "value": round(value, 2)}])[-3000:]


def leaderboard(books: dict) -> list[dict]:
    rows = []
    for name, b in books.items():
        h = b["history"]
        peak, dd = START, 0.0
        for p in h:
            peak = max(peak, p["value"]); dd = min(dd, p["value"] / peak - 1)
        rows.append({"strategy": name, "value": b.get("value", START), "return": b.get("value", START) / START - 1,
                     "worst_drop": dd, "trades": b["trades"], "holding": b.get("holding_text") or sorted(b["shares"]), "since": b.get("started", ""),
                     "eliminated": b.get("eliminated")})
    return sorted(rows, key=lambda r: r["value"], reverse=True)


MIN_DAYS = 20          # trading days of results before anything gets promoted
MIN_LEAD = 0.03        # leader must beat the current paper strategy by 3 points


ELIM_MIN_DAYS = 20       # a bot gets 20 trading days before it can be cut
ELIM_GAP = 0.05          # cut if last place AND more than 5 points behind the Nasdaq benchmark
PROTECTED = {"qqq_hold", "day_trader", "pm_momentum"}  # benchmark + Connor's picks are never auto-cut


def eliminate(books: dict, now: str, protect=()) -> str | None:
    """Death of the losers: at most one bot per day is cut (stops trading, panel stays as a record)."""
    if any(b.get("eliminated", {}).get("t", "")[:10] == now[:10] for b in books.values()):
        return None
    live = [r for r in leaderboard(books) if not books[r["strategy"]].get("eliminated")]
    bench = next((r for r in live if r["strategy"] == "qqq_hold"), None)
    cands = [r for r in live if r["strategy"] not in PROTECTED | set(protect)
             and len({p["t"][:10] for p in books[r["strategy"]]["history"]}) >= ELIM_MIN_DAYS]
    if not cands or not bench:
        return None
    worst = min(cands, key=lambda r: r["return"])
    if worst == min(live, key=lambda r: r["return"]) and bench["return"] - worst["return"] > ELIM_GAP:
        books[worst["strategy"]]["eliminated"] = {"t": now, "why": f"last place at {worst['return']:+.1%}, "
                                                  f"{bench['return'] - worst['return']:.1%} behind the Nasdaq benchmark"}
        return worst["strategy"]
    return None


def promotion(books: dict, current: str) -> dict:
    """Paper-only auto-promotion: after MIN_DAYS, switch paper to the leader if it leads by MIN_LEAD."""
    lb = [r for r in leaderboard(books) if not books[r["strategy"]].get("ghost") and not books[r["strategy"]].get("eliminated")]
    days = len({p["t"][:10] for p in books.get(current, {}).get("history", [])})
    cur = next((r for r in lb if r["strategy"] == current), None)
    lead = lb[0] if lb else None
    if lead and cur and days >= MIN_DAYS and lead["strategy"] != current and lead["return"] - cur["return"] >= MIN_LEAD:
        return {"paper_strategy": lead["strategy"], "why": f"{lead['strategy']} {lead['return']:+.1%} vs {current} {cur['return']:+.1%} over {days} days"}
    return {"paper_strategy": current, "why": f"keeping {current} ({days}/{MIN_DAYS} days of results)"}


def real_money_alerts(books: dict) -> list[dict]:
    """High-bar signals worth texting Connor about. Never acts on them; a person decides."""
    alerts = []
    for r in leaderboard(books):
        b = books[r["strategy"]]
        days = len({p["t"][:10] for p in b.get("history", [])})
        if not b.get("eliminated") and days >= 20 and r["return"] >= 0.10 and r["worst_drop"] > -0.15:
            alerts.append({"id": f"proven-{r['strategy']}-{r['return']:.2f}",
                           "text": f"{r['strategy']} is up {r['return']:+.1%} over {days} trading days with a worst drop of "
                                   f"{r['worst_drop']:.1%}. That's a consistent live edge, worth considering for real money."})
    for e in books.get("pm_objective", {}).get("log", [])[-20:]:
        m = re.search(r"edge \+(\d+)%; consensus of (\d+) sportsbooks", e["why"])
        if m and int(m.group(1)) >= 12 and int(m.group(2)) >= 5:
            alerts.append({"id": f"edge-{e['t']}-{e['why'][:40]}", "text": f"Big sports mispricing on Polymarket: {e['why'][:300]}"})
    return alerts


def main():
    if not (os.environ.get("ALPACA_KEY_ID") and os.environ.get("ALPACA_SECRET_KEY")):
        print("No keys; skipping tournament."); return 0
    from .broker import AlpacaBroker
    br = AlpacaBroker()
    # Polymarket never closes: the Polymarket bots run on every call; the stock bots only while the market is open.
    stocks = not os.environ.get("POLY_ONLY") and (br.market_open() or os.environ.get("TOURNAMENT_FORCE"))
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    DIR.mkdir(parents=True, exist_ok=True)
    p = DIR / "books.json"
    books = json.loads(p.read_text()) if p.exists() else {}
    if stocks:
        sig = {}
        try:
            sig["intraday"] = br.intraday(C.VOLATILE)
        except Exception as e:
            print(f"intraday bars failed (ignored): {e}")
        from .signals import earnings_soon
        sig["earnings"] = earnings_soon(set(C.VOLATILE))
        books = step(br.closes(C.ALLOWLIST), books, now, sig)
    else:
        print("Stock market closed (or Polymarket-only run): stock bots unchanged.")
    from . import polymarket, fairvalue
    if polymarket.ACTIVE:
      polymarket.PROFILES["pm_objective"]["ctx"] = {"now": datetime.now(timezone.utc), "crypto": fairvalue.crypto_context(),
                                                  "sports": fairvalue.sports_context(), "kalshi": kalshi.kalshi_context()}
    for pm in [k for k in books if k.startswith(("polymarket", "pm_")) and k not in polymarket.ACTIVE and not books[k].get("eliminated")]:
        books[pm]["eliminated"] = {"t": now, "why": "archived: moved to Polymarket US only (Dec 19)"}
    for pm in polymarket.ACTIVE:
        if not books.get(pm, {}).get("eliminated"):
            books[pm] = polymarket.step(books.get(pm, {"started": now}), now, profile=pm)
    p.write_text(json.dumps(books, indent=1))
    lb = leaderboard(books)
    prom_p = DIR / "promotion.json"
    current = json.loads(prom_p.read_text())["paper_strategy"] if prom_p.exists() else os.environ.get("PAPER_DEFAULT", "aggressive")
    cut = eliminate(books, now, protect={current})
    if cut:
        print(f"ELIMINATED: {cut}")
        p.write_text(json.dumps(books, indent=1))
    prom = promotion(books, current)
    prom_p.write_text(json.dumps({"t": now, **prom}, indent=2))
    sent = set(json.loads((DIR / "alerts_sent.json").read_text())) if (DIR / "alerts_sent.json").exists() else set()
    (DIR / "alerts.json").write_text(json.dumps([a for a in real_money_alerts(books) if a["id"] not in sent], indent=2))
    (DIR / "leaderboard.json").write_text(json.dumps({"t": now, "rows": lb}, indent=2))
    for r in lb:
        print(f"{r['strategy']:15s} ${r['value']:8.2f}  {r['return']:+.1%}  holding {','.join(r['holding'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
