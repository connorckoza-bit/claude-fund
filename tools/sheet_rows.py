"""Print every trade from the live and paper journals as tracker rows (JSON), optionally
skipping order IDs already in the sheet. Usage: python tools/sheet_rows.py [existing_ids.json]"""
import json, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
seen = set(json.loads(Path(sys.argv[1]).read_text())) if len(sys.argv) > 1 else set()
rows = []
for acct, path in [("Real money", ROOT / "state" / "journal.json"), ("Paper", ROOT / "state" / "paper" / "journal.json")]:
    if not path.exists():
        continue
    for e in json.loads(path.read_text()):
        t = datetime.fromisoformat(e["t"]).astimezone(ZoneInfo("America/New_York")).strftime("%Y-%m-%d %H:%M")
        for o in e.get("orders", []):
            oid = str(o.get("order_id", ""))
            if oid in seen:
                continue
            why = e.get("reasons", {}).get(o["symbol"], "")
            if o["side"] == "sell" and o["symbol"] not in e.get("targets", {}):
                why = "sold: no longer a pick"
            rows.append([t, acct, o["side"].title(), o["symbol"], o["usd"], e["equity"], e.get("strategy", ""), why, oid])
rows.sort(key=lambda r: r[0])
print(json.dumps(rows))
