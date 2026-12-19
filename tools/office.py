"""Post to the Claude Fund office (state/office.json), which docs/office.html shows.
  python3 tools/office.py TEAM --project "what we're working on" [--report "latest finding"] [--to OTHER_TEAM --msg "note"]
Teams: executive, research, create_destroy, brainstorm, hiring, auditor."""
import argparse, json
from datetime import datetime, timezone
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "state" / "office.json"
TEAMS = ["executive", "research", "create_destroy", "brainstorm", "hiring", "auditor", "scout"]


def post(team, project=None, report=None, to=None, msg=None, now=None):
    now = now or datetime.now(timezone.utc).isoformat(timespec="seconds")
    o = json.loads(P.read_text()) if P.exists() else {"teams": {}, "messages": []}
    t = o["teams"].setdefault(team, {})
    if project:
        t["project"] = project
    if report:
        t.setdefault("reports", []).insert(0, {"t": now, "text": report})
        t["reports"] = t["reports"][:10]
    t["last_active"] = now
    if to and msg:
        o["messages"].insert(0, {"t": now, "from": team, "to": to, "text": msg})
        o["messages"] = o["messages"][:100]
    P.parent.mkdir(parents=True, exist_ok=True)
    P.write_text(json.dumps(o, indent=1))
    return o


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("team", choices=TEAMS)
    a.add_argument("--project"); a.add_argument("--report"); a.add_argument("--to"); a.add_argument("--msg")
    x = a.parse_args()
    post(x.team, x.project, x.report, x.to, x.msg)
