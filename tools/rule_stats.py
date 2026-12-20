"""Per-rule live scorecard for the real bot (Hiring, Dec 20): Executive's pull rule needs each rule's own
settled count and P&L per bet, which the daily strategy ledger doesn't split out.
Usage: python3 tools/rule_stats.py  -> prints and writes state/pm_live/rule_stats.json"""
import json, pathlib

def rule_stats(state):
    out = {}
    for c in state.get("closed", []):
        if c.get("pnl") is None:
            continue
        r = c.get("rule") or "untagged"
        o = out.setdefault(r, {"bets": 0, "wins": 0, "pnl": 0.0, "staked": 0.0})
        o["bets"] += 1; o["wins"] += c["pnl"] > 0; o["pnl"] += c["pnl"]; o["staked"] += c.get("cost") or 0
    for o in out.values():
        o["pnl"] = round(o["pnl"], 2); o["staked"] = round(o["staked"], 2)
        o["per_bet_pct"] = round(100 * o["pnl"] / o["staked"], 1) if o["staked"] else None
        o["pull_check"] = o["bets"] >= 20 and (o["per_bet_pct"] or 0) < -5
    return out

if __name__ == "__main__":
    root = pathlib.Path(__file__).resolve().parents[1]
    s = rule_stats(json.load(open(root / "state/pm_live/state.json")))
    json.dump(s, open(root / "state/pm_live/rule_stats.json", "w"), indent=1)
    for r, o in s.items():
        print(f"{r:12} {o['bets']:3} bets {o['wins']} won  ${o['pnl']:+.2f}  {o['per_bet_pct']}%  pull={o['pull_check']}")
