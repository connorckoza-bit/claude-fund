# Claude Fund

Automated, paper-first trading bot. **Real money: [STATUS.md](STATUS.md). Paper mirror: [STATUS-paper.md](STATUS-paper.md).**

- Strategy: trend-following ETF rotation (top 2 of SPY, QQQ, IWM, EFA, EEM, TLT, GLD, VNQ above their 200-day average; T-bills otherwise).
- Runs hourly in market hours via GitHub Actions (`.github/workflows/trade.yml`). Tests must pass before every run.
- Kill switch: at or below $70 equity it sells everything, halts, and opens an issue assigned to the owner.
- Paper by default. Live only if repo variable `ALPACA_PAPER` is set to `false`.

## Restarting after a halt
Delete `state/halt.json` (only after reviewing what happened).

## Setup
Repo secrets: `ALPACA_KEY_ID`, `ALPACA_SECRET_KEY` (live) and `PAPER_ALPACA_KEY_ID`, `PAPER_ALPACA_SECRET_KEY` (paper mirror), under Settings → Secrets and variables → Actions.
