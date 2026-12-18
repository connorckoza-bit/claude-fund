"""Objective fair-value estimates for Polymarket markets, independent of the crowd:
- Crypto price-level markets: probability from the live price and recent volatility (lognormal model).
- Sports head-to-head markets: de-vigged consensus of US sportsbooks via The Odds API (needs ODDS_API_KEY).
Every source is best-effort; if one fails, those markets are simply skipped."""
import json, math, os, re
import urllib.request
from datetime import datetime, timezone

COINS = {"bitcoin": "BTC/USD", "btc": "BTC/USD", "ethereum": "ETH/USD", "eth": "ETH/USD", "solana": "SOL/USD"}


def _ncdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def crypto_context():
    """{'BTC/USD': (price, annual_vol), ...} from Alpaca's free crypto data."""
    try:
        from alpaca.data.historical import CryptoHistoricalDataClient
        from alpaca.data.requests import CryptoBarsRequest
        from alpaca.data.timeframe import TimeFrame
        from datetime import timedelta
        cli = CryptoHistoricalDataClient()
        out = {}
        bars = cli.get_crypto_bars(CryptoBarsRequest(symbol_or_symbols=sorted(set(COINS.values())), timeframe=TimeFrame.Day,
                                                     start=datetime.now(timezone.utc) - timedelta(days=45))).data
        for sym, bs in bars.items():
            px = [b.close for b in bs]
            if len(px) > 20:
                r = [math.log(px[i] / px[i - 1]) for i in range(1, len(px))][-30:]
                m = sum(r) / len(r)
                vol = math.sqrt(sum((x - m) ** 2 for x in r) / (len(r) - 1)) * math.sqrt(365)
                out[sym] = (px[-1], vol)
        return out
    except Exception as e:
        print(f"crypto context failed (ignored): {e}")
        return {}


def crypto_fair(question: str, end: datetime, now: datetime, ctx, kalshi_rows=()) -> dict | None:
    """Fair P(Yes) for 'above $X on date', 'reach $X', 'dip to $X' crypto questions."""
    q = question.lower()
    coin = next((COINS[k] for k in COINS if re.search(rf"\b{k}\b", q)), None)
    m = re.search(r"\$([\d,]+(?:\.\d+)?)\s*(k)?", q)
    if not coin or coin not in ctx or not m:
        return None
    k = float(m.group(1).replace(",", "")) * (1000 if m.group(2) else 1)
    s, vol = ctx[coin]
    t = max((end - now).total_seconds() / (365 * 86400), 1 / (365 * 24))
    sd = vol * math.sqrt(t)
    kind = None
    if "above" in q or "higher than" in q:
        p, kind = _ncdf(math.log(s / k) / sd), "above"
    elif "below" in q or "lower than" in q:
        p, kind = 1 - _ncdf(math.log(s / k) / sd), "below"
    elif ("reach" in q or "hit" in q) and k > s:
        p = min(1.0, 2 * (1 - _ncdf(math.log(k / s) / sd)))      # chance of touching an upper level
    elif "dip" in q and k < s:
        p = min(1.0, 2 * (1 - _ncdf(math.log(s / k) / sd)))      # chance of touching a lower level
    else:
        return None
    src = f"{coin} ${s:,.0f}, vol {vol:.0%}/yr, {t * 365:.1f} days left"
    if kind and kalshi_rows:
        from .kalshi import prob_above
        ka = prob_above(coin, k, end, kalshi_rows)
        if ka is not None:
            kp = ka if kind == "above" else 1 - ka
            if (p - 0.5) * (kp - 0.5) < 0 and abs(p - kp) > 0.15:
                return None                                   # model and Kalshi disagree on direction: no bet
            p, src = (p + kp) / 2, src + f"; blended with Kalshi {kp:.0%}"
    return {"Yes": p, "No": 1 - p, "_src": src}


def sports_context():
    """List of sportsbook consensus events: {'teams': {nickname: fair_prob}}. Needs ODDS_API_KEY."""
    key = os.environ.get("ODDS_API_KEY")
    if not key:
        return []
    try:
        url = f"https://api.the-odds-api.com/v4/sports/upcoming/odds?regions=us&markets=h2h&oddsFormat=decimal&apiKey={key}"
        events = json.loads(urllib.request.urlopen(url, timeout=20).read())
    except Exception as e:
        print(f"odds api failed (ignored): {e}")
        return []
    out = []
    for ev in events:
        probs = {}
        n = 0
        for bk in ev.get("bookmakers", []):
            for mk in bk.get("markets", []):
                if mk.get("key") != "h2h":
                    continue
                imp = {o["name"]: 1 / o["price"] for o in mk["outcomes"] if o.get("price")}
                tot = sum(imp.values())
                if tot <= 0:
                    continue
                n += 1
                for name, v in imp.items():
                    probs[name] = probs.get(name, 0) + v / tot        # remove the bookmaker's margin
        if n >= 3:
            out.append({"teams": {name.split()[-1].lower(): v / n for name, v in probs.items()},
                        "full": {name.split()[-1].lower(): name for name in probs}, "books": n})
    return out


def sports_fair(outcomes: list, ctx) -> dict | None:
    nick = {o: o.split()[-1].lower() for o in outcomes}
    for ev in ctx:
        if set(nick.values()) == set(ev["teams"]):
            fair = {o: ev["teams"][nick[o]] for o in outcomes}
            fair["_src"] = f"consensus of {ev['books']} sportsbooks"
            return fair
    return None
