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

# ---- Strategy selection (per account, set by the workflow) ----
STRATEGY = os.environ.get("STRATEGY", "trend_etf")

# Aggressive stock momentum (paper account). Liquid, fractionable large caps + sector ETFs.
AGGR_UNIVERSE = [
    "AAPL", "MSFT", "NVDA", "AMZN", "META", "GOOGL", "AVGO", "TSLA", "AMD", "NFLX", "CRM", "ORCL",
    "ADBE", "COST", "LLY", "UNH", "JPM", "V", "MA", "GS", "CAT", "GE", "XOM", "CVX", "UBER",
    "MU", "QCOM", "TXN", "ANET", "PANW", "NOW", "ISRG", "BKNG", "HD", "WMT", "KO", "PG",
    "SMH", "XLE", "XLF", "XLK", "XLV", "XLI", "GLD",
]
AGGR_TOP_N = 3                # concentrated: 3 names, ~33% each
AGGR_LOOKBACK = 63            # ~3 months momentum
AGGR_SKIP = 5                 # skip the last week (short-term reversal)
AGGR_SMA = 50                 # each pick must be above its 50-day average
AGGR_KEEP_RANK = 6            # hysteresis: keep a holding while it stays in the top 6
REGIME_SYMBOL, REGIME_SMA = "SPY", 200   # risk-off when SPY is below its 200-day
RISKOFF_EXPOSURE = float(os.environ.get("RISKOFF_EXPOSURE", "0.5"))  # share kept invested when SPY < 200d (backtest: 0.5 beat 0)
INSIDER_BONUS = 0.10          # +10 pts of momentum score for a recent insider cluster buy

LEV_SYMBOLS = ["TQQQ", "QQQ"]   # leveraged trend: 50/50 when QQQ is above its 200-day
ALLOWLIST = ALLOWLIST | set(AGGR_UNIVERSE) | {REGIME_SYMBOL} | set(LEV_SYMBOLS) | {"TQQQ", "SOXL", "UPRO", "TECL", "FAS", "TNA"}

# Playbook rules (see PLAYBOOK.md). Each was backtested before being turned on.
TRAIL_STOP_PCT = float(os.environ.get("TRAIL_STOP_PCT", "0"))      # off: backtest showed it cut returns (0.12 = drop picks >12% below 20d high)
TRAIL_LOOKBACK = 20
VOL_BRAKE = float(os.environ.get("VOL_BRAKE", "0.30"))             # SPY 20d annualized vol above this -> half exposure (0 = off)
VOL_LOOKBACK = 20

# Extra tournament candidates
LEV_ROTATION = ["TQQQ", "SOXL", "UPRO", "TECL", "FAS", "TNA"]   # 3x ETFs; hold the strongest one

# ---- More distinct tournament styles ----
SECTORS = ["XLK", "XLF", "XLV", "XLE", "XLI", "XLY", "XLP", "XLU", "XLB", "XLRE", "XLC"]
DEFENSIVE = ["KO", "PG", "WMT", "COST", "JNJ", "PEP", "MCD", "XLP", "XLU", "XLV", "GLD", "TLT", "VZ", "DUK"]
VOLATILE = ["TSLA", "NVDA", "AMD", "COIN", "MSTR", "PLTR", "SMCI", "MARA", "RIOT", "SOFI", "HOOD", "RIVN",
            "SHOP", "AFRM", "UPST", "ROKU", "SNAP", "MU", "AVGO", "SOXL", "TQQQ", "UBER", "META", "NFLX"]
ALLOWLIST = ALLOWLIST | set(SECTORS) | set(DEFENSIVE) | set(VOLATILE)

DAY_MAX_POS = 3          # day trader: at most 3 positions
DAY_TARGET = 0.03        # take profit at +3%
DAY_STOP = 0.015         # stop loss at -1.5%
DAY_MAX_RUNS = 3         # exit after ~3 checks if neither target nor stop hit
DAY_LAST_ENTRY_HOUR = 15.75  # from 3:45 PM ET: no new entries, and only strong winners are held overnight

ALLOWLIST = ALLOWLIST | {"SOXS", "SQQQ", "LABU", "NVDL", "TSLL", "CONL", "IONQ", "RGTI", "GME", "AMC"}
ALLOWLIST = ALLOWLIST | {"AGG", "IEF", "DBC", "SCHD", "VTI", "BIL"}
