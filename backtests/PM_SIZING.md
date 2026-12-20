# Bet sizing test (Dec 20): 2,000 simulated paths, ~11.6 bets/day, from $123.66, real bets blended in

| Case | Days | Plan | Median | Bad month (p10) | Chance up | Typical worst dip |
|---|---|---|---|---|---|---|
| edge holds | 30 | current 1/2/3% by price | +12% | -47% | 58% | 40% |
| edge holds | 30 | half of current | +10% | -24% | 63% | 22% |
| edge holds | 30 | flat 1% | +2% | -28% | 53% | 23% |
| edge holds | 30 | flat 0.5% | +2% | -14% | 56% | 12% |
| edge holds | 30 | double current | +24% | -79% | 56% | 57% |
| edge holds | 90 | current 1/2/3% by price | +49% | -62% | 64% | 58% |
| edge holds | 90 | half of current | +34% | -30% | 72% | 35% |
| edge holds | 90 | flat 1% | +10% | -43% | 57% | 39% |
| edge holds | 90 | flat 0.5% | +8% | -22% | 62% | 21% |
| edge holds | 90 | double current | +69% | -94% | 60% | 77% |
| cautious | 30 | current 1/2/3% by price | -21% | -63% | 35% | 49% |
| cautious | 30 | half of current | -8% | -36% | 40% | 27% |
| cautious | 30 | flat 1% | -14% | -40% | 32% | 29% |
| cautious | 30 | flat 0.5% | -6% | -22% | 34% | 15% |
| cautious | 30 | double current | -45% | -91% | 34% | 73% |
| cautious | 90 | current 1/2/3% by price | -52% | -87% | 24% | 76% |
| cautious | 90 | half of current | -21% | -58% | 32% | 48% |
| cautious | 90 | flat 1% | -35% | -66% | 18% | 53% |
| cautious | 90 | flat 0.5% | -17% | -40% | 22% | 30% |
| cautious | 90 | double current | -89% | -99% | 20% | 96% |

Recommendation: half of current (0.5/1/1.5% by price band). Keeps most of the growth if the edge holds, roughly halves the dips, and loses far less if it doesn't. Rerun: PYTHONPATH=. python3 tools/sizing_test.py
