# Strategy Lab results

PASS = 60+ bets per half, +3% or better per bet in both halves, t >= 2, under 30% of exits within 10 min.

| Date | Idea | Bets | Avg/bet | Train | Test | t | Quick exits | Result | Note |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-19 | underdog_20_35 | 714 | 14.58% | 13.46% | 16.65% | 2.33 | 0% | **PASS** | Live rule: buy a 20-35c side 4h before start (NHL/NFL/tennis skipped). |
| 2026-12-19 | favorite_late_drift | 71 | -0.88% | -3.51% | 8.13% | -0.1 | 0% | fail | Buy a 55-75c favorite 30 min before start if it rose 3+ pts over the prior 3h. |
