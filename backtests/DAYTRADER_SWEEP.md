# Day-trader exit sweep (vectorbt)

64 trading days of 10-minute bars, 24 volatile stocks, 0.05% cost per side. Entries follow the day trader's rules (up 2-8% today, S&P green, still rising). Sorted by average return per trade.

**Best:** fixed stop + target, stop -3.0%, target +5%: -0.05% per trade over 433 trades.

| rule | stop | target | trades | win rate | avg per trade | sum of trade returns |
|---|---|---|---|---|---|---|
| fixed stop + target | -3.0% | +5% | 433 | 48% | -0.05% | -21.8% |
| fixed stop + target | -3.0% | none (exit at close) | 428 | 48% | -0.07% | -28.0% |
| fixed stop + target | -1.2% | +5% | 525 | 41% | -0.07% | -34.7% |
| fixed stop + target | -1.6% | +5% | 487 | 44% | -0.07% | -32.9% |
| fixed stop + target | -3.0% | +3% | 469 | 48% | -0.07% | -32.2% |
| fixed stop + target | -2.0% | +5% | 461 | 45% | -0.07% | -32.6% |
| fixed stop + target | -0.8% | +5% | 605 | 35% | -0.08% | -46.4% |
| fixed stop + target | -3.0% | +2% | 525 | 49% | -0.08% | -41.0% |
| fixed stop + target | -1.2% | none (exit at close) | 520 | 41% | -0.08% | -40.9% |
| fixed stop + target | -1.6% | none (exit at close) | 482 | 44% | -0.08% | -39.1% |
| fixed stop + target | -0.8% | none (exit at close) | 600 | 35% | -0.08% | -50.3% |
| fixed stop + target | -2.0% | +2% | 562 | 46% | -0.08% | -47.5% |
| fixed stop + target | -2.0% | none (exit at close) | 456 | 45% | -0.09% | -38.8% |
| fixed stop + target | -1.6% | +3% | 529 | 44% | -0.09% | -47.4% |
| fixed stop + target | -1.6% | +2% | 599 | 45% | -0.09% | -55.1% |
| fixed stop + target | -2.0% | +3% | 500 | 45% | -0.09% | -46.7% |
| fixed stop + target | -1.2% | +2% | 646 | 42% | -0.09% | -60.7% |
| fixed stop + target | -1.2% | +3% | 571 | 41% | -0.10% | -54.3% |
| trailing stop | -3.0% | trailing | 443 | 46% | -0.10% | -42.3% |
| fixed stop + target | -0.8% | +3% | 666 | 35% | -0.11% | -70.6% |
| trailing stop | -1.2% | trailing | 641 | 38% | -0.11% | -71.0% |
| trailing stop | -2.0% | trailing | 507 | 41% | -0.11% | -56.5% |
| fixed stop + target | -0.8% | +2% | 739 | 36% | -0.11% | -83.5% |
| trailing stop | -1.6% | trailing | 559 | 39% | -0.14% | -75.7% |
| trailing stop | -0.8% | trailing | 826 | 35% | -0.14% | -113.9% |

_Run 2026-12-18 22:09 UTC._