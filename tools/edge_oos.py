"""Out-of-sample checks of the underdog edge (Dec 20, Connor: "other samples that prove the edge").
1. Sportsbooks: no-vig DraftKings closing lines (ESPN), 2 seasons: do dogs in our bands win more than priced?
2. Kalshi: same rule on another exchange (hourly asks, 4h before the ESPN start, fee 0.07*p*(1-p)).
3. Polymarket last season: day-before price (only daily points exist for old markets), plus the same day-before
   rule on this season's 5-minute data for comparison with the 4h rule.
Writes backtests/EDGE_OOS.md. Usage: PYTHONPATH=. python3 tools/edge_oos.py"""
import gzip, json
from datetime import datetime
from pathlib import Path

import numpy as np

from fund.winprob import load

BT = Path(__file__).resolve().parent.parent / "backtests"
BANDS = {"nba": [(0.25, 0.35)], "ncaa-basketball": [(0.25, 0.35), (0.35, 0.45), (0.25, 0.45)], "cfb": [(0.25, 0.35)],
         "nhl": [(0.25, 0.35)], "nfl": [(0.25, 0.35)]}
imp = lambda ml: 100 / (ml + 100) if ml > 0 else -ml / (-ml + 100)
fee = lambda p: 0.07 * p * (1 - p)


def season(ts_or_iso):
    d = datetime.fromisoformat(ts_or_iso.replace("Z", "+00:00")) if isinstance(ts_or_iso, str) else datetime.utcfromtimestamp(ts_or_iso)
    return "2025-26" if d < datetime(2026, 7, 1, tzinfo=d.tzinfo) else "2026-27"


def line(bets):
    """bets: [(price paid, won)] -> table cells"""
    if not bets:
        return "0 | - | - | - | -"
    p = np.array([b[0] for b in bets]); w = np.array([b[1] for b in bets], float)
    r = w / (p + fee(p)) - 1
    t = r.mean() / (r.std(ddof=1) / np.sqrt(len(r))) if len(r) > 2 else float("nan")
    return f"{len(bets)} | {p.mean():.1%} | {w.mean():.1%} | {w.mean() - p.mean():+.1%} | {r.mean():+.1%} (t {t:+.1f})"


def main():
    L = ["# Does the underdog edge show up outside our 60-day Polymarket sample? (Dec 20)", "",
         "Columns: bets | average price | actual win rate | win rate minus price | return per bet after a ~7%*p*(1-p) fee (t).",
         "A real edge = win rate clearly above price in most rows; t above 2 is the project's bar.", ""]
    # 1. sportsbooks
    L += ["## 1. Sportsbook closing lines (no-vig DraftKings via ESPN), every game with a line", "",
          "| Sport | band | season | bets | price | won | gap | per bet |", "|---|---|---|---|---|---|---|---|"]
    for lg, bands in BANDS.items():
        games = [g for g in load(lg) if g.get("ml_home") and g.get("ml_away") and g["home_score"] != g["away_score"]]
        for lo, hi in bands:
            for s in ("2025-26", "2026-27"):
                bets = []
                for g in games:
                    if season(g["date"]) != s:
                        continue
                    ph, pa = imp(float(g["ml_home"])), imp(float(g["ml_away"]))
                    fh = ph / (ph + pa)
                    for f, won in ((fh, g["home_score"] > g["away_score"]), (1 - fh, g["away_score"] > g["home_score"])):
                        if lo <= f < hi:
                            bets.append((f, won))
                L.append(f"| {lg} | {lo:.0%}-{hi:.0%} | {s} | {line(bets)} |")
    # 2. Kalshi
    L += ["", "## 2. Kalshi game markets, the live rule (first hourly ask in band from 4h before the start)", "",
          "| Sport | band | season | bets | price | won | gap | per bet |", "|---|---|---|---|---|---|---|---|"]
    for lg, bands in BANDS.items():
        f_ = BT / f"kalshi_{lg}.json.gz"
        if not f_.exists():
            continue
        rows = json.load(gzip.open(f_))
        for lo, hi in bands:
            by = {}
            for r in rows:
                pick = None
                for ts, ask, bid in r["c"]:
                    if ts < r["start"] - 4 * 3600 or ts > r["start"] or ask is None or bid is None:
                        continue
                    a, b = float(ask), 1 - float(bid)
                    if lo <= a < hi and 0 < float(bid):
                        pick = (a, r["a_won"]); break
                    if lo <= b < hi and float(bid) > 0:
                        pick = (b, not r["a_won"]); break
                if pick:
                    by.setdefault(season(r["start"]), []).append(pick)
            for s in sorted(by):
                L.append(f"| {lg} | {lo:.0%}-{hi:.0%} | {s} | {line(by[s])} |")
            L.append(f"| {lg} | {lo:.0%}-{hi:.0%} | all | {line([x for v in by.values() for x in v])} |")
    # 3. Polymarket day-before
    L += ["", "## 3. Polymarket, day-before price (last daily point 12h+ before the start), price + 1c", "",
          "| Sport | band | sample | bets | price | won | gap | per bet |", "|---|---|---|---|---|---|---|---|"]
    for lg, bands in BANDS.items():
        prev = BT / f"pmprev_{lg}.json.gz"
        cur = BT / f"pm_hist_{lg}.json.gz"
        for lo, hi in bands:
            if prev.exists():
                bets = []
                for r in json.load(gzip.open(prev)):
                    smin = int(datetime.fromisoformat(r["start"]).timestamp() // 60)
                    for side in (0, 1):
                        pts = [p for t, p in r["d"][side] if t <= smin - 720 and 0.01 < p < 0.99]
                        if pts and lo <= pts[-1] + 0.01 < hi:
                            bets.append((pts[-1] + 0.01, r["won"][side] == 1.0))
                L.append(f"| {lg} | {lo:.0%}-{hi:.0%} | last season | {line(bets)} |")
            if cur.exists():
                b24, b4 = [], []
                for r in json.load(gzip.open(cur)):
                    smin = int(datetime.fromisoformat(r["start"]).timestamp() // 60)
                    for side in (0, 1):
                        h = r["h"][side]
                        early = [p for t, p in h if smin - 26 * 60 <= t <= smin - 22 * 60]
                        if early and lo <= early[0] + 0.01 < hi:
                            b24.append((early[0] + 0.01, r["won"][side] == 1.0))
                        late = next((p + 0.01 for t, p in h if smin - 240 <= t < smin and lo <= p + 0.01 < hi), None)
                        if late is not None:
                            b4.append((late, r["won"][side] == 1.0))
                L.append(f"| {lg} | {lo:.0%}-{hi:.0%} | this season, ~24h before | {line(b24)} |")
                L.append(f"| {lg} | {lo:.0%}-{hi:.0%} | this season, 4h rule (live) | {line(b4)} |")
    (BT / "EDGE_OOS.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
