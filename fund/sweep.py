"""Day-trader exit sweep with vectorbt (github.com/polakowo/vectorbt): replays the day trader's entries on
10-minute bars of its volatile-stock universe over the last ~60 trading days and tries a grid of stop-loss,
take-profit and trailing-stop settings. Everything is closed by 3:50 PM ET (no overnight holds in the sweep).
Writes backtests/DAYTRADER_SWEEP.md. Approximation: the live bot's trail only starts once a trade is +2%."""
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from . import config as C

OUT = Path(__file__).resolve().parent.parent / "backtests" / "DAYTRADER_SWEEP.md"
COST = 0.0005


def fetch(days=90):
    from alpaca.data.enums import Adjustment, DataFeed
    from alpaca.data.historical import StockHistoricalDataClient
    from alpaca.data.requests import StockBarsRequest
    from alpaca.data.timeframe import TimeFrame, TimeFrameUnit
    cli = StockHistoricalDataClient(os.environ["ALPACA_KEY_ID"], os.environ["ALPACA_SECRET_KEY"])
    end = datetime.now(timezone.utc) - timedelta(minutes=20)
    df = cli.get_stock_bars(StockBarsRequest(symbol_or_symbols=sorted(set(C.VOLATILE) | {"SPY"}),
                                             timeframe=TimeFrame(10, TimeFrameUnit.Minute), start=end - timedelta(days=days),
                                             end=end, adjustment=Adjustment.ALL, feed=DataFeed.SIP)).df
    px = df["close"].unstack(0)
    px.index = px.index.tz_convert("America/New_York")
    return px.between_time("09:30", "15:59").ffill()


def signals(px):
    day = px.index.normalize()
    closes = px.groupby(day).last()
    prev = closes.shift(1).reindex(day).set_axis(px.index)
    chg = px / prev - 1
    spy_green = chg["SPY"] > 0
    rising = px / px.shift(2) - 1 >= 0.002                     # still rising over the last ~20 minutes
    t = px.index.hour + px.index.minute / 60
    window = (t >= 9.67) & (t <= 15.5)
    stocks = [c for c in px.columns if c != "SPY"]
    entries = (chg[stocks].ge(0.02) & chg[stocks].le(0.08) & rising[stocks]).mul(spy_green & window, axis=0)
    exits = pd.DataFrame(np.repeat(((t >= 15.83) & (t < 16))[:, None], len(stocks), axis=1), index=px.index, columns=stocks)
    return px[stocks], entries.astype(bool), exits


def run(px, entries, exits):
    import vectorbt as vbt
    grid = []
    for sl in (0.008, 0.012, 0.016, 0.02, 0.03):
        for tp in (0.02, 0.03, 0.05, None):
            grid.append(("fixed stop + target", sl, tp, False))
        grid.append(("trailing stop", sl, None, True))
    rows = []
    for name, sl, tp, trail in grid:
        pf = vbt.Portfolio.from_signals(px, entries, exits, sl_stop=sl, sl_trail=trail, tp_stop=tp if tp else np.inf,
                                        fees=COST, freq="10min", init_cash=100.0, accumulate=False)
        tr = pf.trades.records_readable
        n = len(tr)
        if not n:
            continue
        r = tr["Return"]
        rows.append({"rule": name, "stop": f"-{sl:.1%}", "target": f"+{tp:.0%}" if tp else ("trailing" if trail else "none (exit at close)"),
                     "trades": n, "win rate": f"{(r > 0).mean():.0%}", "avg per trade": f"{r.mean():+.2%}",
                     "_avg": r.mean(), "sum of trade returns": f"{r.sum():+.1%}"})
    return pd.DataFrame(rows).sort_values("_avg", ascending=False)


def _table(df):
    head = "| " + " | ".join(df.columns) + " |"
    return "\n".join([head, "|" + "---|" * len(df.columns)] + ["| " + " | ".join(str(v) for v in r) + " |" for r in df.itertuples(index=False)])


def main():
    px = fetch()
    stocks, entries, exits = signals(px)
    res = run(stocks, entries, exits)
    days = px.index.normalize().nunique()
    best = res.iloc[0]
    md = [f"# Day-trader exit sweep (vectorbt)", "",
          f"{days} trading days of 10-minute bars, {stocks.shape[1]} volatile stocks, {COST:.2%} cost per side. "
          f"Entries follow the day trader's rules (up 2-8% today, S&P green, still rising). Sorted by average return per trade.", "",
          f"**Best:** {best['rule']}, stop {best['stop']}, target {best['target']}: {best['avg per trade']} per trade over {best['trades']} trades.", "",
          _table(res.drop(columns="_avg")), "",
          f"_Run {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC._"]
    OUT.write_text("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
