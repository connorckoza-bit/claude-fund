"""Player props + other untested in-game market types on Polymarket (Dec 20, Connor: "also research if there is value in
the player prop or any other markets on polymarket we have not researched yet").

Research and backtest only: nothing here places orders.

  python -m fund.pm_props us              what Polymarket US lists for upcoming games, by market type, with live best
                                          bid/ask for a sample of each type -> backtests/pm_props_us.json
  python -m fund.pm_props fetch DAYS TAG  settled game events from the international gamma API (all market types except
                                          the moneyline, which earlier research covered), with 10-minute price history
                                          for the 24h before tip-off -> backtests/pm_props_hist_TAG.json.gz (Actions:
                                          needs data-api.polymarket.com)
  python -m fund.pm_props analyze         calibration, side bias, cheap/expensive tails and ladder consistency ->
                                          backtests/PM_PROPS.md

Costs and PASS bar are the Strategy Lab's: buy 1c above the last price, API taker fee 0.0695*p*(1-p), settlement free,
hold to the end. PASS = 60+ bets in each half (train = first 2/3 by game time), +3%/bet or better in both halves,
t >= 2 on per-GAME averages (dozens of props in one game are not independent).
"""
import gzip
import json
import math
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

GAMMA = "https://gamma-api.polymarket.com"
DATA = "https://data-api.polymarket.com"
OUT = Path("backtests")
HALF = 0.01
GAME_SLUG = re.compile(r"^([a-z0-9]+-[a-z0-9]+-[a-z0-9]+-\d{4}-\d{2}-\d{2})(-[a-z0-9-]+)?$")
PROP_TYPES = {"points", "rebounds", "assists", "threes", "steals", "blocks", "turnovers", "pra", "points_rebounds_assists",
              "passing_yards", "rushing_yards", "receiving_yards", "receptions", "anytime_touchdown", "shots_on_goal",
              "goals", "player_points", "strikeouts", "hits", "total_bases"}


def fee(p):
    return 0.0695 * p * (1 - p)


def _get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if 400 <= e.code < 500 and e.code != 429:
                return None
            time.sleep(2 + i * 4)
        except Exception:  # noqa: BLE001
            time.sleep(1 + i * 3)
    return None


def _ts(s):
    if not s:
        return None
    s = str(s).replace(" ", "T").replace("Z", "+00:00")
    if re.search(r"[+-]\d\d$", s):
        s += ":00"
    try:
        d = datetime.fromisoformat(s)
        return d if d.tzinfo else d.replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def family(t, q):
    t = t or ""
    if t in PROP_TYPES or re.search(r"player|touchdown|goalscorer|longest_reception|passing_|rushing_|receiving_", t) or re.search(r":\s*(points|rebounds|assists|threes|steals|blocks|yards|receptions)\b", q or "", re.I):
        return "prop:" + t
    return t or "other"


# ------------------------------------------------------------------ Polymarket US catalogue + books
def us(sample_per_type=25):
    from polymarket_us import PolymarketUS
    c = PolymarketUS()
    evs, off = [], 0
    while off < 8000:
        page = (c.events.list({"active": True, "closed": False, "limit": 100, "offset": off}) or {}).get("events") or []
        evs += page
        if len(page) < 100:
            break
        off += 100
    games = [e for e in evs if e.get("category") == "sports" and re.search(r"\bvs\.?\b|@", e.get("title") or "")
             and (_ts(e.get("startTime") or e.get("endDate")) or datetime.max.replace(tzinfo=timezone.utc)) > datetime.now(timezone.utc)]
    # The list endpoint may trim markets; fetch full events for a sample of games per series.
    per_series, full = Counter(), []
    for e in games:
        s = e.get("seriesSlug") or "?"
        if per_series[s] >= 6:
            continue
        per_series[s] += 1
        try:
            r = c.events.retrieve_by_slug(e["slug"]) or {}
            full.append(r.get("event") or r)
        except Exception as ex:  # noqa: BLE001
            full.append({"slug": e.get("slug"), "error": str(ex)[:200], "markets": e.get("markets") or []})
        time.sleep(0.1)
    types, by_series, books, taken = Counter(), defaultdict(Counter), [], Counter()
    sample_market = None
    for e in full:
        for m in e.get("markets") or []:
            t = m.get("sportsMarketTypeV2") or m.get("sportsMarketType") or "none"
            types[t] += 1
            by_series[e.get("seriesSlug") or "?"][t] += 1
            sample_market = sample_market or m
            key = (e.get("seriesSlug"), t)
            if taken[key] < 10 and m.get("slug") and not m.get("closed"):
                taken[key] += 1
                try:
                    b = (c.markets.bbo(m["slug"]) or {}).get("marketData", {})
                except Exception as ex:  # noqa: BLE001
                    b = {"error": str(ex)[:100]}
                books.append({"type": t, "series": e.get("seriesSlug"), "q": m.get("question"), "slug": m.get("slug"),
                              "fee": m.get("feeCoefficient"), "bbo": b})
                time.sleep(0.1)
    OUT.mkdir(exist_ok=True)
    (OUT / "pm_props_us.json").write_text(json.dumps({
        "t": datetime.now(timezone.utc).isoformat(), "events": len(evs), "game_events": len(games),
        "game_list_market_counts": Counter(len(e.get("markets") or []) for e in games).most_common(20),
        "full_events_fetched": len(full), "types": types.most_common(), "by_series": {k: v.most_common() for k, v in by_series.items()},
        "sample_market": sample_market, "sample_event_keys": list(full[0].keys()) if full else [], "books": books},
        indent=1, default=str))
    print(len(games), "games;", types.most_common(40))


def usprops(series=("nba-2025", "nfl-2025", "nhl-2025", "epl-2025"), games_per=2, per_game=250, budget_s=1500):
    """Live Polymarket US books for EVERY prop/spread/total in the next few games of the main leagues: is the Over
    side's ask really near the mid that the history shows, and how wide are the books?"""
    from polymarket_us import PolymarketUS
    c = PolymarketUS()
    now = datetime.now(timezone.utc)
    out, n, t0 = [], Counter(), time.time()
    for s in series:
        evs, off = [], 0
        while off < 3000:
            try:
                page = (c.events.list({"active": True, "closed": False, "limit": 100, "offset": off, "seriesSlug": s}) or {}).get("events") or []
            except Exception as ex:  # noqa: BLE001
                print(s, "list failed", ex, file=sys.stderr)
                break
            evs += [e for e in page if (e.get("seriesSlug") or s) == s]
            if len(page) < 100:
                break
            off += 100
        games = sorted([e for e in evs if re.search(r"\bvs\.?\b|@", e.get("title") or "")
                        and (_ts(e.get("startTime") or e.get("endDate")) or now) > now],
                       key=lambda e: e.get("startTime") or e.get("endDate") or "")[:games_per]
        for e in games:
            try:
                r = c.events.retrieve_by_slug(e["slug"]) or {}
                full = r.get("event") or r
            except Exception:  # noqa: BLE001
                continue
            ms = [m for m in full.get("markets") or [] if not m.get("closed") and m.get("slug")]
            import random
            random.Random(3).shuffle(ms)
            for m in ms[:per_game]:
                if time.time() - t0 > budget_s * (series.index(s) + 1) / len(series):
                    break
                try:
                    b = (c.markets.bbo(m["slug"]) or {}).get("marketData", {})
                except Exception as ex:  # noqa: BLE001
                    b = {"error": str(ex)[:100]}
                n[s] += 1
                out.append({"series": s, "event": e.get("title"), "start": e.get("startTime") or e.get("endDate"),
                            "type": m.get("sportsMarketType"), "type2": m.get("sportsMarketTypeV2"), "q": m.get("question"),
                            "slug": m.get("slug"), "outcomes": m.get("outcomes"), "sides": m.get("marketSides"),
                            "fee": m.get("feeCoefficient"), "bbo": b})
                time.sleep(0.05)
    OUT.mkdir(exist_ok=True)
    (OUT / "pm_props_us_books.json").write_text(json.dumps({"t": now.isoformat(), "n": n, "books": out}, indent=1, default=str))
    print(len(out), "books", n)


# ------------------------------------------------------------------ fetch (international, history)
def _hist(token, a, b):
    for bucket in (600, 900, 3600):
        d = _get(f"{DATA}/v2/prices-history?" + urllib.parse.urlencode(
            {"token_id": token, "start": int(a.timestamp()), "end": int(b.timestamp()), "bucket_seconds": bucket}))
        pts = (d or {}).get("data") or []
        if pts:
            return [[int(p["timestamp"]), round(float(p["price"]), 4)] for p in pts if 0 <= float(p["price"]) <= 1]
    return []


def fetch(days, tag, max_markets=15000, minvol_prop=150, minvol=500, cap=None):
    now = datetime.now(timezone.utc)
    lo = (now - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    hi = (now - timedelta(hours=8)).strftime("%Y-%m-%dT%H:%M:%SZ")
    todo, seen, off = [], set(), 0
    # minvol=0 run: no volume filter at all (total volume includes in-game trading, so filtering on it favours lines that
    # ended up close to the result = look-ahead). Candidates are listed first, then a random sample of `cap` is fetched.
    unfiltered = minvol == 0
    if unfiltered:
        minvol_prop, max_markets = 0, 10 ** 9
    while off < 30000 and len(todo) < max_markets:
        q = urllib.parse.urlencode({"tag_slug": tag, "closed": "true", "limit": 50, "offset": off, "order": "endDate",
                                    "ascending": "false", "end_date_min": lo, "end_date_max": hi})
        evs = _get(f"{GAMMA}/events?{q}")
        if not isinstance(evs, list) or not evs:
            break
        off += 50
        for e in evs:
            gm = GAME_SLUG.match(e.get("slug") or "")
            if not gm:
                continue
            for m in e.get("markets") or []:
                t = m.get("sportsMarketType")
                if t == "moneyline" or m.get("id") in seen:
                    continue
                try:
                    prices = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
                    toks = json.loads(m.get("clobTokenIds") or "[]")
                    outs = json.loads(m.get("outcomes") or "[]")
                except (ValueError, TypeError):
                    continue
                start = _ts(m.get("gameStartTime")) or _ts(e.get("startTime"))
                vol = float(m.get("volumeNum") or 0)
                fam = family(t, m.get("question"))
                if len(prices) != 2 or len(toks) != 2 or sorted(prices) != [0.0, 1.0] or not start:
                    continue
                if vol < (minvol_prop if fam.startswith("prop:") else minvol):
                    continue
                seen.add(m["id"])
                todo.append({"tag": tag, "event": gm.group(1), "sub": e.get("slug"), "q": m.get("question"), "type": t, "fam": fam,
                             "line": m.get("line"), "outcomes": outs, "won0": prices[0], "vol": round(vol),
                             "start": int(start.timestamp()), "_tok": toks[0]})
                if len(todo) >= max_markets:
                    break
    if unfiltered and cap and len(todo) > cap:
        import random
        random.Random(7).shuffle(todo)
        todo = todo[:cap]
    print(tag, len(todo), "markets to fetch", Counter(r["fam"] for r in todo).most_common(30), file=sys.stderr)

    def one(r):
        s = datetime.fromtimestamp(r["start"], timezone.utc)
        r["h"] = _hist(r.pop("_tok"), s - timedelta(hours=24), s + timedelta(minutes=10))
        return r

    with ThreadPoolExecutor(8) as ex:
        rows = [r for r in ex.map(one, todo) if len(r["h"]) >= 3]
    OUT.mkdir(exist_ok=True)
    with gzip.open(OUT / f"pm_props_{'hist0' if unfiltered else 'hist'}_{tag}.json.gz", "wt") as f:
        json.dump(rows, f)
    print(tag, len(rows), "markets with history")


# ------------------------------------------------------------------ analysis
def load(prefix="hist"):
    rows, seen = [], set()
    for f_ in sorted(OUT.glob(f"pm_props_{prefix}_*.json.gz")):
        with gzip.open(f_, "rt") as f:
            for r in json.load(f):
                k = (r["event"], r["q"])
                if k not in seen:
                    seen.add(k)
                    rows.append(r)
    return rows


def price_at(r, minutes_before, max_age_h=3):
    t = r["start"] - minutes_before * 60
    best = None
    for ts, p in r["h"]:
        if ts > t:
            break
        best = (ts, p)
    if best and t - best[0] <= max_age_h * 3600 and 0.01 < best[1] < 0.99:
        return best[1]
    return None


def bet(p_side, won, slip=HALF):
    buy = round(p_side + slip, 3)
    if not (0.02 <= buy <= 0.98):
        return None
    cost = buy + fee(buy)
    return (won - cost) / cost


def _stats(by_ev):
    ev = [sum(v) / len(v) for v in by_ev.values() if v]
    allr = [x for v in by_ev.values() for x in v]
    n, k = len(allr), len(ev)
    if not n:
        return {"n": 0, "games": 0, "ret": 0.0, "t": 0.0, "win": 0.0}
    m = sum(ev) / k
    sd = math.sqrt(sum((x - m) ** 2 for x in ev) / (k - 1)) if k > 1 else 0
    return {"n": n, "games": k, "ret": round(100 * sum(allr) / n, 2), "t": round(m / (sd / math.sqrt(k)), 2) if sd else 0.0,
            "win": round(100 * sum(x > 0 for x in allr) / n, 1)}


def evaluate(rows, rule, mins, slip=HALF):
    starts = sorted(r["start"] for r in rows)
    if not starts:
        return None
    cut = starts[int(len(starts) * 2 / 3)]
    tr, te, al = defaultdict(list), defaultdict(list), defaultdict(list)
    for r in rows:
        p = price_at(r, mins)
        if p is None:
            continue
        side = rule(p, r)
        if side is None:
            continue
        x = bet(p, r["won0"], slip) if side == 0 else bet(1 - p, 1 - r["won0"], slip)
        if x is None:
            continue
        (tr if r["start"] < cut else te)[r["event"]].append(x)
        al[r["event"]].append(x)
    a, b, c = _stats(al), _stats(tr), _stats(te)
    return {**a, "train": b["ret"], "test": c["ret"], "train_n": b["n"], "test_n": c["n"],
            "PASS": b["n"] >= 60 and c["n"] >= 60 and b["ret"] >= 3 and c["ret"] >= 3 and a["t"] >= 2}


BUCKETS = [(0.02, 0.10), (0.10, 0.20), (0.20, 0.35), (0.35, 0.50), (0.50, 0.65), (0.65, 0.80), (0.80, 0.90), (0.90, 0.98)]


def calibration(rows, mins):
    out = []
    for lo, hi in BUCKETS:
        xs = [(p, r["won0"]) for r in rows if (p := price_at(r, mins)) is not None and lo <= p < hi]
        if len(xs) >= 10:
            out.append(f"{int(lo*100)}-{int(hi*100)}c: priced {100*sum(p for p,_ in xs)/len(xs):.1f}, won {100*sum(w for _,w in xs)/len(xs):.1f}% (n={len(xs)})")
    return out


IDEAS = {
    # side 0 = first outcome: "Yes"/Over for props, Over for totals, the named team for spreads
    "side0 (Over / named team) 30-70c": lambda p, r: 0 if 0.30 <= p <= 0.70 else None,
    "side1 (Under / other team) 30-70c": lambda p, r: 1 if 0.30 <= p <= 0.70 else None,
    "buy cheap side 5-20c": lambda p, r: 0 if 0.05 <= p < 0.20 else (1 if 0.80 < p <= 0.95 else None),
    "buy expensive side 80-95c": lambda p, r: 0 if 0.80 <= p <= 0.95 else (1 if 0.05 <= p <= 0.20 else None),
    "buy side0 when 5-20c": lambda p, r: 0 if 0.05 <= p < 0.20 else None,
    "buy side1 when side0 5-20c": lambda p, r: 1 if 0.05 <= p < 0.20 else None,
    "buy side0 when 80-95c": lambda p, r: 0 if 0.80 <= p <= 0.95 else None,
    "buy side1 when side0 80-95c": lambda p, r: 1 if 0.80 <= p <= 0.95 else None,
}


def _line(q):
    m = re.search(r"(-?\d+(?:\.\d+)?)\)?\s*$", q or "")
    return float(m.group(1)) if m else None


def ladders(rows, mins=60):
    """Over-ladders inside one game: P(over L) must fall as L rises. A violation (lower line's Over cheaper than a higher
    line's Over) is a lock: buy Over(low) + Under(high) pays >= $1. Count violations beyond fees+1c each leg."""
    groups = defaultdict(list)
    for r in rows:
        p = price_at(r, mins)
        if p is None:
            continue
        q = r["q"] or ""
        if r["fam"].startswith("prop:"):
            key = (r["event"], r["fam"], q.split(":")[0])
        elif "totals" in (r["type"] or ""):
            key = (r["event"], r["type"], re.sub(r"O/U.*", "", q))
        else:
            continue
        L = _line(q)
        if L is not None:
            groups[key].append((L, p, r))
    found, pairs = [], 0
    for key, xs in groups.items():
        xs.sort(key=lambda x: x[0])
        for i in range(len(xs)):
            for j in range(i + 1, len(xs)):
                (l1, p1, r1), (l2, p2, r2) = xs[i], xs[j]
                if l1 == l2:
                    continue
                pairs += 1
                c = (p1 + HALF) + fee(p1 + HALF) + (1 - p2 + HALF) + fee(1 - p2 + HALF)
                if c < 1:
                    pay = r1["won0"] + (1 - r2["won0"])
                    found.append({"game": key[0], "what": f"{key[2].strip()} {key[1]} O{l1} @{p1} vs O{l2} @{p2}",
                                  "cost": round(c, 3), "paid": pay, "tag": r1["tag"]})
    return pairs, found


def active(r):
    """At least 3 distinct prices in the 24h before start. Untraded markets print a flat placeholder (often 0.5) that
    nobody could actually buy at; those made fake 'edges' and fake ladder arbs in the first pass."""
    return len({p for ts, p in r["h"] if ts <= r["start"] - 600}) >= 3


def analyze(prefix="hist0"):
    rows = load(prefix)
    n_all = len(rows)
    rows = [r for r in rows if active(r)]
    t = datetime.now(timezone.utc).isoformat(timespec="seconds")
    L = [f"# Player props and other game markets on Polymarket ({t[:10]})", "",
         f"{len(rows)} settled non-moneyline game markets with pre-game trading (of {n_all}; flat/untraded ones dropped). Entry = last print N minutes before tip-off, "
         "buy 1c above it, taker fee 0.0695*p*(1-p), hold to settlement. t-stat on per-game averages.", ""]
    fams = Counter(r["fam"] for r in rows)
    groups = {}
    props = [r for r in rows if r["fam"].startswith("prop:")]
    if props:
        groups["ALL player props"] = props
    for (tag, fam), n in Counter((r["tag"], r["fam"]) for r in rows).most_common():
        if n >= 150:
            groups[f"{tag} {fam}"] = [r for r in rows if r["tag"] == tag and r["fam"] == fam]
    for fam, n in fams.most_common():
        if n >= 300 and sum(1 for r in rows if r["fam"] == fam and True) and len({r["tag"] for r in rows if r["fam"] == fam}) > 1:
            groups[f"all sports {fam}"] = [r for r in rows if r["fam"] == fam]
    res = {"t": t, "markets": len(rows), "families": fams.most_common(), "groups": {}}
    passes = []
    for g, rs in groups.items():
        L += [f"## {g} ({len(rs)} markets, {len({r['event'] for r in rs})} games)", ""]
        for mins in (60, 10):
            L.append(f"Calibration {mins} min before start (side0): " + "; ".join(calibration(rs, mins)))
            L.append("")
        L += ["| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |", "|---|---|---|---|---|---|---|---|---|---|"]
        res["groups"][g] = []
        for name, rule in IDEAS.items():
            for mins in (360, 60, 10):
                e = evaluate(rs, rule, mins)
                if not e or e["n"] < 30:
                    continue
                e.update(name=name, mins=mins)
                res["groups"][g].append(e)
                if e["PASS"]:
                    e2 = evaluate(rs, rule, mins, slip=0.03)
                    passes.append((g, name, mins, e, e2))
                L.append(f"| {name} | {mins}m | {e['n']} | {e['games']} | {e['ret']}% | {e['train']}% ({e['train_n']}) | "
                         f"{e['test']}% ({e['test_n']}) | {e['t']} | {e['win']} | {'**PASS**' if e['PASS'] else 'fail'} |")
        L.append("")
    L += ["## PASS list with 3c slippage instead of 1c", ""]
    for g, name, mins, e, e2 in passes:
        L.append(f"- {g} / {name} / {mins}m: {e['ret']}% (t {e['t']}, n {e['n']}) -> at +3c: {e2['ret']}% train {e2['train']}% test {e2['test']}% t {e2['t']}")
    pairs, found = ladders(rows)
    L += ["", "## Ladder consistency (60 min before start)", "",
          f"{pairs} same-game line pairs checked; {len(found)} priced so that Over(low) + Under(high) cost under $1 after "
          f"1c slippage and fees on both legs.", ""]
    if found:
        by_tag = Counter(f["tag"] for f in found)
        avg_pay = sum(f["paid"] for f in found) / len(found)
        avg_cost = sum(f["cost"] for f in found) / len(found)
        L.append(f"Average cost {avg_cost:.3f}, average payout {avg_pay:.3f} (always >= 1). By sport: {dict(by_tag)}. "
                 f"Games with at least one: {len({f['game'] for f in found})}.")
        L += [f"- {f['game']}: {f['what']} cost {f['cost']} paid {f['paid']}" for f in found[:25]]
    res["ladder"] = {"pairs": pairs, "found": found[:500]}
    L.insert(2, f"Data set: pm_props_{prefix}_*. hist = $500+ volume filter (biased: see notes); hist0 = no volume filter, random sample.")
    (OUT / f"PM_PROPS{'' if prefix == 'hist0' else '_' + prefix}.md").write_text("\n".join(L) + "\n")
    (OUT / "pm_props.json").write_text(json.dumps(res, indent=1))
    print("\n".join(L))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "us":
        us()
    elif cmd == "usprops":
        usprops()
    elif cmd == "fetch":
        if len(sys.argv) > 4:
            fetch(int(sys.argv[2]), sys.argv[3], minvol=int(sys.argv[4]), cap=int(sys.argv[5]))
        else:
            fetch(int(sys.argv[2]), sys.argv[3])
    else:
        analyze(*(sys.argv[2:3] or ["hist0"]))
