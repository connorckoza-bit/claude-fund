"""Proof tracker (Dec 20, Connor: "how do we prove the edge"). Three tests, written to state/pm_live/proof.json:

1. Real bets: settled strategy bets (underdog, crash bid, book gap), return per bet and t-stat.
2. Fake-bet tracker: every underdog that passes the live rules is paper-bought at the live ask, with no cash, cap or
   bet-count limits, and settled from the Polymarket US settlement endpoint. Same rules, much bigger sample.
3. Closing price check: for real and fake bets, the last price seen before the game started vs what we paid.
   Beating the close on average is the fastest sign of a real edge.

Uses only quotes the live bot already fetched, plus up to SETTLE_PER_RUN settlement lookups per run."""
import json
import math
from datetime import datetime, timedelta

FEE = 0.0695           # API taker fee coefficient (before the 70% rebate), conservative
SETTLE_PER_RUN = 8
EDGE = 0.17            # backtest edge per bet for the live rule (Lab: underdog_25_35_live +17.3%)
TARGET_T = 2.0


def _start(slug, now, L):
    try:
        from .game_match import start_of, load
        st = start_of(slug, load())
        if st:
            return datetime.fromisoformat(str(st).replace("Z", "+00:00"))
    except Exception:
        pass
    end = L.GAME_END.get(slug)
    if end:
        try:
            e = datetime.fromisoformat(str(end).replace("Z", "+00:00"))
            if e <= now + timedelta(hours=48):
                return e - timedelta(hours=2, minutes=30)
        except Exception:
            pass
    return None


def qualifies(slug, ask, title, soon, now, L):
    sp = L.sport_of(slug)
    return (slug.startswith(L.GAME_PREFIXES) and slug in soon
            and L.DOG_MIN <= ask <= L.DOG_MAX_BY_SPORT.get(sp, L.DOG_MAX)
            and not (sp in L.DOG_RULES and L.DOG_RULES[sp] is None)
            and not L._too_early(slug, now))


def _stats(rets):
    n = len(rets)
    if not n:
        return {"n": 0, "avg": None, "t": None, "win_rate": None, "needed": None}
    avg = sum(rets) / n
    sd = math.sqrt(sum((r - avg) ** 2 for r in rets) / (n - 1)) if n > 1 else None
    t = avg / (sd / math.sqrt(n)) if sd else None
    needed = math.ceil((TARGET_T * (sd or 1.5) / EDGE) ** 2)
    return {"n": n, "avg": round(avg, 4), "t": None if t is None else round(t, 2),
            "win_rate": round(sum(r > 0 for r in rets) / n, 3), "needed": needed}


def update(client, st, book, quotes, soon, now, stamp, live, L, path):
    try:
        pf = json.loads(path.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        pf = {"fake": {}, "real": {}}
    fake, real = pf.setdefault("fake", {}), pf.setdefault("real", {})
    # 2. new fake bets
    for slug, (mid, ask, title) in quotes.items():
        if slug in fake or not qualifies(slug, ask, title, soon, now, L):
            continue
        s0 = _start(slug, now, L)
        fake[slug] = {"t": stamp, "title": title, "sport": L.sport_of(slug), "paid": round(ask, 3),
                      "start": s0.isoformat() if s0 else None}
    # real bets: remember what we paid and when the game starts
    for slug, b in book.items():
        if b.get("rule") in L.STRATEGY_RULES and b.get("qty") and slug not in real:
            s0 = _start(slug, now, L)
            real[slug] = {"t": b.get("t"), "title": b.get("title"), "rule": b.get("rule"), "paid": round(b["cost"] / b["qty"], 3),
                          "start": s0.isoformat() if s0 else None}
    # 3. closing price: last mid seen before the start
    for d in (fake, real):
        for slug, e in d.items():
            q = quotes.get(slug)
            if q and e.get("start") and now < datetime.fromisoformat(e["start"]):
                e["close"], e["close_t"] = round(q[0], 4), stamp
    # settle fake bets (live runs only; a few lookups per run)
    done = 0
    for slug, e in fake.items():
        if done >= SETTLE_PER_RUN or not live or "won" in e:
            continue
        ref = e.get("start") or e["t"]
        if now < datetime.fromisoformat(ref) + timedelta(hours=4):
            continue
        done += 1
        try:
            v = client.markets.settlement(slug).get("settlement")
            if v is not None:
                e["won"] = float(v)
        except Exception:
            pass
    # summaries
    def ret(paid, won):
        cost = paid + FEE * paid * (1 - paid)
        return won / cost - 1
    fake_r = [ret(e["paid"], e["won"]) for e in fake.values() if "won" in e]
    real_r = [c["pnl"] / c["cost"] for c in st.get("closed", [])
              if c.get("rule") in L.STRATEGY_RULES and c.get("pnl") is not None and c.get("cost")]
    clv = [e["close"] - e["paid"] for d in (fake, real) for e in d.values() if e.get("close") is not None
           and e.get("start") and now >= datetime.fromisoformat(e["start"])]
    c = _stats(clv)
    pf["summary"] = {"t": stamp, "real": _stats(real_r), "fake": _stats(fake_r),
                     "fake_open": sum("won" not in e for e in fake.values()),
                     "clv": {**c, "avg_cents": None if c["avg"] is None else round(c["avg"] * 100, 2),
                             "beat_share": None if not clv else round(sum(x > 0 for x in clv) / len(clv), 3),
                             "needed": 75},
                     "edge_assumed": EDGE}
    path.write_text(json.dumps(pf, indent=1))
    return pf
