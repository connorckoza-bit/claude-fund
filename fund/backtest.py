"""Backtest every strategy on real daily history from Alpaca and write backtests/RESULTS.md.
Run in GitHub Actions (needs Alpaca keys). Trades at the close on the signal day, 5 bps cost
per side, rebalances only when the target set changes, and applies the $70 stop."""
import os, sys
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd
from . import config as C, strategy

COST = 0.0005
START = "2016-01-01"
WINDOW = 260


def fetch(symbols):
    from alpaca.data.historical import StockHistoricalDataClient
    from alpaca.data.requests import StockBarsRequest
    from alpaca.data.timeframe import TimeFrame
    from alpaca.data.enums import Adjustment, DataFeed
    cli = StockHistoricalDataClient(os.environ["ALPACA_KEY_ID"], os.environ["ALPACA_SECRET_KEY"])
    df = cli.get_stock_bars(StockBarsRequest(symbol_or_symbols=sorted(symbols), timeframe=TimeFrame.Day,
                            start=datetime.fromisoformat(START).replace(tzinfo=timezone.utc),
                            adjustment=Adjustment.ALL, feed=DataFeed.SIP)).df
    px = df["close"].unstack(0)
    px.index = pd.to_datetime(px.index).tz_convert("America/New_York").normalize()
    return px.sort_index()


def simulate(px, fn, warmup=WINDOW):
    rets = px.pct_change().fillna(0.0)
    safe = C.SAFE_ASSET if C.SAFE_ASSET in px and px[C.SAFE_ASSET].notna().sum() > 0 else None
    eq, w, curve, stopped, trades = 100.0, {}, [], False, 0
    for i in range(len(px)):
        if i > warmup:
            day_r = sum(wt * (rets.iloc[i].get(s, 0.0) if not (s == C.SAFE_ASSET and pd.isna(px[s].iloc[i]))
                              else rets.iloc[i].get("BIL", 0.0)) for s, wt in w.items())
            eq *= 1 + (0 if pd.isna(day_r) else day_r)
        curve.append(eq)
        if stopped or i < warmup:
            continue
        if eq <= C.EQUITY_FLOOR:
            stopped, w = True, {}
            continue
        win = px.iloc[max(0, i - WINDOW + 1): i + 1]
        closes = {s: win[s].dropna().tolist() for s in win.columns}
        new, _ = fn(closes, set(w), None)
        if set(new) != set(w):
            turnover = sum(abs(new.get(s, 0) - w.get(s, 0)) for s in set(new) | set(w))
            eq *= 1 - COST * turnover
            w, trades = new, trades + 1
    return pd.Series(curve, index=px.index).iloc[warmup:], trades, stopped


def stats(curve):
    yrs = (curve.index[-1] - curve.index[0]).days / 365.25
    dd = (curve / curve.cummax() - 1).min()
    cagr = (curve.iloc[-1] / curve.iloc[0]) ** (1 / yrs) - 1
    worst_from_start = curve.min() / curve.iloc[0] * 100
    return cagr, dd, curve.iloc[-1] / curve.iloc[0] * 100, worst_from_start


def main():
    syms = C.ALLOWLIST | {"BIL", "SPY"}
    px = fetch(syms)
    out = Path(__file__).resolve().parent.parent / "backtests"
    out.mkdir(exist_ok=True)
    runs = {"SPY buy & hold": (lambda c, h, s: ({"SPY": 1.0}, {}))}
    runs.update({k: v for k, v in strategy.STRATEGIES.items()})

    def variant(**cfg):
        def fn(c, h, sig):
            old = {k: getattr(C, k) for k in cfg}
            for k, v in cfg.items():
                setattr(C, k, v)
            try:
                return strategy.aggressive(c, h, sig)
            finally:
                for k, v in old.items():
                    setattr(C, k, v)
        return fn
    runs["aggressive, no playbook rules"] = variant(TRAIL_STOP_PCT=0, VOL_BRAKE=0)
    runs["aggressive + loser cut only"] = variant(VOL_BRAKE=0)
    runs["aggressive + volatility brake only"] = variant(TRAIL_STOP_PCT=0)
    lines = ["# Backtest results", "",
             f"Generated {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC from Alpaca daily data since {START} "
             f"(first {WINDOW} days used as warm-up). 5 bps cost per trade side. $70 stop applied from a $100 start.",
             "", "**Caveat:** the aggressive stock universe is today's large caps, so it has survivorship bias and "
             "overstates past returns. Insider and politician signals can't be backtested here and are excluded.", ""]
    curves = {}
    for period, start in [("Full period", None), ("Last 3 years", px.index[-1] - pd.Timedelta(days=3 * 365 + WINDOW * 1.5)),
                          ("Last 12 months", px.index[-1] - pd.Timedelta(days=365 + WINDOW * 1.5))]:
        sub = px if start is None else px[px.index >= start]
        lines += [f"## {period}", "", "| Strategy | Yearly return | Worst drop | Return per unit of drop | $100 became | Lowest point | Hit $70 stop? | Switches |",
                  "|---|---|---|---|---|---|---|---|"]
        for name, fn in runs.items():
            curve, trades, stopped = simulate(sub, fn)
            cagr, dd, final, low = stats(curve)
            lines.append(f"| {name} | {cagr:+.1%} | {dd:.1%} | {cagr / abs(dd) if dd else 0:.2f} | ${final:,.0f} | ${low:,.0f} | {'YES' if stopped else 'no'} | {trades} |")
            if start is None:
                curves[name] = curve
        lines.append("")
    (out / "RESULTS.md").write_text("\n".join(lines) + "\n")
    pd.DataFrame(curves).round(2).to_csv(out / "curves.csv")
    print("\n".join(lines))


if __name__ == "__main__":
    if not os.environ.get("ALPACA_KEY_ID"):
        sys.exit("needs Alpaca keys")
    main()
