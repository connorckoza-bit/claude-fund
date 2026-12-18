# Backtest results

Generated 2026-12-18 03:22 UTC from Alpaca daily data since 2016-01-01 (first 260 days used as warm-up). 5 bps cost per trade side. $70 stop applied from a $100 start.

**Caveat:** the aggressive stock universe is today's large caps, so it has survivorship bias and overstates past returns. Insider and politician signals can't be backtested here and are excluded.

## Full period

| Strategy | Yearly return | Worst drop | Return per unit of drop | $100 became | Lowest point | Hit $70 stop? | Switches |
|---|---|---|---|---|---|---|---|
| SPY buy & hold | +14.0% | -33.8% | 0.41 | $367 | $99 | no | 1 |
| trend_etf | +5.6% | -32.9% | 0.17 | $172 | $87 | no | 427 |
| aggressive | +27.0% | -40.3% | 0.67 | $1,071 | $96 | no | 363 |
| lev_trend | +25.7% | -41.5% | 0.62 | $970 | $99 | no | 44 |
| lev_rotation | +17.6% | -59.6% | 0.29 | $499 | $75 | no | 240 |
| concentrated | +38.6% | -62.7% | 0.62 | $2,544 | $89 | no | 239 |
| aggressive_5 | +24.5% | -29.6% | 0.83 | $877 | $97 | no | 476 |
| aggressive, no playbook rules | +26.8% | -40.6% | 0.66 | $1,052 | $96 | no | 363 |
| aggressive + loser cut | +22.5% | -33.1% | 0.68 | $752 | $96 | no | 424 |

## Last 3 years

| Strategy | Yearly return | Worst drop | Return per unit of drop | $100 became | Lowest point | Hit $70 stop? | Switches |
|---|---|---|---|---|---|---|---|
| SPY buy & hold | +17.4% | -18.8% | 0.93 | $163 | $100 | no | 1 |
| trend_etf | +10.2% | -19.5% | 0.53 | $134 | $100 | no | 139 |
| aggressive | +27.8% | -40.3% | 0.69 | $210 | $95 | no | 117 |
| lev_trend | +20.8% | -30.6% | 0.68 | $177 | $100 | no | 10 |
| lev_rotation | +42.8% | -59.3% | 0.72 | $294 | $84 | no | 85 |
| concentrated | +25.6% | -50.5% | 0.51 | $199 | $100 | no | 83 |
| aggressive_5 | +29.5% | -29.6% | 1.00 | $219 | $95 | no | 151 |
| aggressive, no playbook rules | +27.8% | -40.6% | 0.69 | $210 | $95 | no | 117 |
| aggressive + loser cut | +15.7% | -33.1% | 0.47 | $155 | $95 | no | 147 |

## Last 12 months

| Strategy | Yearly return | Worst drop | Return per unit of drop | $100 became | Lowest point | Hit $70 stop? | Switches |
|---|---|---|---|---|---|---|---|
| SPY buy & hold | +6.2% | -11.6% | 0.54 | $106 | $93 | no | 1 |
| trend_etf | -2.9% | -19.5% | -0.15 | $97 | $97 | no | 48 |
| aggressive | +13.0% | -40.3% | 0.32 | $113 | $96 | no | 51 |
| lev_trend | -10.7% | -30.6% | -0.35 | $89 | $85 | no | 6 |
| lev_rotation | +60.8% | -59.3% | 1.02 | $162 | $81 | no | 35 |
| concentrated | +7.8% | -50.5% | 0.15 | $108 | $89 | no | 28 |
| aggressive_5 | +19.3% | -29.6% | 0.65 | $120 | $97 | no | 59 |
| aggressive, no playbook rules | +13.1% | -40.6% | 0.32 | $113 | $96 | no | 51 |
| aggressive + loser cut | +2.1% | -33.1% | 0.06 | $102 | $96 | no | 61 |

