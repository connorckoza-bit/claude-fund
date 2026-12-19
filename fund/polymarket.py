"""Polymarket ghost bots (fake money, no real bets). Original strategy: back strong favorites (80-95%) in liquid
markets that resolve within 1-7 days, betting that favorites win slightly more often than their price says.
Each bet is 10% of the bankroll; at most 8 open bets. Prices come from Polymarket's public Gamma API."""
import json
import urllib.request
from datetime import datetime, timedelta, timezone

API = "https://gamma-api.polymarket.com"
START, ENTRY_COST, MIN_LIQ = 100.0, 0.01, 10_000

ACTIVE = ["pm_momentum", "pm_objective", "pm_momentum_max", "pm_momentum_fast", "pm_momentum_strict", "pm_near_resolution", "pm_fade_spike"]

# Each Polymarket bot is a profile: which outcomes it backs, in which time window, and how big.
PROFILES = {
    "polymarket":      {"pmin": 0.80, "pmax": 0.95, "hmin": 24, "hmax": 24 * 7, "stake": 0.10, "max_bets": 8, "pick": "price_band"},
    "pm_sure_thing":   {"pmin": 0.95, "pmax": 0.99, "hmin": 2, "hmax": 48, "stake": 0.12, "max_bets": 8, "pick": "price_band"},
    "pm_underdog":     {"pmin": 0.10, "pmax": 0.30, "hmin": 24, "hmax": 24 * 7, "stake": 0.05, "max_bets": 15, "pick": "price_band"},
    # Day-1 lesson: five correlated "Bitcoin goes up" bets lost 25% when BTC fell. Now: one bet per underlying,
    # quarter-Kelly, max 15% per bet, and a bigger edge required.
    "pm_objective":    {"min_edge": 0.08, "hmin": 1, "hmax": 24 * 10, "stake": 0.0, "max_bets": 5, "pick": "objective",
                        "kelly": 0.25, "cap": 0.15, "pmin": 0.10, "pmax": 0.92, "max_edge": 0.25, "one_per_underlying": True},
    "pm_momentum":     {"pmin": 0.30, "pmax": 0.80, "hmin": 24, "hmax": 24 * 14, "stake": 0.10, "max_bets": 12, "pick": "momentum", "move": 0.05, "confirm_hour": True},
    # Dec 18 (Connor): optimise momentum. Three variants race the original on fake money.
    "pm_momentum_max":    {"pmin": 0.30, "pmax": 0.80, "hmin": 24, "hmax": 24 * 14, "stake": 0.20, "max_bets": 10, "pick": "momentum", "move": 0.05, "confirm_hour": True},
    "pm_momentum_fast":   {"pmin": 0.30, "pmax": 0.80, "hmin": 1, "hmax": 48, "stake": 0.12, "max_bets": 8, "pick": "momentum", "move": 0.05, "confirm_hour": True},
    # Dec 19 (Create & Destroy, from Brainstorm): late moves near settlement often carry real information.
    "pm_near_resolution": {"pmin": 0.75, "pmax": 0.90, "hmin": 2, "hmax": 12, "stake": 0.12, "max_bets": 8, "pick": "momentum", "move": 0.03, "confirm_hour": True},
    "pm_fade_spike":   {"pmin": 0.20, "pmax": 0.80, "hmin": 6, "hmax": 24 * 14, "stake": 0.08, "max_bets": 8, "pick": "momentum", "move": 0.15, "fade": True, "max_liq": 50_000},
    "pm_momentum_strict": {"pmin": 0.35, "pmax": 0.75, "hmin": 6, "hmax": 24 * 14, "stake": 0.15, "max_bets": 6, "pick": "momentum", "move": 0.10, "confirm_hour": True, "min_liq": 50_000},
}


def _get(path):
    req = urllib.request.Request(API + path, headers={"User-Agent": "claude-fund-research"})
    return json.loads(urllib.request.urlopen(req, timeout=20).read())


def _prices(m):
    outs = json.loads(m.get("outcomes") or "[]")
    px = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
    return dict(zip(outs, px))


def _log(b, now, text, value):
    b.setdefault("log", []).append({"t": now, "sold": [], "bought": [], "value": round(value, 2), "why": text})
    b["log"] = b["log"][-500:]


def _candidates(m, P):
    """Return [(outcome, price)] or [(outcome, price, stake_fraction, note)] this profile would back in market m."""
    prices = _prices(m)
    if P["pick"] == "objective":
        from . import fairvalue
        ctx = P.get("ctx", {})
        try:
            end = datetime.fromisoformat(m["endDate"].replace("Z", "+00:00"))
        except (KeyError, ValueError, AttributeError):
            return []
        fair = (fairvalue.crypto_fair(m.get("question", ""), end, ctx["now"], ctx.get("crypto", {}), ctx.get("kalshi", ())) if "now" in ctx else None) \
            or fairvalue.sports_fair(list(prices), ctx.get("sports", []))
        if not fair:
            return []
        best = []
        for o, p in prices.items():
            f = fair.get(o)
            if f is None or not (P["pmin"] <= p <= P["pmax"]):
                continue
            edge = f - p
            if P["min_edge"] <= edge <= P["max_edge"]:      # a 25+ point "edge" is more likely a model error
                kelly = edge / (1 - p)                      # Kelly fraction for a binary bet at price p
                frac = min(P["cap"], P["kelly"] * kelly)
                best.append((o, p, frac, f"fair {f:.0%} vs market {p:.0%} (edge {edge:+.0%}; {fair['_src']})"))
        return best
    if P["pick"] == "momentum":
        outs = list(prices)
        chg = float(m.get("oneDayPriceChange") or 0)
        if len(outs) != 2 or abs(chg) < P["move"]:
            return []
        side = outs[0] if chg > 0 else outs[1]          # follow the 24h move
        if P.get("fade"):                               # control: bet the thin-market spike reverts
            if float(m.get("liquidityNum") or 0) >= P.get("max_liq", 50_000):
                return []
            side = outs[1] if chg > 0 else outs[0]
        hr = float(m.get("oneHourPriceChange") or 0)
        if P.get("confirm_hour") and hr * chg < 0:      # move reversing in the last hour: skip
            return []
        return [(side, prices[side])] if P["pmin"] <= prices[side] <= P["pmax"] else []
    return [(o, p) for o, p in prices.items() if P["pmin"] <= p <= P["pmax"]]


def step(b: dict, now: str, get=_get, profile: str = "polymarket") -> dict:
    P = PROFILES[profile]
    STAKE, MAX_BETS = P["stake"], P["max_bets"]
    b.setdefault("bets", {}); b.setdefault("cash", START); b.setdefault("history", []); b.setdefault("trades", 0)
    b["ghost"], b["shares"] = True, {}
    t_now = datetime.fromisoformat(now)
    # 1) mark open bets, settle resolved ones
    for mid, bet in list(b["bets"].items()):
        try:
            m = get(f"/markets/{mid}")
        except Exception:
            continue
        p = _prices(m).get(bet["outcome"], bet["price"])
        bet["price"] = p
        if m.get("closed"):
            payout = bet["shares"] * (1.0 if p >= 0.99 else 0.0 if p <= 0.01 else p)
            b["cash"] += payout
            b["trades"] += 1
            won = "WON" if p >= 0.99 else "LOST" if p <= 0.01 else "settled"
            _log(b, now, f"{won}: {bet['q']} ({bet['outcome']}) paid ${payout:.2f} on ${bet['stake']:.2f}", 0)
            del b["bets"][mid]
    value = b["cash"] + sum(x["shares"] * x["price"] for x in b["bets"].values())
    # 2) place new bets
    if len(b["bets"]) < MAX_BETS:
        markets = []
        for off in range(0, 500, 100):   # the API pages at 100
            try:
                page = get(f"/markets?active=true&closed=false&limit=100&offset={off}&order=volume24hr&ascending=false")
            except Exception:
                break
            markets += page
            if len(page) < 100:
                break
        cands = []
        for m in markets:
            mid = str(m.get("id"))
            try:
                end = datetime.fromisoformat(m["endDate"].replace("Z", "+00:00"))
            except (KeyError, ValueError, AttributeError):
                continue
            if mid in b["bets"] or not (t_now + timedelta(hours=P["hmin"]) <= end <= t_now + timedelta(hours=P["hmax"])):
                continue
            if float(m.get("liquidityNum") or 0) < P.get("min_liq", MIN_LIQ):
                continue
            for c in _candidates(m, P):
                outcome, p = c[0], c[1]
                frac, note = (c[2], c[3]) if len(c) > 2 else (STAKE, "")
                score = frac if len(c) > 2 else float(m.get("volume24hr") or 0)
                cands.append((score, mid, outcome, p, m.get("question", ""), frac, note))
        def _under(text):
            t = text.lower()
            return next((u for u in ("bitcoin", "ethereum", "solana") if u in t), None)
        held_under = {_under(x["q"]) for x in b["bets"].values()} - {None}
        for _, mid, outcome, p, q, frac, note in sorted(cands, reverse=True, key=lambda c: c[0]):
            if len(b["bets"]) >= MAX_BETS:
                break
            if P.get("one_per_underlying") and _under(q):
                if _under(q) in held_under:
                    continue
                held_under.add(_under(q))
            stake = min(b["cash"], value * frac)
            if stake < 1:
                break
            b["cash"] -= stake
            b["bets"][mid] = {"q": q[:120], "outcome": outcome, "entry": p, "price": p, "stake": round(stake, 2),
                              "shares": stake * (1 - ENTRY_COST) / p, "t": now}
            b["trades"] += 1
            _log(b, now, f"BET ${stake:.2f} on '{outcome}' at {p:.0%}: {q[:120]}", value)
            if P["pick"] == "momentum":
                b["log"][-1]["why"] += " (fading a thin-market spike)" if P.get("fade") else " (following its 24h price move)"
            if note:
                b["log"][-1]["why"] += f" | {note}"
    value = b["cash"] + sum(x["shares"] * x["price"] for x in b["bets"].values())
    b["value"] = round(value, 2)
    b["holding_text"] = [f"{x['outcome']} @ {x['price']:.0%}: {x['q'][:60]}" for x in b["bets"].values()]
    b["history"] = (b["history"] + [{"t": now, "value": round(value, 2)}])[-3000:]
    return b
