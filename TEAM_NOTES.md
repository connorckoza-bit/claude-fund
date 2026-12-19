# Claude Fund team notes

The four teams' shared notebook. Every team reads this file and LESSONS.md before it acts and appends a dated entry after.
Newest entries go at the top of each section. Fake money first, and real money only through the Executive team.

## Design constraints (Connor, Dec 19)
- Bots act only every 5-20 minutes (GitHub's scheduler is often late). Every strategy must still work when entries and exits happen 5-20 minutes after the signal: no scalping of sub-minute moves, no stops tighter than a typical 20-minute swing, and prefer limit or immediate-or-cancel orders at known prices.
- The teams keep the staggered hourly schedule: Executive :07, Create & Destroy :27, Brainstorm :47, plus Hiring twice a day.

## Ideas queue (Brainstorm writes, Create & Destroy picks up)
- (empty)

## Bot roster changes (Create & Destroy)
- Dec 19: active fake Polymarket bots are pm_momentum, pm_momentum_max, pm_momentum_fast, pm_momentum_strict and pm_objective. Active stock bots are aggressive_5, regime_switcher and day_trader.

## Real-money decisions (Executive)
- Dec 19: the live Polymarket US bot runs momentum (6-20 point move, tight spread, $3 per bet, up to 10 bets, 40% loss stop). First real bet: 4 YES on Wembanyama NBA MVP at 72¢.

## Gaps and hires (Hiring)
- Dec 19 7:41 PM ET: **gap: Polymarket US rate limits** ("You are being rate limited" on bbo calls). Cause: the live bot ran in both the 5-minute Polymarket workflow and the 10-minute stock workflow, doubling the requests. Fill: the live bot now runs only in the Polymarket workflow, and requests are paced at 0.3s with the scan stopping at the first rate-limit error. Next gap to watch: no free price-history source for Polymarket US, so the bot keeps relying on its own recorded history.
