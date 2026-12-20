# Entry timing, trigger discipline and edge sizing (Dec 20)

Connor: "research when to buy, what to buy ... trigger discipline ... when you see a big edge find the biggest
comfortable bet." Data: the 520 game sides the live underdog rule would have bought (25-35c, college basketball to
45c, NHL/NFL/tennis/EPL skipped) in the cached 60-day Polymarket histories. Train = earlier 2/3 of games, test = later
1/3. A finding only counts if it holds in both halves. Rerun: `PYTHONPATH=. python3 tools/timing_study.py` and
`PYTHONPATH=. python3 tools/kelly_sweep.py`.

## 1. When to buy: timing barely matters, order type does
- Same games bought anywhere from 12h to 10 min before start return +21% to +22% per bet, in both halves. Pre-game
  prices on these games hardly move (average +0.6 pts from T-4h to the start; 40% rose, 33% fell). Waiting for a
  "better moment" adds nothing; buying early just makes sure we don't miss the game.
- **Resting a bid 1c under the price at T-4h** (maker orders pay no fee on Polymarket) and only crossing the spread at
  T-15m if it never fills: fills 37% of the time and lifts the average from +21.5% to +25.2% per bet (train +24.9%,
  test +25.8%). Bidding 2-3c under fills too rarely (7-14%) to help as much. Caveat: the fill is modeled on price
  prints, so real fills will be somewhat lower. Worth a paper test before it goes live.

## 2. Trigger discipline: which edges to skip
None of the extra filters clears the Lab bar (60+ bets per half, +3% in both halves, t >= 2), so the honest answer
is: don't skip more qualifying bets yet. What was checked:
| Filter | Result |
|---|---|
| Finer price bands (24-26, 27-29, 30-32, 33-35c) | Flip between halves. 33-35c is the weakest (-2%, n72), but not reliably |
| Sport | College basketball is the only sport strong in both halves (+33%, t 3.2). CFB went negative in the later half (n28); soccer has only 4 later games |
| Dog rose 2+ pts over the prior 8h | +37% (both halves, n60). Promising but small; the Lab's 3-pt version failed |
| Choppy price (3c+ range over 3h) | +53% (both halves, n39). Too few bets |
| Evening/night games (after 22:00 UTC) | +27% vs +15% day games, both halves. Not enough gap to skip day games |
These go on the watch list for the paper tracker; any one that keeps holding with 60+ more bets can become a filter.

The real discipline lever is the strategy-level stop: after 50 live underdog bets, if the closing-price check shows we
are not beating the close and the win rate is under the break-even (~31%), halve the size until it recovers.

## 3. How much to bet: size by how sure we are, not by price band
Win rate vs. cost per band (cost = price + fee):
| Band | Bets | Won | Edge | Full Kelly | Kelly if edge is 1 SE smaller |
|---|---|---|---|---|---|
| 25-30c | 216 | 35.6% (train 38.9%, test 29.2%) | +6.6 pts +-3.3 | 9.3% | 4.7% |
| 30-35c | 200 | 37.5% (train 34.5%, test 44.3%) | +3.8 pts +-3.4 | 5.7% | 0.5% |
| 35-45c college bb | 104 | 57.7% (train 55.6%, test 58.8%) | +15.8 pts +-4.8 | 27.2% | 18.8% |

- The current bigger bet on 30-35c (1.5% vs 1%) rests on noise: the two dog bands swap places between halves.
- College basketball 35-45c is the one edge that is big **and** steady. It deserves the larger bet.
- Kelly sizes assume we know the edge; we don't. Research on Kelly with estimation error (Baker & McHale 2013;
  Uhrín et al. 2021) supports a fraction of Kelly, shrinking more when the edge is uncertain.

90-day simulation from $124 (~11.6 bets/day, $25 cap), regular dog / college 35-45c sizes:
| Plan | Edge holds: median, worst dip | Half the edge: median, p10, worst dip, chance of a 40%+ dip |
|---|---|---|
| current (~1.25% / 1.5%) | +1525%, 18% | +272%, +69%, 28%, 13% |
| **1% / 2%** | +1532%, 15% | +288%, +89%, 24%, **7%** |
| 1% / 3% | +2154%, 17% | +431%, +121%, 28%, 15% |
| 1.5% / 3% | +2828%, 20% | +584%, +132%, 35%, 34% |
| 2% / 4% | +3409%, 24% | +938%, +163%, 43%, 59% |
The medians are far too rosy (the backtest edge is much bigger than the 12 live bets so far, which are -21%); use the
table to compare plans, not to forecast. **1% / 2% beats the current sizing on every column** (more growth, smaller
dips). 1% / 3% is the "biggest comfortable" step up: about 1.5x the growth for roughly double the chance of a 40% dip.

## 4. The big-edge bet (sportsbooks price us well above the ask)
Today: base + 0.5% per point of gap, capped at 4%. That is roughly half Kelly of the gap on top of the base, untested.
Proposed: bet half Kelly using the de-vigged sportsbook price as the true chance, `0.5 * (book - cost) / (1 - cost)`,
never less than the base and never more than 3%. Example: dog at 30c, books say 36c -> half Kelly 3.6% -> 3% cap.
Sportsbook prices are the sharpest estimate we have, so this is the one place a bet above 2% is justified.

## Sources
- Polymarket fees: makers pay no fee, only takers (https://docs.polymarket.com/programs/fee-and-rebate-changes-november-2026)
- Favorite-longshot bias on Polymarket; sports is the exception where cheap sides earn positive returns (https://arxiv.org/pdf/2609.12878)
- Optimal sports betting strategies in practice, fractional Kelly under uncertainty (https://arxiv.org/abs/2107.08827)
- Baker & McHale, Optimal Betting Under Parameter Uncertainty (https://pubsonline.informs.org/doi/10.1287/deca.2013.0271)
