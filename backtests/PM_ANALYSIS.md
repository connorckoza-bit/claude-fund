# Polymarket backtest analysis (2026-12-19 22:16 UTC)

2705 markets ({'cfb': 400, 'epl': 251, 'nba': 394, 'ncaa-basketball': 400, 'nfl': 116, 'nhl': 400, 'soccer': 370, 'tennis': 285, 'ufc': 89}); train = games before Nov 22, test = after. Real-bot rules and fees. Avg return is per $3 bet. t above ~2 on BOTH halves = likely real.

## momentum: top settings on train, then checked on test

| Settings | Exit (tp/sl) | Train n | Train avg | Train t | Test n | Test avg | Test win % | Test t |
|---|---|---|---|---|---|---|---|---|
| (0.08, (0.5, 1), 'pre') | hold | 243 | -8.75% | -1.57 | 53 | -11.13% | 51% | -0.9 |
| (0.03, (2, 6), 'pre') | hold | 859 | -5.15% | -1.67 | 416 | 2.78% | 55% | 0.6 |
| (0.05, (0.5, 1), 'pre') | hold | 371 | -7.82% | -1.7 | 105 | -11.32% | 48% | -1.23 |
| (0.03, (0.5, 1), 'pre') | hold | 738 | -6.32% | -1.89 | 283 | 8.1% | 59% | 1.45 |
| (0.08, (2, 6), 'in') | hold | 1961 | -3.66% | -1.91 | 1023 | -3.84% | 57% | -1.45 |
| (0.05, (2, 6), 'in') | hold | 2178 | -3.61% | -1.93 | 1122 | -4.03% | 56% | -1.55 |

Worst on train: (0.05, (1, 2), 'any') (0.06, 0.1) avg -10.71% (t -17.37); (0.03, (0.5, 1), 'any') (0.06, 0.1) avg -10.4% (t -17.56); (0.05, (0.5, 1), 'any') (0.06, 0.1) avg -11.13% (t -18.32)

## fade a drop: top settings on train, then checked on test

| Settings | Exit (tp/sl) | Train n | Train avg | Train t | Test n | Test avg | Test win % | Test t |
|---|---|---|---|---|---|---|---|---|
| (0.2, 1, 'pre') | (0.1, 0.15) | 45 | 33.83% | 4.67 | 3 | -6.56% | 67% | -0.34 |
| (0.2, 0.25, 'pre') | (0.1, 0.15) | 49 | 29.65% | 4.41 | 3 | -7.23% | 67% | -0.37 |
| (0.2, 2, 'pre') | (0.1, 0.15) | 46 | 32.72% | 4.39 | 2 | 12.36% | 100% | 2.88 |
| (0.2, 2, 'pre') | (0.06, 0.1) | 46 | 30.86% | 4.22 | 2 | 6.02% | 100% | 5.49 |
| (0.2, 1, 'pre') | (0.06, 0.1) | 45 | 29.69% | 4.08 | 3 | 5.71% | 100% | 8.1 |
| (0.2, 0.25, 'pre') | (0.06, 0.1) | 49 | 25.68% | 3.99 | 3 | 5.71% | 100% | 8.13 |

Worst on train: (0.08, 0.25, 'in') (0.1, 0.15) avg -8.28% (t -8.98); (0.12, 0.25, 'in') (0.06, 0.1) avg -8.3% (t -9.74); (0.08, 0.25, 'in') (0.06, 0.1) avg -8.02% (t -10.58)

## pre-game price bucket (hold): top settings on train, then checked on test

| Settings | Exit (tp/sl) | Train n | Train avg | Train t | Test n | Test avg | Test win % | Test t |
|---|---|---|---|---|---|---|---|---|
| (30, 0.3, 0.4) | hold | 453 | 3.9% | 0.64 | 217 | -3.24% | 35% | -0.37 |
| (240, 0.3, 0.4) | hold | 458 | 1.74% | 0.28 | 219 | -0.09% | 36% | -0.01 |
| (30, 0.4, 0.5) | hold | 596 | -3.22% | -0.76 | 327 | 1.82% | 48% | 0.31 |
| (240, 0.4, 0.5) | hold | 593 | -5.01% | -1.18 | 317 | 3.41% | 48% | 0.57 |
| (240, 0.5, 0.6) | hold | 621 | -5.91% | -1.74 | 329 | -9.65% | 51% | -2.04 |
| (30, 0.5, 0.6) | hold | 604 | -6.4% | -1.86 | 331 | -7.12% | 52% | -1.52 |

Worst on train: (30, 0.6, 0.7) (9, 9) avg -6.22% (t -2.05); (240, 0.7, 0.7999999999999999) (9, 9) avg -7.85% (t -2.95); (30, 0.7, 0.7999999999999999) (9, 9) avg -9.39% (t -3.54)

## Resting 'stink' bids below a calm price (maker, no fee on the buy)

| Bid below calm price | Phase | Exit | Train n | Train avg | Train t | Test n | Test avg | Test t | Fills by sport | Fills by month |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | pre | (0.1, 0.15) | 71 | -2.88% | -0.58 | 4 | 9.07% | 0.61 | {'nba': 4, 'ncaa-basketball': 18, 'soccer': 1, 'tennis': 52} | {'Oct': 55, 'Nov': 20} |
| 0.1 | pre | hold | 71 | 15.71% | 1.23 | 4 | -0.83% | -0.02 | {'nba': 4, 'ncaa-basketball': 18, 'soccer': 1, 'tennis': 52} | {'Oct': 55, 'Nov': 20} |
| 0.1 | in | (0.1, 0.15) | 606 | -14.86% | -9.03 | 366 | -15.22% | -7.29 | {'cfb': 90, 'epl': 89, 'nba': 107, 'ncaa-basketball': 103, 'nfl': 28, 'nhl': 323, 'soccer': 107, 'tennis': 104, 'ufc': 21} | {'Nov': 382, 'Oct': 336, 'Dec': 254} |
| 0.1 | in | hold | 606 | -11.42% | -2.8 | 366 | -6.07% | -1.13 | {'cfb': 90, 'epl': 89, 'nba': 107, 'ncaa-basketball': 103, 'nfl': 28, 'nhl': 323, 'soccer': 107, 'tennis': 104, 'ufc': 21} | {'Nov': 382, 'Oct': 336, 'Dec': 254} |
| 0.1 | any | (0.1, 0.15) | 675 | -13.58% | -8.65 | 369 | -15.05% | -7.24 | {'cfb': 90, 'epl': 89, 'nba': 111, 'ncaa-basketball': 119, 'nfl': 28, 'nhl': 323, 'soccer': 108, 'tennis': 155, 'ufc': 21} | {'Nov': 400, 'Oct': 390, 'Dec': 254} |
| 0.1 | any | hold | 675 | -8.35% | -2.14 | 369 | -6.23% | -1.17 | {'cfb': 90, 'epl': 89, 'nba': 111, 'ncaa-basketball': 119, 'nfl': 28, 'nhl': 323, 'soccer': 108, 'tennis': 155, 'ufc': 21} | {'Nov': 400, 'Oct': 390, 'Dec': 254} |
| 0.15 | pre | (0.1, 0.15) | 46 | 8.43% | 1.68 | 1 | 0% | 0 | {'ncaa-basketball': 4, 'soccer': 1, 'tennis': 42} | {'Nov': 4, 'Oct': 43} |
| 0.15 | pre | hold | 46 | 3.7% | 0.23 | 1 | 0% | 0 | {'ncaa-basketball': 4, 'soccer': 1, 'tennis': 42} | {'Nov': 4, 'Oct': 43} |
| 0.15 | in | (0.1, 0.15) | 321 | -10.49% | -4.33 | 198 | -9.02% | -3.03 | {'cfb': 17, 'epl': 71, 'nba': 41, 'ncaa-basketball': 28, 'nfl': 11, 'nhl': 178, 'soccer': 84, 'tennis': 75, 'ufc': 14} | {'Oct': 210, 'Nov': 163, 'Dec': 146} |
| 0.15 | in | hold | 321 | -10.37% | -1.81 | 198 | -1.77% | -0.23 | {'cfb': 17, 'epl': 71, 'nba': 41, 'ncaa-basketball': 28, 'nfl': 11, 'nhl': 178, 'soccer': 84, 'tennis': 75, 'ufc': 14} | {'Oct': 210, 'Nov': 163, 'Dec': 146} |
| 0.15 | any | (0.1, 0.15) | 364 | -8.23% | -3.65 | 199 | -8.83% | -2.98 | {'cfb': 17, 'epl': 71, 'nba': 41, 'ncaa-basketball': 32, 'nfl': 11, 'nhl': 178, 'soccer': 85, 'tennis': 114, 'ufc': 14} | {'Oct': 250, 'Nov': 167, 'Dec': 146} |
| 0.15 | any | hold | 364 | -8.42% | -1.54 | 199 | -1.24% | -0.16 | {'cfb': 17, 'epl': 71, 'nba': 41, 'ncaa-basketball': 32, 'nfl': 11, 'nhl': 178, 'soccer': 85, 'tennis': 114, 'ufc': 14} | {'Oct': 250, 'Nov': 167, 'Dec': 146} |
| 0.2 | pre | (0.1, 0.15) | 31 | 25.7% | 4.46 | 2 | 14.09% | 3.8 | {'ncaa-basketball': 4, 'tennis': 29} | {'Nov': 4, 'Oct': 29} |
| 0.2 | pre | hold | 31 | 31.61% | 1.46 | 2 | 21.0% | 890954544.3 | {'ncaa-basketball': 4, 'tennis': 29} | {'Nov': 4, 'Oct': 29} |
| 0.2 | in | (0.1, 0.15) | 145 | 8.84% | 2.2 | 102 | 3.24% | 0.67 | {'cfb': 5, 'epl': 48, 'nba': 24, 'ncaa-basketball': 17, 'nfl': 6, 'nhl': 41, 'soccer': 45, 'tennis': 51, 'ufc': 10} | {'Nov': 54, 'Oct': 110, 'Dec': 83} |
| 0.2 | in | hold | 145 | -0.93% | -0.11 | 102 | 10.8% | 0.99 | {'cfb': 5, 'epl': 48, 'nba': 24, 'ncaa-basketball': 17, 'nfl': 6, 'nhl': 41, 'soccer': 45, 'tennis': 51, 'ufc': 10} | {'Nov': 54, 'Oct': 110, 'Dec': 83} |
| 0.2 | any | (0.1, 0.15) | 177 | 12.05% | 3.46 | 104 | 3.45% | 0.72 | {'cfb': 5, 'epl': 48, 'nba': 24, 'ncaa-basketball': 21, 'nfl': 6, 'nhl': 41, 'soccer': 45, 'tennis': 81, 'ufc': 10} | {'Nov': 58, 'Oct': 140, 'Dec': 83} |
| 0.2 | any | hold | 177 | 5.24% | 0.66 | 104 | 11.0% | 1.02 | {'cfb': 5, 'epl': 48, 'nba': 24, 'ncaa-basketball': 21, 'nfl': 6, 'nhl': 41, 'soccer': 45, 'tennis': 81, 'ufc': 10} | {'Nov': 58, 'Oct': 140, 'Dec': 83} |
| 0.25 | pre | (0.1, 0.15) | 18 | 50.2% | 17.96 | 0 | 0% | 0 | {'tennis': 18} | {'Oct': 18} |
| 0.25 | pre | hold | 18 | 51.04% | 1.93 | 0 | 0% | 0 | {'tennis': 18} | {'Oct': 18} |
| 0.25 | in | (0.1, 0.15) | 81 | 23.39% | 4.0 | 64 | 25.48% | 4.58 | {'epl': 24, 'ncaa-basketball': 7, 'nfl': 4, 'nhl': 22, 'soccer': 22, 'tennis': 38, 'ufc': 9, 'cfb': 1, 'nba': 18} | {'Nov': 21, 'Oct': 67, 'Dec': 57} |
| 0.25 | in | hold | 81 | 17.37% | 1.46 | 64 | 19.52% | 1.48 | {'epl': 24, 'ncaa-basketball': 7, 'nfl': 4, 'nhl': 22, 'soccer': 22, 'tennis': 38, 'ufc': 9, 'cfb': 1, 'nba': 18} | {'Nov': 21, 'Oct': 67, 'Dec': 57} |
| 0.25 | any | (0.1, 0.15) | 100 | 28.73% | 5.87 | 64 | 25.48% | 4.58 | {'epl': 24, 'ncaa-basketball': 7, 'nfl': 4, 'nhl': 22, 'soccer': 22, 'tennis': 57, 'ufc': 9, 'cfb': 1, 'nba': 18} | {'Nov': 21, 'Oct': 86, 'Dec': 57} |
| 0.25 | any | hold | 100 | 24.34% | 2.26 | 64 | 19.52% | 1.48 | {'epl': 24, 'ncaa-basketball': 7, 'nfl': 4, 'nhl': 22, 'soccer': 22, 'tennis': 57, 'ufc': 9, 'cfb': 1, 'nba': 18} | {'Nov': 21, 'Oct': 86, 'Dec': 57} |

## By sport: momentum (5pt, 2-6h, any phase, tp10/sl15) and favorite 30m pre-game (hold), all dates

| Sport | Momentum n | Momentum avg | Momentum t | Favorite n | Favorite avg | Favorite t |
|---|---|---|---|---|---|---|
| cfb | 510 | -9.11% | -6.0 | 298 | -4.58% | -1.14 |
| epl | 224 | -5.34% | -2.08 | 214 | -8.03% | -1.76 |
| nba | 551 | -10.97% | -7.53 | 342 | -6.69% | -1.76 |
| ncaa-basketball | 562 | -6.44% | -4.3 | 317 | -20.7% | -4.97 |
| nfl | 151 | -12.47% | -4.73 | 100 | 0.11% | 0.02 |
| nhl | 541 | -6.86% | -4.2 | 416 | -0.39% | -0.1 |
| soccer | 403 | -8.78% | -4.31 | 307 | -6.12% | -1.53 |
| tennis | 440 | -17.2% | -9.72 | 253 | -13.36% | -2.88 |
| ufc | 49 | -16.18% | -1.95 | 84 | -0.72% | -0.09 |

## Calibration 30 min before start (all prices, no fees)

| Price bucket | Sides | Avg price | Won % |
|---|---|---|---|
| 0.05-0.15 | 207 | 0.107 | 14.0% |
| 0.15-0.25 | 461 | 0.206 | 25.4% |
| 0.25-0.35 | 670 | 0.298 | 33.9% |
| 0.35-0.45 | 837 | 0.402 | 40.7% |
| 0.45-0.55 | 970 | 0.500 | 50.0% |
| 0.55-0.65 | 834 | 0.598 | 59.4% |
| 0.65-0.75 | 669 | 0.702 | 66.1% |
| 0.75-0.85 | 465 | 0.794 | 74.6% |
| 0.85-0.95 | 203 | 0.894 | 86.2% |
| 0.95-1.05 | 35 | 0.985 | 97.1% |
