# Player props and other game markets on Polymarket (2026-12-20)

Data set: pm_props_hist0_*. hist = $500+ volume filter (biased: see notes); hist0 = no volume filter, random sample.
55967 settled non-moneyline game markets with pre-game trading (of 61225; flat/untraded ones dropped). Entry = last print N minutes before tip-off, buy 1c above it, taker fee 0.0695*p*(1-p), hold to settlement. t-stat on per-game averages.

## ALL player props (11562 markets, 305 games)

Calibration 60 min before start (side0): 2-10c: priced 5.9, won 7.9% (n=2489); 10-20c: priced 14.7, won 24.5% (n=2477); 20-35c: priced 27.0, won 44.6% (n=2461); 35-50c: priced 42.5, won 61.9% (n=2358); 50-65c: priced 54.1, won 61.4% (n=697); 65-80c: priced 71.5, won 85.2% (n=142); 80-90c: priced 84.3, won 92.3% (n=26)

Calibration 10 min before start (side0): 2-10c: priced 5.8, won 7.4% (n=2415); 10-20c: priced 14.4, won 18.0% (n=1916); 20-35c: priced 27.4, won 36.5% (n=2032); 35-50c: priced 43.1, won 53.3% (n=2411); 50-65c: priced 55.4, won 57.9% (n=1480); 65-80c: priced 71.3, won 76.1% (n=669); 80-90c: priced 83.1, won 83.3% (n=132)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 3489 | 267 | 38.6% | 40.2% (2376) | 35.18% (1113) | 10.71 | 62.1 | **PASS** |
| side0 (Over / named team) 30-70c | 60m | 3889 | 270 | 37.96% | 38.95% (2664) | 35.79% (1225) | 10.12 | 61.0 | **PASS** |
| side0 (Over / named team) 30-70c | 10m | 4914 | 296 | 13.29% | 19.17% (3144) | 2.85% (1770) | 2.59 | 54.7 | fail |
| side1 (Under / other team) 30-70c | 360m | 3489 | 267 | -34.75% | -34.96% (2376) | -34.3% (1113) | -13.48 | 37.9 | fail |
| side1 (Under / other team) 30-70c | 60m | 3889 | 270 | -33.44% | -33.1% (2664) | -34.18% (1225) | -12.44 | 39.0 | fail |
| side1 (Under / other team) 30-70c | 10m | 4914 | 296 | -18.1% | -22.07% (3144) | -11.06% (1770) | -5.25 | 45.3 | fail |
| buy cheap side 5-20c | 360m | 3942 | 272 | 28.03% | 24.56% (2782) | 36.36% (1160) | 3.54 | 18.0 | **PASS** |
| buy cheap side 5-20c | 60m | 4130 | 275 | 32.9% | 30.07% (2954) | 40.01% (1176) | 4.09 | 18.7 | **PASS** |
| buy cheap side 5-20c | 10m | 3552 | 284 | 8.77% | 11.64% (2527) | 1.68% (1025) | 0.25 | 14.3 | fail |
| buy expensive side 80-95c | 360m | 4036 | 272 | -9.49% | -8.71% (2851) | -11.37% (1185) | -8.84 | 81.5 | fail |
| buy expensive side 80-95c | 60m | 4221 | 276 | -10.01% | -9.21% (3019) | -12.02% (1202) | -9.58 | 81.0 | fail |
| buy expensive side 80-95c | 10m | 3644 | 284 | -5.33% | -5.59% (2592) | -4.7% (1052) | -5.02 | 85.3 | fail |
| buy side0 when 5-20c | 360m | 3922 | 272 | 27.9% | 24.5% (2766) | 36.06% (1156) | 3.52 | 18.0 | **PASS** |
| buy side0 when 5-20c | 60m | 4106 | 275 | 33.49% | 30.91% (2935) | 39.96% (1171) | 4.2 | 18.8 | **PASS** |
| buy side0 when 5-20c | 10m | 3433 | 284 | 9.69% | 12.81% (2439) | 2.02% (994) | 0.49 | 14.3 | fail |
| buy side1 when side0 5-20c | 360m | 3922 | 272 | -9.08% | -8.22% (2766) | -11.13% (1156) | -8.18 | 82.0 | fail |
| buy side1 when side0 5-20c | 60m | 4106 | 275 | -9.97% | -9.23% (2935) | -11.84% (1171) | -9.41 | 81.2 | fail |
| buy side1 when side0 5-20c | 10m | 3433 | 284 | -5.3% | -5.58% (2439) | -4.64% (994) | -5.18 | 85.7 | fail |
| buy side0 when 80-95c | 10m | 133 | 96 | -1.9% | 0.51% (96) | -8.16% (37) | -0.5 | 83.5 | fail |
| buy side1 when side0 80-95c | 10m | 133 | 96 | -12.83% | -22.7% (96) | 12.8% (37) | -0.75 | 16.5 | fail |

## ncaa-basketball totals (5853 markets, 1242 games)

Calibration 60 min before start (side0): 2-10c: priced 7.1, won 3.5% (n=85); 10-20c: priced 16.2, won 13.2% (n=423); 20-35c: priced 26.6, won 18.4% (n=1135); 35-50c: priced 43.9, won 42.0% (n=1089); 50-65c: priced 54.6, won 53.9% (n=1409); 65-80c: priced 72.9, won 79.6% (n=1120); 80-90c: priced 83.2, won 86.8% (n=423); 90-98c: priced 92.5, won 90.6% (n=127)

Calibration 10 min before start (side0): 2-10c: priced 7.0, won 3.1% (n=96); 10-20c: priced 16.0, won 14.6% (n=444); 20-35c: priced 26.5, won 18.5% (n=1137); 35-50c: priced 43.8, won 42.7% (n=1082); 50-65c: priced 54.7, won 53.8% (n=1404); 65-80c: priced 73.1, won 78.6% (n=1102); 80-90c: priced 83.3, won 87.8% (n=452); 90-98c: priced 92.6, won 91.2% (n=136)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 3482 | 1148 | -9.08% | -12.28% (2309) | -2.79% (1173) | -4.17 | 48.2 | fail |
| side0 (Over / named team) 30-70c | 60m | 3051 | 1131 | -8.54% | -11.17% (2135) | -2.4% (916) | -3.24 | 48.3 | fail |
| side0 (Over / named team) 30-70c | 10m | 3022 | 1133 | -7.68% | -10.42% (2108) | -1.36% (914) | -3.32 | 48.9 | fail |
| side1 (Under / other team) 30-70c | 360m | 3482 | 1148 | -2.26% | 0.96% (2309) | -8.59% (1173) | -0.56 | 51.8 | fail |
| side1 (Under / other team) 30-70c | 60m | 3051 | 1131 | -1.49% | 1.07% (2135) | -7.44% (916) | -0.78 | 51.7 | fail |
| side1 (Under / other team) 30-70c | 10m | 3022 | 1133 | -2.77% | -0.3% (2108) | -8.48% (914) | -1.12 | 51.1 | fail |
| buy cheap side 5-20c | 360m | 687 | 490 | -22.17% | -32.02% (482) | 0.99% (205) | -2.28 | 12.5 | fail |
| buy cheap side 5-20c | 60m | 1004 | 657 | -24.63% | -17.47% (577) | -34.3% (427) | -3.06 | 12.3 | fail |
| buy cheap side 5-20c | 10m | 1064 | 693 | -23.37% | -22.3% (616) | -24.85% (448) | -2.89 | 12.4 | fail |
| buy expensive side 80-95c | 360m | 733 | 516 | 0.65% | 2.82% (518) | -4.59% (215) | 0.49 | 87.3 | fail |
| buy expensive side 80-95c | 60m | 1071 | 680 | 0.8% | -0.35% (607) | 2.3% (464) | 0.02 | 87.4 | fail |
| buy expensive side 80-95c | 10m | 1129 | 713 | 1.26% | 0.7% (646) | 1.99% (483) | 0.52 | 87.9 | fail |
| buy side0 when 5-20c | 360m | 342 | 291 | -31.84% | -50.78% (240) | 12.73% (102) | -2.78 | 11.4 | fail |
| buy side0 when 5-20c | 60m | 499 | 401 | -31.1% | -33.03% (290) | -28.43% (209) | -3.33 | 11.6 | fail |
| buy side0 when 5-20c | 10m | 526 | 424 | -28.54% | -34.25% (307) | -20.54% (219) | -2.56 | 12.5 | fail |
| buy side1 when side0 5-20c | 360m | 342 | 291 | 1.73% | 4.99% (240) | -5.93% (102) | 0.78 | 88.6 | fail |
| buy side1 when side0 5-20c | 60m | 499 | 401 | 1.69% | 2.3% (290) | 0.84% (209) | 0.89 | 88.4 | fail |
| buy side1 when side0 5-20c | 10m | 526 | 424 | 0.35% | 1.46% (307) | -1.22% (219) | -0.22 | 87.5 | fail |
| buy side0 when 80-95c | 360m | 375 | 306 | -0.27% | 0.85% (265) | -2.95% (110) | -0.13 | 86.4 | fail |
| buy side0 when 80-95c | 60m | 535 | 432 | 0.79% | -2.13% (300) | 4.52% (235) | 0.01 | 87.5 | fail |
| buy side0 when 80-95c | 10m | 569 | 447 | 1.72% | -0.0% (322) | 3.97% (247) | 0.88 | 88.2 | fail |
| buy side1 when side0 80-95c | 360m | 375 | 306 | -14.77% | -17.53% (265) | -8.12% (110) | -1.23 | 13.6 | fail |
| buy side1 when side0 80-95c | 60m | 535 | 432 | -21.14% | -6.02% (300) | -40.44% (235) | -1.76 | 12.5 | fail |
| buy side1 when side0 80-95c | 10m | 569 | 447 | -21.97% | -14.05% (322) | -32.31% (247) | -2.13 | 11.8 | fail |

## ncaa-basketball spreads (5457 markets, 1232 games)

Calibration 60 min before start (side0): 2-10c: priced 6.0, won 3.9% (n=386); 10-20c: priced 15.7, won 9.2% (n=841); 20-35c: priced 27.3, won 15.3% (n=1744); 35-50c: priced 42.6, won 23.2% (n=1485); 50-65c: priced 55.6, won 54.9% (n=563); 65-80c: priced 71.3, won 73.5% (n=294); 80-90c: priced 83.2, won 93.3% (n=104); 90-98c: priced 93.7, won 100.0% (n=28)

Calibration 10 min before start (side0): 2-10c: priced 5.9, won 3.5% (n=368); 10-20c: priced 15.6, won 9.4% (n=870); 20-35c: priced 27.2, won 15.9% (n=1752); 35-50c: priced 42.6, won 23.2% (n=1468); 50-65c: priced 55.8, won 54.1% (n=555); 65-80c: priced 71.6, won 74.3% (n=311); 80-90c: priced 83.1, won 93.3% (n=89); 90-98c: priced 93.4, won 100.0% (n=27)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 2836 | 1099 | -39.06% | -42.3% (1934) | -32.12% (902) | -15.32 | 30.1 | fail |
| side0 (Over / named team) 30-70c | 60m | 2692 | 1103 | -36.3% | -41.45% (1958) | -22.57% (734) | -13.92 | 31.5 | fail |
| side0 (Over / named team) 30-70c | 10m | 2653 | 1101 | -36.42% | -41.39% (1905) | -23.77% (748) | -14.02 | 31.5 | fail |
| side1 (Under / other team) 30-70c | 360m | 2836 | 1099 | 17.76% | 20.74% (1934) | 11.38% (902) | 7.97 | 69.9 | **PASS** |
| side1 (Under / other team) 30-70c | 60m | 2692 | 1103 | 16.55% | 20.53% (1958) | 5.93% (734) | 7.29 | 68.5 | **PASS** |
| side1 (Under / other team) 30-70c | 10m | 2653 | 1101 | 16.65% | 20.6% (1905) | 6.58% (748) | 7.39 | 68.5 | **PASS** |
| buy cheap side 5-20c | 360m | 786 | 574 | -42.6% | -37.1% (535) | -54.32% (251) | -5.47 | 9.2 | fail |
| buy cheap side 5-20c | 60m | 1200 | 711 | -50.43% | -33.37% (571) | -65.92% (629) | -5.93 | 8.0 | fail |
| buy cheap side 5-20c | 10m | 1206 | 730 | -48.72% | -36.01% (597) | -61.18% (609) | -6.0 | 8.1 | fail |
| buy expensive side 80-95c | 360m | 830 | 603 | 4.07% | 2.94% (568) | 6.52% (262) | 2.62 | 90.8 | fail |
| buy expensive side 80-95c | 60m | 1264 | 736 | 5.09% | 2.24% (607) | 7.72% (657) | 2.92 | 91.9 | fail |
| buy expensive side 80-95c | 10m | 1276 | 758 | 5.09% | 2.97% (631) | 7.16% (645) | 3.16 | 91.8 | fail |
| buy side0 when 5-20c | 360m | 726 | 541 | -42.36% | -37.01% (499) | -54.13% (227) | -5.4 | 9.1 | fail |
| buy side0 when 5-20c | 60m | 1090 | 671 | -48.85% | -30.46% (522) | -65.76% (568) | -5.59 | 8.2 | fail |
| buy side0 when 5-20c | 10m | 1105 | 694 | -46.94% | -33.37% (548) | -60.29% (557) | -5.62 | 8.3 | fail |
| buy side1 when side0 5-20c | 360m | 726 | 541 | 3.76% | 2.78% (499) | 5.91% (227) | 2.63 | 90.9 | fail |
| buy side1 when side0 5-20c | 60m | 1090 | 671 | 4.49% | 1.32% (522) | 7.4% (568) | 2.51 | 91.8 | fail |
| buy side1 when side0 5-20c | 10m | 1105 | 694 | 4.37% | 2.25% (548) | 6.46% (557) | 2.76 | 91.7 | fail |
| buy side0 when 80-95c | 360m | 72 | 64 | 6.11% | 5.5% (45) | 7.12% (27) | 1.19 | 91.7 | fail |
| buy side0 when 80-95c | 60m | 122 | 95 | 9.3% | 8.92% (54) | 9.61% (68) | 3.11 | 94.3 | fail |
| buy side0 when 80-95c | 10m | 107 | 88 | 9.32% | 8.67% (52) | 9.93% (55) | 2.89 | 94.4 | fail |
| buy side1 when side0 80-95c | 360m | 72 | 64 | -54.61% | -50.75% (45) | -61.04% (27) | -2.42 | 8.3 | fail |
| buy side1 when side0 80-95c | 60m | 122 | 95 | -69.43% | -67.67% (54) | -70.83% (68) | -5.02 | 5.7 | fail |
| buy side1 when side0 80-95c | 10m | 107 | 88 | -69.96% | -67.52% (52) | -72.28% (55) | -4.87 | 5.6 | fail |

## cfb spreads (4987 markets, 149 games)

Calibration 60 min before start (side0): 2-10c: priced 6.3, won 4.8% (n=581); 10-20c: priced 14.6, won 12.9% (n=1004); 20-35c: priced 27.0, won 22.0% (n=1183); 35-50c: priced 42.9, won 34.5% (n=951); 50-65c: priced 57.1, won 59.0% (n=622); 65-80c: priced 71.7, won 73.3% (n=424); 80-90c: priced 83.9, won 79.6% (n=167); 90-98c: priced 92.2, won 85.4% (n=48)

Calibration 10 min before start (side0): 2-10c: priced 6.2, won 4.8% (n=607); 10-20c: priced 14.6, won 13.4% (n=976); 20-35c: priced 26.9, won 20.9% (n=1185); 35-50c: priced 42.8, won 36.2% (n=950); 50-65c: priced 57.1, won 58.6% (n=631); 65-80c: priced 71.7, won 73.0% (n=408); 80-90c: priced 83.9, won 79.5% (n=176); 90-98c: priced 92.1, won 84.8% (n=46)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 2099 | 149 | -14.33% | -15.65% (1347) | -11.96% (752) | -2.21 | 43.7 | fail |
| side0 (Over / named team) 30-70c | 60m | 2097 | 149 | -13.6% | -13.84% (1335) | -13.19% (762) | -2.21 | 44.0 | fail |
| side0 (Over / named team) 30-70c | 10m | 2079 | 149 | -13.52% | -13.53% (1313) | -13.51% (766) | -2.28 | 44.1 | fail |
| side1 (Under / other team) 30-70c | 360m | 2099 | 149 | -1.04% | -0.95% (1347) | -1.19% (752) | -0.66 | 56.3 | fail |
| side1 (Under / other team) 30-70c | 60m | 2097 | 149 | 0.26% | 0.69% (1335) | -0.48% (762) | -0.4 | 56.0 | fail |
| side1 (Under / other team) 30-70c | 10m | 2079 | 149 | 0.18% | 0.47% (1313) | -0.3% (766) | -0.26 | 55.9 | fail |
| buy cheap side 5-20c | 360m | 1551 | 149 | -14.98% | -13.37% (975) | -17.7% (576) | -1.75 | 12.6 | fail |
| buy cheap side 5-20c | 60m | 1595 | 149 | -18.87% | -17.91% (987) | -20.42% (608) | -2.03 | 12.2 | fail |
| buy cheap side 5-20c | 10m | 1585 | 149 | -16.37% | -14.29% (992) | -19.85% (593) | -1.68 | 12.3 | fail |
| buy expensive side 80-95c | 360m | 1587 | 149 | -1.47% | -1.26% (993) | -1.81% (594) | -0.05 | 87.5 | fail |
| buy expensive side 80-95c | 60m | 1642 | 149 | -1.12% | -1.21% (1021) | -0.96% (621) | 0.04 | 87.7 | fail |
| buy expensive side 80-95c | 10m | 1636 | 149 | -1.54% | -1.48% (1028) | -1.65% (608) | -0.12 | 87.4 | fail |
| buy side0 when 5-20c | 360m | 1355 | 149 | -20.9% | -23.92% (820) | -16.28% (535) | -1.74 | 11.5 | fail |
| buy side0 when 5-20c | 60m | 1392 | 149 | -24.82% | -29.24% (831) | -18.28% (561) | -2.02 | 11.2 | fail |
| buy side0 when 5-20c | 10m | 1377 | 149 | -21.5% | -24.52% (828) | -16.95% (549) | -2.03 | 11.5 | fail |
| buy side1 when side0 5-20c | 360m | 1355 | 149 | -0.8% | 0.11% (820) | -2.19% (535) | -0.08 | 88.5 | fail |
| buy side1 when side0 5-20c | 60m | 1392 | 149 | -0.32% | 0.6% (831) | -1.69% (561) | 0.03 | 88.8 | fail |
| buy side1 when side0 5-20c | 10m | 1377 | 149 | -0.77% | 0.17% (828) | -2.18% (549) | 0.18 | 88.5 | fail |
| buy side0 when 80-95c | 360m | 202 | 47 | -8.22% | -10.59% (158) | 0.26% (44) | -0.89 | 80.2 | fail |
| buy side0 when 80-95c | 60m | 211 | 49 | -7.16% | -10.75% (162) | 4.74% (49) | -1.17 | 81.0 | fail |
| buy side0 when 80-95c | 10m | 218 | 51 | -7.5% | -9.88% (171) | 1.14% (47) | -0.73 | 80.7 | fail |
| buy side1 when side0 80-95c | 360m | 202 | 47 | 24.47% | 39.72% (158) | -30.3% (44) | 0.16 | 19.8 | fail |
| buy side1 when side0 80-95c | 60m | 211 | 49 | 21.6% | 42.7% (162) | -48.17% (49) | 0.63 | 19.0 | fail |
| buy side1 when side0 80-95c | 10m | 218 | 51 | 22.54% | 39.62% (171) | -39.6% (47) | -0.13 | 19.3 | fail |

## soccer soccer_exact_score (4171 markets, 433 games)

Calibration 60 min before start (side0): 2-10c: priced 4.8, won 2.7% (n=1715); 10-20c: priced 14.0, won 6.3% (n=426); 20-35c: priced 23.1, won 3.8% (n=186); 35-50c: priced 47.0, won 9.1% (n=11)

Calibration 10 min before start (side0): 2-10c: priced 4.8, won 3.0% (n=1547); 10-20c: priced 14.8, won 5.4% (n=576); 20-35c: priced 23.2, won 2.8% (n=177)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| buy cheap side 5-20c | 360m | 1050 | 376 | -52.97% | -50.94% (711) | -57.23% (339) | -6.62 | 5.0 | fail |
| buy cheap side 5-20c | 60m | 1104 | 387 | -53.25% | -56.11% (760) | -46.94% (344) | -7.04 | 4.9 | fail |
| buy cheap side 5-20c | 10m | 1197 | 384 | -56.16% | -60.76% (854) | -44.71% (343) | -6.47 | 4.8 | fail |
| buy expensive side 80-95c | 360m | 1058 | 378 | 3.43% | 3.5% (718) | 3.3% (340) | 3.49 | 95.1 | **PASS** |
| buy expensive side 80-95c | 60m | 1118 | 388 | 3.99% | 4.39% (773) | 3.1% (345) | 3.81 | 95.2 | **PASS** |
| buy expensive side 80-95c | 10m | 1208 | 386 | 5.23% | 6.16% (863) | 2.9% (345) | 4.66 | 95.2 | fail |
| buy side0 when 5-20c | 360m | 1050 | 376 | -52.97% | -50.94% (711) | -57.23% (339) | -6.62 | 5.0 | fail |
| buy side0 when 5-20c | 60m | 1104 | 387 | -53.25% | -56.11% (760) | -46.94% (344) | -7.04 | 4.9 | fail |
| buy side0 when 5-20c | 10m | 1197 | 384 | -56.16% | -60.76% (854) | -44.71% (343) | -6.47 | 4.8 | fail |
| buy side1 when side0 5-20c | 360m | 1050 | 376 | 3.29% | 3.32% (711) | 3.24% (339) | 3.33 | 95.0 | **PASS** |
| buy side1 when side0 5-20c | 60m | 1104 | 387 | 3.77% | 4.09% (760) | 3.04% (344) | 3.7 | 95.1 | **PASS** |
| buy side1 when side0 5-20c | 10m | 1197 | 384 | 5.18% | 6.14% (854) | 2.79% (343) | 4.57 | 95.2 | fail |

## cfb totals (3098 markets, 149 games)

Calibration 60 min before start (side0): 2-10c: priced 7.0, won 7.7% (n=195); 10-20c: priced 14.7, won 10.6% (n=547); 20-35c: priced 27.1, won 22.9% (n=655); 35-50c: priced 42.5, won 43.4% (n=489); 50-65c: priced 57.1, won 62.6% (n=431); 65-80c: priced 72.0, won 75.8% (n=483); 80-90c: priced 84.6, won 89.8% (n=235); 90-98c: priced 92.0, won 96.8% (n=63)

Calibration 10 min before start (side0): 2-10c: priced 6.6, won 7.2% (n=207); 10-20c: priced 14.7, won 10.6% (n=529); 20-35c: priced 26.8, won 22.2% (n=652); 35-50c: priced 42.3, won 44.8% (n=484); 50-65c: priced 57.1, won 61.0% (n=454); 65-80c: priced 72.3, won 76.4% (n=475); 80-90c: priced 84.5, won 90.0% (n=230); 90-98c: priced 92.1, won 94.0% (n=67)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 1233 | 149 | 1.66% | -2.35% (812) | 9.4% (421) | 0.31 | 53.0 | fail |
| side0 (Over / named team) 30-70c | 60m | 1289 | 149 | -1.16% | -3.14% (850) | 2.68% (439) | 0.25 | 51.6 | fail |
| side0 (Over / named team) 30-70c | 10m | 1281 | 149 | -1.43% | -4.05% (827) | 3.36% (454) | 0.05 | 51.6 | fail |
| side1 (Under / other team) 30-70c | 360m | 1233 | 149 | -12.9% | -8.52% (812) | -21.35% (421) | -2.0 | 47.0 | fail |
| side1 (Under / other team) 30-70c | 60m | 1289 | 149 | -10.07% | -7.81% (850) | -14.46% (439) | -1.92 | 48.4 | fail |
| side1 (Under / other team) 30-70c | 10m | 1281 | 149 | -9.84% | -7.5% (827) | -14.09% (454) | -1.76 | 48.4 | fail |
| buy cheap side 5-20c | 360m | 1087 | 149 | -42.4% | -26.01% (718) | -74.28% (369) | -3.03 | 8.3 | fail |
| buy cheap side 5-20c | 60m | 1012 | 146 | -35.8% | -17.42% (650) | -68.8% (362) | -2.65 | 9.4 | fail |
| buy cheap side 5-20c | 10m | 981 | 148 | -31.33% | -8.9% (630) | -71.58% (351) | -2.41 | 9.8 | fail |
| buy expensive side 80-95c | 360m | 1126 | 149 | 3.1% | 0.78% (751) | 7.74% (375) | 1.6 | 91.5 | fail |
| buy expensive side 80-95c | 60m | 1036 | 146 | 2.12% | -0.51% (668) | 6.89% (368) | 1.05 | 90.3 | fail |
| buy expensive side 80-95c | 10m | 1011 | 148 | 1.98% | -0.81% (649) | 6.99% (362) | 1.32 | 90.1 | fail |
| buy side0 when 5-20c | 360m | 767 | 136 | -39.09% | -24.8% (523) | -69.73% (244) | -2.16 | 8.3 | fail |
| buy side0 when 5-20c | 60m | 726 | 137 | -30.37% | -13.73% (486) | -64.07% (240) | -1.86 | 9.8 | fail |
| buy side0 when 5-20c | 10m | 700 | 136 | -28.54% | -9.32% (471) | -68.05% (229) | -1.65 | 9.9 | fail |
| buy side1 when side0 5-20c | 360m | 767 | 136 | 2.61% | 0.32% (523) | 7.51% (244) | 0.96 | 91.7 | fail |
| buy side1 when side0 5-20c | 60m | 726 | 137 | 1.58% | -1.03% (486) | 6.88% (240) | 0.7 | 90.2 | fail |
| buy side1 when side0 5-20c | 10m | 700 | 136 | 1.54% | -1.21% (471) | 7.18% (229) | 0.63 | 90.1 | fail |
| buy side0 when 80-95c | 360m | 334 | 96 | 5.01% | 2.16% (207) | 9.65% (127) | 0.61 | 92.2 | fail |
| buy side0 when 80-95c | 60m | 297 | 97 | 3.79% | 1.2% (173) | 7.4% (124) | 0.3 | 91.2 | fail |
| buy side0 when 80-95c | 10m | 292 | 94 | 3.42% | -0.59% (166) | 8.71% (126) | 0.5 | 90.8 | fail |
| buy side1 when side0 80-95c | 360m | 334 | 96 | -52.41% | -33.37% (207) | -83.44% (127) | -1.96 | 7.8 | fail |
| buy side1 when side0 80-95c | 60m | 297 | 97 | -48.4% | -29.46% (173) | -74.81% (124) | -1.92 | 8.8 | fail |
| buy side1 when side0 80-95c | 10m | 292 | 94 | -40.61% | -11.55% (166) | -78.9% (126) | -1.63 | 9.2 | fail |

## nba prop:points (1659 markets, 186 games)

Calibration 60 min before start (side0): 2-10c: priced 6.2, won 6.8% (n=397); 10-20c: priced 14.2, won 21.4% (n=299); 20-35c: priced 27.3, won 43.2% (n=384); 35-50c: priced 43.4, won 58.9% (n=380); 50-65c: priced 52.9, won 65.9% (n=126)

Calibration 10 min before start (side0): 2-10c: priced 6.1, won 5.6% (n=375); 10-20c: priced 14.0, won 13.5% (n=237); 20-35c: priced 27.9, won 35.8% (n=265); 35-50c: priced 43.9, won 52.0% (n=392); 50-65c: priced 54.7, won 69.9% (n=226); 65-80c: priced 71.8, won 71.4% (n=84); 80-90c: priced 83.1, won 77.3% (n=22)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 495 | 175 | 46.74% | 49.93% (325) | 40.63% (170) | 8.02 | 65.7 | **PASS** |
| side0 (Over / named team) 30-70c | 60m | 622 | 179 | 30.34% | 33.16% (410) | 24.9% (212) | 6.18 | 58.7 | **PASS** |
| side0 (Over / named team) 30-70c | 10m | 753 | 184 | 14.09% | 13.71% (482) | 14.78% (271) | 4.05 | 55.9 | **PASS** |
| side1 (Under / other team) 30-70c | 360m | 495 | 175 | -42.72% | -43.48% (325) | -41.26% (170) | -9.9 | 34.3 | fail |
| side1 (Under / other team) 30-70c | 60m | 622 | 179 | -29.39% | -30.31% (410) | -27.61% (212) | -7.66 | 41.3 | fail |
| side1 (Under / other team) 30-70c | 10m | 753 | 184 | -21.13% | -19.94% (482) | -23.25% (271) | -6.06 | 44.1 | fail |
| buy cheap side 5-20c | 360m | 595 | 176 | 2.64% | 3.13% (393) | 1.69% (202) | 0.66 | 13.8 | fail |
| buy cheap side 5-20c | 60m | 600 | 179 | 16.31% | 14.02% (421) | 21.71% (179) | 1.58 | 15.3 | fail |
| buy cheap side 5-20c | 10m | 529 | 177 | -7.99% | -4.1% (364) | -16.58% (165) | 0.43 | 11.0 | fail |
| buy expensive side 80-95c | 360m | 600 | 176 | -5.19% | -5.09% (396) | -5.38% (204) | -3.0 | 86.2 | fail |
| buy expensive side 80-95c | 60m | 609 | 179 | -7.32% | -6.94% (430) | -8.24% (179) | -4.29 | 84.4 | fail |
| buy expensive side 80-95c | 10m | 541 | 177 | -2.35% | -2.87% (375) | -1.19% (166) | -2.38 | 88.7 | fail |
| buy side0 when 5-20c | 360m | 587 | 176 | 1.56% | 3.02% (388) | -1.28% (199) | 0.69 | 13.6 | fail |
| buy side0 when 5-20c | 60m | 593 | 179 | 16.41% | 14.84% (418) | 20.19% (175) | 1.7 | 15.3 | fail |
| buy side0 when 5-20c | 10m | 509 | 176 | -9.87% | -4.0% (347) | -22.44% (162) | 0.3 | 10.4 | fail |
| buy side1 when side0 5-20c | 360m | 587 | 176 | -5.1% | -4.99% (388) | -5.32% (199) | -2.97 | 86.4 | fail |
| buy side1 when side0 5-20c | 60m | 593 | 179 | -7.19% | -6.85% (418) | -8.02% (175) | -4.33 | 84.7 | fail |
| buy side1 when side0 5-20c | 10m | 509 | 176 | -1.83% | -2.59% (347) | -0.19% (162) | -2.21 | 89.6 | fail |

## nhl totals (1632 markets, 217 games)

Calibration 60 min before start (side0): 2-10c: priced 7.8, won 9.3% (n=162); 10-20c: priced 15.4, won 14.2% (n=162); 20-35c: priced 25.5, won 26.0% (n=277); 35-50c: priced 44.8, won 41.8% (n=165); 50-65c: priced 57.0, won 59.7% (n=221); 65-80c: priced 76.1, won 71.8% (n=124); 80-90c: priced 85.2, won 86.2% (n=276); 90-98c: priced 96.3, won 95.7% (n=235)

Calibration 10 min before start (side0): 2-10c: priced 7.8, won 8.8% (n=159); 10-20c: priced 15.4, won 13.9% (n=166); 20-35c: priced 25.5, won 26.4% (n=276); 35-50c: priced 44.7, won 42.4% (n=165); 50-65c: priced 56.9, won 59.5% (n=222); 65-80c: priced 76.0, won 71.8% (n=124); 80-90c: priced 85.3, won 86.2% (n=275); 90-98c: priced 96.2, won 95.7% (n=235)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 428 | 212 | -5.77% | -5.54% (266) | -6.15% (162) | -0.33 | 50.9 | fail |
| side0 (Over / named team) 30-70c | 60m | 430 | 212 | -6.31% | -5.14% (267) | -8.22% (163) | -0.42 | 50.7 | fail |
| side0 (Over / named team) 30-70c | 10m | 435 | 212 | -5.56% | -3.88% (270) | -8.31% (165) | -0.35 | 50.8 | fail |
| side1 (Under / other team) 30-70c | 360m | 428 | 212 | -5.09% | -5.32% (266) | -4.71% (162) | -1.46 | 49.1 | fail |
| side1 (Under / other team) 30-70c | 60m | 430 | 212 | -4.84% | -5.45% (267) | -3.85% (163) | -1.41 | 49.3 | fail |
| side1 (Under / other team) 30-70c | 10m | 435 | 212 | -5.52% | -6.26% (270) | -4.32% (165) | -1.5 | 49.2 | fail |
| buy cheap side 5-20c | 360m | 605 | 217 | -11.55% | -11.69% (383) | -11.3% (222) | -1.19 | 12.6 | fail |
| buy cheap side 5-20c | 60m | 618 | 217 | -11.68% | -13.1% (390) | -9.25% (228) | -1.04 | 12.5 | fail |
| buy cheap side 5-20c | 10m | 615 | 217 | -13.65% | -13.23% (390) | -14.38% (225) | -1.27 | 12.0 | fail |
| buy expensive side 80-95c | 360m | 632 | 217 | -1.6% | -1.5% (396) | -1.77% (236) | -1.0 | 87.2 | fail |
| buy expensive side 80-95c | 60m | 641 | 217 | -1.62% | -1.71% (405) | -1.44% (236) | -1.13 | 87.2 | fail |
| buy expensive side 80-95c | 10m | 637 | 217 | -1.77% | -1.79% (404) | -1.72% (233) | -1.07 | 87.1 | fail |
| buy side0 when 5-20c | 360m | 323 | 214 | -10.55% | -4.82% (206) | -20.63% (117) | -0.8 | 11.8 | fail |
| buy side0 when 5-20c | 60m | 324 | 214 | -9.77% | -4.24% (205) | -19.29% (119) | -0.72 | 11.7 | fail |
| buy side0 when 5-20c | 10m | 325 | 214 | -11.69% | -4.39% (205) | -24.17% (120) | -0.82 | 11.4 | fail |
| buy side1 when side0 5-20c | 360m | 323 | 214 | -1.88% | -2.94% (206) | -0.03% (117) | -0.63 | 88.2 | fail |
| buy side1 when side0 5-20c | 60m | 324 | 214 | -1.9% | -3.12% (205) | 0.19% (119) | -0.66 | 88.3 | fail |
| buy side1 when side0 5-20c | 10m | 325 | 214 | -1.4% | -3.08% (205) | 1.45% (120) | -0.5 | 88.6 | fail |
| buy side0 when 80-95c | 360m | 297 | 210 | -1.83% | 0.25% (186) | -5.31% (111) | -0.86 | 85.9 | fail |
| buy side0 when 80-95c | 60m | 304 | 211 | -1.11% | 0.7% (192) | -4.22% (112) | -0.83 | 86.5 | fail |
| buy side0 when 80-95c | 10m | 304 | 211 | -1.18% | 0.73% (193) | -4.48% (111) | -0.85 | 86.5 | fail |
| buy side1 when side0 80-95c | 360m | 297 | 210 | -11.02% | -21.14% (186) | 5.94% (111) | -0.59 | 14.1 | fail |
| buy side1 when side0 80-95c | 60m | 304 | 211 | -13.65% | -23.38% (192) | 3.03% (112) | -0.53 | 13.5 | fail |
| buy side1 when side0 80-95c | 10m | 304 | 211 | -13.79% | -23.88% (193) | 3.77% (111) | -0.54 | 13.5 | fail |

## nba prop:rebounds (1607 markets, 186 games)

Calibration 60 min before start (side0): 2-10c: priced 6.5, won 8.7% (n=355); 10-20c: priced 14.4, won 22.5% (n=311); 20-35c: priced 27.4, won 45.0% (n=320); 35-50c: priced 43.2, won 66.0% (n=424); 50-65c: priced 52.4, won 60.9% (n=128); 65-80c: priced 73.8, won 85.7% (n=14)

Calibration 10 min before start (side0): 2-10c: priced 6.2, won 9.4% (n=339); 10-20c: priced 14.2, won 19.7% (n=228); 20-35c: priced 27.7, won 33.3% (n=267); 35-50c: priced 44.0, won 58.9% (n=421); 50-65c: priced 55.0, won 64.0% (n=200); 65-80c: priced 71.2, won 73.4% (n=79); 80-90c: priced 82.9, won 90.3% (n=31)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 536 | 176 | 50.61% | 55.36% (343) | 42.16% (193) | 10.11 | 68.3 | **PASS** |
| side0 (Over / named team) 30-70c | 60m | 659 | 182 | 39.57% | 43.08% (431) | 32.94% (228) | 7.29 | 63.1 | **PASS** |
| side0 (Over / named team) 30-70c | 10m | 749 | 186 | 19.58% | 25.83% (462) | 9.52% (287) | 4.36 | 58.2 | **PASS** |
| side1 (Under / other team) 30-70c | 360m | 536 | 176 | -46.82% | -49.67% (343) | -41.77% (193) | -13.39 | 31.7 | fail |
| side1 (Under / other team) 30-70c | 60m | 659 | 182 | -37.53% | -38.96% (431) | -34.82% (228) | -9.51 | 36.9 | fail |
| side1 (Under / other team) 30-70c | 10m | 749 | 186 | -25.0% | -28.42% (462) | -19.48% (287) | -6.11 | 41.8 | fail |
| buy cheap side 5-20c | 360m | 548 | 174 | 26.64% | 25.77% (382) | 28.65% (166) | 1.71 | 16.6 | fail |
| buy cheap side 5-20c | 60m | 578 | 182 | 24.31% | 26.22% (413) | 19.54% (165) | 1.65 | 16.6 | fail |
| buy cheap side 5-20c | 10m | 499 | 171 | 17.77% | 20.56% (360) | 10.54% (139) | 1.21 | 15.0 | fail |
| buy expensive side 80-95c | 360m | 562 | 177 | -8.27% | -8.29% (391) | -8.24% (171) | -4.29 | 83.1 | fail |
| buy expensive side 80-95c | 60m | 586 | 183 | -8.13% | -7.89% (414) | -8.73% (172) | -3.98 | 83.1 | fail |
| buy expensive side 80-95c | 10m | 506 | 172 | -6.57% | -6.87% (364) | -5.78% (142) | -3.24 | 84.6 | fail |
| buy side0 when 5-20c | 360m | 543 | 173 | 26.57% | 25.65% (377) | 28.65% (166) | 1.74 | 16.6 | fail |
| buy side0 when 5-20c | 60m | 576 | 181 | 24.75% | 26.84% (411) | 19.54% (165) | 1.7 | 16.7 | fail |
| buy side0 when 5-20c | 10m | 468 | 165 | 21.71% | 25.09% (337) | 13.04% (131) | 1.84 | 15.4 | fail |
| buy side1 when side0 5-20c | 360m | 543 | 173 | -8.17% | -7.74% (377) | -9.15% (166) | -4.14 | 83.4 | fail |
| buy side1 when side0 5-20c | 60m | 576 | 181 | -8.01% | -8.08% (411) | -7.81% (165) | -4.11 | 83.3 | fail |
| buy side1 when side0 5-20c | 10m | 468 | 165 | -7.1% | -7.5% (337) | -6.07% (131) | -3.94 | 84.6 | fail |
| buy side0 when 80-95c | 10m | 31 | 28 | 6.82% | 7.87% (23) | 3.81% (8) | 0.79 | 90.3 | fail |
| buy side1 when side0 80-95c | 10m | 31 | 28 | -41.84% | -45.79% (23) | -30.48% (8) | -0.99 | 9.7 | fail |

## nba prop:threes (1363 markets, 186 games)

Calibration 60 min before start (side0): 2-10c: priced 5.6, won 8.0% (n=402); 10-20c: priced 14.7, won 24.8% (n=298); 20-35c: priced 26.6, won 47.1% (n=314); 35-50c: priced 41.8, won 63.2% (n=269); 50-65c: priced 54.2, won 76.5% (n=17); 65-80c: priced 72.0, won 78.9% (n=19)

Calibration 10 min before start (side0): 2-10c: priced 5.5, won 7.4% (n=408); 10-20c: priced 14.5, won 19.3% (n=192); 20-35c: priced 27.8, won 39.3% (n=247); 35-50c: priced 42.0, won 56.5% (n=255); 50-65c: priced 56.9, won 66.1% (n=112); 65-80c: priced 72.9, won 66.3% (n=95); 80-90c: priced 83.7, won 86.4% (n=22)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 324 | 155 | 62.18% | 62.76% (223) | 60.91% (101) | 9.7 | 68.8 | **PASS** |
| side0 (Over / named team) 30-70c | 60m | 378 | 160 | 53.72% | 54.53% (261) | 51.92% (117) | 8.12 | 64.8 | **PASS** |
| side0 (Over / named team) 30-70c | 10m | 488 | 176 | 24.99% | 30.2% (310) | 15.92% (178) | 4.82 | 58.2 | **PASS** |
| side1 (Under / other team) 30-70c | 360m | 324 | 155 | -48.59% | -47.86% (223) | -50.21% (101) | -11.3 | 31.2 | fail |
| side1 (Under / other team) 30-70c | 60m | 378 | 160 | -43.05% | -41.95% (261) | -45.5% (117) | -9.73 | 35.2 | fail |
| side1 (Under / other team) 30-70c | 10m | 488 | 176 | -26.72% | -30.66% (310) | -19.88% (178) | -6.34 | 41.8 | fail |
| buy cheap side 5-20c | 360m | 516 | 174 | 24.83% | 10.5% (353) | 55.88% (163) | 1.78 | 16.9 | fail |
| buy cheap side 5-20c | 60m | 543 | 176 | 38.68% | 25.71% (380) | 68.91% (163) | 2.69 | 18.4 | **PASS** |
| buy cheap side 5-20c | 10m | 440 | 174 | 9.85% | 2.67% (319) | 28.75% (121) | -0.09 | 13.9 | fail |
| buy expensive side 80-95c | 360m | 530 | 174 | -8.78% | -6.63% (362) | -13.41% (168) | -4.36 | 82.8 | fail |
| buy expensive side 80-95c | 60m | 560 | 176 | -10.45% | -8.28% (392) | -15.52% (168) | -5.04 | 80.9 | fail |
| buy expensive side 80-95c | 10m | 452 | 174 | -5.7% | -5.18% (328) | -7.09% (124) | -1.97 | 85.6 | fail |
| buy side0 when 5-20c | 360m | 516 | 174 | 24.83% | 10.5% (353) | 55.88% (163) | 1.78 | 16.9 | fail |
| buy side0 when 5-20c | 60m | 543 | 176 | 38.68% | 25.71% (380) | 68.91% (163) | 2.69 | 18.4 | **PASS** |
| buy side0 when 5-20c | 10m | 421 | 171 | 10.86% | 3.67% (311) | 31.2% (110) | -0.03 | 13.8 | fail |
| buy side1 when side0 5-20c | 360m | 516 | 174 | -8.66% | -6.32% (353) | -13.75% (163) | -4.48 | 83.1 | fail |
| buy side1 when side0 5-20c | 60m | 543 | 176 | -9.89% | -7.62% (380) | -15.17% (163) | -4.87 | 81.6 | fail |
| buy side1 when side0 5-20c | 10m | 421 | 171 | -5.48% | -4.56% (311) | -8.08% (110) | -1.78 | 86.2 | fail |

## soccer soccer_team_totals (1346 markets, 421 games)

Calibration 60 min before start (side0): 2-10c: priced 6.5, won 1.1% (n=183); 10-20c: priced 14.6, won 6.1% (n=312); 20-35c: priced 25.9, won 11.4% (n=342); 35-50c: priced 43.3, won 29.9% (n=197); 50-65c: priced 57.0, won 52.4% (n=103); 65-80c: priced 72.0, won 75.6% (n=127); 80-90c: priced 83.5, won 86.2% (n=65); 90-98c: priced 93.1, won 93.3% (n=15)

Calibration 10 min before start (side0): 2-10c: priced 6.5, won 0.0% (n=186); 10-20c: priced 14.7, won 5.1% (n=354); 20-35c: priced 26.1, won 14.5% (n=296); 35-50c: priced 43.3, won 27.5% (n=193); 50-65c: priced 57.2, won 57.0% (n=114); 65-80c: priced 72.4, won 72.8% (n=125); 80-90c: priced 83.6, won 91.5% (n=59); 90-98c: priced 92.7, won 88.2% (n=17)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 520 | 287 | -41.59% | -50.85% (417) | -4.09% (103) | -6.09 | 30.8 | fail |
| side0 (Over / named team) 30-70c | 60m | 419 | 267 | -26.18% | -34.93% (316) | 0.68% (103) | -2.82 | 38.2 | fail |
| side0 (Over / named team) 30-70c | 10m | 423 | 274 | -29.17% | -38.11% (310) | -4.64% (113) | -3.53 | 37.4 | fail |
| side1 (Under / other team) 30-70c | 360m | 520 | 287 | 27.86% | 36.47% (417) | -6.98% (103) | 3.44 | 69.2 | fail |
| side1 (Under / other team) 30-70c | 60m | 419 | 267 | 10.7% | 18.07% (316) | -11.91% (103) | 0.49 | 61.8 | fail |
| side1 (Under / other team) 30-70c | 10m | 423 | 274 | 11.13% | 19.7% (310) | -12.41% (113) | 0.46 | 62.6 | fail |
| buy cheap side 5-20c | 360m | 234 | 164 | -50.33% | -59.25% (123) | -40.44% (111) | -3.56 | 7.7 | fail |
| buy cheap side 5-20c | 60m | 512 | 279 | -63.79% | -67.35% (338) | -56.88% (174) | -10.18 | 5.7 | fail |
| buy cheap side 5-20c | 10m | 554 | 298 | -72.26% | -71.33% (351) | -73.86% (203) | -11.96 | 4.3 | fail |
| buy expensive side 80-95c | 360m | 250 | 177 | 3.57% | 4.53% (132) | 2.49% (118) | 1.41 | 91.2 | fail |
| buy expensive side 80-95c | 60m | 534 | 287 | 6.24% | 6.13% (349) | 6.46% (185) | 5.95 | 94.0 | **PASS** |
| buy expensive side 80-95c | 10m | 573 | 302 | 7.58% | 7.69% (361) | 7.38% (212) | 7.1 | 95.1 | **PASS** |
| buy side0 when 5-20c | 360m | 171 | 124 | -54.31% | -70.1% (79) | -40.76% (92) | -3.08 | 7.0 | fail |
| buy side0 when 5-20c | 60m | 443 | 252 | -68.84% | -75.28% (288) | -56.88% (155) | -9.31 | 4.7 | fail |
| buy side0 when 5-20c | 10m | 487 | 272 | -77.03% | -78.44% (302) | -74.72% (185) | -13.06 | 3.7 | fail |
| buy side1 when side0 5-20c | 360m | 171 | 124 | 4.39% | 7.02% (79) | 2.12% (92) | 1.44 | 93.0 | fail |
| buy side1 when side0 5-20c | 60m | 443 | 252 | 6.97% | 7.63% (288) | 5.75% (155) | 5.94 | 95.3 | **PASS** |
| buy side1 when side0 5-20c | 10m | 487 | 272 | 8.4% | 8.76% (302) | 7.8% (185) | 8.16 | 96.3 | **PASS** |
| buy side0 when 80-95c | 360m | 71 | 70 | 2.97% | 1.59% (49) | 6.03% (22) | 0.63 | 88.7 | fail |
| buy side0 when 80-95c | 60m | 75 | 73 | 0.23% | -1.64% (54) | 5.05% (21) | -0.03 | 86.7 | fail |
| buy side0 when 80-95c | 10m | 71 | 69 | 4.11% | 3.92% (51) | 4.6% (20) | 0.9 | 90.1 | fail |
| buy side1 when side0 80-95c | 360m | 71 | 70 | -33.61% | -27.5% (49) | -47.23% (22) | -1.38 | 11.3 | fail |
| buy side1 when side0 80-95c | 60m | 75 | 73 | -24.82% | -19.11% (54) | -39.5% (21) | -0.95 | 13.3 | fail |
| buy side1 when side0 80-95c | 10m | 71 | 69 | -34.73% | -30.33% (51) | -45.96% (20) | -1.29 | 9.9 | fail |

## nfl prop:receiving_yards (1342 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 7.2, won 10.1% (n=99); 10-20c: priced 15.2, won 30.7% (n=401); 20-35c: priced 26.5, won 49.2% (n=392); 35-50c: priced 41.1, won 67.4% (n=279); 50-65c: priced 55.4, won 62.9% (n=97); 65-80c: priced 71.1, won 89.7% (n=29)

Calibration 10 min before start (side0): 2-10c: priced 7.1, won 9.3% (n=86); 10-20c: priced 14.5, won 26.6% (n=233); 20-35c: priced 27.1, won 38.3% (n=298); 35-50c: priced 41.8, won 53.4% (n=324); 50-65c: priced 56.7, won 60.9% (n=235); 65-80c: priced 71.0, won 79.2% (n=130); 80-90c: priced 81.9, won 83.3% (n=12)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 555 | 60 | 32.02% | 28.34% (351) | 38.34% (204) | 6.32 | 60.9 | **PASS** |
| side0 (Over / named team) 30-70c | 60m | 502 | 60 | 50.66% | 41.96% (332) | 67.66% (170) | 8.43 | 65.5 | **PASS** |
| side0 (Over / named team) 30-70c | 10m | 724 | 60 | 15.21% | 18.21% (441) | 10.53% (283) | 3.77 | 56.2 | **PASS** |
| side1 (Under / other team) 30-70c | 360m | 555 | 60 | -30.75% | -27.3% (351) | -36.69% (204) | -7.45 | 39.1 | fail |
| side1 (Under / other team) 30-70c | 60m | 502 | 60 | -40.53% | -32.93% (332) | -55.38% (170) | -9.43 | 34.5 | fail |
| side1 (Under / other team) 30-70c | 10m | 724 | 60 | -19.49% | -19.54% (441) | -19.42% (283) | -5.33 | 43.8 | fail |
| buy cheap side 5-20c | 360m | 445 | 60 | 62.07% | 63.13% (280) | 60.28% (165) | 3.96 | 25.8 | **PASS** |
| buy cheap side 5-20c | 60m | 492 | 60 | 68.56% | 62.73% (315) | 78.93% (177) | 4.35 | 27.0 | **PASS** |
| buy cheap side 5-20c | 10m | 316 | 56 | 47.03% | 46.15% (244) | 49.98% (72) | 2.52 | 22.2 | **PASS** |
| buy expensive side 80-95c | 360m | 463 | 60 | -16.51% | -15.8% (294) | -17.76% (169) | -6.03 | 73.4 | fail |
| buy expensive side 80-95c | 60m | 505 | 60 | -16.67% | -15.28% (326) | -19.19% (179) | -6.08 | 73.3 | fail |
| buy expensive side 80-95c | 10m | 336 | 57 | -11.92% | -10.68% (258) | -16.01% (78) | -3.67 | 78.0 | fail |
| buy side0 when 5-20c | 360m | 443 | 60 | 62.8% | 63.13% (280) | 62.24% (163) | 3.98 | 26.0 | **PASS** |
| buy side0 when 5-20c | 60m | 487 | 60 | 70.29% | 65.35% (310) | 78.93% (177) | 4.45 | 27.3 | **PASS** |
| buy side0 when 5-20c | 10m | 308 | 55 | 50.84% | 49.21% (239) | 56.5% (69) | 2.68 | 22.7 | **PASS** |
| buy side1 when side0 5-20c | 360m | 443 | 60 | -16.04% | -15.07% (280) | -17.7% (163) | -5.71 | 74.0 | fail |
| buy side1 when side0 5-20c | 60m | 487 | 60 | -17.54% | -16.34% (310) | -19.65% (177) | -6.34 | 72.7 | fail |
| buy side1 when side0 5-20c | 10m | 308 | 55 | -13.31% | -12.65% (239) | -15.58% (69) | -4.0 | 77.3 | fail |

## nhl spreads (1214 markets, 217 games)

Calibration 60 min before start (side0): 2-10c: priced 6.6, won 6.2% (n=323); 10-20c: priced 14.8, won 11.5% (n=366); 20-35c: priced 26.7, won 24.1% (n=381); 35-50c: priced 40.2, won 41.4% (n=128); 50-65c: priced 54.2, won 53.8% (n=13)

Calibration 10 min before start (side0): 2-10c: priced 6.5, won 6.1% (n=328); 10-20c: priced 14.7, won 11.6% (n=352); 20-35c: priced 26.7, won 23.9% (n=389); 35-50c: priced 40.3, won 40.8% (n=130); 50-65c: priced 55.1, won 58.3% (n=12)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 244 | 200 | -6.79% | -3.48% (154) | -12.46% (90) | -0.88 | 37.7 | fail |
| side0 (Over / named team) 30-70c | 60m | 247 | 199 | -7.01% | -6.41% (155) | -8.03% (92) | -1.0 | 37.7 | fail |
| side0 (Over / named team) 30-70c | 10m | 245 | 200 | -9.14% | -6.78% (155) | -13.2% (90) | -1.16 | 37.1 | fail |
| side1 (Under / other team) 30-70c | 360m | 244 | 200 | -4.75% | -7.41% (154) | -0.2% (90) | -0.78 | 62.3 | fail |
| side1 (Under / other team) 30-70c | 60m | 247 | 199 | -4.62% | -6.06% (155) | -2.19% (92) | -0.7 | 62.3 | fail |
| side1 (Under / other team) 30-70c | 10m | 245 | 200 | -3.69% | -5.91% (155) | 0.13% (90) | -0.63 | 62.9 | fail |
| buy cheap side 5-20c | 360m | 636 | 217 | -33.45% | -36.72% (407) | -27.64% (229) | -2.78 | 8.6 | fail |
| buy cheap side 5-20c | 60m | 622 | 217 | -32.49% | -39.47% (395) | -20.34% (227) | -2.79 | 9.2 | fail |
| buy cheap side 5-20c | 10m | 608 | 217 | -32.07% | -38.0% (385) | -21.84% (223) | -3.11 | 9.2 | fail |
| buy expensive side 80-95c | 360m | 648 | 217 | 0.89% | 1.53% (413) | -0.25% (235) | 0.41 | 90.7 | fail |
| buy expensive side 80-95c | 60m | 627 | 217 | 1.21% | 2.36% (400) | -0.81% (227) | 0.64 | 90.9 | fail |
| buy expensive side 80-95c | 10m | 612 | 217 | 0.96% | 1.85% (388) | -0.58% (224) | 0.63 | 90.8 | fail |
| buy side0 when 5-20c | 360m | 636 | 217 | -33.45% | -36.72% (407) | -27.64% (229) | -2.78 | 8.6 | fail |
| buy side0 when 5-20c | 60m | 622 | 217 | -32.49% | -39.47% (395) | -20.34% (227) | -2.79 | 9.2 | fail |
| buy side0 when 5-20c | 10m | 608 | 217 | -32.07% | -38.0% (385) | -21.84% (223) | -3.11 | 9.2 | fail |
| buy side1 when side0 5-20c | 360m | 636 | 217 | 1.45% | 1.83% (407) | 0.77% (229) | 0.73 | 91.4 | fail |
| buy side1 when side0 5-20c | 60m | 622 | 217 | 1.05% | 2.11% (395) | -0.81% (227) | 0.57 | 90.8 | fail |
| buy side1 when side0 5-20c | 10m | 608 | 217 | 0.82% | 1.69% (385) | -0.68% (223) | 0.57 | 90.8 | fail |

## soccer spreads (1214 markets, 439 games)

Calibration 60 min before start (side0): 2-10c: priced 6.1, won 2.0% (n=509); 10-20c: priced 14.1, won 6.8% (n=323); 20-35c: priced 25.3, won 18.1% (n=155); 35-50c: priced 42.5, won 20.5% (n=44); 50-65c: priced 55.4, won 53.3% (n=15)

Calibration 10 min before start (side0): 2-10c: priced 6.2, won 2.0% (n=550); 10-20c: priced 14.4, won 6.2% (n=308); 20-35c: priced 25.9, won 26.1% (n=115); 35-50c: priced 42.9, won 19.6% (n=51); 50-65c: priced 57.2, won 58.3% (n=12)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 191 | 133 | -68.12% | -71.66% (177) | -23.44% (14) | -8.56 | 14.1 | fail |
| side0 (Over / named team) 30-70c | 60m | 85 | 75 | -26.83% | -25.96% (70) | -30.88% (15) | -1.66 | 31.8 | fail |
| side0 (Over / named team) 30-70c | 10m | 93 | 84 | -32.17% | -29.09% (78) | -48.22% (15) | -2.28 | 29.0 | fail |
| side1 (Under / other team) 30-70c | 360m | 191 | 133 | 46.24% | 48.73% (177) | 14.8% (14) | 7.68 | 85.9 | fail |
| side1 (Under / other team) 30-70c | 60m | 85 | 75 | 12.72% | 11.44% (70) | 18.7% (15) | 1.1 | 68.2 | fail |
| side1 (Under / other team) 30-70c | 10m | 93 | 84 | 18.09% | 16.41% (78) | 26.82% (15) | 1.81 | 71.0 | fail |
| buy cheap side 5-20c | 360m | 329 | 229 | -42.49% | -31.87% (203) | -59.6% (126) | -2.55 | 7.3 | fail |
| buy cheap side 5-20c | 60m | 664 | 346 | -69.07% | -66.43% (444) | -74.39% (220) | -10.73 | 4.2 | fail |
| buy cheap side 5-20c | 10m | 680 | 353 | -71.9% | -70.45% (457) | -74.88% (223) | -11.57 | 3.8 | fail |
| buy expensive side 80-95c | 360m | 342 | 235 | 2.47% | 1.26% (208) | 4.36% (134) | 0.53 | 92.4 | fail |
| buy expensive side 80-95c | 60m | 674 | 350 | 5.43% | 5.07% (451) | 6.15% (223) | 4.53 | 95.5 | **PASS** |
| buy expensive side 80-95c | 10m | 688 | 354 | 5.6% | 5.7% (462) | 5.38% (226) | 5.37 | 95.8 | **PASS** |
| buy side0 when 5-20c | 360m | 328 | 228 | -42.31% | -31.54% (202) | -59.6% (126) | -2.52 | 7.3 | fail |
| buy side0 when 5-20c | 60m | 663 | 346 | -69.02% | -66.35% (443) | -74.39% (220) | -10.73 | 4.2 | fail |
| buy side0 when 5-20c | 10m | 679 | 353 | -71.86% | -70.39% (456) | -74.88% (223) | -11.57 | 3.8 | fail |
| buy side1 when side0 5-20c | 360m | 328 | 228 | 2.4% | 1.27% (202) | 4.22% (126) | 0.54 | 92.7 | fail |
| buy side1 when side0 5-20c | 60m | 663 | 346 | 5.53% | 5.06% (443) | 6.49% (220) | 4.79 | 95.8 | **PASS** |
| buy side1 when side0 5-20c | 10m | 679 | 353 | 5.93% | 6.05% (456) | 5.7% (223) | 6.2 | 96.2 | **PASS** |

## nba prop:assists (1107 markets, 185 games)

Calibration 60 min before start (side0): 2-10c: priced 5.9, won 7.1% (n=322); 10-20c: priced 14.3, won 22.7% (n=185); 20-35c: priced 27.8, won 46.8% (n=233); 35-50c: priced 43.3, won 72.5% (n=244); 50-65c: priced 52.9, won 61.7% (n=60)

Calibration 10 min before start (side0): 2-10c: priced 5.4, won 6.3% (n=271); 10-20c: priced 14.2, won 14.9% (n=161); 20-35c: priced 27.8, won 36.0% (n=175); 35-50c: priced 43.8, won 63.4% (n=257); 50-65c: priced 55.7, won 64.6% (n=130); 65-80c: priced 71.8, won 79.1% (n=43); 80-90c: priced 83.4, won 85.0% (n=20)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 360 | 155 | 55.77% | 55.91% (247) | 55.46% (113) | 8.44 | 68.6 | **PASS** |
| side0 (Over / named team) 30-70c | 60m | 397 | 160 | 54.65% | 57.94% (278) | 46.98% (119) | 8.89 | 68.0 | **PASS** |
| side0 (Over / named team) 30-70c | 10m | 480 | 168 | 29.51% | 31.04% (325) | 26.29% (155) | 5.5 | 61.9 | **PASS** |
| side1 (Under / other team) 30-70c | 360m | 360 | 155 | -47.65% | -48.02% (247) | -46.84% (113) | -10.03 | 31.4 | fail |
| side1 (Under / other team) 30-70c | 60m | 397 | 160 | -45.98% | -47.33% (278) | -42.83% (119) | -9.87 | 32.0 | fail |
| side1 (Under / other team) 30-70c | 10m | 480 | 168 | -31.36% | -32.0% (325) | -30.01% (155) | -6.8 | 38.1 | fail |
| buy cheap side 5-20c | 360m | 356 | 159 | 30.0% | 29.82% (236) | 30.35% (120) | 1.01 | 16.9 | fail |
| buy cheap side 5-20c | 60m | 388 | 163 | 15.39% | 8.22% (264) | 30.67% (124) | 0.83 | 15.5 | fail |
| buy cheap side 5-20c | 10m | 320 | 149 | -7.15% | -8.17% (215) | -5.06% (105) | -0.92 | 12.2 | fail |
| buy expensive side 80-95c | 360m | 364 | 159 | -9.85% | -9.22% (242) | -11.11% (122) | -3.63 | 82.1 | fail |
| buy expensive side 80-95c | 60m | 393 | 163 | -7.22% | -5.92% (268) | -9.99% (125) | -3.07 | 84.5 | fail |
| buy expensive side 80-95c | 10m | 325 | 150 | -2.79% | -2.95% (218) | -2.48% (107) | -0.26 | 87.7 | fail |
| buy side0 when 5-20c | 360m | 354 | 159 | 29.4% | 28.36% (235) | 31.45% (119) | 0.97 | 16.7 | fail |
| buy side0 when 5-20c | 60m | 386 | 163 | 15.99% | 8.63% (263) | 31.73% (123) | 0.87 | 15.5 | fail |
| buy side0 when 5-20c | 10m | 301 | 145 | -6.3% | -9.73% (202) | 0.69% (99) | -0.77 | 12.0 | fail |
| buy side1 when side0 5-20c | 360m | 354 | 159 | -8.65% | -7.55% (235) | -10.81% (119) | -3.02 | 83.3 | fail |
| buy side1 when side0 5-20c | 60m | 386 | 163 | -7.39% | -5.98% (263) | -10.41% (123) | -3.14 | 84.5 | fail |
| buy side1 when side0 5-20c | 10m | 301 | 145 | -2.86% | -2.83% (202) | -2.93% (99) | -0.72 | 88.0 | fail |

## soccer totals (1093 markets, 431 games)

Calibration 60 min before start (side0): 2-10c: priced 5.3, won 2.4% (n=255); 10-20c: priced 14.3, won 10.9% (n=129); 20-35c: priced 26.7, won 19.2% (n=130); 35-50c: priced 42.2, won 40.3% (n=72); 50-65c: priced 56.9, won 44.7% (n=76); 65-80c: priced 72.8, won 75.3% (n=89); 80-90c: priced 83.8, won 83.1% (n=59); 90-98c: priced 94.5, won 93.1% (n=116)

Calibration 10 min before start (side0): 2-10c: priced 5.3, won 2.7% (n=263); 10-20c: priced 14.5, won 13.7% (n=117); 20-35c: priced 27.0, won 18.8% (n=117); 35-50c: priced 42.1, won 40.5% (n=74); 50-65c: priced 57.3, won 48.8% (n=80); 65-80c: priced 73.1, won 74.4% (n=90); 80-90c: priced 83.9, won 81.8% (n=55); 90-98c: priced 94.4, won 93.3% (n=120)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 245 | 197 | -26.93% | -34.41% (184) | -4.34% (61) | -2.93 | 38.0 | fail |
| side0 (Over / named team) 30-70c | 60m | 211 | 182 | -15.3% | -21.62% (152) | 0.96% (59) | -1.56 | 44.1 | fail |
| side0 (Over / named team) 30-70c | 10m | 215 | 187 | -12.73% | -20.04% (154) | 5.71% (61) | -1.32 | 45.1 | fail |
| side1 (Under / other team) 30-70c | 360m | 245 | 197 | 16.31% | 23.42% (184) | -5.13% (61) | 1.41 | 62.0 | fail |
| side1 (Under / other team) 30-70c | 60m | 211 | 182 | 4.87% | 10.36% (152) | -9.28% (59) | 0.12 | 55.9 | fail |
| side1 (Under / other team) 30-70c | 10m | 215 | 187 | 2.42% | 6.95% (154) | -9.02% (61) | -0.09 | 54.9 | fail |
| buy cheap side 5-20c | 360m | 319 | 248 | -45.8% | -30.43% (199) | -71.29% (120) | -3.98 | 8.2 | fail |
| buy cheap side 5-20c | 60m | 390 | 283 | -46.82% | -33.54% (255) | -71.9% (135) | -3.71 | 7.7 | fail |
| buy cheap side 5-20c | 10m | 378 | 281 | -44.52% | -29.32% (250) | -74.2% (128) | -4.02 | 8.2 | fail |
| buy expensive side 80-95c | 360m | 326 | 253 | 1.1% | -1.41% (204) | 5.31% (122) | 0.48 | 91.4 | fail |
| buy expensive side 80-95c | 60m | 391 | 283 | 1.67% | -0.46% (256) | 5.71% (135) | 0.44 | 92.3 | fail |
| buy expensive side 80-95c | 10m | 380 | 282 | 0.68% | -1.82% (251) | 5.54% (129) | 0.3 | 91.6 | fail |
| buy side0 when 5-20c | 360m | 192 | 170 | -53.2% | -36.08% (117) | -79.91% (75) | -4.12 | 6.8 | fail |
| buy side0 when 5-20c | 60m | 268 | 213 | -58.39% | -49.22% (174) | -75.35% (94) | -4.41 | 6.0 | fail |
| buy side0 when 5-20c | 10m | 255 | 208 | -53.07% | -41.18% (172) | -77.72% (83) | -4.22 | 7.1 | fail |
| buy side1 when side0 5-20c | 360m | 192 | 170 | 2.9% | -0.56% (117) | 8.3% (75) | 1.38 | 93.2 | fail |
| buy side1 when side0 5-20c | 60m | 268 | 213 | 3.31% | 1.74% (174) | 6.22% (94) | 1.36 | 94.0 | fail |
| buy side1 when side0 5-20c | 10m | 255 | 208 | 2.02% | 0.24% (172) | 5.71% (83) | 0.82 | 92.9 | fail |
| buy side0 when 80-95c | 360m | 127 | 121 | -0.85% | -2.57% (82) | 2.29% (45) | -0.03 | 89.8 | fail |
| buy side0 when 80-95c | 60m | 123 | 121 | -1.9% | -5.13% (82) | 4.55% (41) | -0.65 | 88.6 | fail |
| buy side0 when 80-95c | 10m | 124 | 122 | -2.26% | -6.32% (79) | 4.86% (45) | -0.49 | 88.7 | fail |
| buy side1 when side0 80-95c | 360m | 127 | 121 | -34.61% | -22.36% (82) | -56.93% (45) | -2.09 | 10.2 | fail |
| buy side1 when side0 80-95c | 60m | 123 | 121 | -22.05% | -1.07% (82) | -64.0% (41) | -0.96 | 11.4 | fail |
| buy side1 when side0 80-95c | 10m | 124 | 122 | -23.73% | 1.32% (79) | -67.72% (45) | -1.25 | 11.3 | fail |

## nfl prop:receptions (885 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 6.9, won 13.1% (n=84); 10-20c: priced 15.0, won 24.0% (n=221); 20-35c: priced 27.6, won 45.5% (n=176); 35-50c: priced 41.4, won 60.5% (n=258); 50-65c: priced 55.6, won 62.8% (n=113)

Calibration 10 min before start (side0): 2-10c: priced 7.0, won 13.8% (n=65); 10-20c: priced 14.8, won 16.2% (n=136); 20-35c: priced 27.3, won 36.1% (n=183); 35-50c: priced 42.3, won 48.2% (n=222); 50-65c: priced 56.7, won 63.3% (n=180); 65-80c: priced 70.4, won 77.9% (n=86)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 350 | 60 | 42.05% | 33.48% (242) | 61.26% (108) | 6.19 | 63.7 | **PASS** |
| side0 (Over / named team) 30-70c | 60m | 454 | 60 | 35.11% | 29.43% (300) | 46.17% (154) | 5.56 | 60.8 | **PASS** |
| side0 (Over / named team) 30-70c | 10m | 513 | 60 | 10.4% | 7.44% (332) | 15.83% (181) | 2.28 | 55.4 | **PASS** |
| side1 (Under / other team) 30-70c | 360m | 350 | 60 | -37.4% | -28.87% (242) | -56.51% (108) | -7.21 | 36.3 | fail |
| side1 (Under / other team) 30-70c | 60m | 454 | 60 | -32.01% | -26.6% (300) | -42.55% (154) | -6.42 | 39.2 | fail |
| side1 (Under / other team) 30-70c | 10m | 513 | 60 | -18.28% | -13.31% (332) | -27.39% (181) | -4.11 | 44.6 | fail |
| buy cheap side 5-20c | 360m | 273 | 56 | 46.84% | 38.45% (165) | 59.66% (108) | 2.99 | 24.2 | **PASS** |
| buy cheap side 5-20c | 60m | 292 | 58 | 41.65% | 42.86% (179) | 39.73% (113) | 2.63 | 21.9 | **PASS** |
| buy cheap side 5-20c | 10m | 194 | 46 | 15.57% | 26.24% (134) | -8.24% (60) | 0.62 | 16.5 | fail |
| buy expensive side 80-95c | 360m | 282 | 57 | -13.62% | -10.59% (171) | -18.28% (111) | -4.07 | 76.2 | fail |
| buy expensive side 80-95c | 60m | 301 | 58 | -11.46% | -10.28% (185) | -13.34% (116) | -3.82 | 78.4 | fail |
| buy expensive side 80-95c | 10m | 203 | 47 | -7.72% | -8.22% (141) | -6.57% (62) | -2.17 | 81.8 | fail |
| buy side0 when 5-20c | 360m | 271 | 56 | 46.22% | 37.32% (163) | 59.66% (108) | 2.99 | 24.0 | **PASS** |
| buy side0 when 5-20c | 60m | 291 | 58 | 42.13% | 42.86% (179) | 40.97% (112) | 2.65 | 22.0 | **PASS** |
| buy side0 when 5-20c | 10m | 190 | 46 | 15.38% | 26.29% (130) | -8.24% (60) | 0.62 | 16.3 | fail |
| buy side1 when side0 5-20c | 360m | 271 | 56 | -14.15% | -11.43% (163) | -18.27% (108) | -4.37 | 76.0 | fail |
| buy side1 when side0 5-20c | 60m | 291 | 58 | -12.16% | -11.36% (179) | -13.43% (112) | -3.99 | 78.0 | fail |
| buy side1 when side0 5-20c | 10m | 190 | 46 | -5.85% | -6.95% (130) | -3.46% (60) | -1.67 | 83.7 | fail |

## nba spreads (737 markets, 182 games)

Calibration 60 min before start (side0): 2-10c: priced 5.2, won 7.0% (n=201); 10-20c: priced 14.2, won 13.1% (n=145); 20-35c: priced 27.6, won 22.6% (n=146); 35-50c: priced 41.0, won 37.9% (n=124); 50-65c: priced 57.3, won 44.0% (n=75); 65-80c: priced 69.8, won 58.3% (n=24)

Calibration 10 min before start (side0): 2-10c: priced 5.2, won 6.8% (n=205); 10-20c: priced 14.1, won 13.8% (n=145); 20-35c: priced 27.4, won 20.7% (n=145); 35-50c: priced 41.0, won 37.3% (n=126); 50-65c: priced 56.9, won 45.9% (n=74); 65-80c: priced 70.0, won 60.0% (n=25)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 268 | 139 | -24.03% | -30.68% (176) | -11.3% (92) | -2.97 | 36.6 | fail |
| side0 (Over / named team) 30-70c | 60m | 263 | 138 | -20.26% | -25.16% (174) | -10.67% (89) | -2.45 | 38.0 | fail |
| side0 (Over / named team) 30-70c | 10m | 260 | 138 | -21.43% | -26.56% (173) | -11.22% (87) | -2.86 | 37.7 | fail |
| side1 (Under / other team) 30-70c | 360m | 268 | 139 | 11.86% | 16.86% (176) | 2.29% (92) | 1.76 | 63.4 | fail |
| side1 (Under / other team) 30-70c | 60m | 263 | 138 | 10.27% | 14.41% (174) | 2.16% (89) | 1.54 | 62.0 | fail |
| side1 (Under / other team) 30-70c | 10m | 260 | 138 | 10.69% | 15.17% (173) | 1.79% (87) | 1.69 | 62.3 | fail |
| buy cheap side 5-20c | 360m | 253 | 143 | -14.82% | -18.3% (165) | -8.31% (88) | -0.35 | 10.7 | fail |
| buy cheap side 5-20c | 60m | 247 | 141 | -16.9% | -17.39% (159) | -16.02% (88) | -0.35 | 10.5 | fail |
| buy cheap side 5-20c | 10m | 252 | 141 | -7.63% | -1.59% (164) | -18.88% (88) | -0.34 | 11.5 | fail |
| buy expensive side 80-95c | 360m | 258 | 143 | -0.88% | -0.84% (170) | -0.94% (88) | -0.53 | 89.1 | fail |
| buy expensive side 80-95c | 60m | 249 | 141 | -0.49% | -0.63% (161) | -0.24% (88) | -0.7 | 89.6 | fail |
| buy expensive side 80-95c | 10m | 254 | 141 | -1.89% | -2.56% (166) | -0.62% (88) | -0.86 | 88.6 | fail |
| buy side0 when 5-20c | 360m | 250 | 142 | -13.8% | -17.3% (163) | -7.26% (87) | -0.32 | 10.8 | fail |
| buy side0 when 5-20c | 60m | 243 | 140 | -15.53% | -15.8% (156) | -15.05% (87) | -0.32 | 10.7 | fail |
| buy side0 when 5-20c | 10m | 249 | 140 | -6.52% | -0.38% (162) | -17.95% (87) | -0.3 | 11.6 | fail |
| buy side1 when side0 5-20c | 360m | 250 | 142 | -1.05% | -0.98% (163) | -1.18% (87) | -0.67 | 89.2 | fail |
| buy side1 when side0 5-20c | 60m | 243 | 140 | -0.97% | -1.26% (156) | -0.43% (87) | -0.79 | 89.3 | fail |
| buy side1 when side0 5-20c | 10m | 249 | 140 | -2.3% | -3.09% (162) | -0.83% (87) | -0.94 | 88.4 | fail |

## nba totals (701 markets, 181 games)

Calibration 60 min before start (side0): 2-10c: priced 7.1, won 1.7% (n=59); 10-20c: priced 14.4, won 12.3% (n=81); 20-35c: priced 26.5, won 21.6% (n=88); 35-50c: priced 43.2, won 42.2% (n=116); 50-65c: priced 56.2, won 56.6% (n=83); 65-80c: priced 73.0, won 69.8% (n=86); 80-90c: priced 85.1, won 80.4% (n=97); 90-98c: priced 93.0, won 94.5% (n=91)

Calibration 10 min before start (side0): 2-10c: priced 6.8, won 3.1% (n=65); 10-20c: priced 14.4, won 9.1% (n=77); 20-35c: priced 26.6, won 24.1% (n=87); 35-50c: priced 43.0, won 43.9% (n=114); 50-65c: priced 56.2, won 54.2% (n=83); 65-80c: priced 73.0, won 69.0% (n=87); 80-90c: priced 85.3, won 82.9% (n=105); 90-98c: priced 93.1, won 93.9% (n=82)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 237 | 141 | -6.08% | -12.08% (163) | 7.14% (74) | -0.72 | 48.5 | fail |
| side0 (Over / named team) 30-70c | 60m | 251 | 145 | -2.61% | -8.11% (169) | 8.73% (82) | -0.44 | 49.8 | fail |
| side0 (Over / named team) 30-70c | 10m | 250 | 147 | -4.47% | -10.47% (171) | 8.52% (79) | -0.52 | 49.2 | fail |
| side1 (Under / other team) 30-70c | 360m | 237 | 141 | -3.03% | 1.11% (163) | -12.14% (74) | -0.53 | 51.5 | fail |
| side1 (Under / other team) 30-70c | 60m | 251 | 145 | -5.32% | -2.58% (169) | -10.96% (82) | -0.69 | 50.2 | fail |
| side1 (Under / other team) 30-70c | 10m | 250 | 147 | -5.01% | -1.37% (171) | -12.89% (79) | -0.74 | 50.8 | fail |
| buy cheap side 5-20c | 360m | 300 | 156 | -28.93% | -10.56% (200) | -65.67% (100) | -1.16 | 10.3 | fail |
| buy cheap side 5-20c | 60m | 299 | 155 | -26.11% | -10.94% (203) | -58.18% (96) | -0.61 | 10.7 | fail |
| buy cheap side 5-20c | 10m | 300 | 153 | -30.19% | -16.93% (202) | -57.53% (98) | -0.83 | 10.0 | fail |
| buy expensive side 80-95c | 360m | 305 | 156 | -1.04% | -4.42% (204) | 5.8% (101) | -1.36 | 89.2 | fail |
| buy expensive side 80-95c | 60m | 312 | 157 | -0.91% | -4.12% (213) | 6.0% (99) | -1.21 | 89.1 | fail |
| buy expensive side 80-95c | 10m | 311 | 154 | -0.16% | -3.11% (211) | 6.07% (100) | -1.02 | 89.7 | fail |
| buy side0 when 5-20c | 360m | 135 | 94 | -49.84% | -35.21% (90) | -79.09% (45) | -2.31 | 7.4 | fail |
| buy side0 when 5-20c | 60m | 134 | 91 | -52.28% | -43.44% (91) | -70.99% (43) | -2.41 | 8.2 | fail |
| buy side0 when 5-20c | 10m | 133 | 94 | -56.53% | -51.58% (87) | -65.9% (46) | -2.46 | 6.8 | fail |
| buy side1 when side0 5-20c | 360m | 135 | 94 | 2.82% | -0.36% (90) | 9.16% (45) | 0.67 | 92.6 | fail |
| buy side1 when side0 5-20c | 60m | 134 | 91 | 1.75% | -0.52% (91) | 6.53% (43) | 0.08 | 91.8 | fail |
| buy side1 when side0 5-20c | 10m | 133 | 94 | 3.25% | 1.47% (87) | 6.61% (46) | 0.58 | 93.2 | fail |
| buy side0 when 80-95c | 360m | 167 | 121 | -3.1% | -7.07% (112) | 4.97% (55) | -1.7 | 87.4 | fail |
| buy side0 when 80-95c | 60m | 173 | 125 | -3.63% | -8.04% (117) | 5.59% (56) | -1.77 | 86.7 | fail |
| buy side0 when 80-95c | 10m | 172 | 121 | -2.85% | -6.72% (118) | 5.61% (54) | -1.62 | 87.2 | fail |
| buy side1 when side0 80-95c | 360m | 167 | 121 | -12.88% | 7.65% (112) | -54.69% (55) | 0.26 | 12.6 | fail |
| buy side1 when side0 80-95c | 60m | 173 | 125 | -4.04% | 18.25% (117) | -50.59% (56) | 0.7 | 13.3 | fail |
| buy side1 when side0 80-95c | 10m | 172 | 121 | -9.23% | 10.33% (118) | -51.98% (54) | 0.42 | 12.8 | fail |

## nfl spreads (697 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 5.8, won 5.9% (n=186); 10-20c: priced 14.2, won 7.7% (n=181); 20-35c: priced 26.7, won 22.1% (n=140); 35-50c: priced 41.5, won 42.5% (n=87); 50-65c: priced 57.4, won 61.2% (n=49); 65-80c: priced 70.6, won 70.6% (n=34)

Calibration 10 min before start (side0): 2-10c: priced 5.7, won 4.8% (n=189); 10-20c: priced 14.2, won 9.2% (n=174); 20-35c: priced 26.6, won 22.6% (n=137); 35-50c: priced 41.1, won 40.2% (n=92); 50-65c: priced 57.7, won 61.2% (n=49); 65-80c: priced 70.6, won 70.6% (n=34)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 192 | 58 | -8.47% | -19.91% (126) | 13.38% (66) | -0.1 | 45.8 | fail |
| side0 (Over / named team) 30-70c | 60m | 191 | 58 | -9.69% | -21.11% (127) | 12.97% (64) | -0.07 | 45.5 | fail |
| side0 (Over / named team) 30-70c | 10m | 195 | 58 | -11.05% | -20.2% (127) | 6.03% (68) | -0.11 | 45.1 | fail |
| side1 (Under / other team) 30-70c | 360m | 192 | 58 | -6.07% | 4.5% (126) | -26.24% (66) | -1.01 | 54.2 | fail |
| side1 (Under / other team) 30-70c | 60m | 191 | 58 | -5.49% | 5.02% (127) | -26.36% (64) | -1.08 | 54.5 | fail |
| side1 (Under / other team) 30-70c | 10m | 195 | 58 | -5.19% | 4.08% (127) | -22.5% (68) | -1.17 | 54.9 | fail |
| buy cheap side 5-20c | 360m | 295 | 58 | -42.52% | -36.95% (198) | -53.87% (97) | -1.55 | 6.8 | fail |
| buy cheap side 5-20c | 60m | 303 | 59 | -42.91% | -47.87% (197) | -33.69% (106) | -1.99 | 7.3 | fail |
| buy cheap side 5-20c | 10m | 286 | 58 | -46.92% | -45.05% (187) | -50.44% (99) | -2.09 | 7.0 | fail |
| buy expensive side 80-95c | 360m | 298 | 59 | 3.55% | 2.84% (198) | 4.94% (100) | 1.21 | 93.0 | fail |
| buy expensive side 80-95c | 60m | 308 | 59 | 3.45% | 3.57% (199) | 3.24% (109) | 1.17 | 92.9 | fail |
| buy expensive side 80-95c | 10m | 288 | 58 | 3.71% | 3.15% (187) | 4.75% (101) | 1.15 | 93.1 | fail |
| buy side0 when 5-20c | 360m | 285 | 57 | -40.5% | -34.64% (191) | -52.4% (94) | -1.47 | 7.0 | fail |
| buy side0 when 5-20c | 60m | 293 | 58 | -40.96% | -45.95% (190) | -31.76% (103) | -1.91 | 7.5 | fail |
| buy side0 when 5-20c | 10m | 276 | 55 | -44.99% | -42.91% (180) | -48.89% (96) | -1.83 | 7.2 | fail |
| buy side1 when side0 5-20c | 360m | 285 | 57 | 3.36% | 2.36% (191) | 5.41% (94) | 0.96 | 93.0 | fail |
| buy side1 when side0 5-20c | 60m | 293 | 58 | 2.72% | 2.9% (190) | 2.38% (103) | 0.85 | 92.5 | fail |
| buy side1 when side0 5-20c | 10m | 276 | 55 | 3.13% | 2.63% (180) | 4.08% (96) | 0.73 | 92.8 | fail |

## nfl first_half_spreads (627 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 7.2, won 5.4% (n=37); 10-20c: priced 14.5, won 12.2% (n=188); 20-35c: priced 26.8, won 22.0% (n=177); 35-50c: priced 42.5, won 30.5% (n=141); 50-65c: priced 55.2, won 59.0% (n=61); 65-80c: priced 69.3, won 88.2% (n=17)

Calibration 10 min before start (side0): 2-10c: priced 7.1, won 2.4% (n=41); 10-20c: priced 15.0, won 16.5% (n=133); 20-35c: priced 27.2, won 21.5% (n=195); 35-50c: priced 42.5, won 24.0% (n=175); 50-65c: priced 55.5, won 61.3% (n=62); 65-80c: priced 71.0, won 88.2% (n=17)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 260 | 60 | -19.34% | -27.39% (200) | 7.51% (60) | -0.47 | 38.8 | fail |
| side0 (Over / named team) 30-70c | 60m | 265 | 60 | -19.17% | -27.24% (202) | 6.74% (63) | -0.33 | 38.9 | fail |
| side0 (Over / named team) 30-70c | 10m | 308 | 60 | -29.94% | -28.39% (203) | -32.91% (105) | -2.63 | 33.4 | fail |
| side1 (Under / other team) 30-70c | 360m | 260 | 60 | 3.91% | 9.24% (200) | -13.87% (60) | -0.75 | 61.2 | fail |
| side1 (Under / other team) 30-70c | 60m | 265 | 60 | 3.31% | 8.66% (202) | -13.86% (63) | -0.97 | 61.1 | fail |
| side1 (Under / other team) 30-70c | 10m | 308 | 60 | 11.08% | 9.51% (203) | 14.12% (105) | 0.72 | 66.6 | fail |
| buy cheap side 5-20c | 360m | 208 | 56 | -30.88% | -28.11% (105) | -33.71% (103) | -1.77 | 11.1 | fail |
| buy cheap side 5-20c | 60m | 220 | 57 | -29.69% | -21.61% (111) | -37.93% (109) | -1.53 | 11.4 | fail |
| buy cheap side 5-20c | 10m | 168 | 57 | -13.5% | -16.03% (114) | -8.16% (54) | -1.18 | 13.7 | fail |
| buy expensive side 80-95c | 360m | 216 | 56 | 0.3% | 0.27% (111) | 0.33% (105) | 0.5 | 88.9 | fail |
| buy expensive side 80-95c | 60m | 224 | 57 | 0.94% | -0.31% (114) | 2.24% (110) | 0.45 | 88.8 | fail |
| buy expensive side 80-95c | 10m | 169 | 57 | -2.15% | -1.97% (115) | -2.54% (54) | -0.27 | 86.4 | fail |
| buy side0 when 5-20c | 360m | 207 | 56 | -30.55% | -28.11% (105) | -33.06% (102) | -1.77 | 11.1 | fail |
| buy side0 when 5-20c | 60m | 218 | 57 | -29.05% | -20.89% (110) | -37.36% (108) | -1.53 | 11.5 | fail |
| buy side0 when 5-20c | 10m | 168 | 57 | -13.5% | -16.03% (114) | -8.16% (54) | -1.18 | 13.7 | fail |
| buy side1 when side0 5-20c | 360m | 207 | 56 | -0.05% | 0.2% (105) | -0.3% (102) | 0.42 | 88.9 | fail |
| buy side1 when side0 5-20c | 60m | 218 | 57 | 0.38% | -1.1% (110) | 1.88% (108) | 0.04 | 88.5 | fail |
| buy side1 when side0 5-20c | 10m | 168 | 57 | -2.3% | -2.18% (114) | -2.54% (54) | -0.28 | 86.3 | fail |

## nba team_totals (612 markets, 180 games)

Calibration 60 min before start (side0): 10-20c: priced 15.4, won 4.8% (n=21); 20-35c: priced 29.0, won 11.2% (n=107); 35-50c: priced 43.1, won 34.4% (n=163); 50-65c: priced 56.6, won 54.3% (n=208); 65-80c: priced 71.0, won 79.1% (n=86); 80-90c: priced 83.7, won 83.3% (n=24)

Calibration 10 min before start (side0): 10-20c: priced 15.4, won 4.2% (n=24); 20-35c: priced 28.1, won 13.0% (n=108); 35-50c: priced 42.8, won 35.1% (n=168); 50-65c: priced 56.8, won 56.3% (n=174); 65-80c: priced 72.0, won 69.4% (n=108); 80-90c: priced 83.7, won 86.2% (n=29)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 447 | 173 | -16.4% | -22.39% (288) | -5.54% (159) | -2.44 | 45.0 | fail |
| side0 (Over / named team) 30-70c | 60m | 453 | 171 | -17.92% | -23.55% (286) | -8.28% (167) | -2.23 | 45.3 | fail |
| side0 (Over / named team) 30-70c | 10m | 410 | 165 | -16.97% | -22.91% (245) | -8.15% (165) | -1.89 | 45.6 | fail |
| side1 (Under / other team) 30-70c | 360m | 447 | 173 | 3.38% | 9.29% (288) | -7.32% (159) | 0.13 | 55.0 | fail |
| side1 (Under / other team) 30-70c | 60m | 453 | 171 | 2.0% | 7.83% (286) | -7.98% (167) | -0.61 | 54.7 | fail |
| side1 (Under / other team) 30-70c | 10m | 410 | 165 | 1.13% | 6.29% (245) | -6.52% (165) | -0.53 | 54.4 | fail |
| buy cheap side 5-20c | 360m | 49 | 40 | -65.23% | -45.04% (31) | -100.0% (18) | -3.11 | 6.1 | fail |
| buy cheap side 5-20c | 60m | 46 | 36 | -35.93% | -10.69% (33) | -100.0% (13) | -1.7 | 10.9 | fail |
| buy cheap side 5-20c | 10m | 53 | 39 | -47.98% | -25.49% (37) | -100.0% (16) | -2.3 | 9.4 | fail |
| buy expensive side 80-95c | 360m | 53 | 42 | 7.46% | 2.56% (34) | 16.23% (19) | 1.34 | 92.5 | fail |
| buy expensive side 80-95c | 60m | 47 | 36 | 3.92% | -1.51% (33) | 16.72% (14) | 0.98 | 89.4 | fail |
| buy expensive side 80-95c | 10m | 55 | 41 | 5.69% | 0.47% (38) | 17.34% (17) | 1.42 | 90.9 | fail |
| buy side0 when 80-95c | 10m | 30 | 27 | 0.99% | -5.16% (22) | 17.89% (8) | -0.03 | 86.7 | fail |
| buy side1 when side0 80-95c | 10m | 30 | 27 | -25.62% | 1.42% (22) | -100.0% (8) | -0.44 | 13.3 | fail |

## nfl prop:rushing_yards (587 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 7.5, won 11.6% (n=43); 10-20c: priced 15.2, won 32.2% (n=180); 20-35c: priced 26.2, won 50.0% (n=158); 35-50c: priced 41.7, won 64.7% (n=116); 50-65c: priced 55.7, won 69.0% (n=42); 65-80c: priced 71.4, won 90.0% (n=30)

Calibration 10 min before start (side0): 2-10c: priced 7.3, won 11.6% (n=43); 10-20c: priced 14.7, won 24.2% (n=99); 20-35c: priced 27.1, won 37.9% (n=132); 35-50c: priced 41.8, won 61.9% (n=147); 50-65c: priced 56.9, won 62.9% (n=89); 65-80c: priced 70.4, won 79.4% (n=63)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 227 | 57 | 28.37% | 25.58% (159) | 34.88% (68) | 3.31 | 61.2 | **PASS** |
| side0 (Over / named team) 30-70c | 60m | 206 | 56 | 42.22% | 40.96% (138) | 44.77% (68) | 4.1 | 65.5 | **PASS** |
| side0 (Over / named team) 30-70c | 10m | 314 | 59 | 26.26% | 33.68% (205) | 12.28% (109) | 4.19 | 61.1 | **PASS** |
| side1 (Under / other team) 30-70c | 360m | 227 | 57 | -28.85% | -25.71% (159) | -36.18% (68) | -3.82 | 38.8 | fail |
| side1 (Under / other team) 30-70c | 60m | 206 | 56 | -41.6% | -38.8% (138) | -47.28% (68) | -5.35 | 34.5 | fail |
| side1 (Under / other team) 30-70c | 10m | 314 | 59 | -28.22% | -32.58% (205) | -20.02% (109) | -4.55 | 38.9 | fail |
| buy cheap side 5-20c | 360m | 190 | 53 | 61.92% | 64.58% (114) | 57.94% (76) | 2.22 | 26.3 | **PASS** |
| buy cheap side 5-20c | 60m | 221 | 55 | 76.56% | 81.1% (135) | 69.43% (86) | 2.92 | 28.5 | **PASS** |
| buy cheap side 5-20c | 10m | 140 | 44 | 49.24% | 57.63% (104) | 25.03% (36) | 1.47 | 20.7 | fail |
| buy expensive side 80-95c | 360m | 195 | 53 | -17.93% | -18.7% (117) | -16.76% (78) | -3.58 | 72.3 | fail |
| buy expensive side 80-95c | 60m | 231 | 56 | -19.31% | -19.76% (143) | -18.59% (88) | -4.38 | 71.0 | fail |
| buy expensive side 80-95c | 10m | 143 | 46 | -11.11% | -12.05% (105) | -8.52% (38) | -2.12 | 79.0 | fail |
| buy side0 when 5-20c | 360m | 190 | 53 | 61.92% | 64.58% (114) | 57.94% (76) | 2.22 | 26.3 | **PASS** |
| buy side0 when 5-20c | 60m | 220 | 55 | 77.36% | 82.45% (134) | 69.43% (86) | 2.92 | 28.6 | **PASS** |
| buy side0 when 5-20c | 10m | 139 | 43 | 50.32% | 59.16% (103) | 25.03% (36) | 1.53 | 20.9 | fail |
| buy side1 when side0 5-20c | 360m | 190 | 53 | -16.41% | -17.63% (114) | -14.57% (76) | -3.37 | 73.7 | fail |
| buy side1 when side0 5-20c | 60m | 220 | 55 | -19.12% | -19.77% (134) | -18.11% (86) | -4.15 | 71.4 | fail |
| buy side1 when side0 5-20c | 10m | 139 | 43 | -11.16% | -12.67% (103) | -6.82% (36) | -2.28 | 79.1 | fail |

## soccer first_half_totals (556 markets, 329 games)

Calibration 60 min before start (side0): 2-10c: priced 5.8, won 4.4% (n=68); 10-20c: priced 14.4, won 6.0% (n=183); 20-35c: priced 26.3, won 18.1% (n=94); 35-50c: priced 40.8, won 38.5% (n=78); 50-65c: priced 58.1, won 57.1% (n=21); 65-80c: priced 72.3, won 70.8% (n=96); 80-90c: priced 82.5, won 78.6% (n=14)

Calibration 10 min before start (side0): 2-10c: priced 6.0, won 3.7% (n=82); 10-20c: priced 14.2, won 6.6% (n=181); 20-35c: priced 25.8, won 16.7% (n=90); 35-50c: priced 41.0, won 46.4% (n=69); 50-65c: priced 57.9, won 45.8% (n=24); 65-80c: priced 72.6, won 72.0% (n=93); 80-90c: priced 83.1, won 80.0% (n=15)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 240 | 205 | -39.3% | -43.03% (159) | -32.0% (81) | -6.36 | 30.8 | fail |
| side0 (Over / named team) 30-70c | 60m | 151 | 143 | -9.68% | -12.63% (96) | -4.54% (55) | -1.26 | 45.0 | fail |
| side0 (Over / named team) 30-70c | 10m | 137 | 132 | -3.92% | -5.88% (90) | -0.17% (47) | -0.43 | 47.4 | fail |
| side1 (Under / other team) 30-70c | 360m | 240 | 205 | 14.66% | 18.22% (159) | 7.68% (81) | 3.0 | 69.2 | **PASS** |
| side1 (Under / other team) 30-70c | 60m | 151 | 143 | -4.2% | -1.21% (96) | -9.44% (55) | -0.38 | 55.0 | fail |
| side1 (Under / other team) 30-70c | 10m | 137 | 132 | -3.8% | -0.1% (90) | -10.87% (47) | -0.4 | 52.6 | fail |
| buy cheap side 5-20c | 360m | 136 | 121 | -20.64% | -1.49% (75) | -44.19% (61) | -0.75 | 11.8 | fail |
| buy cheap side 5-20c | 60m | 238 | 199 | -54.65% | -51.82% (150) | -59.47% (88) | -3.69 | 6.3 | fail |
| buy cheap side 5-20c | 10m | 249 | 209 | -50.38% | -45.71% (154) | -57.95% (95) | -3.28 | 7.2 | fail |
| buy expensive side 80-95c | 360m | 139 | 124 | -0.59% | -4.18% (76) | 3.73% (63) | -0.3 | 87.8 | fail |
| buy expensive side 80-95c | 60m | 248 | 205 | 4.65% | 4.57% (158) | 4.78% (90) | 1.82 | 92.3 | fail |
| buy expensive side 80-95c | 10m | 260 | 214 | 4.19% | 4.62% (161) | 3.48% (99) | 1.65 | 92.3 | fail |
| buy side0 when 5-20c | 360m | 121 | 108 | -28.02% | -11.1% (65) | -47.66% (56) | -1.13 | 9.9 | fail |
| buy side0 when 5-20c | 60m | 226 | 191 | -54.34% | -49.46% (143) | -62.74% (83) | -3.62 | 6.2 | fail |
| buy side0 when 5-20c | 10m | 235 | 199 | -53.68% | -49.04% (145) | -61.15% (90) | -3.57 | 6.4 | fail |
| buy side1 when side0 5-20c | 360m | 121 | 108 | 1.46% | -0.76% (65) | 4.04% (56) | 0.45 | 90.1 | fail |
| buy side1 when side0 5-20c | 60m | 226 | 191 | 5.88% | 5.48% (143) | 6.55% (83) | 2.77 | 93.8 | **PASS** |
| buy side1 when side0 5-20c | 10m | 235 | 199 | 5.13% | 5.43% (145) | 4.65% (90) | 2.49 | 93.6 | **PASS** |

## tennis tennis_match_totals (537 markets, 203 games)

Calibration 60 min before start (side0): 20-35c: priced 27.5, won 22.7% (n=22); 35-50c: priced 47.2, won 42.4% (n=363); 50-65c: priced 53.9, won 55.6% (n=126); 65-80c: priced 69.8, won 57.7% (n=26)

Calibration 10 min before start (side0): 20-35c: priced 27.3, won 34.8% (n=23); 35-50c: priced 48.1, won 42.5% (n=386); 50-65c: priced 53.6, won 59.8% (n=97); 65-80c: priced 69.7, won 40.0% (n=25)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 520 | 201 | -12.5% | -17.0% (348) | -3.39% (172) | -1.49 | 45.2 | fail |
| side0 (Over / named team) 30-70c | 60m | 507 | 201 | -11.52% | -18.82% (348) | 4.46% (159) | -1.62 | 46.0 | fail |
| side0 (Over / named team) 30-70c | 10m | 502 | 201 | -13.65% | -19.6% (342) | -0.95% (160) | -1.86 | 45.0 | fail |
| side1 (Under / other team) 30-70c | 360m | 520 | 201 | 0.98% | 5.77% (348) | -8.72% (172) | -0.25 | 54.8 | fail |
| side1 (Under / other team) 30-70c | 60m | 507 | 201 | 1.89% | 8.93% (348) | -13.5% (159) | 0.16 | 54.0 | fail |
| side1 (Under / other team) 30-70c | 10m | 502 | 201 | 4.37% | 9.74% (342) | -7.1% (160) | 0.48 | 55.0 | fail |

## nfl prop:anytime_touchdowns (528 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 5.4, won 5.2% (n=191); 10-20c: priced 14.3, won 18.0% (n=161); 20-35c: priced 26.0, won 20.7% (n=87); 35-50c: priced 41.8, won 46.3% (n=41); 50-65c: priced 55.5, won 38.5% (n=26)

Calibration 10 min before start (side0): 2-10c: priced 5.5, won 5.1% (n=177); 10-20c: priced 14.4, won 19.4% (n=165); 20-35c: priced 25.8, won 19.3% (n=88); 35-50c: priced 42.1, won 40.0% (n=45); 50-65c: priced 55.9, won 42.3% (n=26)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 75 | 44 | 1.3% | 5.47% (48) | -6.12% (27) | 0.05 | 45.3 | fail |
| side0 (Over / named team) 30-70c | 60m | 89 | 47 | -9.24% | -7.55% (55) | -11.96% (34) | -0.83 | 41.6 | fail |
| side0 (Over / named team) 30-70c | 10m | 94 | 50 | -11.42% | -11.42% (60) | -11.42% (34) | -1.22 | 40.4 | fail |
| side1 (Under / other team) 30-70c | 360m | 75 | 44 | -4.25% | -8.03% (48) | 2.46% (27) | -0.2 | 54.7 | fail |
| side1 (Under / other team) 30-70c | 60m | 89 | 47 | 3.2% | -0.15% (55) | 8.63% (34) | 0.51 | 58.4 | fail |
| side1 (Under / other team) 30-70c | 10m | 94 | 50 | 4.85% | 5.3% (60) | 4.04% (34) | 0.76 | 59.6 | fail |
| buy cheap side 5-20c | 360m | 286 | 60 | 11.16% | 15.65% (193) | 1.85% (93) | 0.23 | 14.0 | fail |
| buy cheap side 5-20c | 60m | 261 | 59 | -4.29% | -7.88% (172) | 2.65% (89) | -0.61 | 13.8 | fail |
| buy cheap side 5-20c | 10m | 269 | 59 | 10.11% | 16.0% (180) | -1.8% (89) | 0.35 | 15.2 | fail |
| buy expensive side 80-95c | 360m | 290 | 60 | -5.21% | -5.16% (197) | -5.33% (93) | -1.8 | 85.5 | fail |
| buy expensive side 80-95c | 60m | 263 | 59 | -4.72% | -3.43% (173) | -7.2% (90) | -1.41 | 85.9 | fail |
| buy expensive side 80-95c | 10m | 272 | 59 | -5.79% | -5.12% (182) | -7.14% (90) | -1.97 | 84.9 | fail |
| buy side0 when 5-20c | 360m | 286 | 60 | 11.16% | 15.65% (193) | 1.85% (93) | 0.23 | 14.0 | fail |
| buy side0 when 5-20c | 60m | 261 | 59 | -4.29% | -7.88% (172) | 2.65% (89) | -0.61 | 13.8 | fail |
| buy side0 when 5-20c | 10m | 269 | 59 | 10.11% | 16.0% (180) | -1.8% (89) | 0.35 | 15.2 | fail |
| buy side1 when side0 5-20c | 360m | 286 | 60 | -4.74% | -4.46% (193) | -5.33% (93) | -1.66 | 86.0 | fail |
| buy side1 when side0 5-20c | 60m | 261 | 59 | -4.46% | -2.87% (172) | -7.53% (89) | -1.31 | 86.2 | fail |
| buy side1 when side0 5-20c | 10m | 269 | 59 | -6.1% | -5.42% (180) | -7.47% (89) | -2.04 | 84.8 | fail |

## nfl second_half_spreads (523 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 7.2, won 6.1% (n=33); 10-20c: priced 14.1, won 7.4% (n=108); 20-35c: priced 27.2, won 24.2% (n=99); 35-50c: priced 44.9, won 27.4% (n=146); 50-65c: priced 52.8, won 23.4% (n=107)

Calibration 10 min before start (side0): 2-10c: priced 7.0, won 6.5% (n=31); 10-20c: priced 14.7, won 11.3% (n=53); 20-35c: priced 26.6, won 15.3% (n=118); 35-50c: priced 44.2, won 24.9% (n=181); 50-65c: priced 52.5, won 25.2% (n=111)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 297 | 60 | -44.59% | -57.43% (243) | 13.19% (54) | -4.18 | 26.6 | fail |
| side0 (Over / named team) 30-70c | 60m | 286 | 60 | -42.3% | -56.32% (228) | 12.83% (58) | -4.16 | 26.9 | fail |
| side0 (Over / named team) 30-70c | 10m | 320 | 60 | -48.21% | -56.41% (235) | -25.55% (85) | -5.95 | 24.7 | fail |
| side1 (Under / other team) 30-70c | 360m | 297 | 60 | 33.0% | 42.7% (243) | -10.63% (54) | 3.65 | 73.4 | fail |
| side1 (Under / other team) 30-70c | 60m | 286 | 60 | 32.54% | 43.15% (228) | -9.18% (58) | 3.66 | 73.1 | fail |
| side1 (Under / other team) 30-70c | 10m | 320 | 60 | 34.36% | 42.28% (235) | 12.47% (85) | 4.77 | 75.3 | **PASS** |
| buy cheap side 5-20c | 360m | 135 | 39 | -60.1% | -3.55% (39) | -83.07% (96) | -0.26 | 5.9 | fail |
| buy cheap side 5-20c | 60m | 137 | 38 | -54.86% | -9.13% (45) | -77.22% (92) | -0.41 | 7.3 | fail |
| buy cheap side 5-20c | 10m | 81 | 36 | -36.29% | -14.81% (42) | -59.42% (39) | -0.49 | 9.9 | fail |
| buy expensive side 80-95c | 360m | 140 | 39 | 4.55% | -3.11% (42) | 7.83% (98) | -0.58 | 93.6 | fail |
| buy expensive side 80-95c | 60m | 143 | 39 | 4.0% | -3.77% (48) | 7.93% (95) | -0.34 | 92.3 | fail |
| buy expensive side 80-95c | 10m | 86 | 36 | 0.45% | -2.58% (45) | 3.78% (41) | -0.34 | 89.5 | fail |
| buy side0 when 5-20c | 360m | 135 | 39 | -60.1% | -3.55% (39) | -83.07% (96) | -0.26 | 5.9 | fail |
| buy side0 when 5-20c | 60m | 137 | 38 | -54.86% | -9.13% (45) | -77.22% (92) | -0.41 | 7.3 | fail |
| buy side0 when 5-20c | 10m | 81 | 36 | -36.29% | -14.81% (42) | -59.42% (39) | -0.49 | 9.9 | fail |
| buy side1 when side0 5-20c | 360m | 135 | 39 | 4.81% | -1.91% (39) | 7.54% (96) | -0.43 | 94.1 | fail |
| buy side1 when side0 5-20c | 60m | 137 | 38 | 4.11% | -2.77% (45) | 7.47% (92) | -0.41 | 92.7 | fail |
| buy side1 when side0 5-20c | 10m | 81 | 36 | 0.63% | -1.43% (42) | 2.85% (39) | -0.3 | 90.1 | fail |

## nfl totals (473 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 6.1, won 11.5% (n=52); 10-20c: priced 14.3, won 15.4% (n=52); 20-35c: priced 26.5, won 25.3% (n=79); 35-50c: priced 41.7, won 42.0% (n=50); 50-65c: priced 57.9, won 76.7% (n=43); 65-80c: priced 72.3, won 72.0% (n=75); 80-90c: priced 85.4, won 85.5% (n=55); 90-98c: priced 94.1, won 92.2% (n=64)

Calibration 10 min before start (side0): 2-10c: priced 6.3, won 9.6% (n=52); 10-20c: priced 14.6, won 17.3% (n=52); 20-35c: priced 26.5, won 27.3% (n=77); 35-50c: priced 41.6, won 39.6% (n=53); 50-65c: priced 58.3, won 75.0% (n=44); 65-80c: priced 72.4, won 72.6% (n=73); 80-90c: priced 85.2, won 84.9% (n=53); 90-98c: priced 94.0, won 92.5% (n=67)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 139 | 58 | 0.33% | -2.28% (82) | 4.08% (57) | 0.3 | 53.2 | fail |
| side0 (Over / named team) 30-70c | 60m | 140 | 59 | -1.95% | -4.42% (84) | 1.75% (56) | 0.31 | 53.6 | fail |
| side0 (Over / named team) 30-70c | 10m | 140 | 59 | -1.47% | -4.99% (83) | 3.65% (57) | 0.25 | 52.9 | fail |
| side1 (Under / other team) 30-70c | 360m | 139 | 58 | -14.87% | -6.92% (82) | -26.32% (57) | -1.34 | 46.8 | fail |
| side1 (Under / other team) 30-70c | 60m | 140 | 59 | -15.09% | -7.95% (84) | -25.82% (56) | -1.59 | 46.4 | fail |
| side1 (Under / other team) 30-70c | 10m | 140 | 59 | -14.1% | -7.17% (83) | -24.2% (57) | -1.46 | 47.1 | fail |
| buy cheap side 5-20c | 360m | 181 | 58 | 14.46% | 44.0% (120) | -43.65% (61) | 0.5 | 14.4 | fail |
| buy cheap side 5-20c | 60m | 176 | 57 | 11.08% | 35.55% (118) | -38.7% (58) | 0.4 | 14.2 | fail |
| buy cheap side 5-20c | 10m | 179 | 59 | 11.49% | 38.63% (119) | -42.33% (60) | 0.35 | 14.5 | fail |
| buy expensive side 80-95c | 360m | 188 | 58 | -4.62% | -7.13% (124) | 0.25% (64) | -1.33 | 85.6 | fail |
| buy expensive side 80-95c | 60m | 183 | 58 | -3.67% | -5.27% (124) | -0.31% (59) | -1.13 | 86.3 | fail |
| buy expensive side 80-95c | 10m | 188 | 59 | -3.87% | -6.27% (125) | 0.9% (63) | -1.05 | 86.2 | fail |
| buy side0 when 5-20c | 360m | 88 | 42 | 23.57% | 51.04% (61) | -38.49% (27) | -0.06 | 15.9 | fail |
| buy side0 when 5-20c | 60m | 86 | 42 | 14.94% | 33.16% (61) | -29.5% (25) | -0.11 | 15.1 | fail |
| buy side0 when 5-20c | 10m | 88 | 43 | 18.43% | 39.66% (62) | -32.21% (26) | -0.2 | 15.9 | fail |
| buy side1 when side0 5-20c | 360m | 88 | 42 | -6.52% | -8.36% (61) | -2.36% (27) | -0.64 | 84.1 | fail |
| buy side1 when side0 5-20c | 60m | 86 | 42 | -5.76% | -7.02% (61) | -2.7% (25) | -0.64 | 84.9 | fail |
| buy side1 when side0 5-20c | 10m | 88 | 43 | -6.56% | -8.58% (62) | -1.74% (26) | -0.51 | 84.1 | fail |
| buy side0 when 80-95c | 360m | 96 | 50 | -2.71% | -5.29% (60) | 1.61% (36) | -0.5 | 87.5 | fail |
| buy side0 when 80-95c | 60m | 92 | 49 | -3.11% | -5.78% (58) | 1.44% (34) | -0.53 | 87.0 | fail |
| buy side0 when 80-95c | 10m | 94 | 49 | -2.99% | -6.22% (58) | 2.22% (36) | -0.55 | 87.2 | fail |
| buy side1 when side0 80-95c | 360m | 96 | 50 | 2.53% | 34.45% (60) | -50.65% (36) | 0.17 | 12.5 | fail |
| buy side1 when side0 80-95c | 60m | 92 | 49 | 5.06% | 35.74% (58) | -47.27% (34) | 0.08 | 13.0 | fail |
| buy side1 when side0 80-95c | 10m | 94 | 49 | 1.44% | 35.13% (58) | -52.84% (36) | 0.01 | 12.8 | fail |

## nba prop:steals (451 markets, 170 games)

Calibration 60 min before start (side0): 2-10c: priced 7.5, won 13.2% (n=76); 10-20c: priced 15.1, won 26.1% (n=138); 20-35c: priced 28.9, won 50.9% (n=110); 35-50c: priced 42.3, won 49.5% (n=93); 50-65c: priced 51.1, won 26.1% (n=23)

Calibration 10 min before start (side0): 2-10c: priced 7.7, won 10.1% (n=69); 10-20c: priced 15.0, won 25.0% (n=116); 20-35c: priced 29.1, won 44.5% (n=110); 35-50c: priced 41.3, won 49.3% (n=73); 50-65c: priced 54.6, won 48.1% (n=54)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 167 | 95 | 19.92% | 12.61% (98) | 30.31% (69) | 2.53 | 47.9 | **PASS** |
| side0 (Over / named team) 30-70c | 60m | 178 | 102 | 26.64% | 16.92% (113) | 43.55% (65) | 2.9 | 50.0 | **PASS** |
| side0 (Over / named team) 30-70c | 10m | 193 | 112 | 18.81% | 13.18% (123) | 28.7% (70) | 1.96 | 51.3 | fail |
| side1 (Under / other team) 30-70c | 360m | 167 | 95 | -10.49% | -7.35% (98) | -14.96% (69) | -2.23 | 52.1 | fail |
| side1 (Under / other team) 30-70c | 60m | 178 | 102 | -15.31% | -9.2% (113) | -25.93% (65) | -2.6 | 50.0 | fail |
| side1 (Under / other team) 30-70c | 10m | 193 | 112 | -15.0% | -9.48% (123) | -24.68% (70) | -2.04 | 48.7 | fail |
| buy cheap side 5-20c | 360m | 191 | 120 | 28.72% | 39.76% (130) | 5.19% (61) | 1.55 | 19.9 | fail |
| buy cheap side 5-20c | 60m | 213 | 129 | 46.58% | 60.75% (153) | 10.47% (60) | 2.42 | 21.6 | **PASS** |
| buy cheap side 5-20c | 10m | 183 | 118 | 33.36% | 48.68% (129) | -3.24% (54) | 1.98 | 19.7 | fail |
| buy expensive side 80-95c | 360m | 198 | 123 | -9.57% | -10.51% (134) | -7.59% (64) | -2.88 | 80.3 | fail |
| buy expensive side 80-95c | 60m | 219 | 132 | -12.54% | -13.68% (155) | -9.78% (64) | -3.85 | 78.1 | fail |
| buy expensive side 80-95c | 10m | 184 | 118 | -10.2% | -12.19% (130) | -5.4% (54) | -3.29 | 80.4 | fail |
| buy side0 when 5-20c | 360m | 191 | 120 | 28.72% | 39.76% (130) | 5.19% (61) | 1.55 | 19.9 | fail |
| buy side0 when 5-20c | 60m | 213 | 129 | 46.58% | 60.75% (153) | 10.47% (60) | 2.42 | 21.6 | **PASS** |
| buy side0 when 5-20c | 10m | 183 | 118 | 33.36% | 48.68% (129) | -3.24% (54) | 1.98 | 19.7 | fail |
| buy side1 when side0 5-20c | 360m | 191 | 120 | -10.08% | -11.51% (130) | -7.04% (61) | -2.98 | 80.1 | fail |
| buy side1 when side0 5-20c | 60m | 213 | 129 | -12.37% | -14.15% (153) | -7.83% (60) | -3.81 | 78.4 | fail |
| buy side1 when side0 5-20c | 10m | 183 | 118 | -10.37% | -12.45% (129) | -5.4% (54) | -3.3 | 80.3 | fail |

## nfl team_totals (445 markets, 60 games)

Calibration 60 min before start (side0): 10-20c: priced 15.4, won 23.1% (n=52); 20-35c: priced 27.9, won 25.3% (n=75); 35-50c: priced 42.2, won 49.3% (n=73); 50-65c: priced 56.8, won 58.7% (n=75); 65-80c: priced 73.0, won 79.5% (n=73); 80-90c: priced 84.1, won 83.7% (n=86); 90-98c: priced 93.4, won 100.0% (n=10)

Calibration 10 min before start (side0): 10-20c: priced 15.3, won 23.4% (n=47); 20-35c: priced 27.9, won 25.3% (n=83); 35-50c: priced 42.3, won 49.3% (n=69); 50-65c: priced 56.9, won 59.2% (n=76); 65-80c: priced 73.0, won 78.4% (n=74); 80-90c: priced 84.2, won 84.7% (n=85); 90-98c: priced 92.9, won 100.0% (n=10)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 204 | 60 | -0.42% | 0.02% (134) | -1.25% (70) | -0.11 | 52.0 | fail |
| side0 (Over / named team) 30-70c | 60m | 203 | 60 | -2.7% | -4.87% (135) | 1.59% (68) | -0.06 | 51.7 | fail |
| side0 (Over / named team) 30-70c | 10m | 207 | 60 | 0.92% | -0.93% (141) | 4.85% (66) | 0.03 | 53.1 | fail |
| side1 (Under / other team) 30-70c | 360m | 204 | 60 | -11.37% | -7.35% (134) | -19.07% (70) | -0.93 | 48.0 | fail |
| side1 (Under / other team) 30-70c | 60m | 203 | 60 | -10.5% | -4.07% (135) | -23.26% (68) | -1.09 | 48.3 | fail |
| side1 (Under / other team) 30-70c | 10m | 207 | 60 | -13.81% | -8.32% (141) | -25.54% (66) | -1.25 | 46.9 | fail |
| buy cheap side 5-20c | 360m | 133 | 56 | -6.64% | -2.64% (90) | -15.01% (43) | -0.7 | 17.3 | fail |
| buy cheap side 5-20c | 60m | 139 | 55 | -7.63% | 3.88% (88) | -27.49% (51) | -0.26 | 16.5 | fail |
| buy cheap side 5-20c | 10m | 132 | 55 | -10.51% | 4.06% (83) | -35.2% (49) | -0.82 | 15.9 | fail |
| buy expensive side 80-95c | 360m | 138 | 58 | -4.71% | -5.73% (94) | -2.52% (44) | -1.02 | 82.6 | fail |
| buy expensive side 80-95c | 60m | 147 | 56 | -5.63% | -5.59% (93) | -5.68% (54) | -1.41 | 81.6 | fail |
| buy expensive side 80-95c | 10m | 145 | 55 | -5.17% | -5.37% (89) | -4.86% (56) | -0.89 | 82.1 | fail |
| buy side0 when 5-20c | 360m | 52 | 35 | 26.37% | 36.93% (32) | 9.47% (20) | 0.41 | 23.1 | fail |
| buy side0 when 5-20c | 60m | 52 | 35 | 32.35% | 56.42% (30) | -0.48% (22) | 0.8 | 23.1 | fail |
| buy side0 when 5-20c | 10m | 47 | 32 | 33.88% | 71.81% (27) | -17.31% (20) | 0.71 | 23.4 | fail |
| buy side1 when side0 5-20c | 360m | 52 | 35 | -10.9% | -13.37% (32) | -6.95% (20) | -1.05 | 76.9 | fail |
| buy side1 when side0 5-20c | 60m | 52 | 35 | -11.0% | -15.58% (30) | -4.76% (22) | -1.37 | 76.9 | fail |
| buy side1 when side0 5-20c | 10m | 47 | 32 | -11.49% | -19.1% (27) | -1.22% (20) | -1.27 | 76.6 | fail |
| buy side0 when 80-95c | 360m | 86 | 50 | -0.97% | -1.79% (62) | 1.17% (24) | -0.96 | 86.0 | fail |
| buy side0 when 80-95c | 60m | 92 | 49 | -2.16% | -1.58% (61) | -3.3% (31) | -1.11 | 84.8 | fail |
| buy side0 when 80-95c | 10m | 92 | 49 | -1.05% | -0.46% (59) | -2.1% (33) | -0.7 | 85.9 | fail |
| buy side1 when side0 80-95c | 360m | 86 | 50 | -26.78% | -22.06% (62) | -38.96% (24) | -0.2 | 14.0 | fail |
| buy side1 when side0 80-95c | 60m | 92 | 49 | -20.52% | -19.67% (61) | -22.21% (31) | 0.03 | 15.2 | fail |
| buy side1 when side0 80-95c | 10m | 92 | 49 | -25.28% | -24.58% (59) | -26.54% (33) | -0.44 | 14.1 | fail |

## nba first_half_totals (412 markets, 170 games)

Calibration 60 min before start (side0): 2-10c: priced 7.8, won 0.0% (n=25); 10-20c: priced 14.2, won 4.9% (n=41); 20-35c: priced 26.4, won 21.5% (n=79); 35-50c: priced 43.2, won 37.3% (n=75); 50-65c: priced 56.8, won 52.9% (n=68); 65-80c: priced 72.7, won 77.9% (n=68); 80-90c: priced 85.5, won 74.2% (n=31); 90-98c: priced 91.8, won 96.0% (n=25)

Calibration 10 min before start (side0): 2-10c: priced 7.7, won 0.0% (n=23); 10-20c: priced 14.0, won 6.4% (n=47); 20-35c: priced 26.4, won 22.4% (n=76); 35-50c: priced 43.2, won 36.1% (n=72); 50-65c: priced 56.8, won 54.3% (n=70); 65-80c: priced 72.5, won 73.4% (n=64); 80-90c: priced 85.6, won 84.2% (n=38); 90-98c: priced 91.8, won 90.9% (n=22)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 168 | 117 | -19.99% | -22.65% (116) | -14.05% (52) | -1.78 | 43.5 | fail |
| side0 (Over / named team) 30-70c | 60m | 179 | 124 | -15.17% | -18.47% (117) | -8.94% (62) | -1.79 | 45.3 | fail |
| side0 (Over / named team) 30-70c | 10m | 183 | 125 | -15.39% | -19.56% (120) | -7.46% (63) | -1.8 | 45.4 | fail |
| side1 (Under / other team) 30-70c | 360m | 168 | 117 | 7.69% | 10.03% (116) | 2.47% (52) | 0.23 | 56.5 | fail |
| side1 (Under / other team) 30-70c | 60m | 179 | 124 | 3.23% | 8.13% (117) | -6.01% (62) | 0.35 | 54.7 | fail |
| side1 (Under / other team) 30-70c | 10m | 183 | 125 | 4.31% | 9.88% (120) | -6.31% (63) | 0.32 | 54.6 | fail |
| buy cheap side 5-20c | 360m | 126 | 89 | -44.76% | -36.29% (83) | -61.1% (43) | -2.51 | 8.7 | fail |
| buy cheap side 5-20c | 60m | 121 | 91 | -46.31% | -30.49% (80) | -77.17% (41) | -2.56 | 8.3 | fail |
| buy cheap side 5-20c | 10m | 128 | 96 | -42.43% | -29.06% (84) | -67.96% (44) | -2.81 | 8.6 | fail |
| buy expensive side 80-95c | 360m | 130 | 91 | 1.71% | 1.38% (84) | 2.31% (46) | 0.57 | 90.8 | fail |
| buy expensive side 80-95c | 60m | 125 | 95 | 1.52% | 0.29% (82) | 3.86% (43) | 0.73 | 91.2 | fail |
| buy expensive side 80-95c | 10m | 133 | 100 | 1.68% | 0.36% (88) | 4.25% (45) | 0.85 | 91.0 | fail |
| buy side0 when 5-20c | 360m | 72 | 62 | -72.72% | -83.61% (46) | -53.45% (26) | -3.75 | 4.2 | fail |
| buy side0 when 5-20c | 60m | 66 | 59 | -80.92% | -81.74% (43) | -79.41% (23) | -5.1 | 3.0 | fail |
| buy side0 when 5-20c | 10m | 69 | 62 | -75.92% | -83.51% (44) | -62.56% (25) | -4.69 | 4.3 | fail |
| buy side1 when side0 5-20c | 360m | 72 | 62 | 6.91% | 9.18% (46) | 2.88% (26) | 1.96 | 95.8 | fail |
| buy side1 when side0 5-20c | 60m | 66 | 59 | 8.0% | 8.54% (43) | 6.99% (23) | 2.86 | 97.0 | fail |
| buy side1 when side0 5-20c | 10m | 69 | 62 | 6.65% | 8.74% (44) | 2.96% (25) | 2.03 | 95.7 | fail |
| buy side0 when 80-95c | 360m | 55 | 47 | -3.99% | -8.88% (37) | 6.07% (18) | -0.73 | 85.5 | fail |
| buy side0 when 80-95c | 60m | 56 | 48 | -7.21% | -10.46% (37) | -0.88% (19) | -1.15 | 83.9 | fail |
| buy side0 when 80-95c | 10m | 60 | 52 | -3.35% | -7.23% (41) | 5.02% (19) | -0.64 | 86.7 | fail |
| buy side1 when side0 80-95c | 360m | 55 | 47 | -9.16% | 22.54% (37) | -74.32% (18) | -0.24 | 14.5 | fail |
| buy side1 when side0 80-95c | 60m | 56 | 48 | 1.59% | 29.06% (37) | -51.91% (19) | -0.04 | 16.1 | fail |
| buy side1 when side0 80-95c | 10m | 60 | 52 | -4.88% | 27.65% (41) | -75.07% (19) | -0.13 | 13.3 | fail |

## tennis tennis_set_handicap (412 markets, 224 games)

Calibration 60 min before start (side0): 2-10c: priced 7.9, won 13.3% (n=15); 10-20c: priced 14.4, won 11.9% (n=59); 20-35c: priced 26.3, won 21.9% (n=105); 35-50c: priced 43.9, won 37.8% (n=143); 50-65c: priced 56.3, won 59.2% (n=71); 65-80c: priced 68.2, won 42.9% (n=14)

Calibration 10 min before start (side0): 2-10c: priced 8.4, won 11.1% (n=18); 10-20c: priced 14.5, won 14.3% (n=49); 20-35c: priced 26.6, won 31.0% (n=84); 35-50c: priced 45.9, won 36.2% (n=163); 50-65c: priced 56.2, won 42.5% (n=73); 65-80c: priced 68.9, won 54.2% (n=24)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 252 | 218 | -13.51% | -12.58% (157) | -15.06% (95) | -1.66 | 43.3 | fail |
| side0 (Over / named team) 30-70c | 60m | 253 | 216 | -12.56% | -14.77% (161) | -8.7% (92) | -1.45 | 43.5 | fail |
| side0 (Over / named team) 30-70c | 10m | 273 | 210 | -25.23% | -27.89% (174) | -20.57% (99) | -3.61 | 38.8 | fail |
| side1 (Under / other team) 30-70c | 360m | 252 | 218 | 1.18% | 2.48% (157) | -0.98% (95) | -0.15 | 56.7 | fail |
| side1 (Under / other team) 30-70c | 60m | 253 | 216 | 2.89% | 7.0% (161) | -4.3% (92) | -0.05 | 56.5 | fail |
| side1 (Under / other team) 30-70c | 10m | 273 | 210 | 14.66% | 16.74% (174) | 11.01% (99) | 1.87 | 61.2 | fail |
| buy cheap side 5-20c | 360m | 80 | 79 | -29.42% | -13.21% (54) | -63.1% (26) | -1.34 | 11.2 | fail |
| buy cheap side 5-20c | 60m | 79 | 79 | -20.77% | -6.62% (57) | -57.46% (22) | -0.76 | 11.4 | fail |
| buy cheap side 5-20c | 10m | 68 | 67 | -12.8% | 4.04% (48) | -53.2% (20) | -0.54 | 13.2 | fail |
| buy expensive side 80-95c | 360m | 85 | 84 | -1.1% | -2.24% (58) | 1.34% (27) | -0.13 | 87.1 | fail |
| buy expensive side 80-95c | 60m | 82 | 82 | 0.86% | -0.25% (59) | 3.71% (23) | 0.22 | 89.0 | fail |
| buy expensive side 80-95c | 10m | 69 | 68 | -2.19% | -3.69% (49) | 1.49% (20) | -0.36 | 87.0 | fail |
| buy side0 when 5-20c | 360m | 79 | 78 | -28.53% | -11.57% (53) | -63.1% (26) | -1.29 | 11.4 | fail |
| buy side0 when 5-20c | 60m | 74 | 74 | -15.42% | -1.43% (54) | -53.2% (20) | -0.53 | 12.2 | fail |
| buy side0 when 5-20c | 10m | 67 | 66 | -11.5% | 6.25% (47) | -53.2% (20) | -0.49 | 13.4 | fail |
| buy side1 when side0 5-20c | 360m | 79 | 78 | 0.31% | -2.11% (53) | 5.24% (26) | 0.23 | 88.6 | fail |
| buy side1 when side0 5-20c | 60m | 74 | 74 | -0.97% | -1.97% (54) | 1.74% (20) | -0.22 | 87.8 | fail |
| buy side1 when side0 5-20c | 10m | 67 | 66 | -2.71% | -4.51% (47) | 1.49% (20) | -0.47 | 86.6 | fail |

## nba first_half_spreads (409 markets, 166 games)

Calibration 60 min before start (side0): 2-10c: priced 6.2, won 11.3% (n=71); 10-20c: priced 14.5, won 12.2% (n=82); 20-35c: priced 26.9, won 25.2% (n=131); 35-50c: priced 41.8, won 38.3% (n=81); 50-65c: priced 55.6, won 63.9% (n=36)

Calibration 10 min before start (side0): 2-10c: priced 6.4, won 9.3% (n=75); 10-20c: priced 14.4, won 17.9% (n=78); 20-35c: priced 26.5, won 22.1% (n=131); 35-50c: priced 41.6, won 38.1% (n=84); 50-65c: priced 55.1, won 60.5% (n=38)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 146 | 106 | -18.79% | -27.81% (109) | 7.79% (37) | -1.69 | 38.4 | fail |
| side0 (Over / named team) 30-70c | 60m | 158 | 113 | -17.79% | -24.36% (109) | -3.18% (49) | -1.55 | 38.6 | fail |
| side0 (Over / named team) 30-70c | 10m | 156 | 114 | -13.61% | -25.95% (110) | 15.9% (46) | -1.28 | 40.4 | fail |
| side1 (Under / other team) 30-70c | 360m | 146 | 106 | 3.96% | 9.95% (109) | -13.69% (37) | 0.35 | 61.6 | fail |
| side1 (Under / other team) 30-70c | 60m | 158 | 113 | 2.21% | 7.98% (109) | -10.62% (49) | 0.24 | 61.4 | fail |
| side1 (Under / other team) 30-70c | 10m | 156 | 114 | 0.78% | 9.87% (110) | -20.96% (46) | 0.16 | 59.6 | fail |
| buy cheap side 5-20c | 360m | 134 | 88 | 17.68% | 34.72% (87) | -13.87% (47) | 0.84 | 14.9 | fail |
| buy cheap side 5-20c | 60m | 133 | 87 | -0.59% | 25.9% (85) | -47.48% (48) | 0.45 | 12.0 | fail |
| buy cheap side 5-20c | 10m | 134 | 87 | 8.26% | 24.0% (89) | -22.88% (45) | 0.6 | 14.2 | fail |
| buy expensive side 80-95c | 360m | 140 | 90 | -5.38% | -7.77% (90) | -1.08% (50) | -1.45 | 85.0 | fail |
| buy expensive side 80-95c | 60m | 136 | 88 | -2.51% | -5.53% (87) | 2.85% (49) | -1.09 | 87.5 | fail |
| buy expensive side 80-95c | 10m | 141 | 90 | -5.37% | -8.52% (93) | 0.75% (48) | -1.46 | 85.1 | fail |
| buy side0 when 5-20c | 360m | 134 | 88 | 17.68% | 34.72% (87) | -13.87% (47) | 0.84 | 14.9 | fail |
| buy side0 when 5-20c | 60m | 133 | 87 | -0.59% | 25.9% (85) | -47.48% (48) | 0.45 | 12.0 | fail |
| buy side0 when 5-20c | 10m | 134 | 87 | 8.26% | 24.0% (89) | -22.88% (45) | 0.6 | 14.2 | fail |
| buy side1 when side0 5-20c | 360m | 134 | 88 | -5.69% | -8.79% (87) | 0.05% (47) | -1.37 | 85.1 | fail |
| buy side1 when side0 5-20c | 60m | 133 | 87 | -2.14% | -6.17% (85) | 4.99% (48) | -0.87 | 88.0 | fail |
| buy side1 when side0 5-20c | 10m | 134 | 87 | -4.97% | -7.15% (89) | -0.66% (45) | -1.41 | 85.8 | fail |

## nfl prop:passing_yards (371 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 6.5, won 16.7% (n=66); 10-20c: priced 14.4, won 25.5% (n=98); 20-35c: priced 26.5, won 64.5% (n=62); 35-50c: priced 41.7, won 77.1% (n=83); 50-65c: priced 57.1, won 84.4% (n=32); 65-80c: priced 74.0, won 78.6% (n=14)

Calibration 10 min before start (side0): 2-10c: priced 6.7, won 18.6% (n=70); 10-20c: priced 13.8, won 13.8% (n=65); 20-35c: priced 27.2, won 50.0% (n=46); 35-50c: priced 41.8, won 79.4% (n=68); 50-65c: priced 58.0, won 72.0% (n=50); 65-80c: priced 72.2, won 81.8% (n=44); 80-90c: priced 84.0, won 73.3% (n=15)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 133 | 56 | 56.89% | 45.29% (88) | 79.58% (45) | 5.61 | 73.7 | fail |
| side0 (Over / named team) 30-70c | 60m | 139 | 57 | 66.25% | 55.25% (89) | 85.83% (50) | 6.68 | 75.5 | fail |
| side0 (Over / named team) 30-70c | 10m | 148 | 58 | 50.08% | 56.37% (101) | 36.55% (47) | 5.17 | 74.3 | fail |
| side1 (Under / other team) 30-70c | 360m | 133 | 56 | -51.12% | -38.11% (88) | -76.56% (45) | -5.89 | 26.3 | fail |
| side1 (Under / other team) 30-70c | 60m | 139 | 57 | -56.58% | -44.03% (89) | -78.91% (50) | -7.36 | 24.5 | fail |
| side1 (Under / other team) 30-70c | 10m | 148 | 58 | -49.17% | -47.91% (101) | -51.88% (47) | -5.21 | 25.7 | fail |
| buy cheap side 5-20c | 360m | 146 | 57 | 73.76% | 23.98% (93) | 161.11% (53) | 1.64 | 21.9 | fail |
| buy cheap side 5-20c | 60m | 158 | 58 | 66.8% | 16.2% (102) | 158.97% (56) | 1.53 | 21.5 | fail |
| buy cheap side 5-20c | 10m | 138 | 55 | 46.14% | -3.56% (91) | 142.38% (47) | 0.84 | 16.7 | fail |
| buy expensive side 80-95c | 360m | 151 | 57 | -15.18% | -10.66% (98) | -23.54% (53) | -3.02 | 76.2 | fail |
| buy expensive side 80-95c | 60m | 161 | 58 | -14.19% | -8.4% (104) | -24.74% (57) | -3.03 | 77.0 | fail |
| buy expensive side 80-95c | 10m | 142 | 55 | -8.53% | -3.98% (93) | -17.16% (49) | -1.51 | 82.4 | fail |
| buy side0 when 5-20c | 360m | 145 | 57 | 74.96% | 25.33% (92) | 161.11% (53) | 1.64 | 22.1 | fail |
| buy side0 when 5-20c | 60m | 152 | 57 | 73.39% | 20.94% (98) | 168.56% (54) | 1.68 | 22.4 | fail |
| buy side0 when 5-20c | 10m | 123 | 54 | 51.56% | -8.06% (84) | 179.96% (39) | 0.75 | 16.3 | fail |
| buy side1 when side0 5-20c | 360m | 145 | 57 | -13.34% | -7.46% (92) | -23.54% (53) | -2.44 | 77.9 | fail |
| buy side1 when side0 5-20c | 60m | 152 | 57 | -13.69% | -7.52% (98) | -24.88% (54) | -2.69 | 77.6 | fail |
| buy side1 when side0 5-20c | 10m | 123 | 54 | -7.59% | -0.53% (84) | -22.78% (39) | -1.15 | 83.7 | fail |

## soccer soccer_halftime_result (349 markets, 256 games)

Calibration 60 min before start (side0): 2-10c: priced 6.4, won 8.3% (n=12); 10-20c: priced 15.9, won 22.0% (n=41); 20-35c: priced 28.0, won 26.9% (n=130); 35-50c: priced 41.1, won 43.3% (n=134); 50-65c: priced 56.1, won 65.2% (n=23)

Calibration 10 min before start (side0): 2-10c: priced 7.1, won 7.7% (n=13); 10-20c: priced 16.4, won 24.4% (n=45); 20-35c: priced 28.1, won 27.5% (n=120); 35-50c: priced 40.8, won 42.3% (n=137); 50-65c: priced 55.5, won 60.0% (n=25)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 211 | 176 | -5.91% | -4.16% (136) | -9.09% (75) | -0.95 | 41.7 | fail |
| side0 (Over / named team) 30-70c | 60m | 210 | 176 | -4.95% | -2.52% (136) | -9.41% (74) | -0.81 | 42.4 | fail |
| side0 (Over / named team) 30-70c | 10m | 210 | 177 | -5.41% | -4.06% (134) | -7.78% (76) | -0.82 | 41.9 | fail |
| side1 (Under / other team) 30-70c | 360m | 211 | 176 | -6.45% | -9.55% (136) | -0.82% (75) | -1.01 | 58.3 | fail |
| side1 (Under / other team) 30-70c | 60m | 210 | 176 | -8.11% | -11.73% (136) | -1.47% (74) | -1.36 | 57.6 | fail |
| side1 (Under / other team) 30-70c | 10m | 210 | 177 | -7.17% | -9.75% (134) | -2.61% (76) | -1.2 | 58.1 | fail |
| buy cheap side 5-20c | 360m | 49 | 48 | 39.59% | 33.29% (37) | 59.04% (12) | 0.87 | 22.4 | fail |
| buy cheap side 5-20c | 60m | 51 | 51 | 29.04% | 34.08% (38) | 14.32% (13) | 0.69 | 19.6 | fail |
| buy cheap side 5-20c | 10m | 56 | 56 | 6.97% | 3.19% (43) | 19.49% (13) | 0.24 | 19.6 | fail |
| buy expensive side 80-95c | 360m | 55 | 54 | -10.81% | -8.88% (41) | -16.46% (14) | -1.61 | 78.2 | fail |
| buy expensive side 80-95c | 60m | 57 | 57 | -7.29% | -8.27% (42) | -4.56% (15) | -1.2 | 80.7 | fail |
| buy expensive side 80-95c | 10m | 59 | 59 | -6.57% | -6.98% (44) | -5.34% (15) | -1.11 | 81.4 | fail |
| buy side0 when 5-20c | 360m | 49 | 48 | 39.59% | 33.29% (37) | 59.04% (12) | 0.87 | 22.4 | fail |
| buy side0 when 5-20c | 60m | 51 | 51 | 29.04% | 34.08% (38) | 14.32% (13) | 0.69 | 19.6 | fail |
| buy side0 when 5-20c | 10m | 56 | 56 | 6.97% | 3.19% (43) | 19.49% (13) | 0.24 | 19.6 | fail |
| buy side1 when side0 5-20c | 360m | 49 | 48 | -12.32% | -8.91% (37) | -22.84% (12) | -1.74 | 77.6 | fail |
| buy side1 when side0 5-20c | 60m | 51 | 51 | -8.33% | -8.23% (38) | -8.62% (13) | -1.29 | 80.4 | fail |
| buy side1 when side0 5-20c | 10m | 56 | 56 | -8.09% | -7.65% (43) | -9.53% (13) | -1.31 | 80.4 | fail |

## nfl first_half_team_totals (344 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 6.1, won 4.5% (n=22); 10-20c: priced 14.0, won 11.1% (n=45); 20-35c: priced 27.6, won 24.4% (n=86); 35-50c: priced 41.3, won 36.3% (n=102); 50-65c: priced 56.3, won 66.7% (n=51); 65-80c: priced 69.8, won 80.6% (n=31)

Calibration 10 min before start (side0): 2-10c: priced 6.1, won 4.3% (n=23); 10-20c: priced 14.3, won 11.1% (n=45); 20-35c: priced 27.5, won 24.1% (n=87); 35-50c: priced 41.6, won 37.3% (n=102); 50-65c: priced 56.5, won 68.1% (n=47); 65-80c: priced 69.9, won 81.2% (n=32)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 188 | 59 | 1.01% | -6.28% (131) | 17.76% (57) | 0.63 | 50.0 | fail |
| side0 (Over / named team) 30-70c | 60m | 207 | 59 | -3.51% | -6.84% (144) | 4.1% (63) | 0.32 | 47.8 | fail |
| side0 (Over / named team) 30-70c | 10m | 199 | 59 | -1.61% | -6.61% (140) | 10.26% (59) | 0.67 | 48.7 | fail |
| side1 (Under / other team) 30-70c | 360m | 188 | 59 | -11.89% | -6.39% (131) | -24.54% (57) | -1.82 | 50.0 | fail |
| side1 (Under / other team) 30-70c | 60m | 207 | 59 | -9.39% | -6.24% (144) | -16.58% (63) | -1.56 | 52.2 | fail |
| side1 (Under / other team) 30-70c | 10m | 199 | 59 | -10.76% | -7.1% (140) | -19.44% (59) | -1.87 | 51.3 | fail |
| buy cheap side 5-20c | 360m | 69 | 32 | -29.76% | -4.99% (35) | -55.25% (34) | -2.02 | 11.6 | fail |
| buy cheap side 5-20c | 60m | 67 | 30 | -31.47% | -18.52% (38) | -48.43% (29) | -2.51 | 10.4 | fail |
| buy cheap side 5-20c | 10m | 68 | 31 | -24.78% | -7.2% (39) | -48.43% (29) | -2.34 | 11.8 | fail |
| buy expensive side 80-95c | 360m | 72 | 32 | -1.68% | -3.23% (36) | -0.13% (36) | 0.3 | 87.5 | fail |
| buy expensive side 80-95c | 60m | 70 | 31 | 1.12% | 0.99% (40) | 1.31% (30) | 1.64 | 90.0 | fail |
| buy expensive side 80-95c | 10m | 69 | 31 | -0.7% | -2.53% (39) | 1.68% (30) | 1.16 | 88.4 | fail |
| buy side0 when 5-20c | 360m | 66 | 32 | -34.31% | -2.19% (34) | -68.44% (32) | -2.26 | 10.6 | fail |
| buy side0 when 5-20c | 60m | 61 | 28 | -33.11% | -14.0% (36) | -60.64% (25) | -2.51 | 9.8 | fail |
| buy side0 when 5-20c | 10m | 61 | 29 | -32.3% | -12.62% (36) | -60.64% (25) | -2.6 | 9.8 | fail |
| buy side1 when side0 5-20c | 360m | 66 | 32 | 0.25% | -4.42% (34) | 5.21% (32) | 0.77 | 89.4 | fail |
| buy side1 when side0 5-20c | 60m | 61 | 28 | 0.72% | -0.93% (36) | 3.1% (25) | 1.49 | 90.2 | fail |
| buy side1 when side0 5-20c | 10m | 61 | 29 | 1.07% | -0.6% (36) | 3.48% (25) | 1.66 | 90.2 | fail |

## nfl prop:two_plus_touchdowns (327 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 4.1, won 1.4% (n=139); 10-20c: priced 13.8, won 9.5% (n=21); 20-35c: priced 28.7, won 13.3% (n=15)

Calibration 10 min before start (side0): 2-10c: priced 4.1, won 1.6% (n=124); 10-20c: priced 13.7, won 2.9% (n=35); 20-35c: priced 27.1, won 14.3% (n=21)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| buy cheap side 5-20c | 360m | 118 | 47 | -59.65% | -48.25% (92) | -100.0% (26) | -3.41 | 4.2 | fail |
| buy cheap side 5-20c | 60m | 67 | 40 | -34.63% | 1.86% (43) | -100.0% (24) | -0.58 | 6.0 | fail |
| buy cheap side 5-20c | 10m | 77 | 46 | -64.04% | -47.76% (53) | -100.0% (24) | -3.9 | 3.9 | fail |
| buy expensive side 80-95c | 360m | 118 | 47 | 4.19% | 3.25% (92) | 7.5% (26) | 1.02 | 95.8 | fail |
| buy expensive side 80-95c | 60m | 67 | 40 | 1.83% | -1.18% (43) | 7.23% (24) | 0.26 | 94.0 | fail |
| buy expensive side 80-95c | 10m | 78 | 46 | 5.2% | 3.58% (54) | 8.84% (24) | 2.43 | 96.2 | fail |
| buy side0 when 5-20c | 360m | 118 | 47 | -59.65% | -48.25% (92) | -100.0% (26) | -3.41 | 4.2 | fail |
| buy side0 when 5-20c | 60m | 67 | 40 | -34.63% | 1.86% (43) | -100.0% (24) | -0.58 | 6.0 | fail |
| buy side0 when 5-20c | 10m | 77 | 46 | -64.04% | -47.76% (53) | -100.0% (24) | -3.9 | 3.9 | fail |
| buy side1 when side0 5-20c | 360m | 118 | 47 | 4.19% | 3.25% (92) | 7.5% (26) | 1.02 | 95.8 | fail |
| buy side1 when side0 5-20c | 60m | 67 | 40 | 1.83% | -1.18% (43) | 7.23% (24) | 0.26 | 94.0 | fail |
| buy side1 when side0 5-20c | 10m | 77 | 46 | 4.98% | 3.24% (53) | 8.84% (24) | 2.41 | 96.1 | fail |

## nfl q1_spreads (321 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 5.8, won 2.1% (n=47); 10-20c: priced 13.9, won 4.8% (n=63); 20-35c: priced 27.3, won 21.0% (n=105); 35-50c: priced 40.5, won 27.1% (n=85); 50-65c: priced 53.8, won 38.9% (n=18)

Calibration 10 min before start (side0): 2-10c: priced 5.5, won 2.1% (n=48); 10-20c: priced 15.6, won 11.1% (n=36); 20-35c: priced 27.6, won 20.9% (n=115); 35-50c: priced 41.8, won 19.6% (n=102); 50-65c: priced 53.6, won 38.9% (n=18)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 131 | 54 | -32.21% | -41.71% (110) | 17.52% (21) | -2.29 | 29.8 | fail |
| side0 (Over / named team) 30-70c | 60m | 134 | 54 | -34.15% | -44.33% (114) | 23.89% (20) | -2.38 | 28.4 | fail |
| side0 (Over / named team) 30-70c | 10m | 154 | 56 | -45.43% | -42.49% (103) | -51.37% (51) | -4.41 | 23.4 | fail |
| side1 (Under / other team) 30-70c | 360m | 131 | 54 | 13.48% | 20.72% (110) | -24.41% (21) | 1.17 | 70.2 | fail |
| side1 (Under / other team) 30-70c | 60m | 134 | 54 | 15.65% | 23.32% (114) | -28.07% (20) | 1.19 | 71.6 | fail |
| side1 (Under / other team) 30-70c | 10m | 154 | 56 | 25.7% | 22.99% (103) | 31.17% (51) | 3.32 | 76.6 | fail |
| buy cheap side 5-20c | 360m | 89 | 34 | -63.28% | -50.75% (29) | -69.33% (60) | -1.06 | 4.5 | fail |
| buy cheap side 5-20c | 60m | 91 | 33 | -66.17% | -53.16% (30) | -72.57% (61) | -3.19 | 4.4 | fail |
| buy cheap side 5-20c | 10m | 64 | 33 | -42.07% | -45.08% (34) | -38.66% (30) | -0.73 | 7.8 | fail |
| buy expensive side 80-95c | 360m | 93 | 36 | 5.21% | 1.43% (32) | 7.19% (61) | 1.08 | 94.6 | fail |
| buy expensive side 80-95c | 60m | 94 | 35 | 7.09% | 5.23% (33) | 8.1% (61) | 3.32 | 95.7 | fail |
| buy expensive side 80-95c | 10m | 65 | 33 | 3.16% | 1.83% (34) | 4.62% (31) | 0.65 | 92.3 | fail |
| buy side0 when 5-20c | 360m | 89 | 34 | -63.28% | -50.75% (29) | -69.33% (60) | -1.06 | 4.5 | fail |
| buy side0 when 5-20c | 60m | 91 | 33 | -66.17% | -53.16% (30) | -72.57% (61) | -3.19 | 4.4 | fail |
| buy side0 when 5-20c | 10m | 64 | 33 | -42.07% | -45.08% (34) | -38.66% (30) | -0.73 | 7.8 | fail |
| buy side1 when side0 5-20c | 360m | 89 | 34 | 5.83% | 3.52% (29) | 6.95% (60) | 1.23 | 95.5 | fail |
| buy side1 when side0 5-20c | 60m | 91 | 33 | 6.61% | 3.56% (30) | 8.1% (61) | 2.76 | 95.6 | fail |
| buy side1 when side0 5-20c | 10m | 64 | 33 | 2.87% | 1.83% (34) | 4.04% (30) | 0.62 | 92.2 | fail |

## nfl q3_spreads (317 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 5.5, won 2.3% (n=43); 10-20c: priced 13.9, won 8.2% (n=73); 20-35c: priced 27.8, won 24.3% (n=103); 35-50c: priced 41.0, won 17.5% (n=80); 50-65c: priced 53.4, won 28.6% (n=14)

Calibration 10 min before start (side0): 2-10c: priced 5.3, won 2.4% (n=42); 10-20c: priced 15.1, won 10.5% (n=38); 20-35c: priced 28.1, won 21.9% (n=114); 35-50c: priced 41.8, won 15.2% (n=105); 50-65c: priced 53.1, won 28.6% (n=14)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 138 | 55 | -45.74% | -63.2% (110) | 22.84% (28) | -3.32 | 22.5 | fail |
| side0 (Over / named team) 30-70c | 60m | 128 | 53 | -44.48% | -60.8% (102) | 19.52% (26) | -2.48 | 22.7 | fail |
| side0 (Over / named team) 30-70c | 10m | 161 | 55 | -53.07% | -59.55% (105) | -40.93% (56) | -4.41 | 19.3 | fail |
| side1 (Under / other team) 30-70c | 360m | 138 | 55 | 29.44% | 42.72% (110) | -22.74% (28) | 2.89 | 77.5 | fail |
| side1 (Under / other team) 30-70c | 60m | 128 | 53 | 25.63% | 37.79% (102) | -22.1% (26) | 2.03 | 77.3 | fail |
| side1 (Under / other team) 30-70c | 10m | 161 | 55 | 31.62% | 35.84% (105) | 23.69% (56) | 3.79 | 80.7 | fail |
| buy cheap side 5-20c | 360m | 92 | 34 | -55.67% | -39.72% (30) | -63.4% (62) | -2.02 | 7.6 | fail |
| buy cheap side 5-20c | 60m | 100 | 36 | -65.32% | -49.45% (35) | -73.86% (65) | -3.23 | 6.0 | fail |
| buy cheap side 5-20c | 10m | 61 | 34 | -63.57% | -67.16% (30) | -60.1% (31) | -3.96 | 6.6 | fail |
| buy expensive side 80-95c | 360m | 95 | 35 | 3.06% | 1.5% (31) | 3.81% (64) | 0.59 | 92.6 | fail |
| buy expensive side 80-95c | 60m | 101 | 37 | 4.83% | 1.21% (36) | 6.83% (65) | 1.33 | 94.1 | fail |
| buy expensive side 80-95c | 10m | 63 | 34 | 4.61% | 4.39% (31) | 4.83% (32) | 1.53 | 93.7 | fail |
| buy side0 when 5-20c | 360m | 92 | 34 | -55.67% | -39.72% (30) | -63.4% (62) | -2.02 | 7.6 | fail |
| buy side0 when 5-20c | 60m | 100 | 36 | -65.32% | -49.45% (35) | -73.86% (65) | -3.23 | 6.0 | fail |
| buy side0 when 5-20c | 10m | 61 | 34 | -63.57% | -67.16% (30) | -60.1% (31) | -3.96 | 6.6 | fail |
| buy side1 when side0 5-20c | 360m | 92 | 34 | 2.44% | 0.82% (30) | 3.23% (62) | 0.44 | 92.4 | fail |
| buy side1 when side0 5-20c | 60m | 100 | 36 | 4.66% | 0.62% (35) | 6.83% (65) | 1.18 | 94.0 | fail |
| buy side1 when side0 5-20c | 10m | 61 | 34 | 4.05% | 3.8% (30) | 4.28% (31) | 1.44 | 93.4 | fail |

## nba q1_totals (301 markets, 150 games)

Calibration 60 min before start (side0): 2-10c: priced 7.5, won 13.0% (n=23); 10-20c: priced 14.7, won 4.0% (n=25); 20-35c: priced 26.9, won 28.3% (n=46); 35-50c: priced 43.4, won 33.3% (n=48); 50-65c: priced 55.1, won 56.2% (n=48); 65-80c: priced 72.8, won 84.4% (n=45); 80-90c: priced 84.7, won 88.6% (n=35); 90-98c: priced 92.4, won 89.7% (n=29)

Calibration 10 min before start (side0): 2-10c: priced 7.3, won 12.5% (n=24); 10-20c: priced 14.1, won 3.2% (n=31); 20-35c: priced 26.5, won 33.3% (n=39); 35-50c: priced 43.6, won 34.7% (n=49); 50-65c: priced 55.4, won 59.6% (n=52); 65-80c: priced 73.6, won 82.1% (n=39); 80-90c: priced 85.2, won 89.7% (n=39); 90-98c: priced 92.4, won 89.3% (n=28)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 129 | 95 | -5.28% | -14.43% (84) | 11.8% (45) | -0.76 | 49.6 | fail |
| side0 (Over / named team) 30-70c | 60m | 119 | 92 | -11.03% | -17.59% (78) | 1.44% (41) | -1.64 | 47.1 | fail |
| side0 (Over / named team) 30-70c | 10m | 121 | 94 | -4.04% | -9.52% (84) | 8.4% (37) | -1.25 | 49.6 | fail |
| side1 (Under / other team) 30-70c | 360m | 129 | 95 | -4.75% | 1.74% (84) | -16.88% (45) | -0.34 | 50.4 | fail |
| side1 (Under / other team) 30-70c | 60m | 119 | 92 | -1.84% | 5.4% (78) | -15.6% (41) | 0.21 | 52.9 | fail |
| side1 (Under / other team) 30-70c | 10m | 121 | 94 | -4.01% | 0.31% (84) | -13.82% (37) | 0.39 | 50.4 | fail |
| buy cheap side 5-20c | 360m | 105 | 84 | -20.79% | 4.72% (69) | -69.67% (36) | -0.5 | 10.5 | fail |
| buy cheap side 5-20c | 60m | 109 | 84 | -18.59% | 13.66% (74) | -86.79% (35) | -1.01 | 9.2 | fail |
| buy cheap side 5-20c | 10m | 118 | 88 | -21.73% | 12.48% (78) | -88.44% (40) | -0.88 | 9.3 | fail |
| buy expensive side 80-95c | 360m | 108 | 85 | -0.03% | -2.99% (70) | 5.42% (38) | -0.36 | 89.8 | fail |
| buy expensive side 80-95c | 60m | 112 | 84 | 0.34% | -2.1% (75) | 5.29% (37) | 0.42 | 90.2 | fail |
| buy expensive side 80-95c | 10m | 120 | 89 | 1.1% | -3.06% (78) | 8.82% (42) | 0.41 | 90.8 | fail |
| buy side0 when 5-20c | 360m | 50 | 46 | -28.73% | -22.76% (32) | -39.35% (18) | -0.64 | 10.0 | fail |
| buy side0 when 5-20c | 60m | 48 | 45 | -23.65% | 0.08% (32) | -71.11% (16) | -0.45 | 8.3 | fail |
| buy side0 when 5-20c | 10m | 54 | 50 | -37.23% | -16.36% (35) | -75.67% (19) | -0.94 | 7.4 | fail |
| buy side1 when side0 5-20c | 360m | 50 | 46 | -0.36% | 0.05% (32) | -1.09% (18) | -0.26 | 90.0 | fail |
| buy side1 when side0 5-20c | 60m | 48 | 45 | 1.7% | -0.19% (32) | 5.47% (16) | 0.21 | 91.7 | fail |
| buy side1 when side0 5-20c | 10m | 54 | 50 | 2.61% | 0.65% (35) | 6.22% (19) | 0.45 | 92.6 | fail |
| buy side0 when 80-95c | 360m | 56 | 51 | -0.51% | -6.29% (37) | 10.72% (19) | -0.13 | 89.3 | fail |
| buy side0 when 80-95c | 60m | 64 | 58 | -0.68% | -3.52% (43) | 5.14% (21) | 0.24 | 89.1 | fail |
| buy side0 when 80-95c | 10m | 66 | 59 | -0.14% | -6.08% (43) | 10.96% (23) | 0.33 | 89.4 | fail |
| buy side1 when side0 80-95c | 360m | 56 | 51 | -15.11% | 28.49% (37) | -100.0% (19) | -0.4 | 10.7 | fail |
| buy side1 when side0 80-95c | 60m | 64 | 58 | -11.56% | 21.13% (43) | -78.5% (21) | -0.84 | 10.9 | fail |
| buy side1 when side0 80-95c | 10m | 66 | 59 | -11.42% | 35.96% (43) | -100.0% (23) | -0.73 | 10.6 | fail |

## nfl q4_spreads (289 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 7.3, won 10.7% (n=28); 10-20c: priced 14.3, won 13.5% (n=74); 20-35c: priced 27.8, won 26.0% (n=104); 35-50c: priced 39.8, won 23.9% (n=67); 50-65c: priced 53.9, won 37.5% (n=16)

Calibration 10 min before start (side0): 2-10c: priced 6.8, won 13.8% (n=29); 10-20c: priced 15.0, won 13.2% (n=38); 20-35c: priced 28.0, won 26.7% (n=105); 35-50c: priced 41.0, won 18.8% (n=101); 50-65c: priced 53.8, won 37.5% (n=16)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 148 | 55 | -47.89% | -44.64% (94) | -53.54% (54) | -4.47 | 22.3 | fail |
| side0 (Over / named team) 30-70c | 60m | 120 | 51 | -27.72% | -32.65% (93) | -10.73% (27) | -2.82 | 29.2 | fail |
| side0 (Over / named team) 30-70c | 10m | 159 | 56 | -38.99% | -30.8% (95) | -51.15% (64) | -3.76 | 24.5 | fail |
| side1 (Under / other team) 30-70c | 360m | 148 | 55 | 28.53% | 26.68% (94) | 31.74% (54) | 3.7 | 77.7 | fail |
| side1 (Under / other team) 30-70c | 60m | 120 | 51 | 13.65% | 16.99% (93) | 2.11% (27) | 2.17 | 70.8 | fail |
| side1 (Under / other team) 30-70c | 10m | 159 | 56 | 22.44% | 16.09% (95) | 31.87% (64) | 3.2 | 75.5 | **PASS** |
| buy cheap side 5-20c | 360m | 73 | 32 | 45.47% | 35.5% (32) | 53.25% (41) | 0.57 | 16.4 | fail |
| buy cheap side 5-20c | 60m | 99 | 34 | -13.56% | 4.58% (35) | -23.48% (64) | -0.79 | 12.1 | fail |
| buy cheap side 5-20c | 10m | 60 | 29 | 1.19% | 25.21% (30) | -22.82% (30) | -0.57 | 13.3 | fail |
| buy expensive side 80-95c | 360m | 74 | 32 | -5.71% | -9.04% (32) | -3.17% (42) | -0.74 | 83.8 | fail |
| buy expensive side 80-95c | 60m | 101 | 34 | -0.73% | -4.58% (35) | 1.31% (66) | -0.14 | 88.1 | fail |
| buy expensive side 80-95c | 10m | 62 | 29 | -3.95% | -6.44% (31) | -1.47% (31) | -0.32 | 85.5 | fail |
| buy side0 when 5-20c | 360m | 73 | 32 | 45.47% | 35.5% (32) | 53.25% (41) | 0.57 | 16.4 | fail |
| buy side0 when 5-20c | 60m | 99 | 34 | -13.56% | 4.58% (35) | -23.48% (64) | -0.79 | 12.1 | fail |
| buy side0 when 5-20c | 10m | 60 | 29 | 1.19% | 25.21% (30) | -22.82% (30) | -0.57 | 13.3 | fail |
| buy side1 when side0 5-20c | 360m | 73 | 32 | -6.08% | -9.04% (32) | -3.78% (41) | -0.75 | 83.6 | fail |
| buy side1 when side0 5-20c | 60m | 99 | 34 | -1.19% | -4.58% (35) | 0.66% (64) | -0.17 | 87.9 | fail |
| buy side1 when side0 5-20c | 10m | 60 | 29 | -2.78% | -7.38% (30) | 1.82% (30) | -0.07 | 86.7 | fail |

## nfl q2_spreads (285 markets, 60 games)

Calibration 60 min before start (side0): 2-10c: priced 6.5, won 11.5% (n=26); 10-20c: priced 14.7, won 7.1% (n=56); 20-35c: priced 27.6, won 18.8% (n=96); 35-50c: priced 40.9, won 24.1% (n=79); 50-65c: priced 53.9, won 41.7% (n=24)

Calibration 10 min before start (side0): 2-10c: priced 6.4, won 11.5% (n=26); 10-20c: priced 14.6, won 8.0% (n=25); 20-35c: priced 27.2, won 16.7% (n=108); 35-50c: priced 42.2, won 21.4% (n=98); 50-65c: priced 54.0, won 41.7% (n=24)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 136 | 55 | -42.09% | -42.94% (112) | -38.13% (24) | -3.81 | 27.2 | fail |
| side0 (Over / named team) 30-70c | 60m | 137 | 53 | -44.77% | -46.25% (113) | -37.79% (24) | -3.07 | 25.5 | fail |
| side0 (Over / named team) 30-70c | 10m | 150 | 57 | -48.82% | -40.45% (102) | -66.59% (48) | -4.45 | 24.0 | fail |
| side1 (Under / other team) 30-70c | 360m | 136 | 55 | 21.16% | 20.64% (112) | 23.6% (24) | 2.11 | 72.8 | fail |
| side1 (Under / other team) 30-70c | 60m | 137 | 53 | 20.98% | 20.56% (113) | 22.98% (24) | 1.66 | 74.5 | fail |
| side1 (Under / other team) 30-70c | 10m | 150 | 57 | 26.38% | 17.82% (102) | 44.55% (48) | 2.41 | 76.0 | fail |
| buy cheap side 5-20c | 360m | 71 | 29 | -29.88% | -6.18% (21) | -39.83% (50) | -0.78 | 8.5 | fail |
| buy cheap side 5-20c | 60m | 75 | 32 | -21.97% | -26.27% (25) | -19.82% (50) | -0.92 | 9.3 | fail |
| buy cheap side 5-20c | 10m | 44 | 25 | 4.14% | -17.02% (22) | 25.3% (22) | 0.07 | 11.4 | fail |
| buy expensive side 80-95c | 360m | 72 | 29 | 1.42% | -3.49% (22) | 3.57% (50) | 0.14 | 90.3 | fail |
| buy expensive side 80-95c | 60m | 76 | 32 | 0.91% | -2.12% (26) | 2.49% (50) | 0.32 | 89.5 | fail |
| buy expensive side 80-95c | 10m | 47 | 27 | -2.57% | -2.07% (24) | -3.08% (23) | -0.69 | 87.2 | fail |
| buy side0 when 5-20c | 360m | 71 | 29 | -29.88% | -6.18% (21) | -39.83% (50) | -0.78 | 8.5 | fail |
| buy side0 when 5-20c | 60m | 75 | 32 | -21.97% | -26.27% (25) | -19.82% (50) | -0.92 | 9.3 | fail |
| buy side0 when 5-20c | 10m | 44 | 25 | 4.14% | -17.02% (22) | 25.3% (22) | 0.07 | 11.4 | fail |
| buy side1 when side0 5-20c | 360m | 71 | 29 | 2.84% | 1.11% (21) | 3.57% (50) | 0.39 | 91.5 | fail |
| buy side1 when side0 5-20c | 60m | 75 | 32 | 2.26% | 1.8% (25) | 2.49% (50) | 0.56 | 90.7 | fail |
| buy side1 when side0 5-20c | 10m | 44 | 25 | -1.46% | 1.29% (22) | -4.21% (22) | -0.35 | 88.6 | fail |

## nba first_half_team_totals (281 markets, 151 games)

Calibration 60 min before start (side0): 20-35c: priced 28.6, won 30.8% (n=39); 35-50c: priced 43.6, won 36.4% (n=99); 50-65c: priced 55.2, won 53.4% (n=103); 65-80c: priced 70.4, won 62.5% (n=40)

Calibration 10 min before start (side0): 20-35c: priced 29.5, won 31.4% (n=35); 35-50c: priced 44.0, won 38.5% (n=96); 50-65c: priced 55.6, won 49.0% (n=104); 65-80c: priced 69.2, won 64.4% (n=45)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 222 | 134 | -11.53% | -18.94% (147) | 2.99% (75) | -1.51 | 45.5 | fail |
| side0 (Over / named team) 30-70c | 60m | 238 | 147 | -11.75% | -19.93% (156) | 3.8% (82) | -2.21 | 46.6 | fail |
| side0 (Over / named team) 30-70c | 10m | 246 | 142 | -13.25% | -21.6% (161) | 2.56% (85) | -2.33 | 46.3 | fail |
| side1 (Under / other team) 30-70c | 360m | 222 | 134 | 5.28% | 8.84% (147) | -1.7% (75) | 0.87 | 54.5 | fail |
| side1 (Under / other team) 30-70c | 60m | 238 | 147 | 1.39% | 9.28% (156) | -13.62% (82) | 0.69 | 53.4 | fail |
| side1 (Under / other team) 30-70c | 10m | 246 | 142 | 3.77% | 10.26% (161) | -8.51% (85) | 1.01 | 53.7 | fail |

## soccer soccer_first_half_team_totals (275 markets, 127 games)

Calibration 60 min before start (side0): 2-10c: priced 7.4, won 0.0% (n=51); 10-20c: priced 15.0, won 8.0% (n=87); 20-35c: priced 27.1, won 9.4% (n=53); 35-50c: priced 42.0, won 34.7% (n=49); 50-65c: priced 55.7, won 64.3% (n=28)

Calibration 10 min before start (side0): 2-10c: priced 7.4, won 0.0% (n=60); 10-20c: priced 14.0, won 7.0% (n=71); 20-35c: priced 26.2, won 14.3% (n=63); 35-50c: priced 42.0, won 34.7% (n=49); 50-65c: priced 56.9, won 60.7% (n=28)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 172 | 100 | -52.88% | -57.24% (123) | -41.93% (49) | -7.45 | 23.3 | fail |
| side0 (Over / named team) 30-70c | 60m | 99 | 69 | -22.7% | -24.34% (66) | -19.4% (33) | -1.39 | 39.4 | fail |
| side0 (Over / named team) 30-70c | 10m | 93 | 65 | -15.23% | -25.49% (68) | 12.69% (25) | -0.81 | 41.9 | fail |
| side1 (Under / other team) 30-70c | 360m | 172 | 100 | 27.98% | 32.07% (123) | 17.72% (49) | 4.38 | 76.7 | fail |
| side1 (Under / other team) 30-70c | 60m | 99 | 69 | 1.89% | 2.51% (66) | 0.66% (33) | -0.17 | 60.6 | fail |
| side1 (Under / other team) 30-70c | 10m | 93 | 65 | 1.09% | 7.49% (68) | -16.34% (25) | -0.18 | 58.1 | fail |
| buy cheap side 5-20c | 360m | 52 | 44 | -59.1% | -24.04% (28) | -100.0% (24) | -2.19 | 7.7 | fail |
| buy cheap side 5-20c | 60m | 134 | 86 | -68.95% | -58.49% (84) | -86.52% (50) | -5.44 | 5.2 | fail |
| buy cheap side 5-20c | 10m | 124 | 78 | -73.54% | -63.79% (72) | -87.04% (52) | -5.1 | 4.0 | fail |
| buy expensive side 80-95c | 360m | 53 | 44 | 6.82% | -0.07% (29) | 15.14% (24) | 1.02 | 92.5 | fail |
| buy expensive side 80-95c | 60m | 134 | 86 | 6.21% | 3.94% (84) | 10.01% (50) | 2.75 | 94.8 | fail |
| buy expensive side 80-95c | 10m | 129 | 82 | 6.97% | 5.27% (75) | 9.34% (54) | 2.93 | 96.1 | fail |
| buy side0 when 5-20c | 360m | 52 | 44 | -59.1% | -24.04% (28) | -100.0% (24) | -2.19 | 7.7 | fail |
| buy side0 when 5-20c | 60m | 134 | 86 | -68.95% | -58.49% (84) | -86.52% (50) | -5.44 | 5.2 | fail |
| buy side0 when 5-20c | 10m | 124 | 78 | -73.54% | -63.79% (72) | -87.04% (52) | -5.1 | 4.0 | fail |
| buy side1 when side0 5-20c | 360m | 52 | 44 | 6.53% | -0.86% (28) | 15.14% (24) | 1.0 | 92.3 | fail |
| buy side1 when side0 5-20c | 60m | 134 | 86 | 6.21% | 3.94% (84) | 10.01% (50) | 2.75 | 94.8 | fail |
| buy side1 when side0 5-20c | 10m | 124 | 78 | 6.37% | 4.58% (72) | 8.85% (52) | 2.5 | 96.0 | fail |

## ufc ufc_round_of_victory (273 markets, 37 games)

Calibration 60 min before start (side0): 2-10c: priced 5.9, won 3.2% (n=158); 10-20c: priced 13.6, won 11.9% (n=67); 20-35c: priced 26.1, won 11.8% (n=17); 35-50c: priced 41.1, won 56.2% (n=16); 50-65c: priced 56.5, won 58.3% (n=12)

Calibration 10 min before start (side0): 2-10c: priced 5.8, won 3.0% (n=166); 10-20c: priced 13.9, won 12.9% (n=62); 20-35c: priced 26.1, won 12.5% (n=16); 35-50c: priced 40.5, won 60.0% (n=15); 50-65c: priced 57.4, won 63.6% (n=11)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 32 | 28 | 7.73% | 5.77% (23) | 12.75% (9) | 0.91 | 53.1 | fail |
| side0 (Over / named team) 30-70c | 60m | 31 | 28 | 11.96% | 10.97% (22) | 14.39% (9) | 0.98 | 54.8 | fail |
| side1 (Under / other team) 30-70c | 360m | 32 | 28 | -14.77% | -16.0% (23) | -11.63% (9) | -1.25 | 46.9 | fail |
| side1 (Under / other team) 30-70c | 60m | 31 | 28 | -16.75% | -18.87% (22) | -11.57% (9) | -1.27 | 45.2 | fail |
| buy cheap side 5-20c | 360m | 186 | 35 | -53.04% | -61.02% (138) | -30.09% (48) | -3.61 | 5.9 | fail |
| buy cheap side 5-20c | 60m | 161 | 35 | -51.34% | -61.85% (117) | -23.39% (44) | -3.56 | 6.8 | fail |
| buy cheap side 5-20c | 10m | 159 | 35 | -48.91% | -58.67% (115) | -23.39% (44) | -3.36 | 6.9 | fail |
| buy expensive side 80-95c | 360m | 187 | 35 | 1.51% | 1.95% (139) | 0.24% (48) | 0.53 | 93.6 | fail |
| buy expensive side 80-95c | 60m | 161 | 35 | 1.56% | 2.24% (117) | -0.24% (44) | 0.57 | 93.2 | fail |
| buy expensive side 80-95c | 10m | 159 | 35 | 1.44% | 2.09% (115) | -0.27% (44) | 0.58 | 93.1 | fail |
| buy side0 when 5-20c | 360m | 186 | 35 | -53.04% | -61.02% (138) | -30.09% (48) | -3.61 | 5.9 | fail |
| buy side0 when 5-20c | 60m | 161 | 35 | -51.34% | -61.85% (117) | -23.39% (44) | -3.56 | 6.8 | fail |
| buy side0 when 5-20c | 10m | 159 | 35 | -48.91% | -58.67% (115) | -23.39% (44) | -3.36 | 6.9 | fail |
| buy side1 when side0 5-20c | 360m | 186 | 35 | 2.06% | 2.69% (138) | 0.24% (48) | 0.98 | 94.1 | fail |
| buy side1 when side0 5-20c | 60m | 161 | 35 | 1.56% | 2.24% (117) | -0.24% (44) | 0.57 | 93.2 | fail |
| buy side1 when side0 5-20c | 10m | 159 | 35 | 1.44% | 2.09% (115) | -0.27% (44) | 0.58 | 93.1 | fail |

## nfl prop:first_touchdowns (271 markets, 59 games)

Calibration 60 min before start (side0): 2-10c: priced 4.3, won 7.8% (n=204); 10-20c: priced 12.9, won 17.2% (n=29)

Calibration 10 min before start (side0): 2-10c: priced 4.9, won 7.2% (n=181); 10-20c: priced 13.2, won 12.9% (n=62); 20-35c: priced 22.7, won 23.1% (n=13)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| buy cheap side 5-20c | 360m | 94 | 47 | 22.67% | 19.1% (65) | 30.69% (29) | 1.07 | 13.8 | fail |
| buy cheap side 5-20c | 60m | 98 | 49 | 27.43% | -0.25% (70) | 96.65% (28) | 1.16 | 12.2 | fail |
| buy cheap side 5-20c | 10m | 149 | 58 | -18.03% | -27.72% (100) | 1.74% (49) | -0.14 | 9.4 | fail |
| buy expensive side 80-95c | 360m | 94 | 47 | -7.1% | -6.58% (65) | -8.29% (29) | -2.0 | 86.2 | fail |
| buy expensive side 80-95c | 60m | 99 | 49 | -5.34% | -2.62% (71) | -12.25% (28) | -1.76 | 87.9 | fail |
| buy expensive side 80-95c | 10m | 152 | 58 | -2.06% | -0.82% (102) | -4.61% (50) | -0.92 | 90.1 | fail |
| buy side0 when 5-20c | 360m | 94 | 47 | 22.67% | 19.1% (65) | 30.69% (29) | 1.07 | 13.8 | fail |
| buy side0 when 5-20c | 60m | 98 | 49 | 27.43% | -0.25% (70) | 96.65% (28) | 1.16 | 12.2 | fail |
| buy side0 when 5-20c | 10m | 149 | 58 | -18.03% | -27.72% (100) | 1.74% (49) | -0.14 | 9.4 | fail |
| buy side1 when side0 5-20c | 360m | 94 | 47 | -7.1% | -6.58% (65) | -8.29% (29) | -2.0 | 86.2 | fail |
| buy side1 when side0 5-20c | 60m | 98 | 49 | -5.62% | -2.97% (70) | -12.25% (28) | -1.84 | 87.8 | fail |
| buy side1 when side0 5-20c | 10m | 149 | 58 | -1.73% | -0.05% (100) | -5.15% (49) | -0.92 | 90.6 | fail |

## soccer prop:soccer_player_goals_plus_assists (223 markets, 45 games)

Calibration 60 min before start (side0): 20-35c: priced 27.1, won 16.7% (n=36); 35-50c: priced 44.0, won 10.0% (n=20)

Calibration 10 min before start (side0): 2-10c: priced 7.7, won 0.0% (n=17); 10-20c: priced 13.6, won 17.2% (n=29); 20-35c: priced 26.8, won 35.5% (n=31); 35-50c: priced 48.1, won 13.9% (n=72); 50-65c: priced 50.1, won 5.4% (n=74)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 60m | 31 | 14 | -57.0% | -44.31% (10) | -63.05% (21) | -1.37 | 16.1 | fail |
| side0 (Over / named team) 30-70c | 10m | 156 | 35 | -71.47% | -78.81% (97) | -59.38% (59) | -3.99 | 12.8 | fail |
| side1 (Under / other team) 30-70c | 60m | 31 | 14 | 36.43% | 41.4% (10) | 34.06% (21) | 1.26 | 83.9 | fail |
| side1 (Under / other team) 30-70c | 10m | 156 | 35 | 61.92% | 67.14% (97) | 53.34% (59) | 3.85 | 87.2 | fail |
| buy cheap side 5-20c | 10m | 46 | 24 | -29.99% | -28.36% (33) | -34.14% (13) | -0.64 | 10.9 | fail |
| buy expensive side 80-95c | 10m | 48 | 25 | -0.48% | -2.01% (34) | 3.21% (14) | -0.2 | 89.6 | fail |
| buy side0 when 5-20c | 10m | 46 | 24 | -29.99% | -28.36% (33) | -34.14% (13) | -0.64 | 10.9 | fail |
| buy side1 when side0 5-20c | 10m | 46 | 24 | -1.46% | -2.73% (33) | 1.78% (13) | -0.39 | 89.1 | fail |

## tennis tennis_set_totals (220 markets, 218 games)

Calibration 60 min before start (side0): 20-35c: priced 30.5, won 30.8% (n=65); 35-50c: priced 39.9, won 35.2% (n=122); 50-65c: priced 58.4, won 50.0% (n=12)

Calibration 10 min before start (side0): 20-35c: priced 30.3, won 29.2% (n=48); 35-50c: priced 42.1, won 37.4% (n=123); 50-65c: priced 57.9, won 53.8% (n=13); 65-80c: priced 66.7, won 21.1% (n=19)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 183 | 183 | -9.61% | -8.0% (120) | -12.66% (63) | -1.08 | 36.6 | fail |
| side0 (Over / named team) 30-70c | 60m | 184 | 184 | -11.39% | -8.83% (123) | -16.54% (61) | -1.3 | 37.0 | fail |
| side0 (Over / named team) 30-70c | 10m | 186 | 185 | -18.21% | -16.32% (124) | -22.0% (62) | -2.24 | 36.6 | fail |
| side1 (Under / other team) 30-70c | 360m | 183 | 183 | 0.5% | -0.29% (120) | 2.0% (63) | 0.09 | 63.4 | fail |
| side1 (Under / other team) 30-70c | 60m | 184 | 184 | 4.43% | 4.53% (123) | 4.24% (61) | 0.71 | 63.0 | fail |
| side1 (Under / other team) 30-70c | 10m | 186 | 185 | 13.78% | 14.55% (124) | 12.25% (62) | 2.03 | 63.4 | **PASS** |

## tennis tennis_set_winner (218 markets, 205 games)

Calibration 60 min before start (side0): 20-35c: priced 27.4, won 47.8% (n=23); 35-50c: priced 45.5, won 42.4% (n=59); 50-65c: priced 53.1, won 66.7% (n=75); 65-80c: priced 72.4, won 72.7% (n=22); 80-90c: priced 84.0, won 90.0% (n=10)

Calibration 10 min before start (side0): 20-35c: priced 27.2, won 40.0% (n=20); 35-50c: priced 46.6, won 58.3% (n=48); 50-65c: priced 53.0, won 67.1% (n=70); 65-80c: priced 71.5, won 48.3% (n=29)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 199 | 188 | 11.45% | 13.62% (135) | 6.87% (64) | 1.74 | 58.3 | fail |
| side0 (Over / named team) 30-70c | 60m | 151 | 141 | 6.5% | 7.26% (93) | 5.27% (58) | 0.82 | 55.0 | fail |
| side0 (Over / named team) 30-70c | 10m | 137 | 132 | 16.02% | 13.72% (90) | 20.4% (47) | 1.97 | 60.6 | fail |
| side1 (Under / other team) 30-70c | 360m | 199 | 188 | -21.19% | -23.22% (135) | -16.9% (64) | -3.24 | 41.7 | fail |
| side1 (Under / other team) 30-70c | 60m | 151 | 141 | -14.69% | -17.58% (93) | -10.06% (58) | -1.86 | 45.0 | fail |
| side1 (Under / other team) 30-70c | 10m | 137 | 132 | -21.86% | -19.14% (90) | -27.07% (47) | -2.56 | 39.4 | fail |

## nba prop:blocks (216 markets, 113 games)

Calibration 60 min before start (side0): 2-10c: priced 7.3, won 7.7% (n=26); 10-20c: priced 14.3, won 24.6% (n=57); 20-35c: priced 28.2, won 40.4% (n=57); 35-50c: priced 45.1, won 38.1% (n=42); 50-65c: priced 50.0, won 0.0% (n=12)

Calibration 10 min before start (side0): 2-10c: priced 7.5, won 9.1% (n=22); 10-20c: priced 13.9, won 18.8% (n=48); 20-35c: priced 27.8, won 42.1% (n=57); 35-50c: priced 44.8, won 26.5% (n=49); 50-65c: priced 54.1, won 30.0% (n=20)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 96 | 65 | -6.12% | 27.76% (50) | -42.95% (46) | -0.06 | 39.6 | fail |
| side0 (Over / named team) 30-70c | 60m | 80 | 57 | 4.59% | 29.18% (47) | -30.44% (33) | 0.23 | 41.2 | fail |
| side0 (Over / named team) 30-70c | 10m | 94 | 65 | -17.24% | -5.09% (56) | -35.15% (38) | -1.17 | 35.1 | fail |
| side1 (Under / other team) 30-70c | 360m | 96 | 65 | 8.09% | -18.69% (50) | 37.21% (46) | 0.14 | 60.4 | fail |
| side1 (Under / other team) 30-70c | 60m | 80 | 57 | 3.15% | -15.2% (47) | 29.29% (33) | 0.19 | 58.8 | fail |
| side1 (Under / other team) 30-70c | 10m | 94 | 65 | 13.37% | 1.12% (56) | 31.43% (38) | 1.14 | 64.9 | fail |
| buy cheap side 5-20c | 360m | 74 | 63 | 31.25% | 0.36% (54) | 114.66% (20) | 0.99 | 18.9 | fail |
| buy cheap side 5-20c | 60m | 81 | 69 | 29.07% | 3.6% (60) | 101.83% (21) | 0.92 | 19.8 | fail |
| buy cheap side 5-20c | 10m | 68 | 61 | 14.36% | -13.2% (53) | 111.75% (15) | 0.34 | 16.2 | fail |
| buy expensive side 80-95c | 360m | 74 | 63 | -9.03% | -6.43% (54) | -16.04% (20) | -1.76 | 81.1 | fail |
| buy expensive side 80-95c | 60m | 82 | 69 | -10.18% | -8.21% (61) | -15.92% (21) | -2.04 | 80.5 | fail |
| buy expensive side 80-95c | 10m | 70 | 61 | -7.41% | -2.35% (54) | -24.48% (16) | -1.27 | 82.9 | fail |
| buy side0 when 5-20c | 360m | 74 | 63 | 31.25% | 0.36% (54) | 114.66% (20) | 0.99 | 18.9 | fail |
| buy side0 when 5-20c | 60m | 81 | 69 | 29.07% | 3.6% (60) | 101.83% (21) | 0.92 | 19.8 | fail |
| buy side0 when 5-20c | 10m | 68 | 61 | 14.36% | -13.2% (53) | 111.75% (15) | 0.34 | 16.2 | fail |
| buy side1 when side0 5-20c | 360m | 74 | 63 | -9.03% | -6.43% (54) | -16.04% (20) | -1.76 | 81.1 | fail |
| buy side1 when side0 5-20c | 60m | 81 | 69 | -10.58% | -8.71% (60) | -15.92% (21) | -2.05 | 80.2 | fail |
| buy side1 when side0 5-20c | 10m | 68 | 61 | -6.48% | -2.81% (53) | -19.44% (15) | -1.13 | 83.8 | fail |

## tennis tennis_first_set_winner (215 markets, 215 games)

Calibration 60 min before start (side0): 20-35c: priced 28.6, won 20.0% (n=35); 35-50c: priced 43.2, won 51.0% (n=51); 50-65c: priced 57.2, won 62.3% (n=77); 65-80c: priced 71.6, won 86.8% (n=38)

Calibration 10 min before start (side0): 20-35c: priced 28.3, won 15.6% (n=32); 35-50c: priced 42.2, won 55.9% (n=59); 50-65c: priced 57.8, won 64.2% (n=67); 65-80c: priced 70.4, won 75.0% (n=40)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 162 | 162 | 5.04% | 3.15% (102) | 8.26% (60) | 0.66 | 56.2 | fail |
| side0 (Over / named team) 30-70c | 60m | 156 | 156 | 2.04% | -0.92% (98) | 7.04% (58) | 0.27 | 55.1 | fail |
| side0 (Over / named team) 30-70c | 10m | 155 | 155 | 9.58% | 9.67% (97) | 9.44% (58) | 1.23 | 58.7 | fail |
| side1 (Under / other team) 30-70c | 360m | 162 | 162 | -17.84% | -13.34% (102) | -25.5% (60) | -2.34 | 43.8 | fail |
| side1 (Under / other team) 30-70c | 60m | 156 | 156 | -14.75% | -9.64% (98) | -23.38% (58) | -1.87 | 44.9 | fail |
| side1 (Under / other team) 30-70c | 10m | 155 | 155 | -21.35% | -18.64% (97) | -25.89% (58) | -2.72 | 41.3 | fail |

## soccer prop:soccer_player_goals (185 markets, 35 games)

Calibration 60 min before start (side0): 20-35c: priced 24.0, won 0.0% (n=37); 35-50c: priced 49.5, won 0.0% (n=21)

Calibration 10 min before start (side0): 2-10c: priced 3.8, won 0.0% (n=46); 10-20c: priced 18.0, won 0.0% (n=33); 20-35c: priced 22.0, won 0.0% (n=10); 35-50c: priced 46.3, won 0.0% (n=20); 50-65c: priced 50.0, won 0.0% (n=45)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 10m | 65 | 15 | -100.0% | -100.0% (56) | -100.0% (9) | 0.0 | 0.0 | fail |
| side1 (Under / other team) 30-70c | 10m | 65 | 15 | 86.25% | 87.53% (56) | 78.24% (9) | 21.19 | 100.0 | fail |
| buy cheap side 5-20c | 10m | 47 | 18 | -100.0% | -100.0% (14) | -100.0% (33) | 0.0 | 0.0 | fail |
| buy expensive side 80-95c | 10m | 51 | 19 | 15.46% | 11.68% (14) | 16.9% (37) | 8.53 | 100.0 | fail |
| buy side0 when 5-20c | 10m | 47 | 18 | -100.0% | -100.0% (14) | -100.0% (33) | 0.0 | 0.0 | fail |
| buy side1 when side0 5-20c | 10m | 47 | 18 | 14.92% | 11.68% (14) | 16.3% (33) | 8.33 | 100.0 | fail |

## soccer prop:soccer_anytime_goalscorer (173 markets, 41 games)

Calibration 60 min before start (side0): 2-10c: priced 6.2, won 0.0% (n=22); 10-20c: priced 14.9, won 16.7% (n=30)

Calibration 10 min before start (side0): 2-10c: priced 4.9, won 4.9% (n=81); 10-20c: priced 14.3, won 5.9% (n=34); 20-35c: priced 27.2, won 33.3% (n=36); 50-65c: priced 50.8, won 36.4% (n=11)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 10m | 30 | 17 | -13.0% | -14.74% (26) | -1.7% (4) | -0.39 | 40.0 | fail |
| side1 (Under / other team) 30-70c | 10m | 30 | 17 | -0.57% | 2.52% (26) | -20.62% (4) | -0.31 | 60.0 | fail |
| buy cheap side 5-20c | 60m | 46 | 24 | -37.87% | -27.11% (32) | -62.46% (14) | -1.98 | 10.9 | fail |
| buy cheap side 5-20c | 10m | 67 | 27 | -67.46% | -42.63% (38) | -100.0% (29) | -6.44 | 4.5 | fail |
| buy expensive side 80-95c | 360m | 30 | 24 | -5.54% | 0.87% (18) | -15.16% (12) | -0.65 | 83.3 | fail |
| buy expensive side 80-95c | 60m | 46 | 24 | -0.73% | -3.06% (32) | 4.6% (14) | 0.39 | 89.1 | fail |
| buy expensive side 80-95c | 10m | 67 | 27 | 5.29% | 2.16% (38) | 9.39% (29) | 3.68 | 95.5 | fail |
| buy side0 when 5-20c | 60m | 46 | 24 | -37.87% | -27.11% (32) | -62.46% (14) | -1.98 | 10.9 | fail |
| buy side0 when 5-20c | 10m | 67 | 27 | -67.46% | -42.63% (38) | -100.0% (29) | -6.44 | 4.5 | fail |
| buy side1 when side0 5-20c | 60m | 46 | 24 | -0.73% | -3.06% (32) | 4.6% (14) | 0.39 | 89.1 | fail |
| buy side1 when side0 5-20c | 10m | 67 | 27 | 5.29% | 2.16% (38) | 9.39% (29) | 3.68 | 95.5 | fail |

## nfl prop:passing_touchdowns (162 markets, 59 games)

Calibration 60 min before start (side0): 2-10c: priced 6.0, won 13.5% (n=52); 10-20c: priced 13.6, won 17.2% (n=29); 20-35c: priced 26.7, won 42.9% (n=21); 35-50c: priced 40.0, won 58.5% (n=41); 50-65c: priced 59.3, won 76.9% (n=13)

Calibration 10 min before start (side0): 2-10c: priced 5.7, won 14.6% (n=41); 10-20c: priced 13.6, won 8.3% (n=36); 20-35c: priced 26.0, won 47.1% (n=17); 35-50c: priced 40.3, won 30.4% (n=23); 50-65c: priced 59.0, won 69.2% (n=13); 65-80c: priced 71.0, won 84.6% (n=26)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 42 | 33 | 45.92% | 27.98% (27) | 78.23% (15) | 2.56 | 71.4 | fail |
| side0 (Over / named team) 30-70c | 60m | 63 | 43 | 40.21% | 29.28% (35) | 53.88% (28) | 2.2 | 63.5 | fail |
| side0 (Over / named team) 30-70c | 10m | 53 | 39 | -1.73% | -9.26% (33) | 10.68% (20) | 0.57 | 54.7 | fail |
| side1 (Under / other team) 30-70c | 360m | 42 | 33 | -50.21% | -32.02% (27) | -82.96% (15) | -3.37 | 28.6 | fail |
| side1 (Under / other team) 30-70c | 60m | 63 | 43 | -37.48% | -24.55% (35) | -53.63% (28) | -2.31 | 36.5 | fail |
| side1 (Under / other team) 30-70c | 10m | 53 | 39 | -21.02% | -9.25% (33) | -40.43% (20) | -2.39 | 45.3 | fail |
| buy cheap side 5-20c | 360m | 62 | 42 | 60.71% | 40.75% (47) | 123.22% (15) | 1.08 | 17.7 | fail |
| buy cheap side 5-20c | 60m | 65 | 39 | 52.93% | 30.15% (49) | 122.7% (16) | 0.86 | 15.4 | fail |
| buy cheap side 5-20c | 10m | 63 | 42 | 28.41% | 17.85% (47) | 59.42% (16) | 0.48 | 12.7 | fail |
| buy expensive side 80-95c | 360m | 64 | 43 | -11.24% | -10.69% (49) | -13.06% (15) | -1.91 | 81.2 | fail |
| buy expensive side 80-95c | 60m | 66 | 40 | -8.79% | -7.84% (50) | -11.78% (16) | -1.65 | 83.3 | fail |
| buy expensive side 80-95c | 10m | 66 | 43 | -3.88% | -4.26% (49) | -2.78% (17) | -0.42 | 86.4 | fail |
| buy side0 when 5-20c | 360m | 62 | 42 | 60.71% | 40.75% (47) | 123.22% (15) | 1.08 | 17.7 | fail |
| buy side0 when 5-20c | 60m | 65 | 39 | 52.93% | 30.15% (49) | 122.7% (16) | 0.86 | 15.4 | fail |
| buy side0 when 5-20c | 10m | 61 | 41 | 32.62% | 23.09% (45) | 59.42% (16) | 0.53 | 13.1 | fail |
| buy side1 when side0 5-20c | 360m | 62 | 42 | -10.35% | -9.48% (47) | -13.06% (15) | -1.76 | 82.3 | fail |
| buy side1 when side0 5-20c | 60m | 65 | 39 | -7.39% | -5.96% (49) | -11.78% (16) | -1.32 | 84.6 | fail |
| buy side1 when side0 5-20c | 10m | 61 | 41 | -3.84% | -3.67% (45) | -4.32% (16) | -0.69 | 86.9 | fail |

## nfl second_half_team_totals (154 markets, 40 games)

Calibration 60 min before start (side0): 20-35c: priced 27.5, won 16.7% (n=12); 35-50c: priced 43.9, won 17.2% (n=87); 50-65c: priced 53.2, won 70.6% (n=34)

Calibration 10 min before start (side0): 20-35c: priced 28.6, won 10.0% (n=10); 35-50c: priced 43.4, won 14.1% (n=85); 50-65c: priced 53.1, won 75.0% (n=40)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 127 | 40 | -31.39% | -33.01% (67) | -29.59% (60) | -3.46 | 35.4 | fail |
| side0 (Over / named team) 30-70c | 60m | 124 | 38 | -38.52% | -43.68% (68) | -32.27% (56) | -3.47 | 32.3 | fail |
| side0 (Over / named team) 30-70c | 10m | 127 | 38 | -36.14% | -40.14% (67) | -31.67% (60) | -3.52 | 33.9 | fail |
| side1 (Under / other team) 30-70c | 360m | 127 | 40 | 9.26% | 13.08% (67) | 4.99% (60) | 1.33 | 64.6 | fail |
| side1 (Under / other team) 30-70c | 60m | 124 | 38 | 16.8% | 22.82% (68) | 9.48% (56) | 1.62 | 67.7 | fail |
| side1 (Under / other team) 30-70c | 10m | 127 | 38 | 13.28% | 18.71% (67) | 7.22% (60) | 1.53 | 66.1 | fail |

## all sports spreads (14306 markets, 2279 games)

Calibration 60 min before start (side0): 2-10c: priced 6.1, won 4.5% (n=2186); 10-20c: priced 14.9, won 10.6% (n=2860); 20-35c: priced 27.1, won 19.0% (n=3749); 35-50c: priced 42.5, won 29.1% (n=2819); 50-65c: priced 56.5, won 56.4% (n=1337); 65-80c: priced 71.4, won 72.6% (n=780); 80-90c: priced 83.6, won 85.6% (n=284); 90-98c: priced 92.7, won 91.0% (n=78)

Calibration 10 min before start (side0): 2-10c: priced 6.0, won 4.3% (n=2247); 10-20c: priced 14.8, won 10.9% (n=2825); 20-35c: priced 27.0, won 19.1% (n=3723); 35-50c: priced 42.4, won 29.5% (n=2817); 50-65c: priced 56.6, won 56.1% (n=1333); 65-80c: priced 71.5, won 72.8% (n=782); 80-90c: priced 83.7, won 84.9% (n=279); 90-98c: priced 92.6, won 90.5% (n=74)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 5830 | 1778 | -28.06% | -27.58% (4139) | -29.23% (1691) | -15.05 | 35.6 | fail |
| side0 (Over / named team) 30-70c | 60m | 5575 | 1722 | -24.65% | -26.54% (4155) | -19.13% (1420) | -12.32 | 37.2 | fail |
| side0 (Over / named team) 30-70c | 10m | 5525 | 1730 | -24.92% | -26.21% (4092) | -21.24% (1433) | -12.79 | 37.2 | fail |
| side1 (Under / other team) 30-70c | 360m | 5830 | 1778 | 9.93% | 9.49% (4139) | 11.0% (1691) | 7.93 | 64.4 | **PASS** |
| side1 (Under / other team) 30-70c | 60m | 5575 | 1722 | 8.38% | 9.88% (4155) | 3.97% (1420) | 5.93 | 62.8 | **PASS** |
| side1 (Under / other team) 30-70c | 10m | 5525 | 1730 | 8.52% | 9.67% (4092) | 5.26% (1433) | 6.27 | 62.8 | **PASS** |
| buy cheap side 5-20c | 360m | 3850 | 1370 | -28.12% | -23.95% (2652) | -37.36% (1198) | -6.43 | 10.2 | fail |
| buy cheap side 5-20c | 60m | 4631 | 1623 | -37.54% | -26.86% (2701) | -52.5% (1930) | -9.61 | 9.1 | fail |
| buy cheap side 5-20c | 10m | 4617 | 1648 | -36.48% | -25.52% (2703) | -51.96% (1914) | -9.92 | 9.2 | fail |
| buy expensive side 80-95c | 360m | 3963 | 1406 | 0.83% | 0.03% (2720) | 2.59% (1243) | 2.23 | 89.7 | fail |
| buy expensive side 80-95c | 60m | 4764 | 1652 | 2.09% | 0.35% (2786) | 4.54% (1978) | 3.9 | 90.8 | fail |
| buy expensive side 80-95c | 10m | 4754 | 1677 | 1.89% | 0.12% (2784) | 4.4% (1970) | 4.17 | 90.7 | fail |
| buy side0 when 5-20c | 360m | 3580 | 1334 | -30.51% | -27.69% (2417) | -36.37% (1163) | -6.31 | 9.7 | fail |
| buy side0 when 5-20c | 60m | 4303 | 1581 | -39.4% | -30.21% (2451) | -51.57% (1852) | -9.34 | 8.8 | fail |
| buy side0 when 5-20c | 10m | 4294 | 1608 | -38.15% | -28.33% (2444) | -51.12% (1850) | -9.7 | 8.9 | fail |
| buy side1 when side0 5-20c | 360m | 3580 | 1334 | 1.13% | 0.53% (2417) | 2.39% (1163) | 2.17 | 90.3 | fail |
| buy side1 when side0 5-20c | 60m | 4303 | 1581 | 2.17% | 0.7% (2451) | 4.11% (1852) | 3.5 | 91.2 | fail |
| buy side1 when side0 5-20c | 10m | 4294 | 1608 | 2.0% | 0.5% (2444) | 3.99% (1850) | 4.03 | 91.1 | fail |
| buy side0 when 80-95c | 360m | 289 | 122 | -3.38% | -5.62% (249) | 10.51% (40) | 0.6 | 84.1 | fail |
| buy side0 when 80-95c | 60m | 348 | 155 | -0.39% | -4.33% (261) | 11.44% (87) | 1.46 | 86.5 | fail |
| buy side0 when 80-95c | 10m | 340 | 150 | -1.16% | -4.3% (272) | 11.4% (68) | 1.76 | 85.9 | fail |
| buy side1 when side0 80-95c | 360m | 289 | 122 | -1.69% | 9.88% (249) | -73.7% (40) | -2.0 | 15.9 | fail |
| buy side1 when side0 80-95c | 60m | 348 | 155 | -15.56% | 4.99% (261) | -77.2% (87) | -2.96 | 13.5 | fail |
| buy side1 when side0 80-95c | 10m | 340 | 150 | -11.98% | 4.42% (272) | -77.58% (68) | -3.68 | 14.1 | fail |

## all sports totals (12961 markets, 2318 games)

Calibration 60 min before start (side0): 2-10c: priced 6.6, won 5.7% (n=808); 10-20c: priced 15.1, won 12.1% (n=1396); 20-35c: priced 26.6, won 21.0% (n=2377); 35-50c: priced 43.5, won 42.4% (n=1994); 50-65c: priced 55.6, won 56.6% (n=2286); 65-80c: priced 72.9, won 77.4% (n=2003); 80-90c: priced 84.3, won 86.6% (n=1169); 90-98c: priced 94.3, won 94.1% (n=706)

Calibration 10 min before start (side0): 2-10c: priced 6.5, won 5.5% (n=842); 10-20c: priced 15.2, won 12.7% (n=1387); 20-35c: priced 26.5, won 21.0% (n=2359); 35-50c: priced 43.3, won 43.3% (n=1985); 50-65c: priced 55.6, won 56.3% (n=2310); 65-80c: priced 73.0, won 76.9% (n=1976); 80-90c: priced 84.3, won 87.1% (n=1195); 90-98c: priced 94.2, won 93.9% (n=717)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 5813 | 1934 | -6.7% | -8.14% (3987) | -3.56% (1826) | -4.1 | 49.3 | fail |
| side0 (Over / named team) 30-70c | 60m | 5420 | 1907 | -6.13% | -7.81% (3878) | -1.91% (1542) | -2.89 | 49.5 | fail |
| side0 (Over / named team) 30-70c | 10m | 5391 | 1916 | -5.65% | -7.53% (3841) | -0.99% (1550) | -2.95 | 49.9 | fail |
| side1 (Under / other team) 30-70c | 360m | 5813 | 1934 | -4.61% | -3.21% (3987) | -7.65% (1826) | -1.7 | 50.7 | fail |
| side1 (Under / other team) 30-70c | 60m | 5420 | 1907 | -4.48% | -2.95% (3878) | -8.31% (1542) | -2.39 | 50.5 | fail |
| side1 (Under / other team) 30-70c | 10m | 5391 | 1916 | -5.23% | -3.63% (3841) | -9.2% (1550) | -2.68 | 50.1 | fail |
| buy cheap side 5-20c | 360m | 3215 | 1349 | -28.45% | -26.8% (2212) | -32.09% (1003) | -4.95 | 10.5 | fail |
| buy cheap side 5-20c | 60m | 3534 | 1546 | -26.78% | -20.53% (2236) | -37.55% (1298) | -5.08 | 10.9 | fail |
| buy cheap side 5-20c | 10m | 3552 | 1582 | -25.39% | -19.95% (2248) | -34.78% (1304) | -5.14 | 11.0 | fail |
| buy expensive side 80-95c | 360m | 3346 | 1380 | 0.7% | 0.98% (2306) | 0.08% (1040) | 0.0 | 89.2 | fail |
| buy expensive side 80-95c | 60m | 3670 | 1572 | 0.52% | -0.27% (2318) | 1.88% (1352) | -0.36 | 88.9 | fail |
| buy expensive side 80-95c | 10m | 3693 | 1604 | 0.54% | 0.02% (2335) | 1.44% (1358) | 0.12 | 88.9 | fail |
| buy side0 when 5-20c | 360m | 1850 | 950 | -32.13% | -30.77% (1328) | -35.59% (522) | -4.85 | 9.6 | fail |
| buy side0 when 5-20c | 60m | 2039 | 1100 | -30.56% | -24.21% (1335) | -42.59% (704) | -5.25 | 10.2 | fail |
| buy side0 when 5-20c | 10m | 2029 | 1121 | -28.79% | -23.57% (1328) | -38.68% (701) | -4.77 | 10.5 | fail |
| buy side1 when side0 5-20c | 360m | 1850 | 950 | 1.3% | 1.32% (1328) | 1.26% (522) | 1.09 | 90.4 | fail |
| buy side1 when side0 5-20c | 60m | 2039 | 1100 | 1.0% | 0.38% (1335) | 2.18% (704) | 0.94 | 89.8 | fail |
| buy side1 when side0 5-20c | 10m | 2029 | 1121 | 0.59% | 0.22% (1328) | 1.31% (701) | 0.2 | 89.5 | fail |
| buy side0 when 80-95c | 360m | 1429 | 933 | 0.21% | 0.77% (932) | -0.84% (497) | -0.95 | 88.3 | fail |
| buy side0 when 80-95c | 60m | 1558 | 1064 | 0.15% | -0.85% (937) | 1.66% (621) | -1.11 | 88.1 | fail |
| buy side0 when 80-95c | 10m | 1590 | 1073 | 0.48% | -0.12% (957) | 1.39% (633) | -0.42 | 88.4 | fail |
| buy side1 when side0 80-95c | 360m | 1429 | 933 | -24.36% | -23.45% (932) | -26.05% (497) | -2.28 | 11.7 | fail |
| buy side1 when side0 80-95c | 60m | 1558 | 1064 | -22.49% | -15.95% (937) | -32.36% (621) | -2.03 | 11.9 | fail |
| buy side1 when side0 80-95c | 10m | 1590 | 1073 | -22.21% | -17.07% (957) | -29.98% (633) | -2.53 | 11.6 | fail |

## all sports first_half_totals (1093 markets, 554 games)

Calibration 60 min before start (side0): 2-10c: priced 6.3, won 3.2% (n=93); 10-20c: priced 14.4, won 6.8% (n=234); 20-35c: priced 26.3, won 21.6% (n=194); 35-50c: priced 42.1, won 38.9% (n=185); 50-65c: priced 57.5, won 56.7% (n=120); 65-80c: priced 72.1, won 75.8% (n=194); 80-90c: priced 84.5, won 76.1% (n=46); 90-98c: priced 91.8, won 96.0% (n=25)

Calibration 10 min before start (side0): 2-10c: priced 6.4, won 2.9% (n=105); 10-20c: priced 14.2, won 7.1% (n=239); 20-35c: priced 26.3, won 22.5% (n=187); 35-50c: priced 42.1, won 41.8% (n=170); 50-65c: priced 57.5, won 54.3% (n=129); 65-80c: priced 72.1, won 75.0% (n=184); 80-90c: priced 84.7, won 83.6% (n=55); 90-98c: priced 91.8, won 90.9% (n=22)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 493 | 370 | -24.81% | -20.76% (337) | -33.54% (156) | -5.5 | 39.8 | fail |
| side0 (Over / named team) 30-70c | 60m | 418 | 316 | -8.3% | -7.3% (303) | -10.91% (115) | -1.83 | 48.1 | fail |
| side0 (Over / named team) 30-70c | 10m | 412 | 307 | -6.53% | -4.61% (305) | -12.01% (107) | -1.27 | 49.0 | fail |
| side1 (Under / other team) 30-70c | 360m | 493 | 370 | 6.22% | 3.95% (337) | 11.12% (156) | 1.61 | 60.2 | fail |
| side1 (Under / other team) 30-70c | 60m | 418 | 316 | -4.58% | -5.45% (303) | -2.29% (115) | -0.61 | 51.9 | fail |
| side1 (Under / other team) 30-70c | 10m | 412 | 307 | -4.17% | -6.51% (305) | 2.49% (107) | -0.64 | 51.0 | fail |
| buy cheap side 5-20c | 360m | 270 | 218 | -32.49% | -28.5% (159) | -38.21% (111) | -2.06 | 10.4 | fail |
| buy cheap side 5-20c | 60m | 370 | 300 | -49.28% | -45.11% (200) | -54.18% (170) | -4.42 | 7.6 | fail |
| buy cheap side 5-20c | 10m | 389 | 317 | -46.75% | -42.14% (212) | -52.29% (177) | -4.23 | 8.0 | fail |
| buy expensive side 80-95c | 360m | 279 | 225 | 0.65% | -1.53% (166) | 3.85% (113) | 0.15 | 89.2 | fail |
| buy expensive side 80-95c | 60m | 386 | 312 | 3.12% | 1.48% (214) | 5.17% (172) | 1.77 | 91.5 | fail |
| buy expensive side 80-95c | 10m | 407 | 327 | 2.94% | 1.75% (225) | 4.4% (182) | 1.75 | 91.4 | fail |
| buy side0 when 5-20c | 360m | 200 | 177 | -44.26% | -53.31% (102) | -34.85% (98) | -2.65 | 8.0 | fail |
| buy side0 when 5-20c | 60m | 302 | 259 | -56.77% | -60.14% (144) | -53.7% (158) | -4.91 | 6.3 | fail |
| buy side0 when 5-20c | 10m | 315 | 272 | -57.03% | -63.23% (152) | -51.25% (163) | -4.83 | 6.3 | fail |
| buy side1 when side0 5-20c | 360m | 200 | 177 | 3.29% | 3.37% (102) | 3.21% (98) | 1.25 | 92.0 | fail |
| buy side1 when side0 5-20c | 60m | 302 | 259 | 5.48% | 5.11% (144) | 5.81% (158) | 3.21 | 93.7 | **PASS** |
| buy side1 when side0 5-20c | 10m | 315 | 272 | 5.1% | 5.77% (152) | 4.47% (163) | 2.83 | 93.7 | **PASS** |
| buy side0 when 80-95c | 360m | 71 | 63 | -5.74% | -8.37% (58) | 5.97% (13) | -1.13 | 83.1 | fail |
| buy side0 when 80-95c | 60m | 71 | 63 | -6.91% | -9.14% (59) | 4.06% (12) | -1.22 | 83.1 | fail |
| buy side0 when 80-95c | 10m | 77 | 69 | -3.26% | -5.32% (63) | 6.03% (14) | -0.68 | 85.7 | fail |
| buy side1 when side0 80-95c | 360m | 71 | 63 | -0.28% | 13.91% (58) | -63.56% (13) | 0.06 | 16.9 | fail |
| buy side1 when side0 80-95c | 60m | 71 | 63 | -0.49% | 11.72% (59) | -60.53% (12) | -0.11 | 16.9 | fail |
| buy side1 when side0 80-95c | 10m | 77 | 69 | -6.79% | 6.01% (63) | -64.41% (14) | -0.23 | 14.3 | fail |

## all sports first_half_spreads (1058 markets, 243 games)

Calibration 60 min before start (side0): 2-10c: priced 6.6, won 8.7% (n=115); 10-20c: priced 14.5, won 11.9% (n=278); 20-35c: priced 26.9, won 23.3% (n=309); 35-50c: priced 42.3, won 33.2% (n=223); 50-65c: priced 55.3, won 59.6% (n=99); 65-80c: priced 69.7, won 80.0% (n=20)

Calibration 10 min before start (side0): 2-10c: priced 6.6, won 6.4% (n=125); 10-20c: priced 14.7, won 16.4% (n=220); 20-35c: priced 26.9, won 21.8% (n=326); 35-50c: priced 42.2, won 28.5% (n=260); 50-65c: priced 55.3, won 60.4% (n=101); 65-80c: priced 70.6, won 80.0% (n=20)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 411 | 171 | -20.12% | -27.32% (318) | 4.47% (93) | -2.06 | 38.2 | fail |
| side0 (Over / named team) 30-70c | 60m | 427 | 177 | -19.41% | -26.03% (320) | 0.37% (107) | -1.79 | 38.4 | fail |
| side0 (Over / named team) 30-70c | 10m | 466 | 176 | -24.77% | -27.28% (322) | -19.17% (144) | -2.45 | 35.6 | fail |
| side1 (Under / other team) 30-70c | 360m | 411 | 171 | 5.03% | 9.79% (318) | -11.25% (93) | 0.4 | 61.8 | fail |
| side1 (Under / other team) 30-70c | 60m | 427 | 177 | 3.65% | 8.76% (320) | -11.63% (107) | 0.06 | 61.6 | fail |
| side1 (Under / other team) 30-70c | 10m | 466 | 176 | 7.99% | 9.99% (322) | 3.53% (144) | 0.64 | 64.4 | fail |
| buy cheap side 5-20c | 360m | 352 | 150 | -14.36% | -1.69% (196) | -30.28% (156) | -0.04 | 12.2 | fail |
| buy cheap side 5-20c | 60m | 367 | 154 | -21.83% | -2.99% (200) | -44.39% (167) | -0.46 | 11.2 | fail |
| buy cheap side 5-20c | 10m | 319 | 157 | -8.97% | -0.44% (207) | -24.73% (112) | -0.33 | 13.2 | fail |
| buy expensive side 80-95c | 360m | 366 | 152 | -1.6% | -3.1% (205) | 0.31% (161) | -0.93 | 87.7 | fail |
| buy expensive side 80-95c | 60m | 374 | 155 | 0.06% | -2.36% (205) | 2.98% (169) | -0.46 | 88.8 | fail |
| buy expensive side 80-95c | 10m | 327 | 160 | -2.89% | -4.64% (212) | 0.34% (115) | -1.06 | 86.5 | fail |
| buy side0 when 5-20c | 360m | 351 | 150 | -14.12% | -1.69% (196) | -29.83% (155) | -0.04 | 12.3 | fail |
| buy side0 when 5-20c | 60m | 365 | 154 | -21.4% | -2.5% (199) | -44.06% (166) | -0.46 | 11.2 | fail |
| buy side0 when 5-20c | 10m | 319 | 157 | -8.97% | -0.44% (207) | -24.73% (112) | -0.33 | 13.2 | fail |
| buy side1 when side0 5-20c | 360m | 351 | 150 | -1.91% | -3.62% (196) | 0.26% (155) | -0.86 | 87.7 | fail |
| buy side1 when side0 5-20c | 60m | 365 | 154 | -0.14% | -3.08% (199) | 3.38% (166) | -0.43 | 88.8 | fail |
| buy side1 when side0 5-20c | 10m | 319 | 157 | -2.74% | -4.1% (207) | -0.24% (112) | -1.0 | 86.8 | fail |

## all sports team_totals (1057 markets, 240 games)

Calibration 60 min before start (side0): 10-20c: priced 15.4, won 17.8% (n=73); 20-35c: priced 28.6, won 17.0% (n=182); 35-50c: priced 42.8, won 39.0% (n=236); 50-65c: priced 56.7, won 55.5% (n=283); 65-80c: priced 71.9, won 79.2% (n=159); 80-90c: priced 84.0, won 83.6% (n=110); 90-98c: priced 93.3, won 100.0% (n=11)

Calibration 10 min before start (side0): 10-20c: priced 15.4, won 16.9% (n=71); 20-35c: priced 28.0, won 18.3% (n=191); 35-50c: priced 42.7, won 39.2% (n=237); 50-65c: priced 56.8, won 57.2% (n=250); 65-80c: priced 72.4, won 73.1% (n=182); 80-90c: priced 84.0, won 85.1% (n=114); 90-98c: priced 93.0, won 100.0% (n=11)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 651 | 233 | -11.39% | -14.15% (419) | -6.4% (232) | -2.17 | 47.2 | fail |
| side0 (Over / named team) 30-70c | 60m | 656 | 231 | -13.21% | -16.56% (415) | -7.46% (241) | -1.95 | 47.3 | fail |
| side0 (Over / named team) 30-70c | 10m | 617 | 225 | -10.97% | -13.37% (382) | -7.08% (235) | -1.63 | 48.1 | fail |
| side1 (Under / other team) 30-70c | 360m | 651 | 233 | -1.24% | 2.48% (419) | -7.96% (232) | -0.34 | 52.8 | fail |
| side1 (Under / other team) 30-70c | 60m | 656 | 231 | -1.87% | 2.8% (415) | -9.91% (241) | -1.08 | 52.7 | fail |
| side1 (Under / other team) 30-70c | 10m | 617 | 225 | -3.88% | -1.1% (382) | -8.4% (235) | -1.06 | 51.9 | fail |
| buy cheap side 5-20c | 360m | 182 | 96 | -22.41% | -16.93% (126) | -34.74% (56) | -2.4 | 14.3 | fail |
| buy cheap side 5-20c | 60m | 185 | 91 | -14.67% | -4.72% (127) | -36.44% (58) | -1.22 | 15.1 | fail |
| buy cheap side 5-20c | 10m | 185 | 94 | -21.25% | -5.62% (126) | -54.63% (59) | -2.02 | 14.1 | fail |
| buy expensive side 80-95c | 360m | 191 | 100 | -1.33% | -2.8% (133) | 2.03% (58) | -0.0 | 85.3 | fail |
| buy expensive side 80-95c | 60m | 194 | 92 | -3.31% | -4.34% (133) | -1.08% (61) | -0.6 | 83.5 | fail |
| buy expensive side 80-95c | 10m | 200 | 96 | -2.18% | -3.9% (132) | 1.14% (68) | 0.22 | 84.5 | fail |
| buy side0 when 5-20c | 360m | 77 | 58 | -14.66% | -8.71% (48) | -24.5% (29) | -1.33 | 15.6 | fail |
| buy side0 when 5-20c | 60m | 73 | 54 | 1.28% | 10.73% (47) | -15.79% (26) | -0.39 | 17.8 | fail |
| buy side0 when 5-20c | 10m | 71 | 52 | -3.97% | 14.76% (45) | -36.4% (26) | -0.61 | 16.9 | fail |
| buy side1 when side0 5-20c | 360m | 77 | 58 | -2.4% | -3.67% (48) | -0.31% (29) | 0.28 | 84.4 | fail |
| buy side1 when side0 5-20c | 60m | 73 | 54 | -4.94% | -6.6% (47) | -1.95% (26) | -0.47 | 82.2 | fail |
| buy side1 when side0 5-20c | 10m | 71 | 52 | -3.93% | -7.84% (45) | 2.83% (26) | -0.27 | 83.1 | fail |
| buy side0 when 80-95c | 360m | 112 | 73 | -1.01% | -2.6% (84) | 3.75% (28) | -1.01 | 85.7 | fail |
| buy side0 when 80-95c | 60m | 117 | 70 | -2.12% | -3.7% (84) | 1.91% (33) | -1.21 | 84.6 | fail |
| buy side0 when 80-95c | 10m | 122 | 76 | -0.55% | -2.7% (84) | 4.21% (38) | -0.58 | 86.1 | fail |
| buy side1 when side0 80-95c | 360m | 112 | 73 | -24.53% | -16.82% (84) | -47.68% (28) | -0.25 | 14.3 | fail |
| buy side1 when side0 80-95c | 60m | 117 | 70 | -16.69% | -7.15% (84) | -40.96% (33) | 0.21 | 15.4 | fail |
| buy side1 when side0 80-95c | 10m | 122 | 76 | -25.37% | -14.53% (84) | -49.32% (38) | -0.62 | 13.9 | fail |

## all sports first_half_team_totals (625 markets, 211 games)

Calibration 60 min before start (side0): 2-10c: priced 6.1, won 4.5% (n=22); 10-20c: priced 14.0, won 11.1% (n=45); 20-35c: priced 27.9, won 26.4% (n=125); 35-50c: priced 42.5, won 36.3% (n=201); 50-65c: priced 55.6, won 57.8% (n=154); 65-80c: priced 70.1, won 70.4% (n=71)

Calibration 10 min before start (side0): 2-10c: priced 6.1, won 4.3% (n=23); 10-20c: priced 14.3, won 10.9% (n=46); 20-35c: priced 28.1, won 26.2% (n=122); 35-50c: priced 42.8, won 37.9% (n=198); 50-65c: priced 55.9, won 55.0% (n=151); 65-80c: priced 69.5, won 71.4% (n=77)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 410 | 193 | -5.78% | -13.6% (280) | 11.05% (130) | -0.95 | 47.6 | fail |
| side0 (Over / named team) 30-70c | 60m | 445 | 206 | -7.92% | -13.86% (303) | 4.76% (142) | -1.74 | 47.2 | fail |
| side0 (Over / named team) 30-70c | 10m | 445 | 201 | -8.05% | -14.84% (304) | 6.6% (141) | -1.57 | 47.4 | fail |
| side1 (Under / other team) 30-70c | 360m | 410 | 193 | -2.59% | 2.19% (280) | -12.9% (130) | -0.06 | 52.4 | fail |
| side1 (Under / other team) 30-70c | 60m | 445 | 206 | -3.62% | 2.0% (303) | -15.62% (142) | -0.06 | 52.8 | fail |
| side1 (Under / other team) 30-70c | 10m | 445 | 201 | -2.73% | 2.35% (304) | -13.66% (141) | 0.08 | 52.6 | fail |
| buy cheap side 5-20c | 360m | 72 | 35 | -32.68% | -4.99% (35) | -58.88% (37) | -2.39 | 11.1 | fail |
| buy cheap side 5-20c | 60m | 67 | 30 | -31.47% | -18.52% (38) | -48.43% (29) | -2.51 | 10.4 | fail |
| buy cheap side 5-20c | 10m | 69 | 32 | -25.87% | -9.52% (40) | -48.43% (29) | -2.48 | 11.6 | fail |
| buy expensive side 80-95c | 360m | 78 | 38 | -1.52% | -4.43% (39) | 1.39% (39) | 0.26 | 87.2 | fail |
| buy expensive side 80-95c | 60m | 70 | 31 | 1.12% | 0.99% (40) | 1.31% (30) | 1.64 | 90.0 | fail |
| buy expensive side 80-95c | 10m | 71 | 33 | -0.15% | -1.49% (41) | 1.68% (30) | 1.47 | 88.7 | fail |
| buy side0 when 5-20c | 360m | 68 | 34 | -36.25% | -2.19% (34) | -70.3% (34) | -2.52 | 10.3 | fail |
| buy side0 when 5-20c | 60m | 61 | 28 | -33.11% | -14.0% (36) | -60.64% (25) | -2.51 | 9.8 | fail |
| buy side0 when 5-20c | 10m | 62 | 30 | -33.39% | -14.98% (37) | -60.64% (25) | -2.75 | 9.7 | fail |
| buy side1 when side0 5-20c | 360m | 68 | 34 | 0.82% | -4.42% (34) | 6.06% (34) | 1.03 | 89.7 | fail |
| buy side1 when side0 5-20c | 60m | 61 | 28 | 0.72% | -0.93% (36) | 3.1% (25) | 1.49 | 90.2 | fail |
| buy side1 when side0 5-20c | 10m | 62 | 30 | 1.31% | -0.16% (37) | 3.48% (25) | 1.81 | 90.3 | fail |

## all sports q1_spreads (461 markets, 162 games)

Calibration 60 min before start (side0): 2-10c: priced 5.8, won 2.1% (n=47); 10-20c: priced 14.0, won 6.1% (n=66); 20-35c: priced 27.4, won 27.2% (n=151); 35-50c: priced 40.8, won 31.5% (n=146); 50-65c: priced 54.4, won 31.0% (n=42)

Calibration 10 min before start (side0): 2-10c: priced 5.5, won 2.1% (n=48); 10-20c: priced 15.7, won 10.5% (n=38); 20-35c: priced 27.6, won 27.9% (n=165); 35-50c: priced 41.6, won 25.0% (n=156); 50-65c: priced 54.1, won 30.6% (n=49)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 222 | 123 | -31.08% | -41.13% (166) | -1.3% (56) | -3.82 | 30.6 | fail |
| side0 (Over / named team) 30-70c | 60m | 236 | 133 | -25.16% | -31.96% (183) | -1.69% (53) | -2.04 | 32.2 | fail |
| side0 (Over / named team) 30-70c | 10m | 260 | 138 | -33.6% | -32.22% (174) | -36.39% (86) | -3.27 | 28.5 | fail |
| side1 (Under / other team) 30-70c | 360m | 222 | 123 | 17.89% | 24.87% (166) | -2.78% (56) | 2.97 | 69.4 | fail |
| side1 (Under / other team) 30-70c | 60m | 236 | 133 | 12.62% | 18.01% (183) | -5.98% (53) | 1.28 | 67.8 | fail |
| side1 (Under / other team) 30-70c | 10m | 260 | 138 | 20.05% | 19.41% (174) | 21.34% (86) | 2.73 | 71.5 | **PASS** |
| buy cheap side 5-20c | 360m | 95 | 40 | -42.22% | -9.52% (34) | -60.44% (61) | 0.1 | 8.4 | fail |
| buy cheap side 5-20c | 60m | 95 | 37 | -62.61% | -43.07% (33) | -73.01% (62) | -2.56 | 5.3 | fail |
| buy cheap side 5-20c | 10m | 66 | 35 | -43.83% | -48.13% (36) | -38.66% (30) | -0.87 | 7.6 | fail |
| buy expensive side 80-95c | 360m | 99 | 42 | 1.22% | -5.88% (37) | 5.46% (62) | -0.87 | 90.9 | fail |
| buy expensive side 80-95c | 60m | 98 | 39 | 6.34% | 3.02% (36) | 8.27% (62) | 1.63 | 94.9 | fail |
| buy expensive side 80-95c | 10m | 67 | 35 | 3.59% | 2.7% (36) | 4.62% (31) | 0.89 | 92.5 | fail |
| buy side0 when 5-20c | 360m | 95 | 40 | -42.22% | -9.52% (34) | -60.44% (61) | 0.1 | 8.4 | fail |
| buy side0 when 5-20c | 60m | 94 | 36 | -62.21% | -43.07% (33) | -72.57% (61) | -2.44 | 5.3 | fail |
| buy side0 when 5-20c | 10m | 66 | 35 | -43.83% | -48.13% (36) | -38.66% (30) | -0.87 | 7.6 | fail |
| buy side1 when side0 5-20c | 360m | 95 | 40 | 1.64% | -4.74% (34) | 5.19% (61) | -0.88 | 91.6 | fail |
| buy side1 when side0 5-20c | 60m | 94 | 36 | 5.72% | 1.31% (33) | 8.1% (61) | 1.13 | 94.7 | fail |
| buy side1 when side0 5-20c | 10m | 66 | 35 | 3.31% | 2.7% (36) | 4.04% (30) | 0.85 | 92.4 | fail |

## all sports q3_spreads (453 markets, 166 games)

Calibration 60 min before start (side0): 2-10c: priced 5.5, won 2.3% (n=43); 10-20c: priced 13.9, won 8.1% (n=74); 20-35c: priced 27.6, won 27.5% (n=160); 35-50c: priced 41.5, won 29.0% (n=124); 50-65c: priced 53.7, won 32.6% (n=43)

Calibration 10 min before start (side0): 2-10c: priced 5.3, won 2.4% (n=42); 10-20c: priced 15.1, won 10.3% (n=39); 20-35c: priced 27.7, won 25.1% (n=167); 35-50c: priced 42.0, won 27.3% (n=154); 50-65c: priced 52.2, won 29.3% (n=41)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 220 | 123 | -27.79% | -38.29% (162) | 1.52% (58) | -1.96 | 31.4 | fail |
| side0 (Over / named team) 30-70c | 60m | 221 | 133 | -27.55% | -35.01% (162) | -7.08% (59) | -1.5 | 31.2 | fail |
| side0 (Over / named team) 30-70c | 10m | 258 | 138 | -33.01% | -33.14% (167) | -32.77% (91) | -2.27 | 28.7 | fail |
| side1 (Under / other team) 30-70c | 360m | 220 | 123 | 16.08% | 24.61% (162) | -7.72% (58) | 1.1 | 68.6 | fail |
| side1 (Under / other team) 30-70c | 60m | 221 | 133 | 15.37% | 20.47% (162) | 1.38% (59) | 0.95 | 68.8 | fail |
| side1 (Under / other team) 30-70c | 10m | 258 | 138 | 19.43% | 19.4% (167) | 19.49% (91) | 1.67 | 71.3 | fail |
| buy cheap side 5-20c | 360m | 102 | 44 | -54.57% | -39.37% (39) | -63.98% (63) | -2.16 | 7.8 | fail |
| buy cheap side 5-20c | 60m | 101 | 37 | -65.66% | -50.86% (36) | -73.86% (65) | -3.37 | 5.9 | fail |
| buy cheap side 5-20c | 10m | 62 | 35 | -64.16% | -68.22% (31) | -60.1% (31) | -4.12 | 6.5 | fail |
| buy expensive side 80-95c | 360m | 105 | 45 | 3.33% | 2.23% (40) | 4.0% (65) | 0.79 | 92.4 | fail |
| buy expensive side 80-95c | 60m | 102 | 38 | 4.93% | 1.58% (37) | 6.83% (65) | 1.44 | 94.1 | fail |
| buy expensive side 80-95c | 10m | 64 | 35 | 4.82% | 4.8% (32) | 4.83% (32) | 1.66 | 93.8 | fail |
| buy side0 when 5-20c | 360m | 102 | 44 | -54.57% | -39.37% (39) | -63.98% (63) | -2.16 | 7.8 | fail |
| buy side0 when 5-20c | 60m | 101 | 37 | -65.66% | -50.86% (36) | -73.86% (65) | -3.37 | 5.9 | fail |
| buy side0 when 5-20c | 10m | 62 | 35 | -64.16% | -68.22% (31) | -60.1% (31) | -4.12 | 6.5 | fail |
| buy side1 when side0 5-20c | 360m | 102 | 44 | 2.78% | 1.73% (39) | 3.44% (63) | 0.66 | 92.2 | fail |
| buy side1 when side0 5-20c | 60m | 101 | 37 | 4.76% | 1.02% (36) | 6.83% (65) | 1.29 | 94.1 | fail |
| buy side1 when side0 5-20c | 10m | 62 | 35 | 4.27% | 4.25% (31) | 4.28% (31) | 1.57 | 93.5 | fail |

## all sports q1_totals (421 markets, 202 games)

Calibration 60 min before start (side0): 2-10c: priced 7.6, won 11.1% (n=27); 10-20c: priced 14.9, won 13.3% (n=45); 20-35c: priced 26.5, won 29.5% (n=78); 35-50c: priced 43.1, won 41.4% (n=70); 50-65c: priced 56.0, won 55.2% (n=67); 65-80c: priced 72.2, won 79.4% (n=63); 80-90c: priced 84.4, won 87.5% (n=40); 90-98c: priced 92.4, won 89.7% (n=29)

Calibration 10 min before start (side0): 2-10c: priced 7.5, won 13.8% (n=29); 10-20c: priced 14.5, won 10.0% (n=50); 20-35c: priced 26.2, won 32.4% (n=71); 35-50c: priced 43.0, won 40.6% (n=69); 50-65c: priced 56.2, won 58.1% (n=74); 65-80c: priced 73.2, won 77.6% (n=58); 80-90c: priced 85.1, won 90.5% (n=42); 90-98c: priced 92.4, won 89.3% (n=28)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 185 | 132 | -3.72% | -17.36% (124) | 24.02% (61) | -0.77 | 50.3 | fail |
| side0 (Over / named team) 30-70c | 60m | 176 | 129 | -8.18% | -19.7% (118) | 15.27% (58) | -1.58 | 48.3 | fail |
| side0 (Over / named team) 30-70c | 10m | 176 | 131 | -2.25% | -13.4% (123) | 23.62% (53) | -1.26 | 50.6 | fail |
| side1 (Under / other team) 30-70c | 360m | 185 | 132 | -4.82% | 7.7% (124) | -30.28% (61) | -0.38 | 49.7 | fail |
| side1 (Under / other team) 30-70c | 60m | 176 | 129 | -2.75% | 10.17% (118) | -29.02% (58) | 0.13 | 51.7 | fail |
| side1 (Under / other team) 30-70c | 10m | 176 | 131 | -4.59% | 6.36% (123) | -30.0% (53) | 0.32 | 49.4 | fail |
| buy cheap side 5-20c | 360m | 131 | 108 | -12.43% | 12.88% (85) | -59.19% (46) | -0.25 | 12.2 | fail |
| buy cheap side 5-20c | 60m | 138 | 111 | -11.66% | 21.14% (93) | -79.45% (45) | -0.74 | 11.6 | fail |
| buy cheap side 5-20c | 10m | 145 | 112 | -15.03% | 17.97% (95) | -77.74% (50) | -0.61 | 11.0 | fail |
| buy expensive side 80-95c | 360m | 136 | 111 | -1.33% | -4.63% (88) | 4.71% (48) | -0.69 | 88.2 | fail |
| buy expensive side 80-95c | 60m | 142 | 112 | -1.55% | -4.58% (95) | 4.57% (47) | -0.33 | 88.0 | fail |
| buy expensive side 80-95c | 10m | 149 | 115 | -0.13% | -4.25% (97) | 7.55% (52) | -0.06 | 89.3 | fail |
| buy side0 when 5-20c | 360m | 72 | 67 | -6.7% | 5.23% (46) | -27.81% (26) | 0.01 | 13.9 | fail |
| buy side0 when 5-20c | 60m | 72 | 68 | -9.44% | 16.57% (48) | -61.48% (24) | -0.13 | 12.5 | fail |
| buy side0 when 5-20c | 10m | 78 | 72 | -17.0% | 7.21% (50) | -60.24% (28) | -0.34 | 11.5 | fail |
| buy side1 when side0 5-20c | 360m | 72 | 67 | -4.28% | -5.92% (46) | -1.38% (26) | -1.12 | 86.1 | fail |
| buy side1 when side0 5-20c | 60m | 72 | 68 | -2.34% | -4.97% (48) | 2.92% (24) | -0.69 | 87.5 | fail |
| buy side1 when side0 5-20c | 10m | 78 | 72 | -1.34% | -4.56% (50) | 4.41% (28) | -0.55 | 88.5 | fail |
| buy side0 when 80-95c | 360m | 60 | 55 | 0.66% | -5.14% (39) | 11.42% (21) | 0.15 | 90.0 | fail |
| buy side0 when 80-95c | 60m | 69 | 63 | -1.07% | -4.75% (46) | 6.3% (23) | 0.1 | 88.4 | fail |
| buy side0 when 80-95c | 10m | 69 | 62 | 0.6% | -5.06% (45) | 11.22% (24) | 0.53 | 89.9 | fail |
| buy side1 when side0 80-95c | 360m | 60 | 55 | -20.77% | 21.9% (39) | -100.0% (21) | -0.62 | 10.0 | fail |
| buy side1 when side0 80-95c | 60m | 69 | 63 | -11.27% | 23.28% (46) | -80.37% (23) | -0.84 | 11.6 | fail |
| buy side1 when side0 80-95c | 10m | 69 | 62 | -15.27% | 29.92% (45) | -100.0% (24) | -0.89 | 10.1 | fail |

## all sports q2_spreads (383 markets, 137 games)

Calibration 60 min before start (side0): 2-10c: priced 6.5, won 11.5% (n=26); 10-20c: priced 14.7, won 7.0% (n=57); 20-35c: priced 28.2, won 19.4% (n=129); 35-50c: priced 41.6, won 31.6% (n=117); 50-65c: priced 53.6, won 45.7% (n=46)

Calibration 10 min before start (side0): 2-10c: priced 6.4, won 11.5% (n=26); 10-20c: priced 14.8, won 7.7% (n=26); 20-35c: priced 27.7, won 17.6% (n=131); 35-50c: priced 42.5, won 28.6% (n=147); 50-65c: priced 53.3, won 43.5% (n=46)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 209 | 117 | -31.82% | -36.95% (163) | -13.67% (46) | -3.04 | 31.6 | fail |
| side0 (Over / named team) 30-70c | 60m | 220 | 121 | -30.72% | -37.14% (172) | -7.69% (48) | -2.6 | 32.3 | fail |
| side0 (Over / named team) 30-70c | 10m | 239 | 130 | -35.07% | -34.28% (168) | -36.94% (71) | -3.46 | 30.5 | fail |
| side1 (Under / other team) 30-70c | 360m | 209 | 117 | 16.6% | 20.39% (163) | 3.19% (46) | 1.81 | 68.4 | fail |
| side1 (Under / other team) 30-70c | 60m | 220 | 121 | 11.2% | 15.15% (172) | -2.98% (48) | 1.02 | 67.7 | fail |
| side1 (Under / other team) 30-70c | 10m | 239 | 130 | 15.92% | 14.2% (168) | 19.98% (71) | 1.56 | 69.5 | fail |
| buy cheap side 5-20c | 360m | 72 | 30 | -30.85% | -10.45% (22) | -39.83% (50) | -0.87 | 8.3 | fail |
| buy cheap side 5-20c | 60m | 76 | 33 | -23.0% | -29.1% (26) | -19.82% (50) | -1.02 | 9.2 | fail |
| buy cheap side 5-20c | 10m | 45 | 26 | 1.83% | -20.63% (23) | 25.3% (22) | -0.0 | 11.1 | fail |
| buy expensive side 80-95c | 360m | 73 | 30 | 1.68% | -2.45% (23) | 3.57% (50) | 0.28 | 90.4 | fail |
| buy expensive side 80-95c | 60m | 77 | 33 | 1.14% | -1.36% (27) | 2.49% (50) | 0.43 | 89.6 | fail |
| buy expensive side 80-95c | 10m | 48 | 28 | -2.1% | -1.2% (25) | -3.08% (23) | -0.58 | 87.5 | fail |
| buy side0 when 5-20c | 360m | 72 | 30 | -30.85% | -10.45% (22) | -39.83% (50) | -0.87 | 8.3 | fail |
| buy side0 when 5-20c | 60m | 76 | 33 | -23.0% | -29.1% (26) | -19.82% (50) | -1.02 | 9.2 | fail |
| buy side0 when 5-20c | 10m | 45 | 26 | 1.83% | -20.63% (23) | 25.3% (22) | -0.0 | 11.1 | fail |
| buy side1 when side0 5-20c | 360m | 72 | 30 | 3.09% | 1.99% (22) | 3.57% (50) | 0.53 | 91.7 | fail |
| buy side1 when side0 5-20c | 60m | 76 | 33 | 2.47% | 2.44% (26) | 2.49% (50) | 0.68 | 90.8 | fail |
| buy side1 when side0 5-20c | 10m | 45 | 26 | -0.99% | 2.09% (23) | -4.21% (22) | -0.22 | 88.9 | fail |

## all sports q4_spreads (381 markets, 133 games)

Calibration 60 min before start (side0): 2-10c: priced 7.3, won 10.7% (n=28); 10-20c: priced 14.3, won 13.5% (n=74); 20-35c: priced 28.2, won 28.5% (n=130); 35-50c: priced 40.9, won 26.2% (n=107); 50-65c: priced 53.3, won 32.4% (n=37)

Calibration 10 min before start (side0): 2-10c: priced 6.8, won 13.8% (n=29); 10-20c: priced 15.0, won 13.2% (n=38); 20-35c: priced 28.5, won 27.5% (n=131); 35-50c: priced 41.5, won 23.8% (n=143); 50-65c: priced 53.3, won 33.3% (n=39)

| Idea | Entry | Bets | Games | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| side0 (Over / named team) 30-70c | 360m | 211 | 104 | -43.48% | -40.41% (132) | -48.61% (79) | -4.45 | 24.6 | fail |
| side0 (Over / named team) 30-70c | 60m | 194 | 111 | -31.57% | -35.22% (140) | -22.11% (54) | -4.03 | 28.9 | fail |
| side0 (Over / named team) 30-70c | 10m | 241 | 123 | -35.79% | -30.24% (150) | -44.92% (91) | -4.07 | 27.0 | fail |
| side1 (Under / other team) 30-70c | 360m | 211 | 104 | 25.56% | 22.82% (132) | 30.13% (79) | 3.38 | 75.4 | **PASS** |
| side1 (Under / other team) 30-70c | 60m | 194 | 111 | 17.3% | 18.85% (140) | 13.29% (54) | 3.06 | 71.1 | fail |
| side1 (Under / other team) 30-70c | 10m | 241 | 123 | 21.31% | 15.43% (150) | 31.0% (91) | 3.3 | 73.0 | **PASS** |
| buy cheap side 5-20c | 360m | 73 | 32 | 45.47% | 35.5% (32) | 53.25% (41) | 0.57 | 16.4 | fail |
| buy cheap side 5-20c | 60m | 99 | 34 | -13.56% | 4.58% (35) | -23.48% (64) | -0.79 | 12.1 | fail |
| buy cheap side 5-20c | 10m | 60 | 29 | 1.19% | 25.21% (30) | -22.82% (30) | -0.57 | 13.3 | fail |
| buy expensive side 80-95c | 360m | 75 | 33 | -5.34% | -9.04% (32) | -2.59% (43) | -0.62 | 84.0 | fail |
| buy expensive side 80-95c | 60m | 101 | 34 | -0.73% | -4.58% (35) | 1.31% (66) | -0.14 | 88.1 | fail |
| buy expensive side 80-95c | 10m | 62 | 29 | -3.95% | -6.44% (31) | -1.47% (31) | -0.32 | 85.5 | fail |
| buy side0 when 5-20c | 360m | 73 | 32 | 45.47% | 35.5% (32) | 53.25% (41) | 0.57 | 16.4 | fail |
| buy side0 when 5-20c | 60m | 99 | 34 | -13.56% | 4.58% (35) | -23.48% (64) | -0.79 | 12.1 | fail |
| buy side0 when 5-20c | 10m | 60 | 29 | 1.19% | 25.21% (30) | -22.82% (30) | -0.57 | 13.3 | fail |
| buy side1 when side0 5-20c | 360m | 73 | 32 | -6.08% | -9.04% (32) | -3.78% (41) | -0.75 | 83.6 | fail |
| buy side1 when side0 5-20c | 60m | 99 | 34 | -1.19% | -4.58% (35) | 0.66% (64) | -0.17 | 87.9 | fail |
| buy side1 when side0 5-20c | 10m | 60 | 29 | -2.78% | -7.38% (30) | 1.82% (30) | -0.07 | 86.7 | fail |

## PASS list with 3c slippage instead of 1c

- ALL player props / side0 (Over / named team) 30-70c / 360m: 38.6% (t 10.71, n 3489) -> at +3c: 32.42% train 33.89% test 29.29% t 9.32
- ALL player props / side0 (Over / named team) 30-70c / 60m: 37.96% (t 10.12, n 3889) -> at +3c: 31.74% train 32.63% test 29.81% t 8.64
- ALL player props / buy cheap side 5-20c / 360m: 28.03% (t 3.54, n 3942) -> at +3c: 9.75% train 6.53% test 17.48% t 0.74
- ALL player props / buy cheap side 5-20c / 60m: 32.9% (t 4.09, n 4130) -> at +3c: 13.99% train 11.33% test 20.65% t 1.11
- ALL player props / buy side0 when 5-20c / 360m: 27.9% (t 3.52, n 3922) -> at +3c: 9.62% train 6.44% test 17.24% t 0.73
- ALL player props / buy side0 when 5-20c / 60m: 33.49% (t 4.2, n 4106) -> at +3c: 14.5% train 12.06% test 20.61% t 1.25
- ncaa-basketball spreads / side1 (Under / other team) 30-70c / 360m: 17.76% (t 7.97, n 2836) -> at +3c: 13.86% train 16.75% test 7.65% t 6.32
- ncaa-basketball spreads / side1 (Under / other team) 30-70c / 60m: 16.55% (t 7.29, n 2692) -> at +3c: 12.65% train 16.54% test 2.29% t 5.68
- ncaa-basketball spreads / side1 (Under / other team) 30-70c / 10m: 16.65% (t 7.39, n 2653) -> at +3c: 12.74% train 16.61% test 2.89% t 5.79
- soccer soccer_exact_score / buy expensive side 80-95c / 360m: 3.43% (t 3.49, n 1058) -> at +3c: 1.35% train 1.41% test 1.23% t 1.02
- soccer soccer_exact_score / buy expensive side 80-95c / 60m: 3.99% (t 3.81, n 1118) -> at +3c: 1.89% train 2.28% test 1.02% t 1.3
- soccer soccer_exact_score / buy side1 when side0 5-20c / 360m: 3.29% (t 3.33, n 1050) -> at +3c: 1.22% train 1.23% test 1.18% t 0.86
- soccer soccer_exact_score / buy side1 when side0 5-20c / 60m: 3.77% (t 3.7, n 1104) -> at +3c: 1.67% train 1.99% test 0.97% t 1.19
- nba prop:points / side0 (Over / named team) 30-70c / 360m: 46.74% (t 8.02, n 495) -> at +3c: 40.24% train 43.2% test 34.57% t 7.25
- nba prop:points / side0 (Over / named team) 30-70c / 60m: 30.34% (t 6.18, n 622) -> at +3c: 24.6% train 27.23% test 19.51% t 5.35
- nba prop:points / side0 (Over / named team) 30-70c / 10m: 14.09% (t 4.05, n 753) -> at +3c: 9.45% train 8.98% test 10.28% t 3.02
- nba prop:rebounds / side0 (Over / named team) 30-70c / 360m: 50.61% (t 10.11, n 536) -> at +3c: 44.03% train 48.54% test 36.0% t 9.29
- nba prop:rebounds / side0 (Over / named team) 30-70c / 60m: 39.57% (t 7.29, n 659) -> at +3c: 33.46% train 36.72% test 27.29% t 6.45
- nba prop:rebounds / side0 (Over / named team) 30-70c / 10m: 19.58% (t 4.36, n 749) -> at +3c: 14.69% train 20.55% test 5.26% t 3.48
- nba prop:threes / side0 (Over / named team) 30-70c / 360m: 62.18% (t 9.7, n 324) -> at +3c: 54.64% train 55.14% test 53.55% t 9.02
- nba prop:threes / side0 (Over / named team) 30-70c / 60m: 53.72% (t 8.12, n 378) -> at +3c: 46.52% train 47.18% test 45.03% t 7.43
- nba prop:threes / side0 (Over / named team) 30-70c / 10m: 24.99% (t 4.82, n 488) -> at +3c: 19.58% train 24.57% test 10.89% t 4.1
- nba prop:threes / buy cheap side 5-20c / 60m: 38.68% (t 2.69, n 543) -> at +3c: 17.8% train 6.43% test 44.32% t 1.65
- nba prop:threes / buy side0 when 5-20c / 60m: 38.68% (t 2.69, n 543) -> at +3c: 17.8% train 6.43% test 44.32% t 1.65
- soccer soccer_team_totals / buy expensive side 80-95c / 60m: 6.24% (t 5.95, n 534) -> at +3c: 4.01% train 3.9% test 4.22% t 4.2
- soccer soccer_team_totals / buy expensive side 80-95c / 10m: 7.58% (t 7.1, n 573) -> at +3c: 5.32% train 5.43% test 5.14% t 5.2
- soccer soccer_team_totals / buy side1 when side0 5-20c / 60m: 6.97% (t 5.94, n 443) -> at +3c: 4.74% train 5.38% test 3.55% t 4.28
- soccer soccer_team_totals / buy side1 when side0 5-20c / 10m: 8.4% (t 8.16, n 487) -> at +3c: 6.13% train 6.49% test 5.55% t 6.18
- nfl prop:receiving_yards / side0 (Over / named team) 30-70c / 360m: 32.02% (t 6.32, n 555) -> at +3c: 26.26% train 22.73% test 32.33% t 5.46
- nfl prop:receiving_yards / side0 (Over / named team) 30-70c / 60m: 50.66% (t 8.43, n 502) -> at +3c: 43.75% train 35.45% test 59.94% t 7.72
- nfl prop:receiving_yards / side0 (Over / named team) 30-70c / 10m: 15.21% (t 3.77, n 724) -> at +3c: 10.43% train 13.18% test 6.16% t 2.79
- nfl prop:receiving_yards / buy cheap side 5-20c / 360m: 62.07% (t 3.96, n 445) -> at +3c: 42.18% train 42.4% test 41.82% t 3.34
- nfl prop:receiving_yards / buy cheap side 5-20c / 60m: 68.56% (t 4.35, n 492) -> at +3c: 47.82% train 42.5% test 57.3% t 3.71
- nfl prop:receiving_yards / buy cheap side 5-20c / 10m: 47.03% (t 2.52, n 316) -> at +3c: 27.61% train 26.86% test 30.18% t 1.89
- nfl prop:receiving_yards / buy side0 when 5-20c / 360m: 62.8% (t 3.98, n 443) -> at +3c: 42.82% train 42.4% test 43.56% t 3.37
- nfl prop:receiving_yards / buy side0 when 5-20c / 60m: 70.29% (t 4.45, n 487) -> at +3c: 49.34% train 44.79% test 57.3% t 3.81
- nfl prop:receiving_yards / buy side0 when 5-20c / 10m: 50.84% (t 2.68, n 308) -> at +3c: 30.93% train 29.51% test 35.84% t 2.07
- soccer spreads / buy expensive side 80-95c / 60m: 5.43% (t 4.53, n 674) -> at +3c: 3.27% train 2.93% test 3.97% t 2.6
- soccer spreads / buy expensive side 80-95c / 10m: 5.6% (t 5.37, n 688) -> at +3c: 3.44% train 3.54% test 3.24% t 3.29
- soccer spreads / buy side1 when side0 5-20c / 60m: 5.53% (t 4.79, n 663) -> at +3c: 3.38% train 2.92% test 4.31% t 2.8
- soccer spreads / buy side1 when side0 5-20c / 10m: 5.93% (t 6.2, n 679) -> at +3c: 3.77% train 3.88% test 3.56% t 4.0
- nba prop:assists / side0 (Over / named team) 30-70c / 360m: 55.77% (t 8.44, n 360) -> at +3c: 48.76% train 48.92% test 48.42% t 7.78
- nba prop:assists / side0 (Over / named team) 30-70c / 60m: 54.65% (t 8.89, n 397) -> at +3c: 47.68% train 50.75% test 40.5% t 8.18
- nba prop:assists / side0 (Over / named team) 30-70c / 10m: 29.51% (t 5.5, n 480) -> at +3c: 24.09% train 25.5% test 21.13% t 4.78
- nfl prop:receptions / side0 (Over / named team) 30-70c / 360m: 42.05% (t 6.19, n 350) -> at +3c: 35.7% train 27.41% test 54.26% t 5.59
- nfl prop:receptions / side0 (Over / named team) 30-70c / 60m: 35.11% (t 5.56, n 454) -> at +3c: 29.12% train 23.6% test 39.88% t 4.87
- nfl prop:receptions / side0 (Over / named team) 30-70c / 10m: 10.4% (t 2.28, n 513) -> at +3c: 5.95% train 2.99% test 11.38% t 1.43
- nfl prop:receptions / buy cheap side 5-20c / 360m: 46.84% (t 2.99, n 273) -> at +3c: 29.26% train 21.41% test 41.26% t 2.26
- nfl prop:receptions / buy cheap side 5-20c / 60m: 41.65% (t 2.63, n 292) -> at +3c: 23.32% train 23.8% test 22.55% t 1.83
- nfl prop:receptions / buy side0 when 5-20c / 360m: 46.22% (t 2.99, n 271) -> at +3c: 28.66% train 20.31% test 41.26% t 2.26
- nfl prop:receptions / buy side0 when 5-20c / 60m: 42.13% (t 2.65, n 291) -> at +3c: 23.74% train 23.8% test 23.65% t 1.86
- nfl prop:rushing_yards / side0 (Over / named team) 30-70c / 360m: 28.37% (t 3.31, n 227) -> at +3c: 22.93% train 20.11% test 29.54% t 2.89
- nfl prop:rushing_yards / side0 (Over / named team) 30-70c / 60m: 42.22% (t 4.1, n 206) -> at +3c: 36.02% train 34.77% test 38.57% t 3.69
- nfl prop:rushing_yards / side0 (Over / named team) 30-70c / 10m: 26.26% (t 4.19, n 314) -> at +3c: 20.99% train 28.05% test 7.71% t 3.65
- nfl prop:rushing_yards / buy cheap side 5-20c / 360m: 61.92% (t 2.22, n 190) -> at +3c: 42.31% train 45.5% test 37.51% t 1.82
- nfl prop:rushing_yards / buy cheap side 5-20c / 60m: 76.56% (t 2.92, n 221) -> at +3c: 55.14% train 59.33% test 48.54% t 2.42
- nfl prop:rushing_yards / buy side0 when 5-20c / 360m: 61.92% (t 2.22, n 190) -> at +3c: 42.31% train 45.5% test 37.51% t 1.82
- nfl prop:rushing_yards / buy side0 when 5-20c / 60m: 77.36% (t 2.92, n 220) -> at +3c: 55.84% train 60.52% test 48.54% t 2.42
- soccer first_half_totals / side1 (Under / other team) 30-70c / 360m: 14.66% (t 3.0, n 240) -> at +3c: 10.86% train 14.28% test 4.15% t 2.39
- soccer first_half_totals / buy side1 when side0 5-20c / 60m: 5.88% (t 2.77, n 226) -> at +3c: 3.66% train 3.26% test 4.34% t 1.7
- soccer first_half_totals / buy side1 when side0 5-20c / 10m: 5.13% (t 2.49, n 235) -> at +3c: 2.94% train 3.22% test 2.5% t 1.41
- nfl second_half_spreads / side1 (Under / other team) 30-70c / 10m: 34.36% (t 4.77, n 320) -> at +3c: 29.71% train 37.28% test 8.78% t 4.23
- nba prop:steals / side0 (Over / named team) 30-70c / 360m: 19.92% (t 2.53, n 167) -> at +3c: 14.0% train 7.04% test 23.87% t 2.07
- nba prop:steals / side0 (Over / named team) 30-70c / 60m: 26.64% (t 2.9, n 178) -> at +3c: 20.34% train 11.09% test 36.42% t 2.41
- nba prop:steals / buy cheap side 5-20c / 60m: 46.58% (t 2.42, n 213) -> at +3c: 27.04% train 39.19% test -3.95% t 1.81
- nba prop:steals / buy side0 when 5-20c / 60m: 46.58% (t 2.42, n 213) -> at +3c: 27.04% train 39.19% test -3.95% t 1.81
- nfl q4_spreads / side1 (Under / other team) 30-70c / 10m: 22.44% (t 3.2, n 159) -> at +3c: 18.6% train 12.43% test 27.76% t 2.72
- tennis tennis_set_totals / side1 (Under / other team) 30-70c / 10m: 13.78% (t 2.03, n 186) -> at +3c: 9.63% train 10.33% test 8.23% t 1.49
- all sports spreads / side1 (Under / other team) 30-70c / 360m: 9.93% (t 7.93, n 5830) -> at +3c: 6.21% train 5.77% test 7.3% t 5.89
- all sports spreads / side1 (Under / other team) 30-70c / 60m: 8.38% (t 5.93, n 5575) -> at +3c: 4.67% train 6.11% test 0.45% t 3.96
- all sports spreads / side1 (Under / other team) 30-70c / 10m: 8.52% (t 6.27, n 5525) -> at +3c: 4.81% train 5.9% test 1.69% t 4.3
- all sports first_half_totals / buy side1 when side0 5-20c / 60m: 5.48% (t 3.21, n 302) -> at +3c: 3.28% train 2.91% test 3.61% t 1.96
- all sports first_half_totals / buy side1 when side0 5-20c / 10m: 5.1% (t 2.83, n 315) -> at +3c: 2.91% train 3.54% test 2.32% t 1.58
- all sports q1_spreads / side1 (Under / other team) 30-70c / 10m: 20.05% (t 2.73, n 260) -> at +3c: 16.13% train 15.51% test 17.39% t 2.19
- all sports q4_spreads / side1 (Under / other team) 30-70c / 360m: 25.56% (t 3.38, n 211) -> at +3c: 21.49% train 18.82% test 25.97% t 2.86
- all sports q4_spreads / side1 (Under / other team) 30-70c / 10m: 21.31% (t 3.3, n 241) -> at +3c: 17.38% train 11.71% test 26.72% t 2.76

## Ladder consistency (60 min before start)

62346 same-game line pairs checked; 3565 priced so that Over(low) + Under(high) cost under $1 after 1c slippage and fees on both legs.

Average cost 0.877, average payout 1.162 (always >= 1). By sport: {'cfb': 1658, 'nba': 201, 'ncaa-basketball': 1316, 'nfl': 214, 'soccer': 117, 'tennis': 59}. Games with at least one: 898.
- cfb-cin-ala-2026-12-18: Cincinnati vs. Alabama: totals O38.5 @0.81 vs O40.5 @0.86 cost 0.989 paid 1.0
- cfb-sala-frest-2026-12-16: South Alabama vs. Fresno State: totals O37.5 @0.715 vs O41.5 @0.835 cost 0.924 paid 1.0
- cfb-sala-frest-2026-12-16: South Alabama vs. Fresno State: totals O39.5 @0.74 vs O41.5 @0.835 cost 0.948 paid 1.0
- cfb-sala-frest-2026-12-16: South Alabama vs. Fresno State: totals O43.5 @0.68 vs O45.5 @0.755 cost 0.973 paid 2.0
- cfb-sala-frest-2026-12-16: South Alabama vs. Fresno State: totals O65.5 @0.285 vs O67.5 @0.355 cost 0.98 paid 1.0
- cfb-sala-frest-2026-12-16: South Alabama vs. Fresno State: totals O71.5 @0.175 vs O73.5 @0.315 cost 0.905 paid 1.0
- cfb-sala-frest-2026-12-16: South Alabama vs. Fresno State: totals O71.5 @0.175 vs O75.5 @0.305 cost 0.915 paid 1.0
- cfb-ntx-buf-2026-12-15: North Texas vs. Buffalo: totals O38.5 @0.815 vs O40.5 @0.86 cost 0.994 paid 1.0
- cfb-ntx-buf-2026-12-15: North Texas vs. Buffalo: totals O58.5 @0.44 vs O78.5 @0.53 cost 0.965 paid 1.0
- cfb-ntx-buf-2026-12-15: North Texas vs. Buffalo: totals O60.5 @0.385 vs O78.5 @0.53 cost 0.909 paid 1.0
- cfb-ntx-buf-2026-12-15: North Texas vs. Buffalo: totals O62.5 @0.35 vs O78.5 @0.53 cost 0.873 paid 1.0
- cfb-ntx-buf-2026-12-15: North Texas vs. Buffalo: totals O64.5 @0.305 vs O78.5 @0.53 cost 0.827 paid 1.0
- cfb-ntx-buf-2026-12-15: North Texas vs. Buffalo: totals O66.5 @0.3 vs O78.5 @0.53 cost 0.822 paid 1.0
- cfb-ntx-buf-2026-12-15: North Texas vs. Buffalo: totals O68.5 @0.28 vs O78.5 @0.53 cost 0.802 paid 1.0
- cfb-ntx-buf-2026-12-15: North Texas vs. Buffalo: totals O70.5 @0.19 vs O72.5 @0.235 cost 0.998 paid 1.0
- cfb-ntx-buf-2026-12-15: North Texas vs. Buffalo: totals O70.5 @0.19 vs O78.5 @0.53 cost 0.708 paid 1.0
- cfb-ntx-buf-2026-12-15: North Texas vs. Buffalo: totals O72.5 @0.235 vs O78.5 @0.53 cost 0.755 paid 1.0
- cfb-ntx-buf-2026-12-15: North Texas vs. Buffalo: totals O74.5 @0.21 vs O78.5 @0.53 cost 0.729 paid 1.0
- cfb-ntx-buf-2026-12-15: North Texas vs. Buffalo: totals O76.5 @0.115 vs O78.5 @0.53 cost 0.63 paid 1.0
- cfb-kenest-tulsa-2026-12-15: Kennesaw State vs. Tulsa: totals O37.5 @0.82 vs O39.5 @0.865 cost 0.993 paid 1.0
- cfb-navy-army-2026-12-12: Navy vs. Army: totals O41.5 @0.445 vs O63.5 @0.5 cost 1.0 paid 2.0
- cfb-navy-army-2026-12-12: Navy vs. Army: totals O41.5 @0.445 vs O65.5 @0.5 cost 1.0 paid 2.0
- cfb-navy-army-2026-12-12: Navy vs. Army: totals O41.5 @0.445 vs O67.5 @0.5 cost 1.0 paid 2.0
- cfb-navy-army-2026-12-12: Navy vs. Army: totals O43.5 @0.405 vs O63.5 @0.5 cost 0.959 paid 2.0
- cfb-navy-army-2026-12-12: Navy vs. Army: totals O43.5 @0.405 vs O65.5 @0.5 cost 0.959 paid 2.0
