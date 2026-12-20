# Own win-probability model vs the sportsbook, as the underdog rule's yardstick (Dec 20)

Matched Polymarket game markets to ESPN games (markets / matched / outcome agrees):
- nba: 400 / 400 / 400
- cfb: 400 / 230 / 230
- ncaa-basketball: 400 / 243 / 243
- nhl: 400 / 301 / 301
- nfl: 118 / 111 / 111

Columns: bets | win rate | average return per bet (t-stat) | return with the live sizing (1-1.5% base + 0.5% per point of gap, max 4%).

## Live sports (NBA, college basketball, college football)

| Rule | half | bets | win | avg/bet | sized |
|---|---|---|---|---|---|
| All dogs, sized by book gap (live today) | all | 306 | 41% | +18.5% (t +2.2) | +18.5% |
| All dogs, sized by book gap (live today) | 1st | 151 | 39% | +17.3% (t +1.4) | +15.9% |
| All dogs, sized by book gap (live today) | 2nd | 155 | 43% | +19.8% (t +1.7) | +20.9% |
| All dogs, sized by model gap | all | 306 | 41% | +18.5% (t +2.2) | +17.9% |
| All dogs, sized by model gap | 1st | 151 | 39% | +17.3% (t +1.4) | +14.0% |
| All dogs, sized by model gap | 2nd | 155 | 43% | +19.8% (t +1.7) | +21.5% |
| Only when book > price | all | 134 | 42% | +26.2% (t +2.0) | +22.3% |
| Only when book > price | 1st | 64 | 47% | +47.1% (t +2.3) | +34.8% |
| Only when book > price | 2nd | 70 | 37% | +7.1% (t +0.4) | +12.3% |
| Only when model > price | all | 173 | 40% | +15.1% (t +1.4) | +16.1% |
| Only when model > price | 1st | 88 | 38% | +8.0% (t +0.5) | +10.4% |
| Only when model > price | 2nd | 85 | 42% | +22.3% (t +1.4) | +21.6% |
| Only when model > price + 5 | all | 122 | 43% | +25.0% (t +1.9) | +24.6% |
| Only when model > price + 5 | 1st | 57 | 40% | +14.7% (t +0.8) | +14.7% |
| Only when model > price + 5 | 2nd | 65 | 46% | +33.9% (t +1.8) | +33.3% |
| Only when book AND model > price | all | 80 | 42% | +27.0% (t +1.6) | +21.8% |
| Only when book AND model > price | 1st | 39 | 44% | +33.5% (t +1.3) | +19.8% |
| Only when book AND model > price | 2nd | 41 | 41% | +20.7% (t +0.9) | +23.5% |
| Model > price but book <= price | all | 93 | 38% | +4.8% (t +0.3) | +3.2% |
| Model > price but book <= price | 1st | 49 | 33% | -12.3% (t -0.7) | -12.7% |
| Model > price but book <= price | 2nd | 44 | 43% | +23.8% (t +1.1) | +20.1% |
| Book > price but model <= price | all | 54 | 41% | +25.1% (t +1.2) | +23.2% |
| Book > price but model <= price | 1st | 25 | 52% | +68.2% (t +2.0) | +62.8% |
| Book > price but model <= price | 2nd | 29 | 31% | -12.1% (t -0.5) | -2.7% |

## All five sports

| Rule | half | bets | win | avg/bet | sized |
|---|---|---|---|---|---|
| All dogs, sized by book gap (live today) | all | 391 | 38% | +10.3% (t +1.4) | +10.6% |
| All dogs, sized by book gap (live today) | 1st | 188 | 36% | +7.0% (t +0.7) | +6.5% |
| All dogs, sized by book gap (live today) | 2nd | 203 | 39% | +13.5% (t +1.3) | +14.1% |
| All dogs, sized by model gap | all | 391 | 38% | +10.3% (t +1.4) | +9.1% |
| All dogs, sized by model gap | 1st | 188 | 36% | +7.0% (t +0.7) | +3.2% |
| All dogs, sized by model gap | 2nd | 203 | 39% | +13.5% (t +1.3) | +14.5% |
| Only when book > price | all | 161 | 40% | +22.2% (t +1.9) | +18.6% |
| Only when book > price | 1st | 77 | 43% | +33.2% (t +1.8) | +25.1% |
| Only when book > price | 2nd | 84 | 38% | +12.2% (t +0.8) | +13.3% |
| Only when model > price | all | 221 | 37% | +6.6% (t +0.7) | +7.3% |
| Only when model > price | 1st | 112 | 34% | -1.8% (t -0.1) | -0.7% |
| Only when model > price | 2nd | 109 | 39% | +15.2% (t +1.1) | +15.0% |
| Only when model > price + 5 | all | 141 | 39% | +12.7% (t +1.0) | +12.4% |
| Only when model > price + 5 | 1st | 66 | 35% | -0.9% (t -0.1) | -0.9% |
| Only when model > price + 5 | 2nd | 75 | 43% | +24.7% (t +1.4) | +24.2% |
| Only when book AND model > price | all | 94 | 40% | +20.8% (t +1.3) | +15.8% |
| Only when book AND model > price | 1st | 47 | 40% | +22.8% (t +1.0) | +12.6% |
| Only when book AND model > price | 2nd | 47 | 40% | +18.8% (t +0.9) | +18.9% |
| Model > price but book <= price | all | 127 | 34% | -3.9% (t -0.3) | -5.1% |
| Model > price but book <= price | 1st | 65 | 29% | -19.5% (t -1.2) | -20.6% |
| Model > price but book <= price | 2nd | 62 | 39% | +12.5% (t +0.7) | +10.5% |
| Book > price but model <= price | all | 67 | 40% | +24.3% (t +1.3) | +22.8% |
| Book > price but model <= price | 1st | 30 | 47% | +49.4% (t +1.6) | +48.6% |
| Book > price but model <= price | 2nd | 37 | 35% | +3.9% (t +0.2) | +6.1% |

## nba

| Rule | half | bets | win | avg/bet | sized |
|---|---|---|---|---|---|
| All dogs, sized by book gap (live today) | all | 124 | 31% | +1.1% (t +0.1) | -1.1% |
| All dogs, sized by book gap (live today) | 1st | 68 | 31% | -2.0% (t -0.1) | +1.0% |
| All dogs, sized by book gap (live today) | 2nd | 56 | 32% | +4.8% (t +0.2) | -3.4% |
| All dogs, sized by model gap | all | 124 | 31% | +1.1% (t +0.1) | -2.6% |
| All dogs, sized by model gap | 1st | 68 | 31% | -2.0% (t -0.1) | -14.8% |
| All dogs, sized by model gap | 2nd | 56 | 32% | +4.8% (t +0.2) | +11.5% |
| Only when book > price | all | 52 | 33% | +5.6% (t +0.3) | -0.0% |
| Only when book > price | 1st | 29 | 38% | +23.3% (t +0.8) | +16.8% |
| Only when book > price | 2nd | 23 | 26% | -16.7% (t -0.6) | -17.9% |
| Only when model > price | all | 68 | 29% | -5.0% (t -0.3) | -7.5% |
| Only when model > price | 1st | 40 | 25% | -21.5% (t -1.0) | -28.0% |
| Only when model > price | 2nd | 28 | 36% | +18.6% (t +0.6) | +17.4% |
| Only when model > price + 5 | all | 43 | 28% | -9.1% (t -0.4) | -9.7% |
| Only when model > price + 5 | 1st | 21 | 14% | -54.3% (t -2.2) | -54.3% |
| Only when model > price + 5 | 2nd | 22 | 41% | +34.0% (t +1.0) | +33.1% |
| Only when book AND model > price | all | 34 | 35% | +13.8% (t +0.5) | +7.1% |
| Only when book AND model > price | 1st | 21 | 33% | +6.5% (t +0.2) | -2.3% |
| Only when book AND model > price | 2nd | 13 | 38% | +25.5% (t +0.6) | +21.2% |
| Model > price but book <= price | all | 34 | 24% | -23.7% (t -1.0) | -26.0% |
| Model > price but book <= price | 1st | 19 | 16% | -52.5% (t -2.0) | -64.5% |
| Model > price but book <= price | 2nd | 15 | 33% | +12.7% (t +0.3) | +15.1% |
| Book > price but model <= price | all | 18 | 28% | -9.8% (t -0.3) | -13.0% |
| Book > price but model <= price | 1st | 8 | 50% | +67.3% (t +1.1) | +75.0% |
| Book > price but model <= price | 2nd | 10 | 10% | -71.5% (t -2.5) | -61.9% |

## cfb

| Rule | half | bets | win | avg/bet | sized |
|---|---|---|---|---|---|
| All dogs, sized by book gap (live today) | all | 62 | 37% | +19.6% (t +1.0) | +19.0% |
| All dogs, sized by book gap (live today) | 1st | 45 | 40% | +30.4% (t +1.3) | +27.5% |
| All dogs, sized by book gap (live today) | 2nd | 17 | 29% | -9.2% (t -0.3) | -0.3% |
| All dogs, sized by model gap | all | 62 | 37% | +19.6% (t +1.0) | +29.3% |
| All dogs, sized by model gap | 1st | 45 | 40% | +30.4% (t +1.3) | +43.7% |
| All dogs, sized by model gap | 2nd | 17 | 29% | -9.2% (t -0.3) | -9.9% |
| Only when book > price | all | 30 | 47% | +51.5% (t +1.7) | +43.9% |
| Only when book > price | 1st | 20 | 50% | +65.7% (t +1.7) | +55.2% |
| Only when book > price | 2nd | 10 | 40% | +23.1% (t +0.5) | +24.3% |
| Only when model > price | all | 34 | 38% | +22.1% (t +0.8) | +35.6% |
| Only when model > price | 1st | 25 | 44% | +40.2% (t +1.2) | +54.3% |
| Only when model > price | 2nd | 9 | 22% | -28.1% (t -0.6) | -17.3% |
| Only when model > price + 5 | all | 24 | 50% | +60.4% (t +1.8) | +60.4% |
| Only when model > price + 5 | 1st | 18 | 56% | +77.9% (t +2.0) | +77.9% |
| Only when model > price + 5 | 2nd | 6 | 33% | +7.8% (t +0.1) | +7.8% |
| Only when book AND model > price | all | 15 | 47% | +50.5% (t +1.2) | +32.4% |
| Only when book AND model > price | 1st | 10 | 60% | +92.3% (t +1.7) | +79.8% |
| Only when book AND model > price | 2nd | 5 | 20% | -33.1% (t -0.5) | -57.0% |
| Model > price but book <= price | all | 19 | 32% | -0.3% (t -0.0) | +9.5% |
| Model > price but book <= price | 1st | 15 | 33% | +5.4% (t +0.1) | +13.5% |
| Model > price but book <= price | 2nd | 4 | 25% | -21.8% (t -0.3) | -6.3% |
| Book > price but model <= price | all | 15 | 47% | +52.5% (t +1.2) | +57.3% |
| Book > price but model <= price | 1st | 10 | 40% | +39.0% (t +0.7) | +25.1% |
| Book > price but model <= price | 2nd | 5 | 60% | +79.4% (t +1.1) | +108.1% |

## ncaa-basketball

| Rule | half | bets | win | avg/bet | sized |
|---|---|---|---|---|---|
| All dogs, sized by book gap (live today) | all | 120 | 52% | +36.0% (t +2.9) | +37.7% |
| All dogs, sized by book gap (live today) | 1st | 38 | 53% | +36.1% (t +1.6) | +29.1% |
| All dogs, sized by book gap (live today) | 2nd | 82 | 52% | +36.0% (t +2.4) | +41.5% |
| All dogs, sized by model gap | all | 120 | 52% | +36.0% (t +2.9) | +31.1% |
| All dogs, sized by model gap | 1st | 38 | 53% | +36.1% (t +1.6) | +26.0% |
| All dogs, sized by model gap | 2nd | 82 | 52% | +36.0% (t +2.4) | +33.5% |
| Only when book > price | all | 52 | 48% | +32.2% (t +1.6) | +33.8% |
| Only when book > price | 1st | 15 | 60% | +68.2% (t +1.8) | +44.7% |
| Only when book > price | 2nd | 37 | 43% | +17.6% (t +0.8) | +29.7% |
| Only when model > price | all | 71 | 51% | +30.9% (t +1.9) | +28.0% |
| Only when model > price | 1st | 23 | 52% | +24.5% (t +0.9) | +22.0% |
| Only when model > price | 2nd | 48 | 50% | +33.9% (t +1.7) | +30.9% |
| Only when model > price + 5 | all | 55 | 53% | +36.1% (t +2.0) | +35.8% |
| Only when model > price + 5 | 1st | 18 | 56% | +32.1% (t +1.1) | +32.1% |
| Only when model > price + 5 | 2nd | 37 | 51% | +38.1% (t +1.7) | +37.6% |
| Only when book AND model > price | all | 31 | 48% | +30.1% (t +1.2) | +32.6% |
| Only when book AND model > price | 1st | 8 | 50% | +30.9% (t +0.6) | +7.0% |
| Only when book AND model > price | 2nd | 23 | 48% | +29.8% (t +1.0) | +41.7% |
| Model > price but book <= price | all | 40 | 52% | +31.5% (t +1.5) | +24.2% |
| Model > price but book <= price | 1st | 15 | 53% | +21.0% (t +0.7) | +19.5% |
| Model > price but book <= price | 2nd | 25 | 52% | +37.8% (t +1.4) | +27.2% |
| Book > price but model <= price | all | 21 | 48% | +35.4% (t +1.1) | +35.7% |
| Book > price but model <= price | 1st | 7 | 71% | +110.9% (t +1.9) | +95.2% |
| Book > price but model <= price | 2nd | 14 | 36% | -2.3% (t -0.1) | +10.0% |

## nhl

| Rule | half | bets | win | avg/bet | sized |
|---|---|---|---|---|---|
| All dogs, sized by book gap (live today) | all | 48 | 29% | -9.9% (t -0.5) | -12.6% |
| All dogs, sized by book gap (live today) | 1st | 21 | 24% | -29.3% (t -1.0) | -29.1% |
| All dogs, sized by book gap (live today) | 2nd | 27 | 33% | +5.2% (t +0.2) | +0.0% |
| All dogs, sized by model gap | all | 48 | 29% | -9.9% (t -0.5) | -17.7% |
| All dogs, sized by model gap | 1st | 21 | 24% | -29.3% (t -1.0) | -45.4% |
| All dogs, sized by model gap | 2nd | 27 | 33% | +5.2% (t +0.2) | +6.1% |
| Only when book > price | all | 14 | 36% | +10.4% (t +0.3) | +5.0% |
| Only when book > price | 1st | 6 | 17% | -53.8% (t -1.2) | -46.2% |
| Only when book > price | 2nd | 8 | 50% | +58.6% (t +1.0) | +42.3% |
| Only when model > price | all | 27 | 26% | -23.9% (t -0.9) | -23.1% |
| Only when model > price | 1st | 14 | 14% | -59.2% (t -2.1) | -62.1% |
| Only when model > price | 2nd | 13 | 38% | +14.1% (t +0.3) | +16.1% |
| Only when model > price + 5 | all | 7 | 14% | -50.5% (t -1.0) | -50.5% |
| Only when model > price + 5 | 1st | 4 | 0% | -100.0% (t -inf) | -100.0% |
| Only when model > price + 5 | 2nd | 3 | 33% | +15.4% (t +0.1) | +15.4% |
| Only when book AND model > price | all | 8 | 25% | -21.1% (t -0.4) | -32.8% |
| Only when book AND model > price | 1st | 4 | 0% | -100.0% (t -inf) | -100.0% |
| Only when book AND model > price | 2nd | 4 | 50% | +57.9% (t +0.6) | +24.4% |
| Model > price but book <= price | all | 19 | 26% | -25.1% (t -0.8) | -26.3% |
| Model > price but book <= price | 1st | 10 | 20% | -42.9% (t -1.1) | -45.3% |
| Model > price but book <= price | 2nd | 9 | 33% | -5.3% (t -0.1) | -7.2% |
| Book > price but model <= price | all | 6 | 50% | +52.4% (t +0.8) | +63.0% |
| Book > price but model <= price | 1st | 2 | 50% | +38.6% (t +0.3) | +59.0% |
| Book > price but model <= price | 2nd | 4 | 50% | +59.3% (t +0.6) | +65.4% |

## nfl

| Rule | half | bets | win | avg/bet | sized |
|---|---|---|---|---|---|
| All dogs, sized by book gap (live today) | all | 37 | 22% | -31.1% (t -1.4) | -32.2% |
| All dogs, sized by book gap (live today) | 1st | 16 | 19% | -42.4% (t -1.4) | -39.3% |
| All dogs, sized by book gap (live today) | 2nd | 21 | 24% | -22.5% (t -0.7) | -26.4% |
| All dogs, sized by model gap | all | 37 | 22% | -31.1% (t -1.4) | -38.1% |
| All dogs, sized by model gap | 1st | 16 | 19% | -42.4% (t -1.4) | -40.9% |
| All dogs, sized by model gap | 2nd | 21 | 24% | -22.5% (t -0.7) | -35.8% |
| Only when book > price | all | 13 | 31% | -6.2% (t -0.2) | -10.8% |
| Only when book > price | 1st | 7 | 29% | -19.6% (t -0.4) | -8.4% |
| Only when book > price | 2nd | 6 | 33% | +9.6% (t +0.1) | -13.7% |
| Only when model > price | all | 21 | 24% | -23.9% (t -0.8) | -37.0% |
| Only when model > price | 1st | 10 | 30% | -7.8% (t -0.2) | -28.3% |
| Only when model > price | 2nd | 11 | 18% | -38.6% (t -0.9) | -45.1% |
| Only when model > price + 5 | all | 12 | 8% | -74.7% (t -3.0) | -74.7% |
| Only when model > price + 5 | 1st | 5 | 0% | -100.0% (t -inf) | -100.0% |
| Only when model > price + 5 | 2nd | 7 | 14% | -56.7% (t -1.3) | -56.7% |
| Only when book AND model > price | all | 6 | 33% | -6.2% (t -0.1) | -4.1% |
| Only when book AND model > price | 1st | 4 | 50% | +40.6% (t +0.5) | +41.2% |
| Only when book AND model > price | 2nd | 2 | 0% | -100.0% (t -inf) | -100.0% |
| Model > price but book <= price | all | 15 | 20% | -31.0% (t -0.8) | -40.2% |
| Model > price but book <= price | 1st | 6 | 17% | -40.2% (t -0.7) | -55.7% |
| Model > price but book <= price | 2nd | 9 | 22% | -24.9% (t -0.5) | -29.1% |
| Book > price but model <= price | all | 7 | 29% | -6.1% (t -0.1) | -18.0% |
| Book > price but model <= price | 1st | 3 | 0% | -100.0% (t -inf) | -100.0% |
| Book > price but model <= price | 2nd | 4 | 50% | +64.4% (t +0.7) | +33.9% |

## How well each source predicts these underdogs

| Source | avg probability | actual win rate | log loss |
|---|---|---|---|
| ask | 32.4% | 37.6% | 0.6551 |
| book | 32.2% | 37.6% | 0.6566 |
| model | 35.4% | 37.6% | 0.6757 |

Halves split at 2026-11-21. Bets: 391 (391 with a sportsbook line).
