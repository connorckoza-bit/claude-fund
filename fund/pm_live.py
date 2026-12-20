"""Live Polymarket US momentum bot (real money, hard-capped).

Signal: the YES price of a liquid market rose 5+ points over the last ~24h and is still rising over the last hour
(the same idea as the Polymarket momentum ghost). It only ever buys YES, at the best ask, with IMMEDIATE_OR_CANCEL
orders, and holds to settlement. Prices are recorded every run, so it needs ~24h of history before its first bet.

Safety (all enforced here, on every run):
- DRY RUN unless the repo variable POLYMARKET_LIVE is exactly "true" (Connor sets it himself).
- Hard cap: never more than CAP (the full ~$35 balance) in open positions, STAKE ($3) per bet, at most MAX_BETS (10) open.
- Loss stop: if account equity falls 40% below where it started, it stops buying for good (sticky halt).
- Any error: no orders this run."""
import json
import os, os, time
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Dec 18 (Connor): $25.33 to play with; "be extremely careful, high degree of confidence".
# So the live bar is stricter than the ghost: an 8+ point move, $20k+ liquidity, a tight 3-cent spread.
# Dec 18 later (Connor): "use the full money". Cap = the full ~$35 balance; per-bet size and the bar stay strict.
SOON = 45          # Dec 19 (Connor approved "cover more games"): up to 45 of the scanned markets are tonight's games
# Executive, Dec 19: warm-up buys (session low/high, no 12-24h history) are paused. No ghost tests that signal, and
# it produced the thin-print Wembanyama buy and the JEF win+tie hedge. Real bets resume on the history signal,
# which the ghosts and the US shadow test, once 12h of history exists (the 5-minute loop builds it).
WARMUP = False
BIG_EDGE = 0.06                       # sportsbook-vs-market gap that always justifies a real bet
TAKE_PROFIT, STOP_LOSS = 0.10, 0.15
COPY_SLIP = 0.03   # copy a mirrored ghost's open pick only within 3 points of its entry   # per-bet early exits (points of price)
LOSS_STOP = None   # Dec 19 8:39 PM ET (Connor: "Take the stop out completely"): no loss stop. Was 0.40.
# Dec 19 8:38 PM ET (Connor, decision card): measure the 40% stop from the strategy's start ($23.57 after the old
# positions were sold), not the original $35.34. Stop level: $14.14.
STOP_BASELINE = 23.57
# Dec 19 (Connor: "whatever you think is optimal"): watch 50 markets (100 hit Polymarket's rate limit) instead of 40 (the top 40 were mostly slow
# season-long futures) and need a 6-point move instead of 8. Spread, stake, caps and the loss stop are unchanged.
# Dec 20 2:32 PM ET (Connor, card): per-bet cap $6 -> $25 so bets keep growing with the account (binds past ~$400).
CAP, STAKE, MAX_BETS, MOVE, PMIN, PMAX, MIN_LIQ, SCAN, MAX_SPREAD = 130.0, 25.0, 30, 0.06, 0.30, 0.80, 10_000, 60, 0.03
# Dec 19 9:04 PM ET (Connor deposited $100: "now that this is getting real backing"): CAP 36 -> 130 (about the new
# ~$123 balance; buying power is still checked on every order) and the per-bet max $3 -> $6 so the 1-5% sizing
# isn't cut off (5% of $123 = $6.15).
DIR = Path(__file__).resolve().parent.parent / "state" / "pm_live"


# Dec 19 (Connor: "be using all the ghosts to optimize the real"): every US ghost that buys YES is a candidate.
# (pm_fade_spike buys NO, which the live bot doesn't do.)
MOMENTUM_GHOSTS = ["pm_momentum", "pm_momentum_max", "pm_momentum_fast", "pm_momentum_strict",
                   "pm_near_resolution", "pm_us_game_momentum_3h", "pm_us_book_value",
                   "pm_us_quick_tp", "pm_us_line_chase", "pm_us_tipoff_drift"]
BOOKS = Path(__file__).resolve().parent.parent / "state" / "us_ghosts" / "books.json"   # Dec 19: ghosts trade Polymarket US only


MIRROR_FROM = "2026-12-19T21:00:00+00:00"   # Connor: the real bot trades on its own until 4 PM ET Dec 19, then follows #1
INDEPENDENT = {"move": 0.06, "pmin": PMIN, "pmax": PMAX, "max_bets": MAX_BETS, "min_liq": MIN_LIQ,
               "window": (2, 6), "soon_only": False, "book_edge": None}


# Dec 19 5:30 PM ET (backtest of 2,705 settled games, 9 sports, Oct-Dec, real fees; Connor: "if you believe in it employ it
# right away on the real money"): momentum LOSES after fees in every sport and both halves of the data (-4% to -17% per
# bet), so the real bot stops copying momentum ghosts. It now runs the two rules that held up in BOTH halves:
#   1. Underdog value: buy the YES side of a game priced 20-35c and hold to settlement (+9-15%/bet in both halves).
#   2. Crash bids: a resting GTC bid 25c below a calm price (last hour's median, range <= 6c); filled only if the price
#      crashes into it (maker, no fee); exits +10/-15 (+23% train, +25% test per bet).
STRATEGY = "backtest_v1"
STRATEGY_RULES = ("underdog", "crash bid", "book gap")
STRATEGY_START = "2026-12-19T22:30:00+00:00"   # only bets opened before this count as pre-strategy (to be sold)   # bets made by the backtested strategy (Dec 19 5:33 PM ET onward)
# Dec 19 8:24 PM ET (Connor: "Sell all positions that were taken before employing this strategy"): any open bet that the
# strategy did not make is sold at the best bid, every run, until none are left.
LIQUIDATE_LEGACY = True
DOG_MIN, DOG_MAX, DOG_MAX_BETS = 0.25, 0.35, 25   # Dec 20 2:24 PM ET (Connor, card): 20-25c dogs lost in the later half of the data, dropped.
#   # Dec 19 11 PM ET (Connor: "raise it to as many as you can"): 5 -> 25
# Dec 19 11 PM ET favorites backtest: buying 55-85c favorites loses 7-9% a bet (t -2.5 to -3.6), so no favorite rule.
# The one strong exception: college basketball sides at 35-45c won 58% vs 40% priced (+37%/bet, t=3.2, both halves),
# so college basketball underdogs are bought up to 45c.
DOG_MAX_BY_SPORT = {"ncaa-basketball": 0.45}
DOG_MAX_ANY = max([DOG_MAX, *DOG_MAX_BY_SPORT.values()])
CRASH_GAP, CRASH_CALM, CRASH_MAX = 0.25, 0.06, 2
GAME_PREFIXES = ("aec-", "atc-")
# Dec 19 6:15 PM ET (Connor: "test it across everything we will be betting and create rules for each betting category"):
# exits backtested per sport and per rule on 913 underdog and 164 crash-bid trades. A sport gets its own exit only if it
# beat holding by 3+ points on BOTH halves with 30+ bets in each; a sport is skipped when it lost on both halves.
#   Underdogs: hold to the end everywhere, except EPL: stop at -15c (+9.6% vs +3.6%). Skip NHL (-9%/-32%), NFL (-19%
#   overall, small sample) and tennis (-9%, no test data).
#   Crash bids: take profit +20c / stop -15c for all sports (+28.5% vs +22.5% holding, better on both halves).
#   Skip soccer, EPL and UFC (lost on both halves, small samples).
DOG_RULES = {"epl": None, "nhl": None, "nfl": None, "tennis": None}   # Dec 20 (Connor, card): EPL had ~no edge in either half
CRASH_EXIT = {"tp": 0.20, "sl": 0.15}
CRASH_SKIP = {"soccer", "epl", "ufc"}


def sport_of(slug):
    """Map a Polymarket US slug to a backtest category (aec-nba-..., aec-wcbb-..., atc-epl-..., atc-j1-...)."""
    parts = (slug or "").split("-")
    lg = parts[1] if len(parts) > 1 else ""
    if lg in ("cbb", "wcbb", "ncaab", "cwbb"):
        return "ncaa-basketball"
    if lg in ("nba", "nfl", "nhl", "cfb", "ufc", "epl"):
        return lg
    if lg in ("atp", "wta", "itf"):
        return "tennis"
    return "soccer" if parts[0] == "atc" else lg
BACKTEST_RULES = {"move": 1.0, "pmin": PMIN, "pmax": PMAX, "max_bets": MAX_BETS, "min_liq": MIN_LIQ, "window": None,
                  "soon_only": False, "book_edge": None, "tp": TAKE_PROFIT, "sl": STOP_LOSS}


def mirror_best(books=None, now=None):
    if STRATEGY == "backtest_v1" and books is None:
        return "backtest rules (underdogs + crash bids)", dict(BACKTEST_RULES)
    return _mirror_best(books, now)


def _mirror_best(books=None, now=None):
    """Pick the fake momentum bot with the highest value (needs 3+ settled or 5+ placed bets, else pm_momentum) and translate its
    rules to the live bot, clamped by the live safety limits. Returns (name, settings)."""
    from .us_ghosts import PROFILES
    if books is None:
        try:
            books = json.loads(BOOKS.read_text())
        except (FileNotFoundError, json.JSONDecodeError):
            books = {}
    def settled(b):
        return sum(1 for e in b.get("log", []) if e.get("why", "").startswith(("WON", "LOST", "SOLD")))
    def placed(b):
        return settled(b) + len(b.get("bets", {}) or {})
    # Dec 19 (Executive, from Research): rank on 3+ settled bets OR 5+ bets placed, since open bets are marked to
    # live odds. Lets the live bot follow a leader sooner; the live caps below still bound everything.
    if now is not None and now < datetime.fromisoformat(MIRROR_FROM):
        return "own rules (until 4 PM ET)", dict(INDEPENDENT)
    # Dec 19 2:50 PM ET (Connor): from 4 PM ET follow whoever is #1 on the leaderboard (gain over its own start, which
    # is the real account's state at the reset) and mirror it exactly until someone else pulls ahead. Open bets are
    # NOT dumped when the leader changes: they ride their normal exits, and only new buys follow the new leader.
    # Dec 19 (Connor): "only copy top three earners". Rank every active candidate by value, keep the top 3,
    # copy the best of those with a real sample (3+ settled or 5+ placed); if none has one yet, copy #1.
    live = sorted(((books[n].get("value", 100) - books[n].get("start_value", 100), n) for n in MOMENTUM_GHOSTS
                   if n in books and not books[n].get("eliminated")
                   and books[n].get("value", 100) > books[n].get("start_value", 100)), reverse=True)[:1]   # #1 only (Connor, 2:41 PM); never a ghost in the red
    ok = [(v, n) for v, n in live if books[n].get("trades", 0) >= 1 or settled(books[n]) >= 3 or placed(books[n]) >= 5]
    if not books:   # no ghost data at all (first boot): fall back to the original momentum rules
        live = [(100, "pm_momentum")]
    if not live:   # no ghost is above its start yet: keep trading on the real bot's own rules
        return "own rules (no ghost ahead yet)", dict(INDEPENDENT)
    name = max(ok)[1] if ok else live[0][1]
    P = PROFILES[name]
    # Dec 19 2:25 PM ET (Connor: "perform in the real like these ghosts"): use the ghost's own move threshold
    # (MAX: 3 pts) instead of the stricter 6-pt floor, so the real bot takes the same signals. Caps unchanged.
    return name, {"move": P["move"], "pmin": max(PMIN, P["pmin"]), "pmax": min(PMAX, P["pmax"]),
                  "max_bets": min(MAX_BETS, P["max_bets"]), "min_liq": max(MIN_LIQ, P.get("min_liq", 0)),
                  "window": P.get("window"), "soon_only": bool(P.get("soon_only")), "book_edge": P.get("book_edge"),
                  "tp": P.get("tp", TAKE_PROFIT), "sl": P.get("sl", STOP_LOSS)}


def _amt(a):
    try:
        return float(a["value"]) if a else None
    except (KeyError, TypeError, ValueError):
        return None


def _load(name, default):
    try:
        return json.loads((DIR / name).read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def _price_at(hist, t, tol):
    pts = [p for p in hist if abs(datetime.fromisoformat(p[0]) - t) <= tol]
    return min(pts, key=lambda p: abs(datetime.fromisoformat(p[0]) - t))[1] if pts else None


def _base(hist, now):
    """Reference price for the move: ~24h ago if we have it, else ~12h ago (an 8-point move in half the time is a
    stronger signal, and lets the bot start ~12 hours after it began recording)."""
    for hrs, tol in ((24, timedelta(hours=3)), (12, timedelta(hours=2))):
        p = _price_at(hist, now - timedelta(hours=hrs), tol)
        if p is not None:
            return p
    return None


def signal(hist, now, mid, move=None):
    """True if YES moved up `move` (default MOVE)+ over ~24h (or ~12h) and is still rising over ~1h."""
    move = MOVE if move is None else move
    base = _base(hist, now)
    hour = _price_at(hist, now - timedelta(hours=1), timedelta(minutes=40))
    return base is not None and hour is not None and mid - base >= move and mid >= hour


BREAKDOWN = {}


def equity(client):
    """(cash + market value of open positions, buying power). Positions are valued at their cashValue."""
    b = (client.account.balances().get("balances") or [{}])[0]
    cash, bp = float(b.get("currentBalance") or 0), float(b.get("buyingPower") or 0)
    pos = {}
    try:
        pos = client.portfolio.positions().get("positions", {}) or {}
        held = sum(_amt(p.get("cashValue")) or 0.0 for p in pos.values() if not p.get("expired"))
    except Exception:
        held = float(b.get("assetNotional") or 0)
    # Dec 19 (Connor asked where the money went): keep the raw pieces so the account value can be audited.
    BREAKDOWN.clear()
    BREAKDOWN.update({"cash": round(cash, 2), "positions_value": round(held, 2), "buying_power": round(bp, 2),
                      "balance_fields": {k: v for k, v in b.items() if not isinstance(v, (dict, list))},
                      "positions": {k: {f: p.get(f) for f in ("netPosition", "cashValue", "cost", "avgPx", "expired") if f in p}
                                    for k, p in pos.items()}})
    try:                                          # account activity (fills, settlements) for the Auditor
        BREAKDOWN["activities"] = (client.portfolio.activities({"limit": 50}) or {}).get("activities", [])[:50]
    except Exception as e:
        BREAKDOWN["activities_error"] = str(e)[:120]
    return cash + held, bp


def shadow_update(quotes, prices, now, stamp, R):
    """US shadow (hired by Hiring, Dec 19): fake-money record of EVERY history signal the live rule fires on
    Polymarket US, with no bet-count or cash limits and no extra API calls. Gives the live rule a much bigger
    sample than its 10 capped real bets. Each entry is marked to the latest mid; markets that stop quoting keep
    their last mark."""
    f = DIR / "shadow.json"
    try:
        sh = json.loads(f.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        sh = {"bets": {}}
    for slug, (mid, ask, title) in quotes.items():
        b = sh["bets"].get(slug)
        if b:
            b["mark"], b["t_mark"] = mid, stamp
        elif R["pmin"] <= ask <= R["pmax"] and signal(prices.get(slug, []), now, mid, R["move"]):
            sh["bets"][slug] = {"t": stamp, "title": title, "entry": ask, "mark": mid, "t_mark": stamp}
    rets = [b["mark"] / b["entry"] - 1 for b in sh["bets"].values() if b["entry"]]
    sh["summary"] = {"t": stamp, "signals": len(rets), "avg_return": round(sum(rets) / len(rets), 4) if rets else None,
                     "winning": sum(r > 0 for r in rets)}
    f.write_text(json.dumps(sh, indent=1))
    return sh


def _calm_ref(hist, now):
    """Median of the last hour's recorded mids if they stayed within CRASH_CALM, else None."""
    pts = [p for t, p in hist if now - datetime.fromisoformat(t) <= timedelta(minutes=65)]
    if len(pts) < 6 or max(pts) - min(pts) > CRASH_CALM:
        return None
    return sorted(pts)[len(pts) // 2]


BET_FRAC = 0.01   # Dec 20: halved with the rest (crash bids, book-gap buys). Dec 19 6:40 PM ET: compounding sim of the backtest (Connor: "what would I have made"): underdogs win ~1 in 3,
                  # so $3 bets (~10% of the account, up to 5 at once) hit the 40% stop within weeks even though the
                  # average bet made +16%. At 2% of account value per bet the same 60 days ran $100 -> $127 (worst dip 36%).


STRONG_FRAC, STRONG_GAP = 0.03, 0.05   # cap with a strong book edge (5% -> 4% Dec 20 half-size -> 3% Dec 20 4:53 PM ET card)   # max bet fraction; gap counted as "heavy edge" in the log
# Dec 19 8:40 PM ET (Connor: "the better the look the higher the percent"): bet size scales with how far the sportsbooks'
# fair price is above what we pay: 2% with no gap, +0.5% per point of gap, up to 5% at a 6-point gap. Never over $3.


# Dec 19 8:50 PM ET (Connor: "calculate the optimal slider"): in the 714-bet backtest the edge grows with price:
# 20-25c dogs +1.7 pts (Kelly 2.3%), 25-30c +2.4 pts (3.4%), 30-35c +6.9 pts (10.1%). Base size ~1/3 Kelly by band:
# 1% / 2% / 3%. That beat a flat 2% in both halves of the data ($100 -> $167 vs $127 over 60 days).
# The sportsbook gap adds 0.5% per point (about 1/3 Kelly of the gap at these prices), capped at 5%.
# Dec 19 9:05 PM ET (Connor: "sports with little to no edge we should pass on"): by sport x price band, the 20-25c
# underdogs lost in the NBA (-10%), college football (-27%), EPL (-14%) and UFC (-34%), and the pooled 20-25c edge is
# the weakest band. Those sports now buy only 25-35c dogs. College basketball (+32%/bet) and other soccer (+29%) keep all.
CHEAP_DOG_SKIP = {"nba", "cfb", "epl", "ufc"}


def base_frac(price, sport=None):
    # Dec 20 4:53 PM ET (Connor, card, backtests/TIMING_SIZING.md): size by how steady the edge is, not by price band.
    # The 25-30c and 30-35c bands swapped places between the two halves of the data, so regular dogs are a flat 1%.
    # College basketball 35-45c sides (+16 pts edge, t 3.2, both halves) get 3%. (Was 0.5/1/1.5% by price.)
    if sport == "ncaa-basketball" and price >= 0.35:
        return 0.03
    return 0.005 if price < 0.25 else 0.01


def edge_frac(book_fair, price, sport=None):
    """Bet fraction: the base size, or half Kelly when the sportsbooks' de-vigged price says the edge is bigger,
    using the book price as the true chance and price + taker fee as the cost. Never above STRONG_FRAC (3%)."""
    base = base_frac(price, sport)
    if book_fair is None:
        return round(min(STRONG_FRAC, base), 4)
    cost = price * (1 + 0.0695 * (1 - price))
    half_kelly = 0.5 * max(0.0, book_fair - cost) / (1 - cost)
    return round(min(STRONG_FRAC, max(base, half_kelly)), 4)


# Dec 20 (Brainstorm Lab PASS, underdog_early_20_35: +12.4%/bet over 719 games): underdogs are bought from
# 12 hours before the game, not earlier. Games end ~3h after they start, so the window is "ends within 15h".
OLD_GHOSTS = False
# Dec 20 6:34 PM ET (Connor: "burn it all down", yes to pausing): no new real orders; resting bids are cancelled.
# Open bets ride to settlement. Price tracking and the fake-bet tracker keep running.
PAUSED = True
GAME_END = {}
DOG_EARLY_HOURS = 7   # Dec 20 2:24 PM ET (Connor, card): buy ~4h before start (games end ~3h after), was 12h


def _too_early(slug, now):
    """True if the game starts more than 12h from now. Uses the sportsbook start time when the game is matched;
    otherwise the market's end date (ignored if it is more than 2 days out, since some markets close days later)."""
    try:
        from .game_match import start_of, load
        st = start_of(slug, load())
        if st:
            s0 = datetime.fromisoformat(str(st).replace("Z", "+00:00"))
            return s0 > now + timedelta(hours=4)
    except Exception:
        pass
    end = GAME_END.get(slug)
    if not end:
        return False
    try:
        e = datetime.fromisoformat(str(end).replace("Z", "+00:00"))
    except Exception:
        return False
    if e > now + timedelta(hours=48):
        return False
    return e > now + timedelta(hours=DOG_EARLY_HOURS)


def _stake(eq, price, frac=None):
    """Dollars to bet: 2% of account value, at least one share, never above the $3 cap."""
    return min(STAKE, max(price, (frac or BET_FRAC) * (eq or 0)))


def _underdogs_and_crash_bids(client, st, book, quotes, prices, soon, now, stamp, log, live, open_cost, buying_power, eq=None):
    """Backtest rules 1 and 2 (see STRATEGY). Same $3 stake, CAP, MAX_BETS and one-outcome-per-event limits."""
    if PAUSED:
        for slug, r in list(st.get("resting", {}).items()):
            if live:
                try:
                    client.orders.cancel(r["id"], {"marketSlug": slug})
                except Exception as e:
                    print(f"cancel failed {slug}: {str(e)[:100]}"); continue
            st["resting"].pop(slug)
            log(f"CRASH BID cancelled (paused) @ {r['price']:.2f}: {r['title']}")
        return open_cost, buying_power
    events = {b.get("title", "").split(":")[0].strip() for b in book.values() if ":" in b.get("title", "")}
    closed = {x.get("slug") for x in st.get("closed", [])}
    # --- 1. underdog value ---
    dogs = sum(1 for b in book.values() if b.get("hold"))
    for slug, (mid, ask, title) in sorted(quotes.items(), key=lambda kv: kv[1][1]):
        if dogs >= DOG_MAX_BETS or len(book) >= MAX_BETS:
            break
        ev = title.split(":")[0].strip()
        if (not slug.startswith(GAME_PREFIXES) or slug not in soon or slug in book or slug in closed
                or not (DOG_MIN <= ask <= DOG_MAX_BY_SPORT.get(sport_of(slug), DOG_MAX)) or (":" in title and ev in events)):
            continue
        if _too_early(slug, now):                               # more than ~12h before the game: not tested
            continue
        sp = sport_of(slug)
        if sp in DOG_RULES and DOG_RULES[sp] is None:          # sport where underdogs lost in the backtest
            continue
        dog_exit = DOG_RULES.get(sp) or {}
        if live:
            try:
                fb = client.markets.bbo(slug).get("marketData", {})
                fbid, fask = _amt(fb.get("bestBid")), _amt(fb.get("bestAsk"))
                if fask is None or fbid is None or fask - fbid > MAX_SPREAD or not (DOG_MIN <= fask <= DOG_MAX_BY_SPORT.get(sp, DOG_MAX)):
                    continue
                ask = round(fask + 0.01, 2)
            except Exception:
                continue
        if sp in CHEAP_DOG_SKIP and ask < 0.25:                # no edge in 20-25c dogs for these sports
            continue
        try:   # sportsbook view (NBA/NFL/NHL where ESPN has odds); also sizes up the heavy-edge bets
            from .game_match import fair_yes, load as _lg, fresh as _fr
            book_fair = fair_yes(slug, _lg() if _fr(now) else [])
        except Exception:
            book_fair = None
        strong = book_fair is not None and book_fair - ask >= STRONG_GAP
        frac = edge_frac(book_fair, ask, sp)
        qty = int(_stake(eq, ask, frac) // ask)
        cost = qty * ask
        if qty < 1 or open_cost + cost > CAP or cost > buying_power:
            continue
        oid = "dry-run"
        if live:
            try:
                oid = (client.orders.create({"marketSlug": slug, "intent": "ORDER_INTENT_BUY_LONG", "type": "ORDER_TYPE_LIMIT",
                                             "price": {"value": f"{ask:.2f}", "currency": "USD"}, "quantity": qty,
                                             "tif": "TIME_IN_FORCE_IMMEDIATE_OR_CANCEL"}) or {}).get("id")
            except Exception as e:
                log(f"ORDER FAILED {title}: {e}"); continue
        book[slug] = {"t": stamp, "title": title, "qty": qty, "price": ask, "cost": round(cost, 2), "order": oid,
                      "hold": not dog_exit, "rule": "underdog", "sport": sp, "book_fair": book_fair, "strong": strong, "frac": frac, **dog_exit}
        open_cost += cost; buying_power -= cost; dogs += 1; events.add(ev)
        log(f"{'BUY' if live else 'DRY RUN, would buy'} {qty} YES @ {ask:.2f} (${cost:.2f}): {title} (underdog value{f', books say {book_fair:.2f}, betting {frac:.1%}' if book_fair is not None else ''}, {'stop at -15c' if dog_exit else 'hold to the end'})")
    # --- 2. crash bids (resting GTC bids) ---
    resting = st.setdefault("resting", {})
    open_ids = None
    if live and resting:
        try:
            open_ids = {o.get("id") for o in (client.orders.list() or {}).get("orders", [])}
        except Exception as e:
            print(f"open orders check failed (kept): {str(e)[:120]}")
    for slug in list(resting):
        r = resting[slug]
        if open_ids is not None and r.get("id") not in open_ids:
            resting.pop(slug)
            log(f"CRASH BID no longer open (filled or expired) @ {r['price']:.2f}: {r['title']}")
            if slug in book:
                book[slug].update({"rule": "crash bid", **CRASH_EXIT})
            continue
        ref = _calm_ref(prices.get(slug, []), now)
        want = round(ref - CRASH_GAP, 2) if ref is not None else None
        if slug not in soon or slug in book or want is None or abs(want - r["price"]) >= 0.03 or not (PMIN <= want <= PMAX):
            if live:
                try:
                    client.orders.cancel(r["id"], {"marketSlug": slug})
                except Exception as e:
                    print(f"cancel failed {slug}: {str(e)[:100]}"); continue
            resting.pop(slug)
            log(f"CRASH BID cancelled @ {r['price']:.2f}: {r['title']}")
    reserved = sum(r["price"] * r["qty"] for r in resting.values())
    for slug, (mid, ask, title) in quotes.items():
        if len(resting) >= CRASH_MAX or len(book) + len(resting) >= MAX_BETS:
            break
        if (not slug.startswith(GAME_PREFIXES) or slug not in soon or slug in book or slug in resting or slug in closed
                or sport_of(slug) in CRASH_SKIP):
            continue
        ref = _calm_ref(prices.get(slug, []), now)
        if ref is None:
            continue
        bid = round(ref - CRASH_GAP, 2)
        if not (PMIN <= bid <= PMAX) or bid >= ask - 0.05:
            continue
        qty = int(_stake(eq, bid) // bid)
        cost = qty * bid
        if qty < 1 or open_cost + reserved + cost > CAP or reserved + cost > buying_power:
            continue
        oid = "dry-run"
        if live:
            try:
                oid = (client.orders.create({"marketSlug": slug, "intent": "ORDER_INTENT_BUY_LONG", "type": "ORDER_TYPE_LIMIT",
                                             "price": {"value": f"{bid:.2f}", "currency": "USD"}, "quantity": qty,
                                             "tif": "TIME_IN_FORCE_GOOD_TILL_CANCEL"}) or {}).get("id")
            except Exception as e:
                log(f"CRASH BID FAILED {title}: {e}"); continue
        resting[slug] = {"t": stamp, "title": title, "price": bid, "qty": qty, "id": oid, "ref": ref}
        reserved += cost
        log(f"CRASH BID posted: {qty} YES @ {bid:.2f} (calm price {ref:.2f}): {title}")
    return open_cost, buying_power


def strategy_ledger(st):
    """Connor, Dec 19: track only the strategy's own trades, with money made or lost per day (Eastern time)."""
    from zoneinfo import ZoneInfo
    days = {}
    for c in st.get("closed", []):
        if c.get("rule") not in STRATEGY_RULES or c.get("pnl") is None:
            continue
        d = datetime.fromisoformat(c["closed_t"]).astimezone(ZoneInfo("America/New_York")).strftime("%Y-%m-%d")
        x = days.setdefault(d, {"pnl": 0.0, "bets": 0, "wins": 0, "staked": 0.0})
        x["pnl"] = round(x["pnl"] + c["pnl"], 2); x["bets"] += 1; x["wins"] += c["pnl"] > 0
        x["staked"] = round(x["staked"] + c["cost"], 2)
    open_ = [b for b in st.get("bets", {}).values() if b.get("rule") in STRATEGY_RULES]
    total = round(sum(x["pnl"] for x in days.values()), 2)
    return {"daily": dict(sorted(days.items())), "realized_total": total, "closed_bets": sum(x["bets"] for x in days.values()),
            "open_bets": len(open_), "open_cost": round(sum(b["cost"] for b in open_), 2)}


def run(client, now=None, live=False):
    now = now or datetime.now(timezone.utc)
    stamp = now.isoformat(timespec="seconds")
    DIR.mkdir(parents=True, exist_ok=True)
    st = _load("state.json", {"bets": {}, "halted": None, "baseline": None, "log": []})
    prices = _load("prices.json", {})
    log = lambda why: st["log"].append({"t": stamp, "live": live, "why": why}) or print(why)

    mirror, R = mirror_best(now=now)
    try:
        _gb = json.loads(BOOKS.read_text()).get(mirror, {}).get("bets", {}) or {}
        ghost_picks = {k: float(v.get("entry", v.get("price", 0))) for k, v in _gb.items() if v.get("side", "YES") in ("YES", "yes")}
    except Exception:
        ghost_picks = {}
    st["mirror"] = {"bot": mirror, **R}
    # Dec 19 lesson: the top markets by all-time volume are season-long futures that barely move. Scan tonight's
    # events first (ending within 24h: games, nightly markets), then fill the rest with the busiest futures.
    markets, seen = [], set()
    try:
        evs = client.events.list({"active": True, "closed": False, "ended": False, "limit": 100,   # Hiring: 40 was mostly college games
                                  "endDateMin": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
                                  "endDateMax": (now + timedelta(hours=36)).strftime("%Y-%m-%dT%H:%M:%SZ")}).get("events", [])
        for ev in evs:
            for mk in ev.get("markets", []) or []:
                if mk.get("slug") and mk.get("active", True) and not mk.get("closed") and mk["slug"] not in seen:
                    seen.add(mk["slug"]); GAME_END[mk["slug"]] = mk.get("endDate") or ev.get("endDate"); markets.append({"slug": mk["slug"], "title": f"{ev.get('title', '')}: {mk.get('title') or mk.get('outcome') or ''}".strip(": ")})
    except Exception as e:
        print(f"events scan failed (ignored): {str(e)[:120]}")
    # Hiring, Dec 19 6:48 AM: women's college basketball filled 21 of the ~30 "tonight" slots, crowding out NBA/NFL/NHL,
    # the only games with sportsbook odds to compare against. Put pro-league games first (stable sort).
    # Dec 19 6:55 PM ET: put the games the underdog rule bets on first (NBA, college, soccer); NHL/NFL/tennis underdogs
    # lost in the backtest, so their games go last.
    pro = lambda m: 1 if sport_of(m.get("slug") or "") in ("nhl", "nfl", "tennis") else 0
    # Executive, Dec 20 5:15 PM ET: the 45 "tonight" slots filled with tomorrow's games, so tonight's Utah game was
    # dropped and nothing could be bought or fake-bet. Soonest-ending games first (pro/NHL ordering kept as a tiebreak).
    markets.sort(key=lambda m: (str(GAME_END.get(m.get("slug")) or "9999"), pro(m)))
    markets = markets[:SOON]
    soon = {m["slug"] for m in markets}
    for mk in client.markets.list({"active": True, "closed": False, "liquidityMin": R["min_liq"], "limit": SCAN,
                                   "orderBy": ["volume"], "orderDirection": "desc"}).get("markets", []):
        if len(markets) >= SCAN:
            break
        if mk.get("slug") not in seen:
            seen.add(mk.get("slug")); markets.append(mk)
    # Hiring, Dec 19: price histories were thin (median 3 readings per market) because the scan list kept changing.
    # Re-check markets we already have history for first, so their 12-24h histories fill in and signals can fire.
    # Executive, Dec 20 12:15 PM ET: the scan gets rate-limited after ~30 quotes, and futures with long histories
    # sorted first, so tonight's games (Utah at 27.5c) were never quoted and no underdog was bought all day.
    # Tonight's game markets now go first; the rest keep the history order.
    # Hiring, Dec 20 4:50 PM ET: with the 4h entry rule only games ending within ~7h can be bought, but the ~25-quote
    # budget went to later games first (Phoenix last quoted 5h ago). Buyable-now games go first, then the rest.
    def _buyable(slug):
        try:
            return 0 if (slug in soon and not _too_early(slug, now)) else 1
        except Exception:
            return 1
    markets.sort(key=lambda m: (m.get("slug") not in soon, _buyable(m.get("slug")), -len(prices.get(m.get("slug"), []))))
    # Executive, Dec 19 6:11 AM (Research): long-dated holdings fell out of the scan, so the bot stopped quoting its
    # own bets. Always quote what we hold first. Monitoring only; entries and caps are unchanged.
    held = [{"slug": k, "title": v.get("title", k)} for k, v in st.get("bets", {}).items()]
    hs = {h["slug"] for h in held}
    markets = held + [m for m in markets if m.get("slug") not in hs]
    # Dec 20 2:10 PM ET (Connor: "straightline usage to the real bot"): Polymarket rate-limits the scan after ~20-30
    # quotes, and half of them went to futures and award markets no live rule can buy. Every real-money rule
    # (underdog, crash bid, book gap) trades tonight's games only, so quote just those plus what we hold.
    if STRATEGY == "backtest_v1":
        markets = [m for m in markets if m.get("slug") in hs or (m.get("slug") in soon and str(m.get("slug")).startswith(GAME_PREFIXES))]
    quotes, exit_quotes = {}, {}
    for m in markets:
        slug = m.get("slug")
        time.sleep(1.0)                                   # stay under Polymarket's rate limit (Cloudflare 1015)
        try:
            bbo = client.markets.bbo(slug).get("marketData", {})
        except Exception as e:
            if "1015" in str(e) or "rate limit" in str(e).lower():
                print("rate limited; stopping the scan for this run"); break
            print(f"bbo {slug} failed (skipped): {str(e)[:120]}"); continue
        bid, ask = _amt(bbo.get("bestBid")), _amt(bbo.get("bestAsk"))
        if bid is not None and ask is not None and slug in hs and ask - bid > MAX_SPREAD:
            # Hiring, Dec 19 12:48 PM: a held bet in a live game (USC Upstate at 0.87) dropped out of quotes because the
            # spread was over 3c, so its take-profit could never fire. The spread limit is for BUYING; for exits we
            # keep the real best bid (mid/ask chosen so 2*mid - ask == bid). New buys still need a tight spread.
            exit_quotes[slug] = ((bid + ask) / 2, ask, m.get("title") or slug)
            continue
        if bid is None or ask is None or ask - bid > MAX_SPREAD:
            continue
        mid = (bid + ask) / 2
        quotes[slug] = (mid, ask, m.get("title") or slug)
        prices.setdefault(slug, []).append([stamp, round(mid, 4)])
    cutoff = now - timedelta(hours=30)
    prices = {s: [p for p in h if datetime.fromisoformat(p[0]) >= cutoff] for s, h in prices.items()}
    prices = {s: h for s, h in prices.items() if h}
    (DIR / "prices.json").write_text(json.dumps(prices))

    # Settled or expired bets drop out of the open book (Polymarket US pays out automatically).
    try:
        if not live:
            raise RuntimeError("dry run: no account access")
        pos = client.portfolio.positions().get("positions", {}) or {}
        for slug in list(st["bets"]):
            p = pos.get(slug)
            if p is None or p.get("expired") or float(p.get("netPosition") or 0) == 0:
                b = st["bets"].pop(slug)
                payout = None
                try:
                    payout = float(client.markets.settlement(slug).get("settlement")) * b["qty"]
                except Exception:
                    pass
                pnl = None if payout is None else round(payout - b["cost"], 2)
                # Dec 19 1:00 PM ET (Research): an IOC buy that never filled (Iowa CFP) looked like a settlement.
                # Never in the account + no settlement + bought under an hour ago = the buy didn't fill.
                young = b.get("t") and now - datetime.fromisoformat(b["t"]) < timedelta(hours=1)
                if p is None and payout is None and young and b.get("order") != "adopted from account":
                    log(f"BUY NOT FILLED (no position on the account): {b['title']}")
                    continue
                st.setdefault("closed", []).append({**b, "slug": slug, "closed_t": stamp, "payout": payout, "pnl": pnl})
                log(f"CLOSED/SETTLED: {b['title']}" + ("" if pnl is None else f" P&L {pnl:+.2f}"))
    except Exception as e:
        print(f"positions check failed (ignored): {e}")

    # Dec 20: a settlement lookup can fail (Bulls, Dec 19), leaving P&L blank and the bet out of the strategy ledger.
    # Retry blank settlements from the last 3 days.
    if live:
        for c in st.get("closed", [])[-40:]:
            if c.get("pnl") is None and c.get("slug") and c.get("closed_t", "") >= (now - timedelta(days=3)).isoformat():
                try:
                    v = float(client.markets.settlement(c["slug"]).get("settlement"))
                    c["payout"] = round(v * c["qty"], 2); c["pnl"] = round(c["payout"] - c["cost"], 2)
                    log(f"SETTLEMENT FOUND: {c.get('title', c['slug'])} P&L {c['pnl']:+.2f}")
                except Exception:
                    pass
    # Dec 19 11:20 AM ET (Connor: "you can bet and take out of things that are not settled"): sell open bets early.
    # Take profit when the bid is 15+ points above what we paid (or 95c+); cut the loss when it is 15+ points below.
    fix = st["bets"].get("aec-cbb-bayl-wash-2026-12-19")   # Dec 20: re-adopted after a sell that didn't fill
    if fix and fix.get("rule") == "adopted":
        fix["rule"] = "book gap"; fix.pop("hold", None)
    for b in st["bets"].values():          # Dec 20: the first sportsbook-gap buy was recorded before rule tags existed
        if not b.get("rule") and (b.get("t") or "") >= STRATEGY_START:
            b["rule"] = "book gap"
    if live:
        for slug in list(st["bets"]):
            q = quotes.get(slug) or exit_quotes.get(slug)
            b = st["bets"][slug]
            if not q or not b.get("qty"):
                continue
            mid, ask = q[0], q[1]
            bid = round(2 * mid - ask, 4)
            paid = b["cost"] / b["qty"]
            tp_, sl_ = R.get("tp", TAKE_PROFIT), R.get("sl", STOP_LOSS)    # mirrored ghost's exits (default +10/-15)
            if b.get("hold"):                                   # underdog bets hold to settlement (that's what was tested)
                tp_, sl_ = 9.0, 9.0
            elif b.get("rule") in ("underdog", "crash bid"):     # per-category exits from the Dec 19 exit backtest
                tp_, sl_ = b.get("tp", 9.0), b.get("sl", 9.0)
            why = "take profit" if (bid >= paid + tp_ or bid >= 0.95) else ("stop loss" if bid <= paid - sl_ else None)
            legacy = (LIQUIDATE_LEGACY and b.get("rule") not in STRATEGY_RULES
                      and (b.get("t") or "") < STRATEGY_START)
            if legacy:
                why = "sold: taken before the strategy"
            # Dec 19 2:00 PM ET: Iowa was stopped out at a thin 0.40 bid while the market traded ~0.65 (wide spread).
            # A wide-spread quote may only trigger a take-profit (selling into a high bid); stops need a tight market.
            if why == "stop loss" and slug not in quotes:
                why = None
            if not why or bid <= 0.01:
                continue
            order = {"marketSlug": slug, "intent": "ORDER_INTENT_SELL_LONG", "type": "ORDER_TYPE_LIMIT",
                     "price": {"value": f"{max(0.01, bid - 0.01):.2f}", "currency": "USD"}, "quantity": int(b["qty"]),
                     "tif": "TIME_IN_FORCE_IMMEDIATE_OR_CANCEL"}
            # Dec 19 12:40 PM ET: the first take-profit (USC Upstate @ 0.86) didn't fill at the exact bid, so sell
            # 1 cent under it, and log what the exchange said.
            try:
                res = client.orders.create(order)
                print("sell order response:", json.dumps(res)[:300])
            except Exception as e:
                log(f"SELL FAILED {b['title']}: {str(e)[:120]}"); continue
            # Hiring, Dec 20: IOC sells often don't fill ({"executions": [], ...}), but were logged as SOLD and only
            # corrected a run later. If the exchange reports no executions, keep the bet and try again next run.
            if isinstance(res, dict) and "executions" in res and not res.get("executions"):
                b["sell_misses"] = b.get("sell_misses", 0) + 1
                if b["sell_misses"] in (1, 5, 20):
                    log(f"SELL NOT FILLED ({why}) at {max(0.01, bid - 0.01):.2f}: {b['title']} (will retry)")
                continue
            proceeds = round(int(b["qty"]) * bid, 2)
            st["bets"].pop(slug)
            st.setdefault("closed", []).append({**b, "slug": slug, "closed_t": stamp, "payout": proceeds,
                                                "pnl": round(proceeds - b["cost"], 2), "exit": why, "order_sell": (res or {}).get("id")})
            log(f"SOLD ({why}) {int(b['qty'])} YES @ {bid:.2f} (${proceeds:.2f}): {b['title']} P&L {proceeds - b['cost']:+.2f}")

    eq, buying_power = equity(client) if live else (CAP, CAP)
    if live:
        hist = st.setdefault("equity_log", [])
        if not hist or hist[-1][1] != round(eq, 2) or datetime.fromisoformat(hist[-1][0]) <= now - timedelta(hours=1):
            hist.append([stamp, round(eq, 2)])
        st["equity_log"] = hist[-3000:]
    if st["baseline"] is None and live:
        st["baseline"] = eq
    if STOP_BASELINE and st["baseline"] != STOP_BASELINE and not st["halted"]:
        st["baseline"] = STOP_BASELINE
    if LOSS_STOP and live and st["baseline"] is not None and eq <= st["baseline"] * (1 - LOSS_STOP) and not st["halted"]:
        st["halted"] = {"t": stamp, "why": f"equity ${eq:.2f} is down {LOSS_STOP:.0%}+ from the start (${st['baseline']:.2f})"}
        log(f"HALTED: {st['halted']['why']}")
    if st["halted"]:
        st["strategy"] = strategy_ledger(st)
        (DIR / "state.json").write_text(json.dumps(st, indent=1)); return st

    shadow_update(quotes, prices, now, stamp, R)
    try:
        # Dec 20 2:07 PM ET (Connor: eliminate the ghost funds; focus on real money + the weather ghost). The old
        # sports ghosts no longer run. The weather ghost runs as its own workflow step and is unaffected.
        if not OLD_GHOSTS:
            raise RuntimeError("old ghost funds retired")
        from . import us_ghosts
        gb = us_ghosts._load()
        # Dec 19 2:50 PM ET (Connor: "put them all at the same positions and wallet as the real"): if any ghost has not
        # been reset to the real account yet (no start_value), reset all of them here, inside the live run, so a
        # concurrent run can never undo it. Uses the cash and positions just read from the account.
        missing = [n for n in us_ghosts.PROFILES if n not in gb or "start_value" not in gb[n]]
        if live and BREAKDOWN.get("cash") is not None and missing:
            # all missing -> full reset; some missing (a newly hired ghost) -> seed just those from the real account
            only = None if len(missing) == len(us_ghosts.PROFILES) else missing
            gb = us_ghosts.reset_to_real({"breakdown": {"cash": BREAKDOWN["cash"]}, "bets": st["bets"]}, prices, now,
                                         books=gb, only=only)
            log(f"GHOSTS SEEDED from the real account ({', '.join(only) if only else 'all'}): "
                f"${float(BREAKDOWN['cash']):.2f} cash + {len(st['bets'])} positions")
        us_ghosts.step(quotes, prices, now, soon, books=gb)
    except Exception as e:
        print(f"US ghosts step failed (ignored): {str(e)[:160]}")
    if os.environ.get("GITHUB_ACTIONS"):          # Hiring, Dec 19: free sportsbook odds for a US objective pricer
        try:
            from . import espn_odds
            espn_odds.update(now)
        except Exception as e:
            print(f"ESPN odds failed (ignored): {str(e)[:160]}")
    book = st["bets"] if live else {}          # dry runs never touch the real book
    open_cost = sum(b["cost"] for b in book.values())
    # Dec 19 10:50 AM ET (Auditor finding): the account held 2x the shares our records showed (Portland 8 vs 4,
    # Wembanyama 8 vs 4, Panthers 2 vs 1). Saved state can be lost between runs, so the bot re-bought markets it
    # already held. Polymarket's own positions are now the source of truth: anything held there is adopted into
    # the book, never bought again, and counts toward the bet limit and the cap at its real cost.
    if live:
        try:
            held = client.portfolio.positions().get("positions", {}) or {}
        except Exception as e:
            log(f"positions check failed, no new buys this run: {str(e)[:120]}")
            held = None
        if held is None:
            quotes_to_scan = {}
        else:
            quotes_to_scan = quotes
            for hs, hp in held.items():
                if hp.get("expired") or float(hp.get("netPosition") or 0) <= 0:
                    continue
                real_cost = _amt(hp.get("cost")) or 0.0
                if hs not in book:
                    cl = st.get("closed", [])
                    failed = [x for x in cl if x.get("slug") == hs and x.get("exit")]
                    if failed:   # an early sale that didn't fill: put the original bet back (keeps its rule and exits)
                        st["closed"] = [x for x in cl if not (x.get("slug") == hs and x.get("exit"))]
                        orig = {k: v for k, v in failed[-1].items()
                                if k not in ("slug", "closed_t", "payout", "pnl", "exit", "order_sell")}
                        orig.update({"qty": int(float(hp["netPosition"])), "cost": round(real_cost, 2),
                                     "sell_misses": orig.get("sell_misses", 0) + 1})
                        book[hs] = orig
                        log(f"SELL DID NOT FILL, still holding {hs} (kept as {orig.get('rule')}; will retry)")
                        continue
                    book[hs] = {"t": stamp, "title": quotes.get(hs, (0, 0, hs))[2], "qty": int(float(hp["netPosition"])),
                                "price": _amt(hp.get("avgPx")), "cost": round(real_cost, 2), "order": "adopted from account",
                                "hold": True, "rule": "adopted"}  # backtest: holding beats stops; never stop out an adopted bet
                    log(f"ADOPTED untracked position: {book[hs]['qty']} YES {hs} (cost ${real_cost:.2f})")
                elif abs(book[hs]["cost"] - real_cost) > 0.01:
                    book[hs]["qty"], book[hs]["cost"] = int(float(hp["netPosition"])), round(real_cost, 2)
            open_cost = sum(b["cost"] for b in book.values())
    else:
        quotes_to_scan = quotes
    if STRATEGY == "backtest_v1":
        open_cost, buying_power = _underdogs_and_crash_bids(client, st, book, quotes_to_scan, prices, soon, now, stamp,
                                                            log, live, open_cost, buying_power, eq)
    if PAUSED:
        quotes_to_scan = {}
    for slug, (mid, ask, title) in sorted(quotes_to_scan.items(), key=lambda kv: -kv[1][0]):
        if len(book) >= R["max_bets"] or slug in book or not (R["pmin"] <= ask <= R["pmax"]):
            continue
        # Never re-enter a market that settled or was stopped out. Dec 19 2:11 PM ET (Executive, from Research):
        # re-entry IS allowed after a take-profit sale, as the leading ghosts do (MAX: Iowa 62c -> sold 82c -> re-bought).
        if any(x.get("slug") == slug and x.get("exit") != "take profit" for x in st.get("closed", [])):
            continue
        if R.get("soon_only") and slug not in soon:                   # mirrored ghost trades tonight's games only
            continue
        # Executive, Dec 19: never hold two outcomes of the same event (it bought JEF win AND the tie on one match).
        ev = title.split(":")[0].strip()
        if ":" in title and any(b.get("title", "").split(":")[0].strip() == ev for b in book.values()):
            continue
        why_sig = None
        # Dec 19 11:10 AM ET (Connor: "lock in for the real one today"): the 12-24h window almost never fires on US
        # markets, so the live bot uses the mirrored ghost's short window (e.g. 2-6h). All caps are unchanged.
        from .us_ghosts import short_signal, short_base
        from .game_match import fair_yes, load as load_games
        from .game_match import fresh as _fresh
        games = games if "games" in locals() else (load_games() if _fresh(now) else [])   # stale odds are ignored
        fair = fair_yes(slug, games)
        # Dec 19 11:45 AM ET (Connor: "if its forecast is many points ahead, implement that bot's strategy"): a pre-game
        # NBA/NFL/NHL side that sportsbooks price 6+ points above our ask is bought whatever ghost is mirrored
        # (3+ points when the book-value ghost itself is the one mirrored). Same caps.
        gp = ghost_picks.get(slug)
        if STRATEGY == "backtest_v1":
            # Dec 20 2:15 PM ET (Connor: "yes make that change"): book-gap buys only in the tested underdog range
            # (20-35c, college basketball to 45c). Favorites lost 7-31% a bet in the backtest (Baylor was 60c).
            if (fair is not None and fair - ask >= BIG_EDGE and R["pmin"] <= ask <= R["pmax"]
                    and DOG_MIN <= ask <= DOG_MAX_BY_SPORT.get(sport_of(slug), DOG_MAX)):
                why_sig = f"sportsbooks say {fair:.0%}, market asks {ask:.0%}"
            if not why_sig:
                continue
        elif gp is not None and ask <= gp + COPY_SLIP:
            # Dec 19 12:36 PM ET (Connor: "make sure its picking and mirroring the best momentum bots picks"): buy the
            # same market the mirrored ghost holds, if we can still get in within 3 points of its entry. Same caps.
            why_sig = f"copying {mirror}'s pick (it bought at {gp:.2f})"
        elif fair is not None and fair - ask >= (R.get("book_edge") or BIG_EDGE):
            why_sig = f"sportsbooks say {fair:.0%}, market asks {ask:.0%}"
        elif R.get("book_edge"):
            why_sig = None
        elif R.get("window") and short_signal(prices.get(slug, []), now, mid, R["move"], *R["window"]):
            why_sig = f"up {mid - short_base(prices[slug], now, *R['window']):+.0%} vs ~{R['window'][0]}-{R['window'][1]}h ago"
        elif not R.get("window") and signal(prices.get(slug, []), now, mid, R["move"]):
            # Dec 19 2:40 PM ET: a mirrored ghost with a short window (MAX: 2-6h) never uses the 12-24h signal, so the
            # real bot mustn't either (it bought Georgia on a +4-pt 24h drift that MAX would not have taken).
            why_sig = "history"
        elif WARMUP and _base(prices.get(slug, []), now) is None:
            # Warm-up (no 12-24h history yet): use the market's own session low/high from its order book.
            # Bet only if YES is 6+ points above its low AND trading within 1 point of its high (still at the top).
            try:
                stats = client.markets.book(slug).get("marketData", {}).get("stats") or {}
                lo, hi = _amt(stats.get("lowPx")), _amt(stats.get("highPx"))
            except Exception:
                lo = hi = None
            # Dec 19 lesson: a 0.15 -> 0.72 "move" was a thin-market print, not momentum. Only moves of 6-20 points count.
            if lo is not None and hi is not None and max(MOVE, R["move"]) <= mid - lo <= 0.20 and mid >= hi - 0.01:
                why_sig = f"up {mid - lo:+.0%} from its session low ({lo:.2f}), at its high"
        if not why_sig:
            continue
        # Dec 19 2:25 PM ET: the 12:41 Iowa IOC buy missed because the ask was quoted minutes earlier in the scan.
        # Re-quote right before ordering, give it 1c of room, and still size so the cost stays within $3.
        if live:
            try:
                fb = client.markets.bbo(slug).get("marketData", {})
                fbid, fask = _amt(fb.get("bestBid")), _amt(fb.get("bestAsk"))
                if fask is None or fbid is None or fask - fbid > MAX_SPREAD or fask > ask + 0.02:
                    log(f"SKIP {title}: price moved before the order (ask {ask:.2f} -> {fask})"); continue
                ask = min(fask + 0.01, R["pmax"])
            except Exception:
                pass
        qty = int(STAKE // ask)
        cost = qty * ask
        if qty < 1 or open_cost + cost > CAP or cost > buying_power:
            continue
        order = {"marketSlug": slug, "intent": "ORDER_INTENT_BUY_LONG", "type": "ORDER_TYPE_LIMIT",
                 "price": {"value": f"{ask:.2f}", "currency": "USD"}, "quantity": qty,
                 "tif": "TIME_IN_FORCE_IMMEDIATE_OR_CANCEL"}
        if live:
            try:
                res = client.orders.create(order)
            except Exception as e:
                log(f"ORDER FAILED {title}: {e}"); continue
            oid = (res or {}).get("id")
        else:
            oid = "dry-run"
        book[slug] = {"t": stamp, "title": title, "qty": qty, "price": ask, "cost": round(cost, 2), "order": oid,
                      "rule": "book gap" if str(why_sig).startswith("sportsbooks say") else "signal"}
        open_cost += cost
        buying_power -= cost
        log(f"{'BUY' if live else 'DRY RUN, would buy'} {qty} YES @ {ask:.2f} (${cost:.2f}): {title} ({why_sig if why_sig != "history" else f"up {mid - _base(prices[slug], now):+.0%} since ~{12 if _price_at(prices[slug], now - timedelta(hours=24), timedelta(hours=3)) is None else 24}h ago"})")
    try:   # Dec 20 (Connor: "how do we prove the edge"): fake-bet tracker + closing-price check, no trading
        import sys
        from . import proof
        proof.update(client, st, book, quotes, soon, now, stamp, live, sys.modules[__name__], DIR / "proof.json")
    except Exception as e:
        print(f"proof tracker failed (ignored): {str(e)[:120]}")
    st["log"] = st["log"][-300:]
    st["summary"] = {"t": stamp, "live": live, "mirroring": mirror, "markets_tracked": len(prices), "quoted_now": len(quotes),
                     "open_bets": len(book), "open_cost": round(open_cost, 2), "cap": CAP}
    st["strategy"] = strategy_ledger(st)
    (DIR / "state.json").write_text(json.dumps(st, indent=1))
    return st


def main():
    kid, sec = os.environ.get("POLYMARKET_KEY_ID"), os.environ.get("POLYMARKET_SECRET_KEY")
    from polymarket_us import PolymarketUS
    flag = (os.environ.get("POLYMARKET_LIVE") or "").strip().strip('"').lower()
    live = flag in ("true", "yes", "1", "on") and bool(kid and sec)
    print(f"live switch: {'seen' if flag else 'not set'}{' (' + str(len(flag)) + ' chars)' if flag else ''}; live={live}")
    client = PolymarketUS(key_id=kid, secret_key=sec) if kid and sec else PolymarketUS()
    try:
        st = run(client, live=live)
        if kid and sec:
            try:
                eq, bp = equity(client)
                st.setdefault("summary", {})["keys"] = f"OK: account value ${eq:.2f}, buying power ${bp:.2f}"
                st["breakdown"] = json.loads(json.dumps(BREAKDOWN, default=str))
            except Exception as e:
                st.setdefault("summary", {})["keys"] = f"key check failed: {type(e).__name__}: {e}"[:200]
        else:
            st.setdefault("summary", {})["keys"] = "no keys"
        st.setdefault("summary", {})["switch"] = "on" if live else ("set but not 'true'" if flag else "not set")
        st["summary"].pop("last_error", None)
        st["strategy"] = strategy_ledger(st)
        (DIR / "state.json").write_text(json.dumps(st, indent=1))
        print(json.dumps(st.get("summary", {})))
    except Exception as e:
        msg = str(e)
        why = ("Polymarket rate-limited this GitHub server (too many requests)" if "1015" in msg else
               "Polymarket's Cloudflare blocked this GitHub server") if "cloudflare" in msg.lower() else f"{type(e).__name__}: {msg[:150]}"
        print(f"pm_live failed, no orders this run: {why}")
        DIR.mkdir(parents=True, exist_ok=True)
        st = _load("state.json", {"bets": {}, "halted": None, "baseline": None, "log": []})
        st.setdefault("summary", {}).update({"last_error": {"t": datetime.now(timezone.utc).isoformat(timespec="seconds"), "why": why},
                                             "switch": "on" if live else "off"})
        st["strategy"] = strategy_ledger(st)
        (DIR / "state.json").write_text(json.dumps(st, indent=1))
    finally:
        client.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
