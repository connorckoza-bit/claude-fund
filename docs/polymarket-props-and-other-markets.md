# Is there edge in player props or other untested Polymarket markets? (Dec 20, 2026)

Asked by Connor: "also research if there is value in the player prop or any other markets on polymarket we have not researched yet." Research and backtest only; nothing here touches the live bot.

## Bottom line
- **Nothing passes the bar on prices we could actually buy at.** Every big "edge" in props, alt spreads/totals, quarters/halves, exact scores and soccer extras came from markets that never trade. Their history shows a mid-price between a lowball bid and a high ask, not a price anyone could fill.
- **One lead worth a fake-money test: buying the Over ("Yes, reaches the number") on player props.** On props that traded at least $100, buying the Over at 30-70c one hour before tip returned +20% a bet (409 bets, 172 games, +20% in both halves, t 3.9). On props with $1k+ volume it shrinks to +7.5% (107 bets, t 1.2, not significant). The history can't tell us whether real Over asks are near those prices, so the next step is a ghost that records live asks.
- **Polymarket US lists these markets.** In the sampled upcoming games: about 2,500 NBA props, 900 NHL props, 300+ college football props and 370-430 EPL/La Liga props, plus spreads and totals with alternate lines. Every US sports market sampled lists a fee coefficient of 0.11, above the 0.0695 API taker rate used in the backtests.

## What was tested
- 45 days (first pass) and then 30 days (clean pass) of settled game markets from the international gamma API, every type except the moneyline: NBA, NFL, NHL, college basketball and football, soccer, tennis and UFC. The clean pass is a random sample of 61,225 markets from 2,602 games, with no volume filter. Code: `fund/pm_props.py`, run on GitHub Actions. Results: `backtests/PM_PROPS.md` (clean) and `backtests/PM_PROPS_hist.md` (first pass).
- Same costs and PASS bar as the lab: buy 1c above the last print 6h, 1h or 10 min before start, taker fee 0.0695 x p x (1-p), hold to settlement. PASS = 60+ bets in each half, +3%/bet in both halves, t >= 2, with the t-stat on per-game averages.
- Ideas run on every type: Over/named side at 30-70c, Under/other side at 30-70c, cheap side 5-20c, expensive side 80-95c, plus a ladder check (is a lower line's Over ever cheaper than a higher line's?).

## Why the first results were fake (two traps, both fixed)
1. **Volume filter = look-ahead.** The first pass kept markets with $500+ lifetime volume. That volume includes in-game trading, which piles into the alt lines that end up near the final score. So it kept the cheap lines that went on to win. That pass showed cheap alt spreads in college basketball at +145% a bet. In the clean sample those same bets lose.
2. **Untraded markets show fake prices.** 70-90% of props, quarter/half lines, team totals and exact scores never trade at all. Their history is the midpoint of a wide quote. Example: soccer alt spreads with zero volume: "buy the cheap side" returned -100% (never won once), and "buy the 80-95c side" returned +10% with t 41. Both come from fake prices, not edge. The 3,565 "ladder arbs" were the same thing: placeholder 50c prints on far-off lines.

## Clean results, traded markets only ($100+ volume, 1h before start)
| Market family | Markets | Best idea | Avg/bet | Train | Test | t | Result |
|---|---|---|---|---|---|---|---|
| Player props (all sports) | 967 | Buy Over at 30-70c | +20% | +20% | +20% | 3.9 | passes, but see caveat |
| Spreads (main + alt) | 5,083 | none positive in both halves | - | - | - | - | fail |
| Totals (main + alt) | 4,827 | Under when Over is 80-95c | +33% | +57% | -3% | 2.7 | fail (test half negative) |
| Soccer exact score | 768 | Cheap side 5-20c | +15% | +7% | +31% | 1.3 | fail |
| 1H totals | 477 | Cheap side 5-20c | +2% | +5% | -1% | -0.1 | fail |
| NFL 2H spreads | 331 | Other team 30-70c | +24% | +34% | -8% | 2.0 | fail (test negative) |
| 1H spreads | 231 | Named team 30-70c | +2% | -3% | +15% | 0.7 | fail |
| Soccer team totals | 200 | nothing positive | - | - | - | - | fail |

The props Over lead by volume tier (1h before start, Over 30-70c):
| Volume | Bets | Over | Under |
|---|---|---|---|
| never traded | 2,884 | +40% | -35% |
| $1+ | 1,005 | +32% | -29% |
| $100+ | 409 | +20% | -23% |
| $1,000+ | 107 | +7.5% (t 1.2) | -15% |

Reading: Over and Under add up to about the fee, so the history price is a consistent mid that leans low on the Over. The more a prop trades, the smaller the lean. That fits a market maker who quotes the Over low on the bid side. It may or may not mean the ask is cheap. Sportsbook history goes the other way (Unders win slightly more), so treat this as unproven until we see real asks.

UFC (method/round/distance) and tennis (set winner/handicap/totals) samples were too small for a verdict (under 600 markets each, mostly untraded).

## Suggested next step (separate thread, fake money only)
A "prop Over" ghost in `fund/us_ghosts.py`: every 5-minute run, for Polymarket US NBA/NFL/NHL player props starting in 1-6 hours, log the best Over ask, best Under ask and depth. Paper-buy the Over when its ask is 30-70c and the two asks add up to no more than $1.04. Settle from the US settlement endpoint. After about 2 weeks (roughly 1,000 props) we'd know whether the lean survives real asks and the 0.11 US fee.

## Live Polymarket US books (snapshot Dec 20, 512 markets from 2 upcoming games each in NBA, NFL, NHL, EPL)
- **US prop books are tight, unlike the international ones.** Median bid-ask spread is 1c for NBA, NFL and NHL props (87-97% at 2c or less), 2c for EPL props. Spreads and totals are 1c everywhere. Depth at the top is small (roughly 5-25 contracts), which is enough for $3-25 bets.
- **US props use a different format.** They are milestones ("Will Trey McBride record 80+ receiving yards?" 31c/32c, "Will Miles Bridges record at least 25 points+rebounds+assists?" 53c/54c), not international "O/U 26.5" lines. Most have never traded: a market maker quotes both sides, and few people take them.
- What this means: the "Over" lean can be tested on US with real 1c asks right away. Since US prices look like market-maker quotes rather than history mids, a ghost is the only way to know if the lean is there. Raw snapshot: `backtests/pm_props_us_books.json`.
