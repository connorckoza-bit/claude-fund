"""US ghost bots (Dec 19, Connor: "make sure the ghosts are all trading US only").
Fake-money bots that trade ONLY Polymarket US markets, so the real account can copy any of them. They reuse the
quotes and price history the live bot already fetches every 5 minutes (no extra API calls).
Each bot starts with a fake $100. YES bets are bought at the ask and marked to the mid; NO bets (spike fader) are
bought at 1 - bid and marked to 1 - mid. A market at 98c+ or 2c- counts as settled (WON / LOST)."""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent / "state" / "us_ghosts"
START = 100.0

# Dec 19 10:45 AM ET (Connor: "none of the ghosts are trading"): the original 12-24h window never fired on US
# markets (games don't stay listed 12h, futures barely move). Every ghost now uses a short window that can fire.
# 11 AM ET (Connor: "they should all be reading market and making calls right now"): thresholds lowered so each
# ghost acts on a quiet market; near_resolution now backs steady favorites (75-90c) in games within 36h.
PROFILES = {
    "pm_momentum":        {"move": 0.03, "pmin": 0.30, "pmax": 0.80, "stake": 0.10, "max_bets": 12, "window": (2, 6)},
    "pm_momentum_max":    {"move": 0.03, "pmin": 0.30, "pmax": 0.80, "stake": 0.20, "max_bets": 10, "window": (2, 6)},
    "pm_momentum_fast":   {"move": 0.02, "pmin": 0.30, "pmax": 0.80, "stake": 0.12, "max_bets": 8, "soon_only": True,
                           "window": (1, 3)},
    "pm_momentum_strict": {"move": 0.05, "pmin": 0.35, "pmax": 0.75, "stake": 0.15, "max_bets": 6, "window": (3, 8)},
    "pm_near_resolution": {"move": 0.0, "pmin": 0.75, "pmax": 0.90, "stake": 0.12, "max_bets": 8, "soon_only": True,
                           "window": (1, 4)},
    "pm_fade_spike":      {"move": 0.05, "pmin": 0.30, "pmax": 0.85, "stake": 0.10, "max_bets": 8, "fade": True,
                           "window": (1, 4)},
    # Hired Dec 19 9:48 AM ET (Research: 12-24h windows never fire on US games). 4+ point rise vs 2-6h ago, still rising.
    "pm_us_game_momentum_3h": {"move": 0.03, "pmin": 0.30, "pmax": 0.80, "stake": 0.10, "max_bets": 10, "soon_only": True,
                               "window": (2, 6)},
    # Dec 19 11:40 AM ET (Connor: hire whoever gets us closer): back the side ESPN's no-vig sportsbook odds say is
    # underpriced on Polymarket US by 3+ points, pre-game NBA/NFL/NHL only.
    "pm_us_book_value": {"move": 0.0, "pmin": 0.20, "pmax": 0.85, "stake": 0.10, "max_bets": 10, "soon_only": True,
                         "book_edge": 0.03},
    # Dec 19 3:30 PM ET (Connor: "make sure ghosts are employing all the strategies you think will be aggressive and
    # profitable"). Built from the Ideas queue, all under the real limits and starting from the real account:
    # Quick take-profit: game momentum, but cash out at +6 points and cut at -10 (tests "profits came from selling early").
    "pm_us_quick_tp": {"move": 0.03, "pmin": 0.30, "pmax": 0.80, "stake": 0.10, "max_bets": 10, "soon_only": True,
                       "window": (2, 6), "tp": 0.06, "sl": 0.10},
    # Line chase: the sportsbook line moved 3+ points toward a side since its last pull and Polymarket has not followed.
    "pm_us_line_chase": {"move": 0.0, "pmin": 0.25, "pmax": 0.85, "stake": 0.10, "max_bets": 10, "soon_only": True,
                         "line_chase": 0.03, "tp": 0.06, "sl": 0.10},
    # Edge maker (research: makers +1.1%/trade vs takers -1.1%; maker fee 0 on Polymarket US): when sportsbooks price a
    # pre-game pro side 3+ points above our bid, post a resting bid 1c above the best bid instead of paying the ask.
    # Fills only if sellers later come down through our price (back of queue); cancelled when the edge fades or <5 min to start.
    "pm_us_edge_maker": {"move": 0.0, "pmin": 0.30, "pmax": 0.80, "stake": 0.10, "max_bets": 10, "soon_only": True,
                         "book_edge": 0.03, "maker": True},
    # Tip-off drift: within 90 min of a pro game's start, price up 3+ points vs 60-90 min ago and not above the book line.
    "pm_us_tipoff_drift": {"move": 0.03, "pmin": 0.30, "pmax": 0.80, "stake": 0.10, "max_bets": 10, "soon_only": True,
                           "tipoff": True},
}


# Hiring, Dec 19 1:48 PM: the real account pays about 2-3% per trade (Auditor: 5c on a $4.15 sale, 8c on a $2.50 buy).
# Ghosts paid nothing, so their P&L (and the "copy the top 3" ranking) was flattering. Charge 2% on buys and early sales.
FEE = 0.02   # legacy flat rate (kept for reference/tests); trades now use taker_fee() below


def taker_fee(price, shares):
    """Dec 19 4 PM ET (research + Auditor): Polymarket US API taker fee = 0.0695 x p x (1-p) per share (matches the real
    account: ORL 7 @ 0.40 -> $0.12). A 70% API rebate may be credited later; not counted until it shows up. Makers pay 0."""
    return round(0.0695 * price * (1 - price) * shares, 4)

# Dec 19 2:45 PM ET (Connor: "make the ghosts exact replicas of the parameters for the real"): every ghost trades
# with the real bot's limits. Each ghost keeps only its own SIGNAL (move, window, filters); sizing and limits are real.
REAL_STAKE, REAL_MAX_BETS, REAL_PMIN, REAL_PMAX = 3.0, 10, 0.30, 0.80

def _maker_step(b, P, quotes, now, stamp, log):
    """Resting-bid simulation for the edge-maker ghost: fill, cancel or post orders. Cash is reserved while an order rests."""
    from .game_match import fair_yes, start_of, load, fresh
    games = load() if fresh(now) else []
    orders = b.setdefault("orders", {})
    for slug in list(orders):
        o, q = orders[slug], quotes.get(slug)
        st_ = start_of(slug, games)
        try:
            mins = (datetime.fromisoformat(st_.replace("Z", "+00:00")) - now).total_seconds() / 60 if st_ else None
        except ValueError:
            mins = None
        fair = fair_yes(slug, games)
        if q and q[1] <= o["limit"] - 0.01:                     # sellers came through our price: filled (no fee as maker)
            orders.pop(slug)
            b["bets"][slug] = {"t": stamp, "title": o["title"], "side": "YES", "entry": o["limit"], "price": o["limit"],
                               "stake": round(o["limit"] * o["qty"], 2), "shares": o["qty"]}
            b["trades"] += 1
            log(f"FILLED (maker) {o['qty']} YES @ {o['limit']:.2f}: {o['title']}")
        elif not q or fair is None or mins is None or mins < 5 or fair - o["limit"] < 0.02:
            orders.pop(slug)
            b["cash"] += round(o["limit"] * o["qty"], 2)            # release the reserved cash
            log(f"CANCELLED bid @ {o['limit']:.2f}: {o['title']}")
    for slug, (mid, ask, title) in quotes.items():
        if len(b["bets"]) + len(orders) >= min(P["max_bets"], REAL_MAX_BETS) or slug in b["bets"] or slug in orders:
            continue
        fair, st_ = fair_yes(slug, games), start_of(slug, games)
        if fair is None or not st_:
            continue
        try:
            mins = (datetime.fromisoformat(st_.replace("Z", "+00:00")) - now).total_seconds() / 60
        except ValueError:
            continue
        bid = 2 * mid - ask
        limit = round(min(bid + 0.01, ask - 0.01), 2)
        if mins < 5 or not (max(P["pmin"], REAL_PMIN) <= limit <= min(P["pmax"], REAL_PMAX)) or fair - limit < P["book_edge"]:
            continue
        qty = int(REAL_STAKE // limit)
        if qty < 1 or limit * qty > b["cash"]:
            continue
        b["cash"] -= round(limit * qty, 2)
        orders[slug] = {"t": stamp, "title": title, "limit": limit, "qty": qty}
        log(f"POSTED bid {qty} YES @ {limit:.2f} (sportsbooks say {fair:.0%}): {title}")


def short_base(hist, now, lo, hi):
    past = [(datetime.fromisoformat(t), p) for t, p in hist if timedelta(hours=lo) <= now - datetime.fromisoformat(t) <= timedelta(hours=hi)]
    return min(past)[1] if past else None


def short_signal(hist, now, mid, move, lo, hi):
    """YES rose `move`+ vs the earliest reading lo-hi hours ago, and is at or above the latest earlier reading."""
    past = [(datetime.fromisoformat(t), p) for t, p in hist if timedelta(hours=lo) <= now - datetime.fromisoformat(t) <= timedelta(hours=hi)]
    if not past:
        return False
    base = min(past)[1]
    prev = [p for t, p in hist if datetime.fromisoformat(t) < now]
    return mid - base >= move and (not prev or mid >= prev[-1])


def _load():
    try:
        return json.loads((DIR / "books.json").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def step(quotes, prices, now, soon=(), books=None, save=True):
    """quotes: slug -> (mid, ask, title). prices: slug -> [[iso, mid], ...]. soon: slugs settling within 24h."""
    from .pm_live import signal, _base
    stamp = now.isoformat(timespec="seconds")
    books = _load() if books is None else books
    soon = set(soon)
    for name, P in PROFILES.items():
        b = books.setdefault(name, {"started": stamp, "cash": START, "bets": {}, "log": [], "history": [], "trades": 0,
                                    "value": START, "ghost": True, "venue": "Polymarket US"})
        log = lambda why, v=None: b["log"].append({"t": stamp, "value": round(v if v is not None else b["value"], 2), "why": why})
        # 1) mark and settle open bets
        for slug in list(b["bets"]):
            x = b["bets"][slug]
            q = quotes.get(slug)
            if q:
                mid, ask = q[0], q[1]
                bid = 2 * mid - ask
                # Dec 19 2:30 PM ET (Connor: "reflect the fees in the ghosts so it's as close to real as possible"):
                # value and sell at what the real bot could actually get: the bid for YES (1 - ask for NO), not the mid.
                x["price"] = round(1 - ask if x["side"] == "NO" else bid, 4)
            # Dec 19 (Connor): ghosts trade like the real bot, including early exits: take profit +10 points, stop loss -15.
            if 0.02 < x["price"] < 0.98 and q and (x["price"] >= x["entry"] + P.get("tp", 0.10) or x["price"] <= x["entry"] - P.get("sl", 0.15)):
                pay = round(x["shares"] * x["price"] - taker_fee(x["price"], x["shares"]), 2)   # taker fee on the sale
                b["cash"] += pay
                b["bets"].pop(slug)
                log(f"SOLD ({'take profit' if x['price'] > x['entry'] else 'stop loss'}): {x['title']} ({x['side']}) ${pay:.2f} on ${x['stake']:.2f}")
                continue
            if x["price"] >= 0.98 or x["price"] <= 0.02:
                won = x["price"] >= 0.98
                pay = x["shares"] * (1.0 if won else 0.0)
                b["cash"] += pay
                b["bets"].pop(slug)
                log(f"{'WON' if won else 'LOST'}: {x['title']} ({x['side']}) paid ${pay:.2f} on ${x['stake']:.2f}")
        if P.get("maker"):
            _maker_step(b, P, quotes, now, stamp, log)
        value = b["cash"] + sum(x["shares"] * x["price"] for x in b["bets"].values())
        # 2) new bets
        for slug, (mid, ask, title) in sorted(quotes.items(), key=lambda kv: -kv[1][0]):
            if b.get("eliminated"):
                break
            if len(b["bets"]) >= min(P["max_bets"], REAL_MAX_BETS) or slug in b["bets"]:
                continue
            if P.get("soon_only") and slug not in soon:
                continue
            ev = title.split(":")[0].strip()      # one outcome per event (same rule as the live bot)
            if ":" in title and any(x["title"].split(":")[0].strip() == ev for x in b["bets"].values()):
                continue
            hist = prices.get(slug, [])
            if P.get("fade"):
                base = short_base(hist, now, *P["window"]) if P.get("window") else _base(hist, now)
                if base is None or mid - base < P["move"]:
                    continue
                side, price = "NO", round(1 - mid + (ask - mid), 4)
            else:
                if P.get("book_edge") and not P.get("maker"):
                    from .game_match import fair_yes, load, fresh
                    games = games if "games" in locals() else (load() if fresh(now) else [])
                    fair = fair_yes(slug, games)
                    ok = fair is not None and fair - ask >= P["book_edge"]
                elif P.get("maker"):
                    ok = False                                    # makers post resting bids in step 3, never take
                elif P.get("line_chase"):
                    from .game_match import line_move, load, fresh
                    games = games if "games" in locals() else (load() if fresh(now) else [])
                    lm = line_move(slug, games)
                    pm_base = short_base(hist, now, 0.2, 0.6)       # Polymarket ~12-36 min ago, the book pull spacing (15 min)
                    ok = lm is not None and lm >= P["line_chase"] and pm_base is not None and mid - pm_base < 0.01
                elif P.get("tipoff"):
                    from .game_match import fair_yes, start_of, load, fresh
                    games = games if "games" in locals() else (load() if fresh(now) else [])
                    st_ = start_of(slug, games)
                    try:
                        mins = (datetime.fromisoformat(st_.replace("Z", "+00:00")) - now).total_seconds() / 60 if st_ else None
                    except ValueError:
                        mins = None
                    fair = fair_yes(slug, games)
                    ok = (mins is not None and 0 < mins <= 90 and fair is not None and ask <= fair + 0.01
                          and short_signal(hist, now, mid, P["move"], 1.0, 1.5))
                else:
                    ok = short_signal(hist, now, mid, P["move"], *P["window"]) if P.get("window") else signal(hist, now, mid, P["move"])
                if not (max(P["pmin"], REAL_PMIN) <= ask <= min(P["pmax"], REAL_PMAX)) or not ok:
                    continue
                side, price = "YES", ask
            if not (0.02 < price < 0.98):
                continue
            qty = int(REAL_STAKE // price)                       # whole shares, $3 max, like the real bot
            stake = round(qty * price, 2)
            if qty < 1 or stake + taker_fee(price, qty) > b["cash"]:
                continue
            b["cash"] -= round(stake + taker_fee(price, qty), 4)     # taker fee on the buy
            b["bets"][slug] = {"t": stamp, "title": title, "side": side, "entry": price, "price": price,
                               "stake": stake, "shares": qty}
            b["trades"] += 1
            w = P.get("window")
            base = short_base(hist, now, *w) if w else _base(hist, now)
            ago = f"{w[0]}-{w[1]}h" if w else "12-24h"
            log(f"BET ${stake:.2f} on {side} at {price:.0%}: {title}" + (f" (moved {mid - base:+.0%} vs ~{ago} ago)" if base is not None else ""), value)
        b["value"] = round(b["cash"] + sum(x["shares"] * x["price"] for x in b["bets"].values())
                           + sum(o["limit"] * o["qty"] for o in b.get("orders", {}).values()), 2)
        if not b["history"] or b["history"][-1]["value"] != b["value"] or \
                now - datetime.fromisoformat(b["history"][-1]["t"]) >= timedelta(minutes=30):
            b["history"].append({"t": stamp, "value": b["value"]})
        b["history"], b["log"] = b["history"][-2000:], b["log"][-300:]
        peak, dd = b.get("start_value", START), 0.0
        for h in b["history"]:
            peak = max(peak, h["value"]); dd = min(dd, h["value"] / peak - 1)
        b["worst_drop"] = round(dd, 4)
        b["holding_text"] = [f"{x['side']} @ {x['price']:.0%}: {x['title']}" for x in b["bets"].values()]
    if save:
        DIR.mkdir(parents=True, exist_ok=True)
        (DIR / "books.json").write_text(json.dumps(books, indent=1))
    return books


def reset_to_real(real_state, prices, now, books=None, save=True, only=None):
    """Dec 19 2:45 PM ET (Connor): start every ghost from the real account's exact cash and positions, so the
    only difference between them is the signal each one trades. Old books are archived by the caller."""
    stamp = now.isoformat(timespec="seconds")
    cash = float(real_state["breakdown"]["cash"])
    held = {}
    for slug, x in real_state.get("bets", {}).items():
        last = (prices.get(slug) or [[None, x["cost"] / x["qty"]]])[-1][1]
        held[slug] = {"t": x.get("t", stamp), "title": x.get("title", slug), "side": "YES", "entry": round(x["cost"] / x["qty"], 4),
                      "price": last, "stake": x["cost"], "shares": x["qty"], "inherited": True}
    out = dict(books or {}) if only else {}
    for name in (only or PROFILES):
        v = round(cash + sum(h["shares"] * h["price"] for h in held.values()), 2)
        out[name] = {"started": stamp, "start_value": v, "cash": cash, "bets": json.loads(json.dumps(held)),
                     "log": [{"t": stamp, "value": v, "why": f"RESET to the real account: ${cash:.2f} cash + {len(held)} real positions"}],
                     "history": [{"t": stamp, "value": v}], "trades": 0, "value": v, "ghost": True, "venue": "Polymarket US"}
    if "pm_momentum" in out and not only:
      out["pm_momentum"]["eliminated"] = {"t": stamp, "why": "duplicate of Momentum MAX once both use the real bot's $3 sizing"}
    if save:
        DIR.mkdir(parents=True, exist_ok=True)
        (DIR / "books.json").write_text(json.dumps(out, indent=1))
    return out
