# Non-sports Polymarket backtest (2026-12-20)

9818 settled binary non-sports markets with $5k+ volume, scheduled to end in the window (entry times count back from the scheduled end, so early YES resolutions don't leak in). Buy at last price + 1c, taker fee 0.0695*p*(1-p), hold to settlement. t-stat on per-event averages. Markets already pinned at 1c/99c before entry are skipped.

## all non-sports (ex up/down) (9513 markets, 3153 events)

Calibration 168h before close: 0-5c priced 2.5 won 2.8% (n=1024); 5-10c priced 7.2 won 6.5% (n=387); 10-20c priced 14.2 won 15.8% (n=475); 20-35c priced 26.7 won 28.6% (n=423); 35-50c priced 42.4 won 53.9% (n=306); 50-65c priced 57.3 won 59.4% (n=165); 65-80c priced 71.8 won 70.7% (n=188); 80-90c priced 84.6 won 89.7% (n=175); 90-95c priced 92.5 won 93.8% (n=129); 95-100c priced 96.9 won 98.4% (n=383)

Calibration 24h before close: 0-5c priced 2.0 won 2.5% (n=1401); 5-10c priced 7.1 won 10.8% (n=454); 10-20c priced 14.6 won 16.8% (n=660); 20-35c priced 27.0 won 29.0% (n=866); 35-50c priced 41.7 won 45.5% (n=747); 50-65c priced 56.3 won 57.5% (n=445); 65-80c priced 71.9 won 74.9% (n=251); 80-90c priced 85.0 won 83.4% (n=151); 90-95c priced 92.7 won 97.7% (n=133); 95-100c priced 97.9 won 99.2% (n=595)

| Idea | Entry | Bets | Events | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| no_on_longshots_2_15 | 168h | 1020 | 542 | -1.61% | -1.35% (792) | -2.52% (228) | -1.77 | 92.5 | fail |
| no_on_longshots_2_15 | 24h | 1134 | 850 | -4.03% | -1.96% (622) | -6.54% (512) | -4.83 | 89.9 | fail |
| no_on_longshots_5_20 | 168h | 862 | 457 | -2.49% | -2.1% (661) | -3.75% (201) | -2.31 | 88.4 | fail |
| no_on_longshots_5_20 | 24h | 1114 | 848 | -5.0% | -2.9% (586) | -7.34% (528) | -4.61 | 85.6 | fail |
| yes_on_longshots_5_20 | 168h | 862 | 457 | -15.1% | -18.8% (661) | -2.95% (201) | -0.97 | 11.6 | fail |
| yes_on_longshots_5_20 | 24h | 1114 | 848 | 8.62% | -7.28% (586) | 26.27% (528) | 1.53 | 14.4 | fail |
| yes_favorites_80_95 | 168h | 304 | 264 | 2.11% | 1.79% (225) | 3.02% (79) | 1.24 | 91.4 | fail |
| yes_favorites_80_95 | 24h | 284 | 253 | -0.2% | -0.43% (209) | 0.43% (75) | 0.12 | 90.1 | fail |
| yes_favorites_65_80 | 168h | 188 | 167 | -4.94% | -3.39% (140) | -9.47% (48) | -0.76 | 70.7 | fail |
| yes_favorites_65_80 | 24h | 251 | 232 | 0.63% | 3.29% (150) | -3.33% (101) | 0.28 | 74.9 | fail |
| no_nothing_happens_15_50 | 720h | 21 | 18 | -60.13% | -59.81% (14) | -60.75% (7) | -5.07 | 28.6 | fail |
| no_nothing_happens_15_50 | 168h | 919 | 585 | -11.85% | -12.12% (689) | -11.04% (230) | -6.67 | 64.7 | fail |
| no_nothing_happens_15_50 | 24h | 1924 | 1238 | -7.66% | -7.68% (766) | -7.65% (1158) | -5.87 | 66.0 | fail |
| yes_underdogs_15_50 | 720h | 21 | 18 | 99.82% | 109.13% (14) | 81.2% (7) | 3.46 | 71.4 | fail |
| yes_underdogs_15_50 | 168h | 919 | 585 | 6.15% | 7.57% (689) | 1.88% (230) | 2.35 | 35.3 | fail |
| yes_underdogs_15_50 | 24h | 1924 | 1238 | 1.29% | -0.41% (766) | 2.41% (1158) | 1.12 | 34.0 | fail |
| yes_underdogs_20_35 | 168h | 423 | 327 | -2.39% | 5.73% (311) | -24.91% (112) | 0.47 | 28.6 | fail |
| yes_underdogs_20_35 | 24h | 866 | 715 | -1.27% | -4.83% (355) | 1.2% (511) | -0.03 | 29.0 | fail |
| yes_underdogs_15_50_multi | 168h | 728 | 464 | 6.82% | 10.5% (560) | -5.42% (168) | 2.13 | 34.8 | fail |
| yes_underdogs_15_50_multi | 24h | 1768 | 1143 | 0.38% | -0.41% (650) | 0.84% (1118) | 0.5 | 33.8 | fail |
| yes_underdogs_15_50_single | 168h | 191 | 121 | 3.57% | -5.14% (129) | 21.67% (62) | 1.02 | 37.2 | fail |
| yes_underdogs_15_50_single | 24h | 156 | 95 | 11.58% | -0.43% (116) | 46.39% (40) | 1.89 | 36.5 | fail |
| no_coinflip_35_65 | 168h | 471 | 341 | -19.44% | -17.98% (349) | -23.62% (122) | -5.42 | 44.2 | fail |
| no_coinflip_35_65 | 24h | 1192 | 909 | -10.0% | -12.03% (453) | -8.75% (739) | -4.33 | 50.0 | fail |

## economy (674 markets, 195 events)

Calibration 168h before close: 0-5c priced 2.3 won 5.2% (n=96); 5-10c priced 7.1 won 16.7% (n=48); 10-20c priced 14.5 won 20.0% (n=80); 20-35c priced 26.8 won 32.1% (n=81); 35-50c priced 41.7 won 43.8% (n=64); 50-65c priced 57.3 won 56.2% (n=16); 65-80c priced 71.0 won 63.2% (n=19); 80-90c priced 84.8 won 81.2% (n=16); 90-95c priced 92.3 won 100.0% (n=7); 95-100c priced 97.3 won 100.0% (n=21)

Calibration 24h before close: 0-5c priced 1.9 won 2.2% (n=92); 5-10c priced 7.2 won 23.1% (n=39); 10-20c priced 14.1 won 10.9% (n=64); 20-35c priced 27.0 won 38.7% (n=75); 35-50c priced 42.1 won 59.4% (n=32); 50-65c priced 57.1 won 55.6% (n=27); 65-80c priced 72.9 won 50.0% (n=16); 80-90c priced 84.3 won 87.5% (n=8); 90-95c priced 91.8 won 77.8% (n=9); 95-100c priced 98.1 won 97.0% (n=33)

| Idea | Entry | Bets | Events | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| no_on_longshots_2_15 | 168h | 119 | 83 | -7.42% | -7.07% (83) | -8.23% (36) | -1.78 | 86.6 | fail |
| no_on_longshots_2_15 | 24h | 98 | 75 | -7.96% | -3.64% (67) | -17.3% (31) | -2.03 | 85.7 | fail |
| no_on_longshots_5_20 | 168h | 128 | 87 | -9.7% | -9.47% (91) | -10.26% (37) | -2.51 | 81.2 | fail |
| no_on_longshots_5_20 | 24h | 103 | 77 | -5.96% | -1.5% (70) | -15.43% (33) | -1.03 | 84.5 | fail |
| yes_on_longshots_5_20 | 168h | 128 | 87 | 43.52% | 45.43% (91) | 38.82% (37) | 1.46 | 18.8 | fail |
| yes_on_longshots_5_20 | 24h | 103 | 77 | 36.01% | 2.45% (70) | 107.19% (33) | 0.71 | 15.5 | fail |
| yes_favorites_80_95 | 168h | 23 | 23 | -2.23% | -0.27% (10) | -3.74% (13) | -0.27 | 87.0 | fail |
| no_nothing_happens_15_50 | 168h | 185 | 104 | -10.29% | -5.39% (125) | -20.48% (60) | -2.62 | 65.4 | fail |
| no_nothing_happens_15_50 | 24h | 134 | 85 | -17.47% | -10.79% (87) | -29.83% (47) | -3.95 | 61.9 | fail |
| yes_underdogs_15_50 | 168h | 185 | 104 | 9.71% | 4.63% (125) | 20.3% (60) | 1.45 | 34.6 | fail |
| yes_underdogs_15_50 | 24h | 134 | 85 | 18.79% | 8.97% (87) | 36.98% (47) | 2.13 | 38.1 | fail |
| yes_underdogs_20_35 | 168h | 81 | 58 | 8.68% | 18.97% (56) | -14.36% (25) | 1.08 | 32.1 | fail |
| yes_underdogs_20_35 | 24h | 75 | 61 | 32.62% | 25.13% (52) | 49.53% (23) | 1.9 | 38.7 | fail |
| yes_underdogs_15_50_multi | 168h | 170 | 91 | 7.71% | 4.26% (119) | 15.74% (51) | 1.4 | 33.5 | fail |
| yes_underdogs_15_50_multi | 24h | 126 | 79 | 9.87% | 7.58% (85) | 14.61% (41) | 1.66 | 35.7 | fail |
| no_coinflip_35_65 | 168h | 80 | 62 | -7.62% | 5.07% (51) | -29.94% (29) | -0.64 | 53.8 | fail |
| no_coinflip_35_65 | 24h | 59 | 53 | -20.07% | -8.6% (33) | -34.63% (26) | -1.82 | 42.4 | fail |

## finance (33 markets, 8 events)

Calibration 168h before close: 0-5c priced 1.4 won 0.0% (n=4); 10-20c priced 14.0 won 0.0% (n=1); 20-35c priced 20.0 won 0.0% (n=1); 50-65c priced 58.5 won 100.0% (n=1); 65-80c priced 66.6 won 0.0% (n=1); 80-90c priced 85.5 won 100.0% (n=1); 95-100c priced 98.0 won 100.0% (n=6)

Calibration 24h before close: 0-5c priced 0.9 won 0.0% (n=3); 10-20c priced 13.8 won 0.0% (n=2); 50-65c priced 60.2 won 0.0% (n=1); 65-80c priced 67.5 won 100.0% (n=1); 80-90c priced 85.5 won 100.0% (n=1); 90-95c priced 94.5 won 100.0% (n=1); 95-100c priced 99.8 won 100.0% (n=2)

| Idea | Entry | Bets | Events | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|

## geopolitics (693 markets, 208 events)

Calibration 168h before close: 0-5c priced 2.4 won 1.4% (n=70); 5-10c priced 7.0 won 0.0% (n=23); 10-20c priced 14.3 won 19.0% (n=42); 20-35c priced 27.6 won 34.8% (n=46); 35-50c priced 44.2 won 70.0% (n=30); 50-65c priced 57.3 won 84.2% (n=19); 65-80c priced 71.8 won 83.3% (n=30); 80-90c priced 84.1 won 90.2% (n=41); 90-95c priced 91.9 won 66.7% (n=12); 95-100c priced 96.9 won 93.3% (n=15)

Calibration 24h before close: 0-5c priced 2.1 won 1.0% (n=97); 5-10c priced 6.8 won 0.0% (n=29); 10-20c priced 15.2 won 9.1% (n=22); 20-35c priced 27.2 won 30.8% (n=26); 35-50c priced 41.5 won 47.1% (n=17); 50-65c priced 55.6 won 75.0% (n=16); 65-80c priced 71.4 won 80.8% (n=26); 80-90c priced 85.2 won 83.3% (n=24); 90-95c priced 92.7 won 96.0% (n=25); 95-100c priced 97.7 won 97.7% (n=44)

| Idea | Entry | Bets | Events | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| no_on_longshots_2_15 | 168h | 68 | 45 | -0.83% | -4.16% (48) | 7.16% (20) | -0.94 | 92.6 | fail |
| no_on_longshots_2_15 | 24h | 66 | 45 | 3.72% | 3.29% (46) | 4.71% (20) | 1.37 | 98.5 | fail |
| no_on_longshots_5_20 | 168h | 65 | 42 | -2.73% | -5.78% (47) | 5.23% (18) | -1.24 | 87.7 | fail |
| no_on_longshots_5_20 | 24h | 51 | 33 | 5.35% | 7.45% (39) | -1.48% (12) | 1.39 | 96.1 | fail |
| yes_on_longshots_5_20 | 168h | 65 | 42 | -24.06% | -5.05% (47) | -73.69% (18) | 0.22 | 12.3 | fail |
| yes_on_longshots_5_20 | 24h | 51 | 33 | -79.13% | -84.86% (39) | -60.53% (12) | -5.45 | 3.9 | fail |
| yes_favorites_80_95 | 168h | 53 | 20 | -2.63% | -1.03% (43) | -9.54% (10) | -0.51 | 84.9 | fail |
| yes_favorites_80_95 | 24h | 49 | 19 | -0.97% | -4.32% (38) | 10.62% (11) | 1.1 | 89.8 | fail |
| yes_favorites_65_80 | 168h | 30 | 17 | 12.56% | 7.44% (19) | 21.4% (11) | 0.64 | 83.3 | fail |
| yes_favorites_65_80 | 24h | 26 | 15 | 8.73% | 7.9% (19) | 10.97% (7) | 1.08 | 80.8 | fail |
| no_nothing_happens_15_50 | 168h | 92 | 61 | -22.64% | -30.38% (59) | -8.81% (33) | -2.66 | 56.5 | fail |
| no_nothing_happens_15_50 | 24h | 56 | 37 | -8.16% | -7.19% (39) | -10.4% (17) | -1.54 | 67.9 | fail |
| yes_underdogs_15_50 | 168h | 92 | 61 | 26.29% | 39.6% (59) | 2.49% (33) | 1.26 | 43.5 | fail |
| yes_underdogs_15_50 | 24h | 56 | 37 | -3.4% | -6.55% (39) | 3.83% (17) | 0.54 | 32.1 | fail |
| yes_underdogs_20_35 | 168h | 46 | 38 | 23.62% | 45.46% (25) | -2.37% (21) | 1.1 | 34.8 | fail |
| yes_underdogs_20_35 | 24h | 26 | 23 | -2.78% | 5.73% (16) | -16.39% (10) | 0.1 | 30.8 | fail |
| yes_underdogs_15_50_multi | 168h | 35 | 21 | 20.69% | 51.88% (22) | -32.09% (13) | 0.66 | 34.3 | fail |
| yes_underdogs_15_50_multi | 24h | 26 | 16 | 3.7% | 35.77% (18) | -68.46% (8) | -0.07 | 30.8 | fail |
| yes_underdogs_15_50_single | 168h | 57 | 40 | 29.73% | 32.31% (37) | 24.97% (20) | 1.06 | 49.1 | fail |
| yes_underdogs_15_50_single | 24h | 30 | 21 | -9.55% | -42.83% (21) | 68.1% (9) | 0.74 | 33.3 | fail |
| no_coinflip_35_65 | 168h | 49 | 33 | -56.18% | -61.57% (38) | -37.55% (11) | -4.11 | 24.5 | fail |
| no_coinflip_35_65 | 24h | 33 | 24 | -31.25% | -41.55% (27) | 15.1% (6) | -1.63 | 39.4 | fail |

## politics (3214 markets, 1159 events)

Calibration 168h before close: 0-5c priced 2.6 won 1.5% (n=453); 5-10c priced 7.2 won 6.0% (n=149); 10-20c priced 13.9 won 15.2% (n=158); 20-35c priced 26.9 won 25.0% (n=120); 35-50c priced 40.3 won 51.9% (n=54); 50-65c priced 58.5 won 60.0% (n=50); 65-80c priced 72.3 won 76.2% (n=63); 80-90c priced 84.5 won 90.2% (n=61); 90-95c priced 92.9 won 96.6% (n=59); 95-100c priced 96.8 won 99.3% (n=284)

Calibration 24h before close: 0-5c priced 1.9 won 0.9% (n=442); 5-10c priced 7.1 won 8.0% (n=100); 10-20c priced 14.4 won 15.5% (n=148); 20-35c priced 26.5 won 28.2% (n=149); 35-50c priced 41.5 won 39.4% (n=109); 50-65c priced 56.6 won 55.7% (n=70); 65-80c priced 73.0 won 79.5% (n=73); 80-90c priced 84.7 won 91.4% (n=58); 90-95c priced 92.8 won 100.0% (n=54); 95-100c priced 97.8 won 99.0% (n=300)

| Idea | Entry | Bets | Events | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| no_on_longshots_2_15 | 168h | 424 | 226 | -0.26% | 2.91% (169) | -2.35% (255) | 0.98 | 94.1 | fail |
| no_on_longshots_2_15 | 24h | 255 | 191 | -0.12% | 0.91% (127) | -1.15% (128) | 0.49 | 93.3 | fail |
| no_on_longshots_5_20 | 168h | 307 | 152 | -1.97% | 3.85% (91) | -4.42% (216) | -0.48 | 89.3 | fail |
| no_on_longshots_5_20 | 24h | 248 | 192 | -3.17% | -1.74% (124) | -4.6% (124) | -0.78 | 87.5 | fail |
| yes_on_longshots_5_20 | 168h | 307 | 152 | -20.49% | -59.93% (91) | -3.87% (216) | -1.95 | 10.7 | fail |
| yes_on_longshots_5_20 | 24h | 248 | 192 | -12.98% | -20.75% (124) | -5.2% (124) | -1.82 | 12.5 | fail |
| yes_favorites_80_95 | 168h | 120 | 118 | 3.39% | 6.56% (66) | -0.49% (54) | 1.22 | 93.3 | fail |
| yes_favorites_80_95 | 24h | 112 | 112 | 5.89% | 6.12% (63) | 5.58% (49) | 2.64 | 95.5 | fail |
| yes_favorites_65_80 | 168h | 63 | 61 | 1.91% | -6.37% (31) | 9.92% (32) | 0.34 | 76.2 | fail |
| yes_favorites_65_80 | 24h | 73 | 73 | 5.01% | 0.38% (34) | 9.05% (39) | 0.79 | 79.5 | fail |
| no_nothing_happens_15_50 | 168h | 227 | 163 | -8.06% | -12.34% (128) | -2.53% (99) | -2.39 | 69.2 | fail |
| no_nothing_happens_15_50 | 24h | 319 | 208 | -5.3% | -10.56% (158) | -0.14% (161) | -1.35 | 68.7 | fail |
| yes_underdogs_15_50 | 168h | 227 | 163 | -0.71% | 1.21% (128) | -3.19% (99) | 0.38 | 30.8 | fail |
| yes_underdogs_15_50 | 24h | 319 | 208 | -1.69% | 5.11% (158) | -8.36% (161) | -0.52 | 31.3 | fail |
| yes_underdogs_20_35 | 168h | 120 | 98 | -18.16% | -11.65% (67) | -26.4% (53) | -0.87 | 25.0 | fail |
| yes_underdogs_20_35 | 24h | 149 | 122 | -5.21% | -5.55% (79) | -4.83% (70) | -0.72 | 28.2 | fail |
| yes_underdogs_15_50_multi | 168h | 211 | 148 | -7.27% | -1.91% (118) | -14.08% (93) | -0.39 | 29.4 | fail |
| yes_underdogs_15_50_multi | 24h | 307 | 199 | -2.31% | 3.94% (154) | -8.61% (153) | -0.62 | 30.9 | fail |
| no_coinflip_35_65 | 168h | 104 | 73 | -16.02% | -18.9% (64) | -11.43% (40) | -1.91 | 44.2 | fail |
| no_coinflip_35_65 | 24h | 179 | 125 | -2.62% | -3.44% (79) | -1.97% (100) | -0.15 | 54.2 | fail |

## pop-culture (1698 markets, 445 events)

Calibration 168h before close: 0-5c priced 2.2 won 3.5% (n=201); 5-10c priced 7.2 won 5.6% (n=89); 10-20c priced 14.3 won 13.3% (n=120); 20-35c priced 26.0 won 26.3% (n=76); 35-50c priced 43.6 won 53.8% (n=91); 50-65c priced 55.3 won 51.4% (n=35); 65-80c priced 71.3 won 56.2% (n=32); 80-90c priced 84.1 won 92.9% (n=14); 90-95c priced 92.0 won 100.0% (n=22); 95-100c priced 96.9 won 88.0% (n=25)

Calibration 24h before close: 0-5c priced 1.8 won 1.1% (n=264); 5-10c priced 7.0 won 6.2% (n=64); 10-20c priced 14.4 won 18.3% (n=82); 20-35c priced 26.5 won 23.5% (n=81); 35-50c priced 42.5 won 43.8% (n=89); 50-65c priced 56.5 won 51.5% (n=66); 65-80c priced 72.0 won 71.4% (n=56); 80-90c priced 85.9 won 66.7% (n=33); 90-95c priced 92.7 won 100.0% (n=20); 95-100c priced 98.4 won 100.0% (n=126)

| Idea | Entry | Bets | Events | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| no_on_longshots_2_15 | 168h | 213 | 69 | -0.88% | -1.29% (163) | 0.45% (50) | -0.68 | 92.5 | fail |
| no_on_longshots_2_15 | 24h | 174 | 115 | -0.68% | -0.72% (107) | -0.62% (67) | -0.74 | 93.7 | fail |
| no_on_longshots_5_20 | 168h | 209 | 70 | -0.48% | -1.41% (159) | 2.46% (50) | -0.5 | 90.0 | fail |
| no_on_longshots_5_20 | 24h | 146 | 104 | -3.9% | -5.03% (98) | -1.58% (48) | -1.58 | 87.0 | fail |
| yes_on_longshots_5_20 | 168h | 209 | 70 | -27.86% | -26.14% (159) | -33.32% (50) | -1.06 | 10.0 | fail |
| yes_on_longshots_5_20 | 24h | 146 | 104 | -2.96% | 2.59% (98) | -14.3% (48) | 0.32 | 13.0 | fail |
| yes_favorites_80_95 | 168h | 36 | 31 | 7.32% | 11.21% (14) | 4.85% (22) | 1.82 | 97.2 | fail |
| yes_favorites_80_95 | 24h | 53 | 52 | -12.51% | -16.35% (33) | -6.19% (20) | -2.05 | 79.2 | fail |
| yes_favorites_65_80 | 168h | 32 | 28 | -24.47% | 12.46% (7) | -34.82% (25) | -1.29 | 56.2 | fail |
| yes_favorites_65_80 | 24h | 56 | 48 | -3.91% | 6.25% (38) | -25.38% (18) | -0.21 | 71.4 | fail |
| no_nothing_happens_15_50 | 168h | 216 | 117 | -10.8% | 0.25% (100) | -20.32% (116) | -3.84 | 64.4 | fail |
| no_nothing_happens_15_50 | 24h | 207 | 127 | -4.1% | 0.95% (132) | -12.98% (75) | -1.22 | 68.1 | fail |
| yes_underdogs_15_50 | 168h | 216 | 117 | 0.94% | -11.96% (100) | 12.06% (116) | 1.76 | 35.6 | fail |
| yes_underdogs_15_50 | 24h | 207 | 127 | -7.17% | -12.36% (132) | 1.97% (75) | -0.16 | 31.9 | fail |
| yes_underdogs_20_35 | 168h | 76 | 50 | -8.69% | -6.56% (39) | -10.95% (37) | 0.35 | 26.3 | fail |
| yes_underdogs_20_35 | 24h | 81 | 61 | -19.77% | -24.56% (51) | -11.65% (30) | -1.18 | 23.5 | fail |
| yes_underdogs_15_50_multi | 168h | 156 | 91 | 16.6% | -5.84% (86) | 44.18% (70) | 2.72 | 40.4 | fail |
| yes_underdogs_15_50_multi | 24h | 124 | 83 | -15.02% | -22.06% (92) | 5.22% (32) | -1.0 | 30.6 | fail |
| yes_underdogs_15_50_single | 168h | 60 | 26 | -39.78% | -49.53% (14) | -36.82% (46) | -1.42 | 23.3 | fail |
| yes_underdogs_15_50_single | 24h | 83 | 44 | 4.56% | 9.94% (40) | -0.45% (43) | 0.85 | 33.7 | fail |
| no_coinflip_35_65 | 168h | 126 | 92 | -15.07% | 3.07% (37) | -22.61% (89) | -2.79 | 46.8 | fail |
| no_coinflip_35_65 | 24h | 155 | 112 | -1.3% | 0.62% (93) | -4.17% (62) | -1.06 | 52.9 | fail |

## tech (788 markets, 215 events)

Calibration 168h before close: 0-5c priced 2.5 won 4.8% (n=165); 5-10c priced 7.2 won 3.6% (n=55); 10-20c priced 14.4 won 8.1% (n=37); 20-35c priced 26.4 won 23.4% (n=64); 35-50c priced 42.0 won 59.5% (n=42); 50-65c priced 57.8 won 61.8% (n=34); 65-80c priced 71.3 won 64.3% (n=28); 80-90c priced 85.0 won 88.9% (n=36); 90-95c priced 92.6 won 92.0% (n=25); 95-100c priced 96.8 won 100.0% (n=26)

Calibration 24h before close: 0-5c priced 2.1 won 1.4% (n=208); 5-10c priced 7.2 won 6.5% (n=31); 10-20c priced 14.3 won 9.4% (n=32); 20-35c priced 26.2 won 46.7% (n=15); 35-50c priced 40.4 won 42.9% (n=7); 50-65c priced 55.1 won 66.7% (n=9); 65-80c priced 71.8 won 87.5% (n=8); 80-90c priced 84.4 won 88.2% (n=17); 90-95c priced 93.1 won 100.0% (n=21); 95-100c priced 97.6 won 100.0% (n=75)

| Idea | Entry | Bets | Events | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| no_on_longshots_2_15 | 168h | 136 | 83 | -0.53% | -1.41% (104) | 2.34% (32) | -0.72 | 94.1 | fail |
| no_on_longshots_2_15 | 24h | 89 | 58 | -1.82% | -2.9% (61) | 0.52% (28) | -1.28 | 93.3 | fail |
| no_on_longshots_5_20 | 168h | 92 | 65 | 3.4% | 1.68% (71) | 9.24% (21) | 0.66 | 94.6 | fail |
| no_on_longshots_5_20 | 24h | 63 | 35 | 1.45% | 0.64% (45) | 3.46% (18) | -0.53 | 92.1 | fail |
| yes_on_longshots_5_20 | 168h | 92 | 65 | -56.59% | -43.75% (71) | -100.0% (21) | -1.6 | 5.4 | fail |
| yes_on_longshots_5_20 | 24h | 63 | 35 | -37.07% | -36.47% (45) | -38.55% (18) | -0.21 | 7.9 | fail |
| yes_favorites_80_95 | 168h | 61 | 61 | 0.55% | -2.79% (41) | 7.4% (20) | 0.13 | 90.2 | fail |
| yes_favorites_80_95 | 24h | 38 | 38 | 4.62% | 7.45% (24) | -0.24% (14) | 1.11 | 94.7 | fail |
| yes_favorites_65_80 | 168h | 28 | 26 | -14.17% | -14.8% (19) | -12.82% (9) | -0.61 | 64.3 | fail |
| no_nothing_happens_15_50 | 168h | 121 | 82 | -10.66% | -5.86% (75) | -18.49% (46) | -1.99 | 65.3 | fail |
| no_nothing_happens_15_50 | 24h | 38 | 23 | -9.22% | -4.21% (25) | -18.86% (13) | -1.6 | 71.1 | fail |
| yes_underdogs_15_50 | 168h | 121 | 82 | -2.93% | -7.88% (75) | 5.14% (46) | -0.3 | 34.7 | fail |
| yes_underdogs_15_50 | 24h | 38 | 23 | -2.72% | -22.19% (25) | 34.72% (13) | 0.77 | 28.9 | fail |
| yes_underdogs_20_35 | 168h | 64 | 49 | -19.6% | -22.12% (42) | -14.81% (22) | -1.87 | 23.4 | fail |
| yes_underdogs_15_50_multi | 168h | 91 | 65 | 1.77% | 1.14% (54) | 2.7% (37) | -0.13 | 35.2 | fail |
| yes_underdogs_15_50_multi | 24h | 20 | 13 | -8.22% | -4.16% (12) | -14.31% (8) | 0.29 | 25.0 | fail |
| yes_underdogs_15_50_single | 168h | 30 | 17 | -17.2% | -31.07% (21) | 15.17% (9) | -0.41 | 33.3 | fail |
| no_coinflip_35_65 | 168h | 76 | 51 | -25.9% | -24.87% (43) | -27.24% (33) | -4.21 | 39.5 | fail |

## weather (2074 markets, 819 events)

Calibration 168h before close: 0-5c priced 2.2 won 0.0% (n=6); 5-10c priced 6.2 won 0.0% (n=2); 10-20c priced 13.2 won 44.4% (n=9); 20-35c priced 27.4 won 33.3% (n=9); 35-50c priced 43.5 won 50.0% (n=6); 50-65c priced 50.8 won 0.0% (n=2); 95-100c priced 97.2 won 100.0% (n=2)

Calibration 24h before close: 0-5c priced 2.5 won 8.2% (n=243); 5-10c priced 7.1 won 14.1% (n=177); 10-20c priced 14.9 won 19.8% (n=283); 20-35c priced 27.2 won 27.8% (n=493); 35-50c priced 41.7 won 45.9% (n=475); 50-65c priced 56.1 won 59.0% (n=244); 65-80c priced 70.6 won 71.7% (n=60); 80-90c priced 86.4 won 100.0% (n=4); 95-100c priced 97.9 won 100.0% (n=5)

| Idea | Entry | Bets | Events | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| no_on_longshots_2_15 | 24h | 415 | 340 | -8.85% | -6.44% (271) | -13.38% (144) | -5.03 | 85.1 | fail |
| no_on_longshots_5_20 | 24h | 460 | 378 | -8.24% | -8.82% (291) | -7.24% (169) | -4.53 | 82.4 | fail |
| yes_on_longshots_5_20 | 24h | 460 | 378 | 35.11% | 34.39% (291) | 36.35% (169) | 2.83 | 17.6 | **PASS** |
| yes_favorites_65_80 | 24h | 60 | 60 | -2.08% | -2.9% (27) | -1.41% (33) | -0.26 | 71.7 | fail |
| no_nothing_happens_15_50 | 24h | 1110 | 716 | -7.23% | -7.25% (702) | -7.2% (408) | -3.82 | 65.3 | fail |
| yes_underdogs_15_50 | 24h | 1110 | 716 | 0.69% | 2.83% (702) | -2.99% (408) | 0.36 | 34.7 | fail |
| yes_underdogs_20_35 | 24h | 493 | 412 | -5.2% | -10.19% (318) | 3.86% (175) | -0.6 | 27.8 | fail |
| yes_underdogs_15_50_multi | 24h | 1110 | 716 | 0.69% | 2.83% (702) | -2.99% (408) | 0.36 | 34.7 | fail |
| no_coinflip_35_65 | 24h | 719 | 553 | -11.67% | -14.95% (446) | -6.32% (273) | -3.73 | 49.7 | fail |

## world (307 markets, 86 events)

Calibration 168h before close: 0-5c priced 2.9 won 4.0% (n=25); 5-10c priced 7.3 won 5.9% (n=17); 10-20c priced 15.5 won 16.7% (n=24); 20-35c priced 26.2 won 40.0% (n=20); 35-50c priced 42.7 won 57.9% (n=19); 50-65c priced 59.5 won 28.6% (n=7); 65-80c priced 73.6 won 80.0% (n=15); 80-90c priced 86.0 won 100.0% (n=6); 90-95c priced 90.7 won 100.0% (n=3); 95-100c priced 96.7 won 100.0% (n=3)

Calibration 24h before close: 0-5c priced 2.2 won 4.9% (n=41); 5-10c priced 6.3 won 7.1% (n=14); 10-20c priced 14.9 won 15.4% (n=26); 20-35c priced 27.3 won 33.3% (n=27); 35-50c priced 39.7 won 55.6% (n=18); 50-65c priced 58.1 won 50.0% (n=12); 65-80c priced 72.0 won 90.9% (n=11); 80-90c priced 84.0 won 60.0% (n=5); 90-95c priced 92.4 won 100.0% (n=3); 95-100c priced 96.7 won 100.0% (n=10)

| Idea | Entry | Bets | Events | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| no_on_longshots_2_15 | 168h | 40 | 22 | -4.29% | -0.37% (29) | -14.61% (11) | -0.76 | 90.0 | fail |
| no_on_longshots_2_15 | 24h | 36 | 25 | -1.71% | 2.52% (22) | -8.34% (14) | -0.76 | 91.7 | fail |
| no_on_longshots_5_20 | 168h | 41 | 25 | -1.99% | 2.69% (27) | -11.02% (14) | 0.33 | 87.8 | fail |
| no_on_longshots_5_20 | 24h | 40 | 26 | -2.69% | 6.8% (25) | -18.5% (15) | -0.33 | 87.5 | fail |
| yes_on_longshots_5_20 | 168h | 41 | 25 | -6.26% | -19.49% (27) | 19.24% (14) | -1.31 | 12.2 | fail |
| yes_on_longshots_5_20 | 24h | 40 | 26 | -10.9% | -70.99% (25) | 89.24% (15) | 0.06 | 12.5 | fail |
| no_nothing_happens_15_50 | 168h | 54 | 40 | -18.27% | -15.03% (32) | -22.98% (22) | -2.29 | 61.1 | fail |
| no_nothing_happens_15_50 | 24h | 58 | 40 | -16.2% | -16.49% (33) | -15.8% (25) | -2.26 | 62.1 | fail |
| yes_underdogs_15_50 | 168h | 54 | 40 | 14.96% | 0.41% (32) | 36.11% (22) | 0.92 | 38.9 | fail |
| yes_underdogs_15_50 | 24h | 58 | 40 | 20.82% | 5.79% (33) | 40.66% (25) | 1.13 | 37.9 | fail |
| yes_underdogs_20_35 | 168h | 20 | 19 | 39.31% | 20.24% (14) | 83.8% (6) | 1.13 | 40.0 | fail |
| yes_underdogs_20_35 | 24h | 27 | 24 | 16.24% | 28.0% (18) | -7.29% (9) | 0.49 | 33.3 | fail |
| yes_underdogs_15_50_multi | 168h | 51 | 37 | 17.97% | 3.65% (31) | 40.15% (20) | 1.07 | 39.2 | fail |
| yes_underdogs_15_50_multi | 24h | 55 | 37 | 23.64% | 12.62% (31) | 37.88% (24) | 1.28 | 38.2 | fail |
| no_coinflip_35_65 | 168h | 26 | 23 | -5.66% | -2.49% (18) | -12.78% (8) | -0.21 | 50.0 | fail |
| no_coinflip_35_65 | 24h | 30 | 27 | -14.78% | -19.02% (19) | -7.45% (11) | -1.04 | 46.7 | fail |

## crypto up/down (305 markets, 96 events)

Calibration 168h before close: 0-5c priced 3.1 won 5.9% (n=17); 5-10c priced 6.6 won 0.0% (n=8); 10-20c priced 15.2 won 20.8% (n=24); 20-35c priced 28.0 won 21.6% (n=37); 35-50c priced 41.6 won 22.2% (n=9); 50-65c priced 60.3 won 50.0% (n=2); 65-80c priced 70.8 won 100.0% (n=2); 80-90c priced 81.5 won 0.0% (n=1); 90-95c priced 92.5 won 100.0% (n=2); 95-100c priced 98.2 won 100.0% (n=4)

Calibration 24h before close: 0-5c priced 1.6 won 0.0% (n=65); 5-10c priced 6.8 won 0.0% (n=14); 10-20c priced 15.5 won 23.1% (n=26); 20-35c priced 28.3 won 32.5% (n=40); 35-50c priced 39.1 won 31.8% (n=22); 50-65c priced 57.0 won 68.4% (n=19); 65-80c priced 70.4 won 82.4% (n=17); 80-90c priced 85.5 won 100.0% (n=1); 90-95c priced 94.2 won 100.0% (n=2); 95-100c priced 98.7 won 100.0% (n=14)

| Idea | Entry | Bets | Events | Avg/bet | Train | Test | t | Win% | Result |
|---|---|---|---|---|---|---|---|---|---|
| no_on_longshots_2_15 | 168h | 26 | 19 | -5.39% | -7.49% (14) | -2.95% (12) | -0.46 | 88.5 | fail |
| no_on_longshots_2_15 | 24h | 35 | 32 | -6.47% | -2.8% (25) | -15.65% (10) | -1.07 | 88.6 | fail |
| no_on_longshots_5_20 | 168h | 32 | 17 | -4.99% | -4.43% (19) | -5.81% (13) | -0.71 | 84.4 | fail |
| no_on_longshots_5_20 | 24h | 40 | 30 | -4.58% | 1.08% (30) | -21.55% (10) | -0.94 | 85.0 | fail |
| yes_on_longshots_5_20 | 168h | 32 | 17 | -6.82% | 1.52% (19) | -19.02% (13) | -0.03 | 15.6 | fail |
| yes_on_longshots_5_20 | 24h | 40 | 30 | 2.03% | -31.78% (30) | 103.45% (10) | 0.34 | 15.0 | fail |
| no_nothing_happens_15_50 | 168h | 60 | 22 | 5.59% | 9.82% (27) | 2.13% (33) | 0.54 | 78.3 | fail |
| no_nothing_happens_15_50 | 24h | 79 | 53 | -1.89% | -5.29% (59) | 8.14% (20) | -0.04 | 72.2 | fail |
| yes_underdogs_15_50 | 168h | 60 | 22 | -21.31% | -36.18% (27) | -9.14% (33) | -0.96 | 21.7 | fail |
| yes_underdogs_15_50 | 24h | 79 | 53 | -13.47% | -9.07% (59) | -26.44% (20) | -0.74 | 27.8 | fail |
| yes_underdogs_20_35 | 168h | 37 | 18 | -27.03% | -31.35% (17) | -23.35% (20) | -1.09 | 21.6 | fail |
| yes_underdogs_20_35 | 24h | 40 | 31 | 1.3% | 18.81% (28) | -39.55% (12) | 0.33 | 32.5 | fail |
| yes_underdogs_15_50_multi | 168h | 56 | 21 | -15.69% | -25.08% (23) | -9.14% (33) | -0.75 | 23.2 | fail |
| yes_underdogs_15_50_multi | 24h | 78 | 52 | -16.37% | -9.07% (59) | -39.03% (19) | -0.99 | 26.9 | fail |
| no_coinflip_35_65 | 24h | 41 | 31 | -8.99% | 7.84% (28) | -45.24% (13) | -0.58 | 51.2 | fail |

