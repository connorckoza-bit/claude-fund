"""Hard limits. The risk layer enforces these no matter what the strategy says."""
import os

PAPER = os.environ.get("ALPACA_PAPER", "true").lower() != "false"  # live only if explicitly "false"
EQUITY_FLOOR = float(os.environ.get("EQUITY_FLOOR", "70"))         # stop everything at or below this
MAX_POSITION_PCT = 0.60       # no single holding above 60% of equity
MIN_ORDER_USD = 1.00          # Alpaca's fractional minimum
CASH_BUFFER_PCT = 0.02        # keep 2% cash for rounding/fees
MAX_ORDERS_PER_RUN = 10       # runaway-loop guard

# Trend-following ETF rotation universe (liquid, fractionable ETFs only)
RISK_ASSETS = ["SPY", "QQQ", "IWM", "EFA", "EEM", "TLT", "GLD", "VNQ"]
SAFE_ASSET = "SGOV"           # T-bill ETF used as "cash" when nothing is trending
ALLOWLIST = set(RISK_ASSETS) | {SAFE_ASSET}

TOP_N = 2                     # hold the 2 strongest trending assets
MOMENTUM_DAYS = 126           # ~6 months
TREND_SMA_DAYS = 200
