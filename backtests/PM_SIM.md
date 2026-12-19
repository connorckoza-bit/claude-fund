# $100 simulation of backtest_v1 (Dec 19)

```
data through Dec 19 ; first trade Oct 18
last 7 days: $100 -> $180.16 (+80.16), worst drawdown 40%, bets {'dog': 32, 'crash': 22}, win rate 54%
last 30 days: $100 -> $176.12 (+76.12), worst drawdown 77%, bets {'dog': 180, 'crash': 27}, win rate 37%
all data: $100 -> $1341.25 (+1241.25), worst drawdown 93%, bets {'dog': 357, 'crash': 93}, win rate 42%

both rules      7d       stop=True : $  180.16 dd  40% bets  54 win 54% 
both rules      7d       stop=False: $  180.16 dd  40% bets  54 win 54% 
both rules      30d      stop=True : $  176.12 dd  77% bets 207 win 37% 
both rules      30d      stop=False: $  176.12 dd  77% bets 207 win 37% 
both rules      all ~60d stop=True : $ 1341.25 dd  93% bets 450 win 42% 
both rules      all ~60d stop=False: $ 1341.25 dd  93% bets 450 win 42% 
underdogs only  7d       stop=True : $   68.82 dd  42% bets  32 win 25% 
underdogs only  7d       stop=False: $   68.82 dd  42% bets  32 win 25% 
underdogs only  30d      stop=True : $   58.12 dd  81% bets 167 win 29% HALTED Dec 15
underdogs only  30d      stop=False: $   57.22 dd  81% bets 180 win 29% 
underdogs only  all ~60d stop=True : $   49.87 dd  88% bets 142 win 30% HALTED Nov 13
underdogs only  all ~60d stop=False: $   28.97 dd  93% bets 357 win 29% 
crash bids only 7d       stop=True : $  287.14 dd   3% bets  25 win 96% 
crash bids only 7d       stop=False: $  287.14 dd   3% bets  25 win 96% 
crash bids only 30d      stop=True : $  366.81 dd   4% bets  32 win 94% 
crash bids only 30d      stop=False: $  366.81 dd   4% bets  32 win 94% 
crash bids only all ~60d stop=True : $ 6680.42 dd   9% bets 100 win 93% 
crash bids only all ~60d stop=False: $ 6680.42 dd   9% bets 100 win 93% 

dog trades after sport skips: 714 mean return/bet 15.9 %  median -100.0 win 33 %
7d 43 mean 8.2 % flat-bet $3 total P&L 10.56
30d 299 mean 17.2 % flat-bet $3 total P&L 154.22
all 714 mean 15.9 % flat-bet $3 total P&L 339.88
crash 109 mean 51.9 % win 94 %; exit within 10 min: 98

underdogs, 1.0% per bet: 7d $98 dd4% n32 | 30d $106 dd10% n180 | all $117 dd17% n357
underdogs, 2.0% per bet: 7d $95 dd9% n32 | 30d $112 dd21% n180 | all $127 dd36% n357
underdogs, 3.0% per bet: 7d $91 dd15% n32 | 30d $111 dd31% n180 | all $123 dd50% n357
underdogs, 5.0% per bet: 7d $85 dd25% n32 | 30d $102 dd52% n180 | all $102 dd71% n357
underdogs, 8.5% per bet: 7d $69 dd42% n32 | 30d $59 dd80% HALT n167 | all $50 dd89% HALT n142
```
