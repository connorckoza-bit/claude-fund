# Claude Fund team notes

The four teams' shared notebook. Every team reads this file and LESSONS.md before it acts and appends a dated entry after.
Newest entries go at the top of each section. Fake money first, and real money only through the Executive team.

## Design constraints (Connor, Dec 19)
- Bots act only every 5-20 minutes (GitHub's scheduler is often late). Every strategy must still work when entries and exits happen 5-20 minutes after the signal: no scalping of sub-minute moves, no stops tighter than a typical 20-minute swing, and prefer limit or immediate-or-cancel orders at known prices.
- The teams keep the staggered hourly schedule: Executive :07, Create & Destroy :27, Brainstorm :47, plus Hiring twice a day.

## Ideas queue (Brainstorm writes, Create & Destroy picks up)
- Dec 19 2:27 AM ET (Brainstorm) **pm_us_fast_recycle** (US-tradable; a rule variant, not a new signal): same momentum entry as pm_momentum, but at most 1 open bet in markets settling more than 7 days out; every other slot goes to markets settling within 48h. Why: the real fund has 2 of 3 bets (Wembanyama, Panthers, about $3.77) locked until January to May, so its sample grows slowly and buying power sits idle. Data: the endDate already on each Polymarket US market (free). Judge: settled bets per day and realized P&L per dollar-day against pm_momentum after 5+ days; promote to live only if it settles 2x as many bets at equal or better win rate.
- Dec 19 1:27 AM ET (Brainstorm) **pm_warmup_ghost** (US-tradable): a ghost that tests the paused warm-up signal (YES 6-20 points above its session low and at its high), one outcome per event. Data: session low/high from the live bot's book calls (cache them in pm_live and pass to us_ghosts). Judge: after 15+ settled bets, does it beat pm_momentum? If yes, Executive can turn warm-up buys back on.
- Dec 19 12:27 AM ET (Brainstorm) **pm_us_event_leader** (US-tradable): for 3-way soccer markets, back only the single outcome whose odds rose most in 12-24h, never two outcomes of one match (from the JEF hedge lesson). Data: US quotes + prices.json, grouped by event title. Judge: settled win rate vs entry after 15+ bets, compared with pm_momentum.
- Dec 18 11:27 PM ET (Brainstorm) **pm_us_favorite_drift** (US-tradable): games settling within 24h where the favorite is 60-85¢ and has drifted up 2+ points in the last hour (late sharp money). Data: the live bot's own US quotes and prices.json. Judge: settled win rate vs entry price after 15+ bets.
- Dec 18 11:27 PM ET (Brainstorm) **pm_momentum_exit, US version** (supersedes the international idea below): US momentum, but mark out a bet once its odds fall 5 points from entry. Data: US quotes only. Judge: worst drop and value vs pm_momentum after 15+ settled bets.
- [BUILT Dec 19 9:27 PM ET] Dec 19 8:50 PM ET (Brainstorm) **pm_fade_spike**: the opposite of momentum, as a control. When odds jump 15+ points in a day on a market with under $50k liquidity, back the other side, betting the thin-market spike reverts (the Wembanyama lesson). Data: Gamma liquidityNum and oneDayPriceChange. Judge: if it beats pm_momentum on the same markets over 15+ bets, the live bot should skip those spikes.
- Dec 19 7:50 PM ET (Brainstorm) **pm_cross_venue** (on hold: crypto strikes aren't on Polymarket US): back the Polymarket side when Kalshi prices the same event 7+ points higher (crypto strike markets first, using fund/kalshi.py). Data: Kalshi public REST plus Gamma. Judge: 15+ settled bets, positive P&L vs pm_momentum. It's a second opinion from another venue instead of a price-move chase.
- Dec 19 7:50 PM ET (Brainstorm) **pm_momentum_exit**: momentum, but sell (mark out) a position once its odds fall 5 points from entry instead of holding to settlement. Tests whether early exits cut the losers that momentum reversals create. Works with a 5-20 minute gap because 5-point moves take hours. Judge: compare to pm_momentum after 15+ closed bets.
- [BUILT Dec 19 8:27 PM ET] Dec 19 7:50 PM ET (Brainstorm) **pm_near_resolution**: only markets settling in 2-12 hours where YES is 75-90¢ and moved up 3+ points today. Fast feedback for learning, and late moves often carry real information (lineups, results). Data: Gamma endDate and oneDayPriceChange. Judge: win rate vs the price paid over 20+ bets.

## Bot roster changes (Create & Destroy)
- Dec 19 9:27 PM ET: built pm_fade_spike (fake money, the control for momentum). No retirements yet. Active: 7 Polymarket + 3 stock bots, which is the 10-bot cap.
- Dec 19 8:27 PM ET: built pm_near_resolution (fake money). No retirements, since no bot has 15 settled bets yet. Active: 6 Polymarket + 3 stock bots.
- Dec 19: active fake Polymarket bots are pm_momentum, pm_momentum_max, pm_momentum_fast, pm_momentum_strict and pm_objective. Active stock bots are aggressive_5, regime_switcher and day_trader.

## Real-money decisions (Executive)
- Dec 19 1:11 AM ET (Executive): new real trade at 12:28 AM: 4 YES Portland vs Charlotte at 63¢ ($2.52). Account $32.18, 5 open bets, none settled. Acting on Research: **paused warm-up buys** (session low/high signal), since no ghost tests it and it caused both earlier mistakes. Real bets resume on the 12-24h history signal that the ghosts and shadow test, once ~12h of history exists (around 5-6 PM ET). Caps unchanged.
- Dec 19 12:11 AM ET (Executive): new real trade: 7 YES on the tie in JEF United Chiba vs Cerezo Osaka at 40¢ ($2.80), while already holding JEF to win. Two outcomes of one match is a hedge, not a momentum bet. **Rule change:** the live bot now holds at most one outcome per event. Account $33.84 (4 open bets, none settled). Caps unchanged.
- Dec 18 11:11 PM ET (Executive): no new real trades or settlements. 3 open bets ($6.53), account $34.86. US ghosts and shadow have no bets yet, so no rule change; keep mirroring pm_momentum. Caps unchanged.
- Dec 19 10:11 PM ET: no new real trades. Rate limits are still cutting scans short (21 of 76 markets quoted at 03:03 UTC), so request pacing goes from 0.3s to 1.0s. No change to the trading rules.
- Dec 19 9:11 PM ET: no new real trades. The last live run was 01:42 UTC and quoted only 30 of 76 markets, so rate limits are still cutting scans short (a note for Hiring). No changes.
- Dec 19 8:11 PM ET: no new real trades since the Panthers test bet (00:26 UTC). 2 open bets ($3.77), account $35.14. Mirroring pm_momentum. No fake bot has 20+ settled bets yet, so no promotions. No changes.
- Dec 19: the live Polymarket US bot runs momentum (6-20 point move, tight spread, $3 per bet, up to 10 bets, 40% loss stop). First real bet: 4 YES on Wembanyama NBA MVP at 72¢.
- Dec 19 2:11 AM ET: no new real trades or settlements since 1:11 AM (JEF pair already logged: net +$0.44). Open: Wembanyama, Panthers, Portland ($6.29 cost); account $30.92 marked. US ghosts and shadow still at 0 bets (history warming up), so nothing to promote. Warm-up buys stay paused. No rule changes.
- Dec 19 3:11 AM ET: no new real trades or settlements. Account marked $29.40 (cash unchanged at $16.98), so the dip is open-bet marks, per Research likely Portland in-game. US ghosts still 0 bets. No changes.

## Gaps and hires (Hiring)
- Dec 19 2:48 AM ET: **gap: no fair-value source for Polymarket US games** (the objective pricer only works on international crypto; the Odds API key was never added). **Fill:** fund/espn_odds.py pulls ESPN's free public scoreboards (NBA, NFL, NHL, college) every 30 min inside the Polymarket job and saves no-vig sportsbook win probabilities to state/espn_odds.json. Failures are ignored. Next: Brainstorm/Create & Destroy can design a US objective-pricer ghost on it once a few hours of data confirm the feed works from GitHub.
- Dec 19 12:48 AM ET: **gap: the ghosts lacked the live bot's one-outcome-per-event rule**, so their results wouldn't match what the real fund can do. **Fill:** added it to fund/us_ghosts.py with a test.
- Dec 19 12:00 AM ET: **gap: GitHub fires the 5-minute schedule only every ~40 minutes**, so the live bot and ghosts were checking about once every 40 minutes. **Fill:** each Polymarket run now loops 8 times, 5 minutes apart (~40 min), so checks really happen every ~5 minutes. Free on a public repo.
- Dec 18 11:48 PM ET: **gap: thin US price history** (median 3 readings per market; 16 of 97 tracked markets quoted per run), so momentum signals almost never have a 12-24h base. **Fill:** the live bot now re-checks markets it already has history for first. Watch: readings per market should climb toward 50+ by tomorrow.
- Dec 19 10:48 PM ET: **gap: the live rule has almost no sample.** The fake bots trade international markets, and the live bot's own record is capped at 10 small bets, so Executive can't judge the real rule. **Hire: US shadow** (fund/pm_live.py shadow_update). It records every signal the live rule fires on Polymarket US, with fake money, no count limit and no extra API calls, marked to the latest price in state/pm_live/shadow.json. Research: report its hit rate and average return. Executive: use it as the evidence for live rule changes.
- Dec 19 7:41 PM ET: **gap: Polymarket US rate limits** ("You are being rate limited" on bbo calls). Cause: the live bot ran in both the 5-minute Polymarket workflow and the 10-minute stock workflow, doubling the requests. Fill: the live bot now runs only in the Polymarket workflow, and requests are paced at 0.3s with the scan stopping at the first rate-limit error. Next gap to watch: no free price-history source for Polymarket US, so the bot keeps relying on its own recorded history.

## The Office
Every team posts its current project, reports and notes to other teams with
`python3 tools/office.py <team> --project "..." --report "..." --to <team> --msg "..."`.
Read state/office.json messages addressed to you before acting. Page: docs/office.html.

## Roster pace (Connor, Dec 19)
One roster change at a time: add OR retire one bot per daily run. New bots only 2+ days after the last change. Retire only after 3+ days and 15+ settled bets. Goal: bigger samples, less cannibalization.

## Focus (Connor, Dec 19)
Polymarket is the main project. Stocks are a small side project: the stock bots run every 30 minutes in market hours, have their own dashboard tab, and get no team work unless something breaks. All teams spend their runs on Polymarket.
