"""Fetch ESPN game history for the win-probability model (Dec 20, Connor: "build our own expected odds").

Scoreboards (scores, home/away, neutral site) for last season and this one, then each game's summary:
the pregame DraftKings moneyline ESPN shows (pickcenter) and the box score (who played, minutes, goalies).
Writes backtests/espn_<league>.json.gz. Usage: python tools/espn_history.py [league ...]"""
import gzip, json, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path

BASE = "https://site.api.espn.com/apis/site/v2/sports/"
LEAGUES = {   # path, extra scoreboard params, season windows
    "nba": ("basketball/nba", "", [("2025-10-21", "2026-06-20"), ("2026-10-01", "2026-12-20")]),
    "nhl": ("hockey/nhl", "", [("2025-10-07", "2026-06-20"), ("2026-10-01", "2026-12-20")]),
    "nfl": ("football/nfl", "", [("2025-09-04", "2026-02-10"), ("2026-09-01", "2026-12-20")]),
    "cfb": ("football/college-football", "&groups=80", [("2025-08-23", "2026-01-20"), ("2026-08-20", "2026-12-20")]),
    "ncaa-basketball": ("basketball/mens-college-basketball", "&groups=50",
                        [("2025-11-03", "2026-04-07"), ("2026-11-01", "2026-12-20")]),
}
OUT = Path(__file__).resolve().parent.parent / "backtests"


def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
                return json.loads(r.read())
        except Exception as e:  # noqa: BLE001
            if i == tries - 1:
                print("failed", url[-90:], e, file=sys.stderr)
                return None
            time.sleep(1 + 2 * i)


def days(a, b):
    d, e = date.fromisoformat(a), date.fromisoformat(b)
    while d <= e:
        yield d
        d += timedelta(days=1)


def board(path, extra, d):
    js = get(f"{BASE}{path}/scoreboard?dates={d:%Y%m%d}&limit=500{extra}") or {}
    out = []
    for ev in js.get("events", []):
        c = (ev.get("competitions") or [{}])[0]
        if (c.get("status") or {}).get("type", {}).get("completed") is not True:
            continue
        t = {x["homeAway"]: x for x in c.get("competitors", [])}
        if set(t) != {"home", "away"}:
            continue
        out.append({"id": ev["id"], "date": ev["date"], "neutral": bool(c.get("neutralSite")),
                    "season_type": (ev.get("season") or {}).get("type"),
                    **{f"{k}_{f}": v for k in ("home", "away") for f, v in (
                        ("id", t[k]["team"]["id"]), ("abbr", t[k]["team"].get("abbreviation")),
                        ("name", t[k]["team"].get("displayName")), ("loc", t[k]["team"].get("location")),
                        ("short", t[k]["team"].get("shortDisplayName")), ("score", float(t[k].get("score") or 0)))}})
    return out


def summary(path, g):
    js = get(f"{BASE}{path}/summary?event={g['id']}")
    if not js:
        return g
    pc = [p for p in js.get("pickcenter") or [] if (p.get("homeTeamOdds") or {}).get("moneyLine")]
    if pc:
        p = pc[0]
        g["ml_home"], g["ml_away"] = p["homeTeamOdds"]["moneyLine"], p["awayTeamOdds"].get("moneyLine")
        g["spread"], g["book"] = p.get("spread"), (p.get("provider") or {}).get("name")
    box = {}
    for team in (js.get("boxscore") or {}).get("players") or []:
        rows = []
        for grp in team.get("statistics") or []:
            lab = [l.lower() for l in grp.get("labels") or grp.get("keys") or []]
            for a in grp.get("athletes") or []:
                if not (a.get("athlete") or {}).get("id"):
                    continue
                st = dict(zip(lab, a.get("stats") or []))
                rows.append({"id": a["athlete"]["id"], "n": a["athlete"].get("shortName"), "g": grp.get("name") or grp.get("type"),
                             "start": bool(a.get("starter")), "dnp": bool(a.get("didNotPlay")) or not a.get("stats"), "s": st})
        box[team["team"]["id"]] = rows
    g["box"] = box
    return g


def fetch(league):
    path, extra, seasons = LEAGUES[league]
    with ThreadPoolExecutor(8) as ex:
        games = [g for gs in ex.map(lambda d: board(path, extra, d), [d for a, b in seasons for d in days(a, b)]) for g in gs]
    games = list({g["id"]: g for g in games}.values())
    print(league, len(games), "games", file=sys.stderr)
    with ThreadPoolExecutor(10) as ex:
        games = list(ex.map(lambda g: summary(path, g), games))
    games.sort(key=lambda g: g["date"])
    with gzip.open(OUT / f"espn_{league}.json.gz", "wt") as f:
        json.dump(games, f, separators=(",", ":"))
    print(league, "saved", sum("ml_home" in g for g in games), "with odds", file=sys.stderr)


if __name__ == "__main__":
    for lg in sys.argv[1:] or LEAGUES:
        fetch(lg)
