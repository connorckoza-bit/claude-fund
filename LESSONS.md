# Shared lessons (every bot, fake and real)

Each review reads this file first, adds what it learned, and applies anything that is relevant to the other bots.

## Real money (Polymarket US)
- **Dec 19: the first live bet came from a thin-market price swing.** It bought 4 YES on Victor Wembanyama (NBA MVP, settles May 2027) at 72¢ because the market "rose" from a 15¢ session low. A 57-point jump in one session is almost always a stale or thin print, not momentum. Fix: warm-up moves only count between 6 and 20 points.
- **Dec 19: the account value left out open positions.** Cash fell when bets were placed, so the 40% loss stop could have tripped with no real loss. Fix: account value = cash + the market value of positions.
- The Polymarket US API has no price history, so a new bot needs to record its own history before history-based signals work.

## Fake money (Polymarket ghosts)
- **Dec 18: Polymarket momentum +19% on day 1, but almost all of it came from one 34% underdog that won.** Don't treat one hit as an edge; judge it after dozens of settled bets.
- **Dec 18: the objective pricer lost 25% on day 1 by placing 5 correlated "Bitcoin goes up" bets.** Fix: one bet per underlying, quarter-Kelly sizing. The same rule applies to the live bot: don't stack bets that win or lose on the same event.

## Fake money (stocks)
- **Dec 18: the mega day trader made 143 trades and lost 1.1%, mostly to costs.** Heavy churn on small accounts loses money. Cut.
- **Dec 18: "Cut losses at -12%" lowered the worst drop but cost returns on momentum stocks.** It stays off. The volatility brake (half to T-bills in wild markets) is kept.
- Sitting 100% in T-bills in downtrends missed rebounds. Now 50% stays invested.

- Dec 19: test data leaked into state/us_ghosts/books.json (fake markets "m0, m1..."). Cause: a module wrote to its real
  state folder while tests only redirected pm_live's folder. Fix: an autouse test fixture redirects every state writer.
  Rule: any new module that writes state must get a test fixture before its first commit.

- Dec 19: the live bot bought two outcomes of the same soccer match (JEF win and the tie). In a 3-way market, both can
  "rise" as the third falls, so momentum fires on both. Rule: one outcome per event.
- Dec 19 (Hiring): Research and Executive called the Portland bet "lost, awaiting settlement" from an account-value drop alone; the game had not even started. Check the market's own price and game time before diagnosing a bet.
- Dec 19 (Research): after 14h of US price history, only 16 markets had a 12-24h base and all were season-long futures; the biggest 12h move was 3 points. Game markets come and go within a day, so they never get a 12h base. A 12-24h momentum rule will almost never fire on Polymarket US; shorter windows (2-6h) on today's games are where moves happen.
- Dec 19: never trust our own saved book for real money. State was lost between runs and the bot double-bought 4 markets and lost track of one; the account's positions and activity are the source of truth.
- Dec 19 (Research) When most ghosts hold the same one bet, their ranking is just stake size times that bet's price move, not skill. On Dec 19 at noon, 6 of 7 US ghosts held only USC Upstate (W); game_momentum_3h "leads" at $101.11 because of that. Treat rank as meaningless until a ghost has 5+ distinct settled bets.
- Dec 19 (Research) First realized ghost results: every momentum ghost that held USC Upstate (W) sold at take profit (+25-28 pts) and leads ($105-$111); fade_spike took the other side and lost (-$6). One market drove all of it, so it is a single data point, but it is the first evidence that momentum + early take-profit works on US college games.
- Dec 19 (Research) An IOC buy can fail to fill and the live bot still logs it as BUY (Iowa CFP 12:41 PM: logged 4 @ 0.62, then "settled" 7 min later with no payout; cash shows it never filled). Always confirm a buy against the account before reporting it.
- Dec 19 (Research) Never stop-loss on a thin bid. Iowa CFP was sold at 0.40 (-$0.89) while it traded ~0.65; the stop fired off a wide-spread book that only Hiring's exit fix made visible. Stops now need a tight (3c) market; wide books can only trigger take-profits.
- Dec 19 (Research) Momentum ghosts with +10 take-profit are winning by cycling: MAX bought USC 58c -> sold, Iowa 62c -> sold 82c, re-bought 63c. MAX $118, strict $113, game_3h $110 (after fees from 1:48 PM). fast ($96.68) and near_resolution ($97.43) lose: too many small, noisy trades.
- Dec 20: before calling a "no buys" outage, check what the bot already holds. Tonight's underdogs had been bought the night before, so a quiet day was correct, not a bug.
