"""Thin Alpaca wrapper plus a fake broker for tests."""
import os
from datetime import datetime, timedelta, timezone
from . import config as C


class AlpacaBroker:
    def __init__(self):
        from alpaca.trading.client import TradingClient
        from alpaca.data.historical import StockHistoricalDataClient
        key, secret = os.environ["ALPACA_KEY_ID"], os.environ["ALPACA_SECRET_KEY"]
        self.t = TradingClient(key, secret, paper=C.PAPER)
        self.d = StockHistoricalDataClient(key, secret)

    def equity(self) -> float:
        return float(self.t.get_account().equity)

    def positions(self) -> dict[str, float]:
        return {p.symbol: float(p.market_value) for p in self.t.get_all_positions()}

    def market_open(self) -> bool:
        return self.t.get_clock().is_open

    def closes(self, symbols, days=320) -> dict[str, list[float]]:
        from alpaca.data.requests import StockBarsRequest
        from alpaca.data.timeframe import TimeFrame
        from alpaca.data.enums import DataFeed
        req = StockBarsRequest(symbol_or_symbols=list(symbols), timeframe=TimeFrame.Day,
                               start=datetime.now(timezone.utc) - timedelta(days=days * 1.5),
                               feed=DataFeed.IEX)
        bars = self.d.get_stock_bars(req).data
        return {s: [b.close for b in bars.get(s, [])] for s in symbols}

    def intraday(self, symbols, minutes=40) -> dict[str, list[float]]:
        """Recent 5-minute closes (IEX, free) for the last `minutes`."""
        from alpaca.data.requests import StockBarsRequest
        from alpaca.data.timeframe import TimeFrame, TimeFrameUnit
        from alpaca.data.enums import DataFeed
        req = StockBarsRequest(symbol_or_symbols=list(symbols), timeframe=TimeFrame(5, TimeFrameUnit.Minute),
                               start=datetime.now(timezone.utc) - timedelta(minutes=minutes), feed=DataFeed.IEX)
        bars = self.d.get_stock_bars(req).data
        return {s: [b.close for b in bars.get(s, [])] for s in symbols}

    def submit(self, o: dict) -> str:
        if o["close"]:
            return str(self.t.close_position(o["symbol"]).id)
        from alpaca.trading.requests import MarketOrderRequest
        from alpaca.trading.enums import OrderSide, TimeInForce
        r = self.t.submit_order(MarketOrderRequest(symbol=o["symbol"], notional=o["usd"],
                                side=OrderSide.BUY if o["side"] == "buy" else OrderSide.SELL,
                                time_in_force=TimeInForce.DAY))
        return str(r.id)

    def liquidate(self) -> None:
        self.t.cancel_orders()
        self.t.close_all_positions(cancel_orders=True)


class FakeBroker:
    offline = True

    def __init__(self, equity=100.0, positions=None, closes=None, is_open=True):
        self._eq, self._pos, self._closes, self._open = equity, dict(positions or {}), closes or {}, is_open
        self.submitted, self.liquidated = [], False

    def equity(self): return self._eq
    def positions(self): return dict(self._pos)
    def market_open(self): return self._open
    def closes(self, symbols, days=320): return {s: self._closes.get(s, []) for s in symbols}
    def submit(self, o): self.submitted.append(o); return f"fake-{len(self.submitted)}"
    def liquidate(self): self.liquidated = True; self._pos = {}
