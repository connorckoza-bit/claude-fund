# Polymarket backtest analysis (2026-12-20 10:57 UTC)

2659 markets ({'cfb': 400, 'epl': 253, 'nba': 400, 'ncaa-basketball': 400, 'nfl': 118, 'nhl': 400, 'soccer': 385, 'tennis': 214, 'ufc': 89}); train = games before Nov 23, test = after. Real-bot rules and fees. Avg return is per $3 bet. t above ~2 on BOTH halves = likely real.

## momentum: top settings on train, then checked on test

| Settings | Exit (tp/sl) | Train n | Train avg | Train t | Test n | Test avg | Test win % | Test t |
|---|---|---|---|---|---|---|---|---|
| (0.03, (0.5, 1), 'pre') | hold | 687 | -2.82% | -0.8 | 278 | 8.03% | 59% | 1.43 |
| (0.03, (2, 6), 'pre') | hold | 823 | -2.58% | -0.81 | 413 | 2.14% | 55% | 0.46 |
| (0.08, (0.5, 1), 'pre') | hold | 202 | -5.27% | -0.83 | 47 | -5.78% | 53% | -0.43 |
| (0.08, (1, 2), 'pre') | hold | 198 | -5.32% | -0.84 | 53 | -14.49% | 51% | -1.25 |
| (0.05, (0.5, 1), 'pre') | hold | 319 | -4.34% | -0.86 | 100 | -8.85% | 49% | -0.93 |
| (0.03, (1, 2), 'pre') | hold | 742 | -3.79% | -1.13 | 330 | 4.33% | 56% | 0.84 |

Worst on train: (0.05, (1, 2), 'any') (0.06, 0.1) avg -10.46% (t -16.65); (0.03, (0.5, 1), 'any') (0.06, 0.1) avg -10.07% (t -16.78); (0.05, (0.5, 1), 'any') (0.06, 0.1) avg -10.86% (t -17.54)

## fade a drop: top settings on train, then checked on test

| Settings | Exit (tp/sl) | Train n | Train avg | Train t | Test n | Test avg | Test win % | Test t |
|---|---|---|---|---|---|---|---|---|
| (0.12, 0.25, 'pre') | (0.06, 0.1) | 101 | 11.35% | 3.53 | 16 | 3.88% | 88% | 0.71 |
| (0.2, 1, 'pre') | (0.06, 0.1) | 31 | 27.75% | 3.22 | 3 | 5.71% | 100% | 8.1 |
| (0.2, 0.25, 'pre') | (0.06, 0.1) | 31 | 22.2% | 2.97 | 3 | 5.71% | 100% | 8.13 |
| (0.2, 1, 'pre') | (0.1, 0.15) | 31 | 27.28% | 2.95 | 3 | -6.56% | 67% | -0.34 |
| (0.2, 0.25, 'pre') | (0.1, 0.15) | 31 | 23.24% | 2.84 | 3 | -7.23% | 67% | -0.37 |
| (0.2, 2, 'pre') | (0.06, 0.1) | 31 | 26.42% | 2.84 | 2 | 6.02% | 100% | 5.49 |

Worst on train: (0.08, 0.25, 'any') (0.06, 0.1) avg -7.31% (t -9.62); (0.12, 0.25, 'in') (0.06, 0.1) avg -9.19% (t -10.72); (0.08, 0.25, 'in') (0.06, 0.1) avg -8.71% (t -11.32)

## pre-game price bucket (hold): top settings on train, then checked on test

| Settings | Exit (tp/sl) | Train n | Train avg | Train t | Test n | Test avg | Test win % | Test t |
|---|---|---|---|---|---|---|---|---|
| (30, 0.3, 0.4) | hold | 441 | 2.96% | 0.48 | 214 | -5.3% | 35% | -0.61 |
| (240, 0.3, 0.4) | hold | 442 | 1.98% | 0.32 | 215 | -1.9% | 35% | -0.21 |
| (30, 0.4, 0.5) | hold | 589 | -1.14% | -0.27 | 323 | 2.46% | 48% | 0.42 |
| (240, 0.4, 0.5) | hold | 583 | -3.56% | -0.83 | 314 | 3.11% | 48% | 0.52 |
| (240, 0.5, 0.6) | hold | 602 | -6.19% | -1.79 | 326 | -9.88% | 51% | -2.08 |
| (30, 0.5, 0.6) | hold | 583 | -6.97% | -1.99 | 328 | -7.95% | 52% | -1.69 |

Worst on train: (240, 0.6, 0.7) (9, 9) avg -7.89% (t -2.53); (240, 0.7, 0.7999999999999999) (9, 9) avg -8.38% (t -3.11); (30, 0.7, 0.7999999999999999) (9, 9) avg -9.62% (t -3.59)

## Resting 'stink' bids below a calm price (maker, no fee on the buy)

| Bid below calm price | Phase | Exit | Train n | Train avg | Train t | Test n | Test avg | Test t | Fills by sport | Fills by month |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.1 | pre | (0.1, 0.15) | 53 | -3.76% | -0.64 | 4 | 9.07% | 0.61 | {'nba': 4, 'ncaa-basketball': 18, 'soccer': 1, 'tennis': 34} | {'Oct': 37, 'Nov': 20} |
| 0.1 | pre | hold | 53 | 12.57% | 0.85 | 4 | -0.83% | -0.02 | {'nba': 4, 'ncaa-basketball': 18, 'soccer': 1, 'tennis': 34} | {'Oct': 37, 'Nov': 20} |
| 0.1 | in | (0.1, 0.15) | 596 | -16.61% | -9.89 | 366 | -14.31% | -6.84 | {'cfb': 93, 'epl': 91, 'nba': 108, 'ncaa-basketball': 103, 'nfl': 28, 'nhl': 324, 'soccer': 116, 'tennis': 78, 'ufc': 21} | {'Nov': 378, 'Oct': 325, 'Dec': 259} |
| 0.1 | in | hold | 596 | -15.87% | -3.88 | 366 | -4.6% | -0.86 | {'cfb': 93, 'epl': 91, 'nba': 108, 'ncaa-basketball': 103, 'nfl': 28, 'nhl': 324, 'soccer': 116, 'tennis': 78, 'ufc': 21} | {'Nov': 378, 'Oct': 325, 'Dec': 259} |
| 0.1 | any | (0.1, 0.15) | 649 | -15.44% | -9.53 | 369 | -14.15% | -6.79 | {'cfb': 93, 'epl': 91, 'nba': 112, 'ncaa-basketball': 119, 'nfl': 28, 'nhl': 324, 'soccer': 117, 'tennis': 113, 'ufc': 21} | {'Nov': 396, 'Oct': 363, 'Dec': 259} |
| 0.1 | any | hold | 649 | -13.32% | -3.37 | 369 | -4.78% | -0.89 | {'cfb': 93, 'epl': 91, 'nba': 112, 'ncaa-basketball': 119, 'nfl': 28, 'nhl': 324, 'soccer': 117, 'tennis': 113, 'ufc': 21} | {'Nov': 396, 'Oct': 363, 'Dec': 259} |
| 0.15 | pre | (0.1, 0.15) | 32 | 8.53% | 1.37 | 1 | 0% | 0 | {'ncaa-basketball': 4, 'soccer': 1, 'tennis': 28} | {'Nov': 4, 'Oct': 29} |
| 0.15 | pre | hold | 32 | -2.01% | -0.1 | 1 | 0% | 0 | {'ncaa-basketball': 4, 'soccer': 1, 'tennis': 28} | {'Nov': 4, 'Oct': 29} |
| 0.15 | in | (0.1, 0.15) | 315 | -13.09% | -5.23 | 199 | -7.39% | -2.47 | {'cfb': 20, 'epl': 73, 'nba': 40, 'ncaa-basketball': 28, 'nfl': 11, 'nhl': 180, 'soccer': 93, 'tennis': 55, 'ufc': 14} | {'Oct': 202, 'Nov': 161, 'Dec': 151} |
| 0.15 | in | hold | 315 | -14.84% | -2.52 | 199 | -0.5% | -0.07 | {'cfb': 20, 'epl': 73, 'nba': 40, 'ncaa-basketball': 28, 'nfl': 11, 'nhl': 180, 'soccer': 93, 'tennis': 55, 'ufc': 14} | {'Oct': 202, 'Nov': 161, 'Dec': 151} |
| 0.15 | any | (0.1, 0.15) | 346 | -11.07% | -4.66 | 200 | -7.2% | -2.42 | {'cfb': 20, 'epl': 73, 'nba': 40, 'ncaa-basketball': 32, 'nfl': 11, 'nhl': 180, 'soccer': 94, 'tennis': 82, 'ufc': 14} | {'Oct': 230, 'Nov': 165, 'Dec': 151} |
| 0.15 | any | hold | 346 | -13.61% | -2.41 | 200 | 0.01% | 0.0 | {'cfb': 20, 'epl': 73, 'nba': 40, 'ncaa-basketball': 32, 'nfl': 11, 'nhl': 180, 'soccer': 94, 'tennis': 82, 'ufc': 14} | {'Oct': 230, 'Nov': 165, 'Dec': 151} |
| 0.2 | pre | (0.1, 0.15) | 20 | 29.15% | 4.22 | 2 | 14.09% | 3.8 | {'ncaa-basketball': 4, 'tennis': 18} | {'Nov': 4, 'Oct': 18} |
| 0.2 | pre | hold | 20 | 32.45% | 1.12 | 2 | 21.0% | 890954544.3 | {'ncaa-basketball': 4, 'tennis': 18} | {'Nov': 4, 'Oct': 18} |
| 0.2 | in | (0.1, 0.15) | 141 | 3.39% | 0.81 | 104 | 4.74% | 0.99 | {'cfb': 8, 'epl': 49, 'nba': 23, 'ncaa-basketball': 17, 'nfl': 6, 'nhl': 41, 'soccer': 53, 'tennis': 38, 'ufc': 10} | {'Oct': 107, 'Nov': 52, 'Dec': 86} |
| 0.2 | in | hold | 141 | -12.47% | -1.43 | 104 | 13.61% | 1.27 | {'cfb': 8, 'epl': 49, 'nba': 23, 'ncaa-basketball': 17, 'nfl': 6, 'nhl': 41, 'soccer': 53, 'tennis': 38, 'ufc': 10} | {'Oct': 107, 'Nov': 52, 'Dec': 86} |
| 0.2 | any | (0.1, 0.15) | 162 | 6.88% | 1.81 | 106 | 4.91% | 1.05 | {'cfb': 8, 'epl': 49, 'nba': 23, 'ncaa-basketball': 21, 'nfl': 6, 'nhl': 41, 'soccer': 53, 'tennis': 57, 'ufc': 10} | {'Oct': 126, 'Nov': 56, 'Dec': 86} |
| 0.2 | any | hold | 162 | -6.35% | -0.75 | 106 | 13.75% | 1.3 | {'cfb': 8, 'epl': 49, 'nba': 23, 'ncaa-basketball': 21, 'nfl': 6, 'nhl': 41, 'soccer': 53, 'tennis': 57, 'ufc': 10} | {'Oct': 126, 'Nov': 56, 'Dec': 86} |
| 0.25 | pre | (0.1, 0.15) | 10 | 55.39% | 13.78 | 0 | 0% | 0 | {'tennis': 10} | {'Oct': 10} |
| 0.25 | pre | hold | 10 | 53.27% | 1.28 | 0 | 0% | 0 | {'tennis': 10} | {'Oct': 10} |
| 0.25 | in | (0.1, 0.15) | 73 | 12.19% | 1.8 | 67 | 26.29% | 4.94 | {'epl': 25, 'ncaa-basketball': 7, 'nfl': 4, 'nhl': 23, 'soccer': 23, 'tennis': 28, 'ufc': 9, 'cfb': 4, 'nba': 17} | {'Nov': 21, 'Oct': 59, 'Dec': 60} |
| 0.25 | in | hold | 73 | -4.34% | -0.34 | 67 | 22.61% | 1.77 | {'epl': 25, 'ncaa-basketball': 7, 'nfl': 4, 'nhl': 23, 'soccer': 23, 'tennis': 28, 'ufc': 9, 'cfb': 4, 'nba': 17} | {'Nov': 21, 'Oct': 59, 'Dec': 60} |
| 0.25 | any | (0.1, 0.15) | 84 | 18.07% | 2.94 | 67 | 26.29% | 4.94 | {'epl': 25, 'ncaa-basketball': 7, 'nfl': 4, 'nhl': 23, 'soccer': 23, 'tennis': 39, 'ufc': 9, 'cfb': 4, 'nba': 17} | {'Nov': 21, 'Oct': 70, 'Dec': 60} |
| 0.25 | any | hold | 84 | 3.86% | 0.32 | 67 | 22.61% | 1.77 | {'epl': 25, 'ncaa-basketball': 7, 'nfl': 4, 'nhl': 23, 'soccer': 23, 'tennis': 39, 'ufc': 9, 'cfb': 4, 'nba': 17} | {'Nov': 21, 'Oct': 70, 'Dec': 60} |

## By sport: momentum (5pt, 2-6h, any phase, tp10/sl15) and favorite 30m pre-game (hold), all dates

| Sport | Momentum n | Momentum avg | Momentum t | Favorite n | Favorite avg | Favorite t |
|---|---|---|---|---|---|---|
| cfb | 511 | -9.53% | -6.29 | 296 | -4.13% | -1.03 |
| epl | 227 | -5.68% | -2.23 | 217 | -7.94% | -1.75 |
| nba | 570 | -10.7% | -7.55 | 353 | -5.5% | -1.47 |
| ncaa-basketball | 562 | -6.44% | -4.3 | 317 | -20.7% | -4.97 |
| nfl | 154 | -11.73% | -4.47 | 101 | 0.56% | 0.08 |
| nhl | 540 | -7.36% | -4.46 | 418 | -1.56% | -0.41 |
| soccer | 410 | -9.0% | -4.3 | 301 | -9.21% | -2.29 |
| tennis | 328 | -17.12% | -8.59 | 192 | -14.34% | -2.71 |
| ufc | 49 | -16.18% | -1.95 | 84 | -0.72% | -0.09 |

## Calibration 30 min before start (all prices, no fees)

| Price bucket | Sides | Avg price | Won % |
|---|---|---|---|
| 0.05-0.15 | 203 | 0.107 | 14.8% |
| 0.15-0.25 | 455 | 0.205 | 25.5% |
| 0.25-0.35 | 661 | 0.298 | 34.3% |
| 0.35-0.45 | 824 | 0.403 | 40.7% |
| 0.45-0.55 | 940 | 0.500 | 50.0% |
| 0.55-0.65 | 822 | 0.598 | 59.4% |
| 0.65-0.75 | 660 | 0.702 | 65.6% |
| 0.75-0.85 | 459 | 0.795 | 74.5% |
| 0.85-0.95 | 199 | 0.894 | 85.4% |
| 0.95-1.05 | 35 | 0.985 | 97.1% |
