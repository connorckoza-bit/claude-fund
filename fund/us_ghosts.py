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


# ---------------------------------------------------------------------------------------------------------------
# Weather longshot ghost (Dec 20, Connor: "Sure make a ghost"). Research: backtests/PM_NONSPORTS_FINDINGS.md on branch
# claude/project-thread-b8bf2p. Buying 5-20c "Highest/Lowest temperature in <city>" buckets 24-48h before the scheduled
# end returned +35%/bet on history, but history only had last-trade prices and the edge is gone at last+3c. This ghost
# records REAL Polymarket US asks to find out whether the edge survives the actual spread.
# FAKE MONEY ONLY. It runs as its own step (python -m fund.us_ghosts weather) with a keyless client, which cannot place
# orders. It keeps its own file (weather.json) and is NOT in PROFILES or books.json, so the live bot can never mirror it.
import re
import time
from math import sqrt

WEATHER = {"ask_min": 0.05, "ask_max": 0.20, "max_spread": 0.02, "hours": (24, 48), "stake": 3.0,
           "requote_min": 20, "requote_far_min": 60, "max_quotes": 12, "max_settles": 10, "sleep": 1.2}
# Smoke test Dec 20: 41 quick quotes got Polymarket's rate limit (1015). The live bot runs just before this on the same
# server, so stay small: 12 quotes a run at 1.2s, and buckets far from the 5-20c band are re-quoted hourly, not every 20 min.
WEATHER_TITLE = re.compile(r"^\s*(highest|lowest) temperature in ", re.I)
# Check-in bar (coordinator note, Dec 20): real-ask results still +3%/bet or better, with enough bets to mean something.
GOOD_RET, GOOD_BETS, GOOD_DAYS = 0.03, 100, 30


def _w_load():
    try:
        return json.loads((DIR / "weather.json").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _iso(s):
    return datetime.fromisoformat(str(s).replace("Z", "+00:00"))


def _num(a):
    if a is None:
        return None
    if isinstance(a, dict):
        a = a.get("value", a.get("amount"))
    try:
        return float(a)
    except (TypeError, ValueError):
        return None


def bucket_label(slug):
    """tc-temp-nychigh-2026-12-20-gte44lt45f -> '44-45F'; ...-lt44f -> 'under 44F'; ...-gte52f -> '52F or more'."""
    tail = re.sub(r"^.*-\d{4}-\d{2}-\d{2}-", "", slug or "")
    m = re.fullmatch(r"gte(-?\d+)lt(-?\d+)([fc])", tail, re.I)
    if m:
        return f"{m[1]}-{m[2]}{m[3].upper()}"
    m = re.fullmatch(r"(lt|gte)(-?\d+)([fc])", tail, re.I)
    if m:
        return f"under {m[2]}{m[3].upper()}" if m[1].lower() == "lt" else f"{m[2]}{m[3].upper()} or more"
    return tail or slug


def weather_events(client, now):
    """Temperature events whose scheduled end is 24-48h away: [(event, markets)]."""
    lo, hi = WEATHER["hours"]
    q = {"active": True, "closed": False, "limit": 100,
         "endDateMin": (now + timedelta(hours=lo)).strftime("%Y-%m-%dT%H:%M:%SZ"),
         "endDateMax": (now + timedelta(hours=hi)).strftime("%Y-%m-%dT%H:%M:%SZ")}
    out = []
    for extra in ({"categories": ["climate"]}, {}):          # category filter first; fall back to a full scan
        seen = set()
        for off in range(0, 1000, 100):
            page = (client.events.list({**q, **extra, "offset": off}) or {}).get("events") or []
            for e in page:
                if e.get("slug") not in seen and WEATHER_TITLE.search(e.get("title") or ""):
                    seen.add(e.get("slug")); out.append(e)
            if len(page) < 100:
                break
        if out:
            break
    return out


def weather_step(client, now=None, state=None, save=True, sleep=time.sleep):
    now = now or datetime.now(timezone.utc)
    stamp = now.isoformat(timespec="seconds")
    W = state if state is not None else _w_load()
    W.setdefault("started", stamp)
    W["rules"] = {**WEATHER, "note": "fake money; buy YES at the real ask, hold to settlement, taker fee on the buy"}
    for k in ("bets", "seen"):
        W.setdefault(k, {})
    W.setdefault("log", []); W.setdefault("quotes", {"in_band": 0, "in_band_tight": 0, "calls": 0, "errors": 0})
    log = lambda why: W["log"].append({"t": stamp, "why": why}) or print("weather:", why)

    # 1) settle bets whose scheduled end has passed
    n = 0
    for slug, b in W["bets"].items():
        if b["status"] != "open" or now < _iso(b.get("market_end") or b["end"]) + timedelta(hours=2) or n >= WEATHER["max_settles"]:
            continue
        n += 1
        val = None
        try:
            val = _num((client.markets.settlement(slug) or {}).get("settlement"))
        except Exception as e:  # noqa: BLE001  (not settled yet, or endpoint refused): try again next run
            b["settle_error"] = str(e)[:100]
        # Smoke test Dec 20: /settlement returns 1 or 0 for settled temperature buckets.
        if val is not None and val < 0.5:          # make sure a 0 really is settled: a live book means it is not
            try:
                bb = (client.markets.bbo(slug) or {}).get("marketData", {})
                if (_num(bb.get("bestBid")) or 0) > 0.02:
                    val = None
            except Exception:  # noqa: BLE001
                pass
            sleep(WEATHER["sleep"])
        if val is None:
            if now > _iso(b["end"]) + timedelta(days=7):
                b["status"] = "unresolved"; log(f"UNRESOLVED after 7 days (left out of results): {b['title']}")
            continue
        b["payout"] = round(b["qty"] * val, 4)
        b["pnl"] = round(b["payout"] - b["cost"], 4)
        b["ret"] = round(b["pnl"] / b["cost"], 4)
        b["status"], b["settled_t"], b["settlement"] = ("won" if val >= 0.5 else "lost"), stamp, val
        log(f"{b['status'].upper()}: {b['title']} bought @ {b['ask']:.2f}, {b['ret']:+.0%}")

    # 2) find buckets 24-48h from their scheduled end and quote them (fewest-recent quotes first, capped per run)
    try:
        events = weather_events(client, now)
    except Exception as e:  # noqa: BLE001
        events = []; log(f"event scan failed: {str(e)[:120]}")
    cands = []
    for e in events:
        end = e.get("endDate")
        if not end:
            continue
        hrs = (_iso(end) - now).total_seconds() / 3600
        if not (WEATHER["hours"][0] <= hrs <= WEATHER["hours"][1]):
            continue
        for m in e.get("markets") or []:
            slug = m.get("slug")
            if not slug or m.get("closed") or slug in W["bets"]:
                continue
            sn = W["seen"].get(slug, {})
            last, la = sn.get("last"), sn.get("ask")
            far = la is not None and not (WEATHER["ask_min"] - 0.03 <= la <= WEATHER["ask_max"] + 0.05)
            if last and now - _iso(last) < timedelta(minutes=WEATHER["requote_far_min" if far else "requote_min"]):
                continue
            cands.append((last or "", slug, e, end, hrs, bucket_label(slug), m.get("endDate")))
    cands.sort(key=lambda c: c[0])
    for _, slug, e, end, hrs, label, mend in cands[:WEATHER["max_quotes"]]:
        sleep(WEATHER["sleep"])                                # stay well under Polymarket's rate limit
        W["quotes"]["calls"] += 1
        try:
            bb = (client.markets.bbo(slug) or {}).get("marketData", {})
        except Exception as ex:  # noqa: BLE001
            W["quotes"]["errors"] += 1
            if "1015" in str(ex) or "rate limit" in str(ex).lower():
                log("rate limited; stopping quotes for this run"); break
            continue
        bid, ask = _num(bb.get("bestBid")), _num(bb.get("bestAsk"))
        s = W["seen"].setdefault(slug, {"event": e.get("slug"), "title": f"{e.get('title')}: {label}", "end": end,
                                        "n": 0, "in_band": 0, "tight": 0})
        s["last"], s["n"] = stamp, s["n"] + 1
        s["bid"], s["ask"] = bid, ask
        if ask is None or not (WEATHER["ask_min"] <= ask <= WEATHER["ask_max"]):
            continue
        spread = round(ask - bid, 4) if bid is not None else None
        s["in_band"] += 1; W["quotes"]["in_band"] += 1
        if spread is None or spread > WEATHER["max_spread"] + 1e-9:
            s["wide"] = spread
            continue
        s["tight"] += 1; W["quotes"]["in_band_tight"] += 1
        qty = int(WEATHER["stake"] / ask + 1e-9)          # 3.0 // 0.1 is 29 in floats
        fee = taker_fee(ask, qty)
        W["bets"][slug] = {"t": stamp, "title": s["title"], "event": e.get("slug"), "end": end, "market_end": mend,
                           "hours_left": round(hrs, 1),
                           "ask": ask, "bid": bid, "spread": spread, "ask_depth": bb.get("askDepth"),
                           "bid_depth": bb.get("bidDepth"), "qty": qty, "fee": fee,
                           "cost": round(qty * ask + fee, 4), "status": "open"}
        log(f"FAKE BUY {qty} YES @ {ask:.2f} (bid {bid:.2f}, {hrs:.0f}h left): {s['title']}")

    # 3) forget quotes for markets that ended 3+ days ago (bets are kept forever)
    W["seen"] = {k: v for k, v in W["seen"].items() if now - _iso(v["end"]) < timedelta(days=3)}
    W["log"] = W["log"][-500:]
    W["summary"] = weather_summary(W, now)
    if save:
        DIR.mkdir(parents=True, exist_ok=True)
        (DIR / "weather.json").write_text(json.dumps(W, indent=1))
        (DIR / "WEATHER.md").write_text(weather_report(W))
    return W


def weather_summary(W, now=None):
    done = [b for b in W["bets"].values() if b["status"] in ("won", "lost")]
    by_day = {}
    for b in done:
        by_day.setdefault(b["event"], []).append(b["ret"])
    avgs = [sum(v) / len(v) for v in by_day.values()]
    k = len(avgs)
    mean = sum(avgs) / k if k else 0.0
    sd = sqrt(sum((a - mean) ** 2 for a in avgs) / (k - 1)) if k > 1 else 0.0
    cost = sum(b["cost"] for b in done)
    pnl = sum(b["pnl"] for b in done)
    avg = sum(b["ret"] for b in done) / len(done) if done else 0.0
    q = W.get("quotes", {})
    s = {"t": (now or datetime.now(timezone.utc)).isoformat(timespec="seconds"), "settled": len(done),
         "won": sum(b["status"] == "won" for b in done), "open": sum(b["status"] == "open" for b in W["bets"].values()),
         "city_days": k, "avg_ret_per_bet": round(avg, 4), "staked": round(cost, 2), "pnl": round(pnl, 2),
         "roi": round(pnl / cost, 4) if cost else 0.0, "t_stat": round(mean / (sd / sqrt(k)), 2) if k > 1 and sd else None,
         "avg_spread": round(sum(b["spread"] for b in W["bets"].values()) / len(W["bets"]), 4) if W["bets"] else None,
         "tight_share": round(q.get("in_band_tight", 0) / q["in_band"], 3) if q.get("in_band") else None}
    s["going_well"] = bool(avg >= GOOD_RET and len(done) >= GOOD_BETS and k >= GOOD_DAYS)
    return s


def weather_report(W):
    s = W["summary"]
    rows = sorted(W["bets"].values(), key=lambda b: b["t"], reverse=True)[:40]
    lines = ["# Weather longshot ghost (fake money)", "",
             f"Updated {s['t']}. Started {W.get('started')}. Rules: buy YES on Polymarket US \"Highest/Lowest temperature\" "
             f"buckets 24-48h before the scheduled end when the real ask is 5-20c and the spread is 2c or less; "
             f"${WEATHER['stake']:.0f} per bet, taker fee on the buy, hold to settlement.", "",
             f"- Settled bets: {s['settled']} ({s['won']} won) over {s['city_days']} city-days; open: {s['open']}",
             f"- Average return per bet: {s['avg_ret_per_bet']:+.1%}; P&L ${s['pnl']:+.2f} on ${s['staked']:.2f} staked "
             f"({s['roi']:+.1%}); t-stat by city-day: {s['t_stat']}",
             f"- Average spread paid: {s['avg_spread']}; share of 5-20c quotes with a spread of 2c or less: {s['tight_share']}",
             f"- Going well (avg +{GOOD_RET:.0%}/bet or better, {GOOD_BETS}+ settled bets, {GOOD_DAYS}+ city-days): "
             f"{'YES' if s['going_well'] else 'not yet'}", "",
             "| Bought (UTC) | Market | Ask | Bid | Spread | Hours left | Result | Return |", "|---|---|---|---|---|---|---|---|"]
    for b in rows:
        lines.append(f"| {b['t'][:16]} | {b['title']} | {b['ask']:.2f} | {b['bid']:.2f} | {b['spread']:.2f} | "
                     f"{b['hours_left']} | {b['status']} | {'' if 'ret' not in b else format(b['ret'], '+.0%')} |")
    return "\n".join(lines) + "\n"


def _weather_main():
    from polymarket_us import PolymarketUS
    client = PolymarketUS()          # no keys on purpose: this client cannot trade
    try:
        s = weather_step(client)["summary"]
        print("weather:", json.dumps(s))
    except Exception as e:  # noqa: BLE001
        print(f"weather ghost failed (ignored): {type(e).__name__}: {str(e)[:150]}")
    finally:
        client.close()
    return 0


if __name__ == "__main__":
    import sys
    if sys.argv[1:2] == ["weather"]:
        raise SystemExit(_weather_main())
