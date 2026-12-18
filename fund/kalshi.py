"""Kalshi prices as a second, independent fair-value source for Polymarket crypto price markets.
Primary path: pmxt (github.com/pmxt-dev/pmxt, MIT), which normalizes Kalshi markets. Fallback: Kalshi's public REST API.
Each row is (coin, close_time, strike, P(price >= strike)). Best-effort: any failure means no Kalshi check."""
import json, re, urllib.request
from datetime import datetime, timedelta

SERIES = {"BTC/USD": ("KXBTCD", "Bitcoin price"), "ETH/USD": ("KXETHD", "Ethereum price")}
REST = "https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker={}&status=open&limit=1000"
MAX_SPREAD = 0.10


def _strike(label):
    m = re.search(r"\$([\d,]+(?:\.\d+)?)\s+or above", label or "")
    return float(m.group(1).replace(",", "")) if m else None


def _rows_pmxt():
    import pmxt
    k, rows = pmxt.Kalshi(), []
    for coin, (_, query) in SERIES.items():
        for m in k.fetch_markets(query=query, limit=500):
            if not m.resolution_date or "price on" not in (m.title or "").lower():
                continue
            for o in m.outcomes:
                s = _strike(o.label)
                if s and o.price is not None:
                    rows.append((coin, m.resolution_date, s, float(o.price)))
    return rows


def _rows_rest():
    rows = []
    for coin, (series, _) in SERIES.items():
        with urllib.request.urlopen(REST.format(series), timeout=20) as r:
            for m in json.load(r).get("markets", []):
                if m.get("strike_type") != "greater" or m.get("floor_strike") is None:
                    continue
                bid, ask = float(m.get("yes_bid_dollars") or 0), float(m.get("yes_ask_dollars") or 0)
                if ask <= 0 or ask - bid > MAX_SPREAD:
                    continue                                    # no real two-sided quote
                close = datetime.fromisoformat(m["close_time"].replace("Z", "+00:00"))
                rows.append((coin, close, float(m["floor_strike"]) + 0.01, (bid + ask) / 2))
    return rows


def kalshi_context():
    for name, fn in (("pmxt", _rows_pmxt), ("kalshi rest", _rows_rest)):
        try:
            rows = fn()
            if rows:
                print(f"kalshi: {len(rows)} strike quotes via {name}")
                return rows
        except Exception as e:
            print(f"kalshi via {name} failed (ignored): {e}")
    return []


def prob_above(coin, strike, end, rows, window=timedelta(hours=12)):
    """Kalshi-implied P(coin >= strike) at the Kalshi close nearest `end` (within 12h), interpolated between strikes."""
    near = [r for r in rows if r[0] == coin and abs(r[1] - end) <= window]
    if not near:
        return None
    close = min({r[1] for r in near}, key=lambda c: abs(c - end))
    pts = sorted((r[2], r[3]) for r in near if r[1] == close)
    if len(pts) < 3 or not (pts[0][0] <= strike <= pts[-1][0]):
        return None
    for (k1, p1), (k2, p2) in zip(pts, pts[1:]):
        if k1 <= strike <= k2:
            return p1 if k2 == k1 else p1 + (p2 - p1) * (strike - k1) / (k2 - k1)
    return None
