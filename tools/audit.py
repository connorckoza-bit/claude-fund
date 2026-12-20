"""Hourly Auditor reconciliation (Dec 20). Writes state/audit.json and a TEAM_NOTES "Audit" line.
Realized P&L should only move when a bet settles or sells, so a change in implied realized with the same
closed-bet count is an unexplained gap."""
import json, datetime as D, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
DEPOSITS = 135.34
d = json.load(open(R / "state/pm_live/state.json")); b = d["breakdown"]; s = d["strategy"]
try:
    prev = json.load(open(R / "state/audit.json"))
except Exception:
    prev = {}
pv = b["positions_value"]; eq = round(b["cash"] + pv, 2); unr = round(pv - s["open_cost"], 2)
tot = round(eq - DEPOSITS, 2); rl = round(tot - unr, 2)
same = prev.get("strategy", {}).get("closed_bets") == s["closed_bets"] and len(d.get("closed", [])) == prev.get("closed_n", len(d.get("closed", [])))
gap = round(rl - prev["realized_implied"], 2) if same and "realized_implied" in prev else 0.0
# Polymarket US pays back 70% of API taker fees (until Dec 31) as cash: that is income, not a gap.
rebates = 0.0
for act in b.get("activities") or []:
    ch = act.get("accountBalanceChange") or {}
    if "REBATE" in act.get("type", "") and "COMPLETED" in ch.get("status", "") and ch.get("updateTime", "") > prev.get("t", "9"):
        rebates += float(ch["amount"]["value"])
gap = round(gap - rebates, 2)
now = D.datetime.now(D.timezone.utc)
a = {"t": now.isoformat(timespec="seconds"), "cash": b["cash"], "positions_value": pv, "equity": eq, "deposits": DEPOSITS,
     "total_pnl": tot, "open_cost": s["open_cost"], "unrealized_vs_cost": unr, "realized_implied": rl,
     "closed_n": len(d.get("closed", [])), "strategy": s, "gap": gap, "fee_rebates_since_last": round(rebates, 2), "last_run": d["summary"]["t"]}
json.dump(a, open(R / "state/audit.json", "w"), indent=1)
et = (now - D.timedelta(hours=5)).strftime("%b %-d %-I:%M %p ET")
p = R / "TEAM_NOTES.md"; t = p.read_text()
t = t.replace("## Audit\n", f"## Audit\n- {et} (Auditor): equity ${eq}, total {tot}, unrealized {unr}, realized {rl}; unexplained gap {gap}. Strategy {s['realized_total']} over {s['closed_bets']}.\n", 1)
p.write_text(t)
print(json.dumps({k: a[k] for k in ("equity", "total_pnl", "unrealized_vs_cost", "realized_implied", "gap", "last_run")}))
