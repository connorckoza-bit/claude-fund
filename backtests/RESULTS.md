# Backtest results

Generated 2026-12-17 23:51 UTC from Alpaca daily data since 2016-01-01 (first 260 days used as warm-up). 5 bps cost per trade side. $70 stop applied from a $100 start.

**Caveat:** the aggressive stock universe is today's large caps, so it has survivorship bias and overstates past returns. Insider and politician signals can't be backtested here and are excluded.

## Full period

| Strategy | Yearly return | Worst drop | Return per unit of drop | $100 became | Lowest point | Hit $70 stop? | Switches |
|---|---|---|---|---|---|---|---|
| SPY buy & hold | +14.0% | -33.8% | 0.41 | $367 | $99 | no | 1 |
| trend_etf | +5.6% | -32.9% | 0.17 | $172 | $87 | no | 427 |
| aggressive | +22.5% | -33.1% | 0.68 | $752 | $96 | no | 424 |
| lev_trend | +25.7% | -41.5% | 0.62 | $970 | $99 | no | 44 |
| aggressive, no playbook rules | +26.8% | -40.6% | 0.66 | $1,052 | $96 | no | 363 |
| aggressive + loser cut only | +22.3% | -33.5% | 0.67 | $737 | $96 | no | 424 |
| aggressive + volatility brake only | +27.0% | -40.3% | 0.67 | $1,071 | $96 | no | 363 |

## Last 3 years

| Strategy | Yearly return | Worst drop | Return per unit of drop | $100 became | Lowest point | Hit $70 stop? | Switches |
|---|---|---|---|---|---|---|---|
| SPY buy & hold | +17.4% | -18.8% | 0.93 | $163 | $100 | no | 1 |
| trend_etf | +10.2% | -19.5% | 0.53 | $134 | $100 | no | 139 |
| aggressive | +15.7% | -33.1% | 0.47 | $155 | $95 | no | 147 |
| lev_trend | +20.8% | -30.6% | 0.68 | $177 | $100 | no | 10 |
| aggressive, no playbook rules | +27.8% | -40.6% | 0.69 | $210 | $95 | no | 117 |
| aggressive + loser cut only | +15.7% | -33.5% | 0.47 | $156 | $95 | no | 147 |
| aggressive + volatility brake only | +27.8% | -40.3% | 0.69 | $210 | $95 | no | 117 |

## Last 12 months

| Strategy | Yearly return | Worst drop | Return per unit of drop | $100 became | Lowest point | Hit $70 stop? | Switches |
|---|---|---|---|---|---|---|---|
| SPY buy & hold | +6.2% | -11.6% | 0.54 | $106 | $93 | no | 1 |
| trend_etf | -2.9% | -19.5% | -0.15 | $97 | $97 | no | 48 |
| aggressive | +2.1% | -33.1% | 0.06 | $102 | $96 | no | 61 |
| lev_trend | -10.7% | -30.6% | -0.35 | $89 | $85 | no | 6 |
| aggressive, no playbook rules | +13.1% | -40.6% | 0.32 | $113 | $96 | no | 51 |
| aggressive + loser cut only | +2.2% | -33.5% | 0.06 | $102 | $96 | no | 61 |
| aggressive + volatility brake only | +13.0% | -40.3% | 0.32 | $113 | $96 | no | 51 |

