# Backtest results

Generated 2026-12-18 16:53 UTC from Alpaca daily data since 2016-01-01 (first 260 days used as warm-up). 5 bps cost per trade side. $70 stop applied from a $100 start.

**Caveat:** the aggressive stock universe is today's large caps, so it has survivorship bias and overstates past returns. Insider and politician signals can't be backtested here and are excluded.

## Full period

| Strategy | Yearly return | Worst drop | Return per unit of drop | $100 became | Lowest point | Hit $70 stop? | Switches |
|---|---|---|---|---|---|---|---|
| SPY buy & hold | +14.2% | -33.8% | 0.42 | $373 | $99 | no | 1 |
| trend_etf | +5.7% | -32.9% | 0.17 | $173 | $87 | no | 427 |
| aggressive | +27.0% | -40.3% | 0.67 | $1,071 | $96 | no | 363 |
| lev_trend | +25.7% | -41.5% | 0.62 | $970 | $99 | no | 44 |
| lev_rotation | +17.6% | -59.6% | 0.29 | $499 | $75 | no | 240 |
| concentrated | +38.6% | -62.7% | 0.62 | $2,546 | $89 | no | 239 |
| aggressive_5 | +24.5% | -29.6% | 0.83 | $877 | $97 | no | 476 |
| dip_buyer | +19.0% | -45.8% | 0.42 | $564 | $99 | no | 1307 |
| low_vol_defensive | +6.6% | -21.6% | 0.31 | $189 | $100 | no | 449 |
| sector_rotation | +10.2% | -33.5% | 0.30 | $262 | $83 | no | 506 |
| breakout | +30.5% | -56.8% | 0.54 | $1,407 | $99 | no | 520 |
| lev_rotation_free | +15.4% | -72.8% | 0.21 | $416 | $85 | no | 248 |
| core_satellite | +19.8% | -27.9% | 0.71 | $599 | $99 | no | 476 |
| dual_momentum | +4.6% | -30.0% | 0.15 | $157 | $93 | no | 119 |
| all_weather | +5.9% | -24.0% | 0.25 | $177 | $99 | no | 1 |
| qqq_hold | +19.5% | -35.0% | 0.56 | $587 | $100 | no | 1 |
| aggressive_5, 50% invested in downtrends | +25.2% | -29.3% | 0.86 | $930 | $97 | no | 634 |
| aggressive_5, fully invested always | +25.4% | -32.9% | 0.77 | $948 | $97 | no | 634 |
| aggressive, no playbook rules | +26.8% | -40.6% | 0.66 | $1,053 | $96 | no | 363 |
| aggressive + loser cut | +22.5% | -33.1% | 0.68 | $752 | $96 | no | 424 |

## Last 3 years

| Strategy | Yearly return | Worst drop | Return per unit of drop | $100 became | Lowest point | Hit $70 stop? | Switches |
|---|---|---|---|---|---|---|---|
| SPY buy & hold | +17.9% | -18.8% | 0.95 | $164 | $100 | no | 1 |
| trend_etf | +10.3% | -19.5% | 0.53 | $135 | $100 | no | 139 |
| aggressive | +28.4% | -40.3% | 0.71 | $213 | $96 | no | 117 |
| lev_trend | +20.5% | -30.6% | 0.67 | $176 | $100 | no | 10 |
| lev_rotation | +41.6% | -59.4% | 0.70 | $287 | $82 | no | 85 |
| concentrated | +24.9% | -50.5% | 0.49 | $196 | $100 | no | 83 |
| aggressive_5 | +28.6% | -29.6% | 0.97 | $214 | $96 | no | 150 |
| dip_buyer | +16.4% | -28.8% | 0.57 | $158 | $97 | no | 389 |
| low_vol_defensive | +11.5% | -11.1% | 1.04 | $139 | $100 | no | 122 |
| sector_rotation | +19.3% | -20.9% | 0.93 | $171 | $100 | no | 148 |
| breakout | +36.6% | -41.4% | 0.88 | $257 | $93 | no | 168 |
| lev_rotation_free | +41.6% | -59.4% | 0.70 | $287 | $82 | no | 85 |
| core_satellite | +22.7% | -18.7% | 1.21 | $186 | $100 | no | 150 |
| dual_momentum | +7.3% | -23.9% | 0.31 | $124 | $100 | no | 41 |
| all_weather | +8.2% | -7.0% | 1.18 | $127 | $100 | no | 1 |
| qqq_hold | +20.3% | -22.8% | 0.89 | $175 | $100 | no | 1 |
| aggressive_5, 50% invested in downtrends | +28.7% | -29.3% | 0.98 | $215 | $96 | no | 177 |
| aggressive_5, fully invested always | +29.2% | -29.2% | 1.00 | $217 | $96 | no | 177 |
| aggressive, no playbook rules | +28.5% | -40.6% | 0.70 | $214 | $96 | no | 117 |
| aggressive + loser cut | +16.3% | -33.1% | 0.49 | $158 | $96 | no | 147 |

## Last 12 months

| Strategy | Yearly return | Worst drop | Return per unit of drop | $100 became | Lowest point | Hit $70 stop? | Switches |
|---|---|---|---|---|---|---|---|
| SPY buy & hold | +7.2% | -11.6% | 0.62 | $107 | $92 | no | 1 |
| trend_etf | -3.2% | -19.5% | -0.16 | $97 | $96 | no | 48 |
| aggressive | +9.8% | -40.3% | 0.24 | $110 | $94 | no | 51 |
| lev_trend | -11.4% | -30.6% | -0.37 | $88 | $84 | no | 6 |
| lev_rotation | +54.9% | -59.4% | 0.93 | $156 | $78 | no | 35 |
| concentrated | +3.3% | -50.5% | 0.07 | $103 | $85 | no | 28 |
| aggressive_5 | +18.0% | -29.6% | 0.61 | $118 | $95 | no | 60 |
| dip_buyer | +1.1% | -23.3% | 0.05 | $101 | $87 | no | 115 |
| low_vol_defensive | +7.2% | -11.1% | 0.65 | $107 | $98 | no | 33 |
| sector_rotation | +25.3% | -6.0% | 4.24 | $126 | $100 | no | 50 |
| breakout | +8.7% | -41.4% | 0.21 | $109 | $85 | no | 64 |
| lev_rotation_free | +54.9% | -59.4% | 0.93 | $156 | $78 | no | 35 |
| core_satellite | +11.7% | -17.5% | 0.67 | $112 | $96 | no | 60 |
| dual_momentum | +5.0% | -13.9% | 0.36 | $105 | $99 | no | 21 |
| all_weather | +1.8% | -5.8% | 0.31 | $102 | $99 | no | 1 |
| qqq_hold | +8.0% | -19.9% | 0.40 | $108 | $89 | no | 1 |
| aggressive_5, 50% invested in downtrends | +21.5% | -29.3% | 0.74 | $122 | $95 | no | 66 |
| aggressive_5, fully invested always | +25.1% | -29.2% | 0.86 | $126 | $95 | no | 66 |
| aggressive, no playbook rules | +9.9% | -40.6% | 0.24 | $110 | $94 | no | 51 |
| aggressive + loser cut | -0.9% | -33.1% | -0.03 | $99 | $94 | no | 61 |

