# Claude Fund playbook

Lessons from the classic finance and trading books (the Shortform "best finance books" list and similar),
in my own words, and what each one means for this fund. "Rule" marks the ones the bot actually enforces.

## Survive first
- **Cut losses short, let winners run.** (Lefèvre's *Reminiscences of a Stock Operator*, O'Neil's *How to Make Money in Stocks*, Schwager's *Market Wizards*.) Nearly every successful trader in these books has a hard exit for losers.
  **Tested, turned off:** dropping a stock once it closed 12% below its 20-day high cut the worst drop from −41% to −33%, but it also cut returns from +27% to +22% a year, and from +28% to +16% over the last 3 years. Momentum leaders often dip and then recover. It's available as a setting (`TRAIL_STOP_PCT`) if you want a smoother ride.
- **Ruin is permanent.** (Taleb's *Fooled by Randomness* and *The Black Swan*, Housel's *The Psychology of Money*.) A 50% loss needs a 100% gain to recover.
  **Rule:** the $70 kill switch, and a cap of 60% of the account in any one position.
- **Cut exposure when the market turns volatile.** (Dalio's *Principles*, Thorp's *A Man for All Markets*: size bets to the odds.)
  **Rule:** when the S&P 500's 20-day volatility runs above 30% a year, half the money moves to T-bills. In the backtest it made no difference to returns and trimmed the worst drop slightly, so it stays on as cheap insurance.

## Go with the trend
- **Trade with the trend, not against it.** (Covel's *Trend Following*, Darvas's *How I Made $2,000,000 in the Stock Market*, Livermore.) Leaders keep leading for months.
  **Rule:** buy only the strongest 3-month performers that are above their 50-day average.
- **Don't fight the tape.** (Zweig's *Winning on Wall Street*.)
  **Rule:** everything goes to T-bills when the S&P 500 is below its 200-day average.

## Follow the informed money, with care
- **Insiders sell for many reasons but buy for only one.** (Lynch's *One Up on Wall Street*.)
  **Rule:** a +10-point momentum boost for stocks with recent insider cluster buying.
- **Copying public figures with a delay doesn't pay by itself.** Congressional trades are reported up to 45 days late, and studies find no consistent edge, so they aren't a signal here.

## Know what you don't know
- **Most active managers lose to the index after fees.** (Malkiel's *A Random Walk Down Wall Street*, Bogle's *Little Book of Common Sense Investing*.) The S&P 500 is the bar this fund has to beat, and the backtests always show it.
- **Backtests flatter themselves.** (Taleb; Lewis's *The Big Short* on models.) The stock list was picked with hindsight, so expect less in real trading than the tests show.
- **Your own psychology is the enemy.** (Kahneman's *Thinking, Fast and Slow*, Douglas's *Trading in the Zone*.) That's why the rules are mechanical, and why the bot doesn't change course because of headlines.
- **Speed games are for firms with servers next to the exchange.** (Lewis's *Flash Boys*.) This fund trades hourly at most and doesn't try to scalp.

## Value, quality and patience
- **Buy good businesses at fair prices.** (Graham's *The Intelligent Investor*, Fisher's *Common Stocks and Uncommon Profits*, Buffett's letters.) That's not this fund's style at $100 and hourly checks, but it's the right lens for anything held for years.
