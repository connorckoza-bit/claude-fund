# Backtest results

Generated 2026-12-18 21:59 UTC from Alpaca daily data since 2016-01-01 (first 260 days used as warm-up). 5 bps cost per trade side. $70 stop applied from a $100 start.

**Caveat:** the aggressive stock universe is today's large caps, so it has survivorship bias and overstates past returns. Insider and politician signals can't be backtested here and are excluded.

## Full period

| Strategy | Yearly return | Worst drop | Return per unit of drop | $100 became | Lowest point | Hit $70 stop? | Switches |
|---|---|---|---|---|---|---|---|
| SPY buy & hold | +14.2% | -33.8% | 0.42 | $372 | $99 | no | 1 |
| trend_etf | +5.6% | -32.9% | 0.17 | $172 | $87 | no | 427 |
| aggressive | +26.8% | -40.1% | 0.67 | $1,054 | $96 | no | 466 |
| lev_trend | +25.7% | -41.5% | 0.62 | $970 | $99 | no | 44 |
| lev_rotation | +17.6% | -59.6% | 0.29 | $499 | $75 | no | 240 |
| concentrated | +38.6% | -64.8% | 0.60 | $2,556 | $89 | no | 313 |
| aggressive_5 | +25.2% | -29.3% | 0.86 | $927 | $97 | no | 634 |
| dip_buyer | +19.0% | -45.8% | 0.42 | $564 | $99 | no | 1307 |
| low_vol_defensive | +6.6% | -21.6% | 0.31 | $189 | $100 | no | 449 |
| sector_rotation | +10.2% | -33.5% | 0.30 | $262 | $83 | no | 506 |
| breakout | +30.6% | -56.8% | 0.54 | $1,413 | $99 | no | 520 |
| lev_rotation_free | +15.4% | -72.8% | 0.21 | $415 | $85 | no | 248 |
| core_satellite | +19.9% | -27.5% | 0.72 | $607 | $99 | no | 634 |
| dual_momentum | +4.6% | -30.0% | 0.15 | $157 | $93 | no | 119 |
| all_weather | +5.9% | -24.0% | 0.25 | $177 | $99 | no | 1 |
| qqq_hold | +19.6% | -35.0% | 0.56 | $589 | $100 | no | 1 |
| regime_switcher | +17.6% | -34.5% | 0.51 | $499 | $98 | no | 906 |
| aggressive_5, 50% invested in downtrends | +25.2% | -29.3% | 0.86 | $927 | $97 | no | 634 |
| aggressive_5, fully invested always | +25.4% | -32.9% | 0.77 | $943 | $97 | no | 634 |
| aggressive, no playbook rules | +26.1% | -40.0% | 0.65 | $996 | $96 | no | 469 |
| aggressive + loser cut | +22.5% | -32.9% | 0.68 | $748 | $96 | no | 529 |

## Last 3 years

| Strategy | Yearly return | Worst drop | Return per unit of drop | $100 became | Lowest point | Hit $70 stop? | Switches |
|---|---|---|---|---|---|---|---|
| SPY buy & hold | +17.8% | -18.8% | 0.95 | $164 | $100 | no | 1 |
| trend_etf | +10.1% | -19.5% | 0.52 | $134 | $100 | no | 139 |
| aggressive | +27.5% | -40.1% | 0.69 | $209 | $96 | no | 132 |
| lev_trend | +20.5% | -30.6% | 0.67 | $176 | $100 | no | 10 |
| lev_rotation | +41.6% | -59.4% | 0.70 | $287 | $82 | no | 85 |
| concentrated | +26.7% | -50.3% | 0.53 | $205 | $100 | no | 93 |
| aggressive_5 | +28.6% | -29.3% | 0.98 | $214 | $96 | no | 177 |
| dip_buyer | +16.4% | -28.8% | 0.57 | $158 | $97 | no | 389 |
| low_vol_defensive | +11.3% | -11.1% | 1.02 | $138 | $100 | no | 122 |
| sector_rotation | +19.2% | -20.9% | 0.92 | $170 | $100 | no | 148 |
| breakout | +36.8% | -41.4% | 0.89 | $258 | $93 | no | 168 |
| lev_rotation_free | +41.6% | -59.4% | 0.70 | $287 | $82 | no | 85 |
| core_satellite | +22.7% | -19.7% | 1.15 | $186 | $100 | no | 177 |
| dual_momentum | +7.3% | -23.9% | 0.31 | $124 | $100 | no | 41 |
| all_weather | +8.2% | -7.0% | 1.18 | $127 | $100 | no | 1 |
| qqq_hold | +20.5% | -22.8% | 0.90 | $176 | $100 | no | 1 |
| regime_switcher | +24.3% | -31.2% | 0.78 | $193 | $92 | no | 270 |
| aggressive_5, 50% invested in downtrends | +28.6% | -29.3% | 0.98 | $214 | $96 | no | 177 |
| aggressive_5, fully invested always | +29.0% | -29.2% | 0.99 | $216 | $96 | no | 177 |
| aggressive, no playbook rules | +27.8% | -40.0% | 0.69 | $210 | $96 | no | 133 |
| aggressive + loser cut | +15.7% | -32.9% | 0.48 | $155 | $96 | no | 162 |

## Last 12 months

| Strategy | Yearly return | Worst drop | Return per unit of drop | $100 became | Lowest point | Hit $70 stop? | Switches |
|---|---|---|---|---|---|---|---|
| SPY buy & hold | +7.1% | -11.6% | 0.61 | $107 | $92 | no | 1 |
| trend_etf | -3.7% | -19.5% | -0.19 | $96 | $96 | no | 48 |
| aggressive | +8.4% | -40.1% | 0.21 | $109 | $94 | no | 54 |
| lev_trend | -11.4% | -30.6% | -0.37 | $88 | $84 | no | 6 |
| lev_rotation | +54.9% | -59.4% | 0.93 | $156 | $78 | no | 35 |
| concentrated | +3.6% | -50.3% | 0.07 | $104 | $85 | no | 30 |
| aggressive_5 | +21.2% | -29.3% | 0.72 | $122 | $95 | no | 66 |
| dip_buyer | +1.0% | -23.3% | 0.04 | $101 | $87 | no | 115 |
| low_vol_defensive | +6.7% | -11.1% | 0.60 | $107 | $98 | no | 33 |
| sector_rotation | +25.1% | -6.0% | 4.20 | $126 | $100 | no | 50 |
| breakout | +9.2% | -41.4% | 0.22 | $109 | $85 | no | 64 |
| lev_rotation_free | +54.9% | -59.4% | 0.93 | $156 | $78 | no | 35 |
| core_satellite | +12.7% | -17.5% | 0.73 | $113 | $96 | no | 66 |
| dual_momentum | +4.9% | -13.9% | 0.35 | $105 | $99 | no | 21 |
| all_weather | +1.7% | -5.8% | 0.30 | $102 | $99 | no | 1 |
| qqq_hold | +8.3% | -19.9% | 0.42 | $108 | $89 | no | 1 |
| regime_switcher | +41.4% | -19.8% | 2.10 | $142 | $93 | no | 108 |
| aggressive_5, 50% invested in downtrends | +21.2% | -29.3% | 0.72 | $122 | $95 | no | 66 |
| aggressive_5, fully invested always | +24.4% | -29.2% | 0.83 | $125 | $95 | no | 66 |
| aggressive, no playbook rules | +8.5% | -40.0% | 0.21 | $109 | $94 | no | 55 |
| aggressive + loser cut | -1.5% | -32.9% | -0.05 | $98 | $94 | no | 64 |

