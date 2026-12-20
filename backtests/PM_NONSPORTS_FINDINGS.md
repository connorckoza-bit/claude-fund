# Is there edge in non-sports Polymarket markets? (Dec 20, 2026)

Asked by Connor: "Research non sport trades on polymarket and see if there is edge there." Research and backtest only; nothing here touches the live bot.

## Bottom line
- **Most non-sports markets are priced about right, and the popular "fade the longshot / nothing ever happens" bets lose money after fees.** Of ~100 rule x category x entry-time tests on 9,500 settled markets, one passed the Strategy Lab bar.
- **The one lead: daily temperature markets ("Highest temperature in NYC on Dec 19?").** Buying a 5-20c bucket about 24h before the scheduled end returned +35% per bet over 460 bets (378 city-days), +34% in train and +36% in test, t = 2.8. It also holds at 36h and 48h entries. Polymarket US lists these markets for ~13 US cities, so it can actually be traded on this account.
- **It is not ready for money.** The edge disappears if we pay 3c+ above the last price (thin longshot books), the data covers only ~6 weeks (Nov-Dec), and the US-city subset alone (84 bets) is too small to pass on its own. Next step is a ghost bot on Polymarket US temperature markets that records real asks.

## What Polymarket US offers outside sports (live catalogue pulled Dec 20)
About 990 non-sports events (~8,600 markets) vs ~2,800 sports events: politics 287, culture 238 (awards, music, TV), climate/weather 143, macro 95 (Fed, gas prices, GDP), crypto 71, tech 62 (AI model rankings, releases), finance 49, geopolitics 35, science 7. Most are long-dated (resolve in 2027-2028). The short, frequently-settling ones are the daily temperature markets (high/low for NYC, Miami, Chicago, LA, SF, Philadelphia, Austin, Seattle, Atlanta, Des Moines), "where will it rain/snow" markets, and month-end crypto/gas price ladders. Raw list: `backtests/pm_ns_us.json`.

## Method
- Settled binary markets from the international Polymarket gamma API, tags politics, crypto, economy, finance, pop-culture, tech, geopolitics, weather, world, science; $5k+ volume; scheduled end in the last ~120 days; hourly (or 6-hourly) prices for their final 30 days (`fund/pm_nonsports.py`, run on GitHub Actions).
- Same costs as the lab: buy 1c above the last price, Polymarket US API taker fee 0.0695 x p x (1-p), hold to settlement.
- Same PASS bar: 60+ bets in each half (train = first 2/3 by end date), +3%/bet or better in both halves, t >= 2. The t-stat is on per-event averages, because 10 candidates in one race are not 10 independent bets.
- Entry times count back from the **scheduled** end date. A first pass anchored on the close time and looked great for "buy YES" bets; that was look-ahead (markets that hit YES early close early and get into the sample while their NO twins are still open). Fixed before any of the numbers below.

## Results
Calibration across all 9,500 markets (24h before the scheduled end): prices track outcomes within a few points everywhere. 0-5c won 2.5% (priced 2.0), 5-10c won 10.8% (7.1), 10-20c 16.8% (14.6), 20-35c 29.0% (27.0), 35-50c 45.5% (41.7), 80-90c 83.4% (85.0), 90-95c 97.7% (92.7). The small tilt is toward cheap YES winning slightly more than priced, which is the opposite of the classic favorite-longshot bias, but too small to beat fees outside weather.

| Idea (all non-sports) | Entry | Bets | Avg/bet | Train | Test | Result |
|---|---|---|---|---|---|---|
| Buy NO on 2-15c longshots | 24h | 986 | -4.4% | -2.1% | -7.0% | fail |
| "Nothing ever happens": buy NO when YES is 15-50c | 24h | 1,744 | -8.1% | -9.2% | -7.4% | fail (significantly negative) |
| Buy YES 15-50c underdogs | 24h | 1,744 | +2.1% | +4.4% | +0.6% | fail |
| Buy YES 80-95c favorites | 24h | 245 | +1.3% | +1.4% | +0.7% | fail |
| **Weather: buy YES 5-20c temperature buckets** | **24h** | **460** | **+35.1%** | **+34.4%** | **+36.4%** | **PASS (t 2.8)** |

Near misses worth watching (both halves positive, but too few bets or t < 2):
- Politics, buy YES 80-95c favorites 24h out: +5.9%/bet, t 2.6, 112 bets (train half under 60). Fits published work that political prices are squeezed toward 50% ([arXiv 2602.19520](https://arxiv.org/abs/2602.19520)).
- Economy, buy YES 15-50c 24h out: +18.8%/bet, t 2.1, 134 bets (Fed/CPI brackets); train +9%, test +37%, so unstable.

### Temperature stress tests
| Variant | Bets | Avg/bet | Train | Test | t |
|---|---|---|---|---|---|
| 5-20c, 12h before end | 433 | +17% | +19% | +15% | 1.4 (fail) |
| 5-20c, 24h | 458 | +35% | +34% | +36% | 2.8 PASS |
| 5-20c, 36h | 510 | +56% | +34% | +98% | 4.2 PASS |
| 5-20c, 48h | 558 | +41% | +41% | +42% | 3.6 PASS |
| 1-5c, 24h | 194 | +125% | +90% | +198% | 2.2 PASS (lottery-like, 9% win) |
| 20-35c, 24h | 491 | -5% | -10% | +4% | fail |
| 5-20c, 24h, pay last+2c | 458 | +23% | +22% | +25% | 2.2 PASS |
| 5-20c, 24h, pay last+3c | 458 | +14% | +13% | +15% | 1.7 fail |
| 5-20c, 24h, pay last+4c | 458 | +6% | +5% | +7% | 1.2 fail |
| US cities only, 24h | 84 | +48% | +74% | +1% | 1.3 fail |
| Non-US cities, 24h | 374 | +31% | +21% | +50% | 2.5 PASS |

Reading: the market under-prices the "surprise" temperature buckets a day or two out, and the edge fades as the day approaches (forecasts sharpen). It is concentrated in the cheapest buckets, so execution cost decides everything.

## Risks / why not to bet it yet
1. **Spread.** History is last-trade/mid prices. On a 7c bucket, a 3c spread wipes out the edge. Need real asks from Polymarket US books.
2. **Short sample.** Six weeks, one season (Nov-Dec). Weather regimes change.
3. **US subset is small.** Most of the edge in the sample comes from international cities (Seoul, Tokyo, Paris...), which Polymarket US doesn't list.
4. **Lottery profile.** 82% of bets lose; a $3 stake strategy needs many bets for the average to show up.

## Suggested next step (separate thread, not the live bot)
Add a fake-money "weather longshot" ghost to `fund/us_ghosts.py`: every 5-minute run, for each Polymarket US temperature market 24-48h from its end, buy any bucket whose ask is 5-20c and the spread is 2c or less; log ask, bid and outcome. After ~2-3 weeks we'd have real-fill evidence for the US cities. Pairing it with a free forecast (NWS point forecast for each city) would let it buy only buckets the forecast says are underpriced, which is how the published weather bots work.
