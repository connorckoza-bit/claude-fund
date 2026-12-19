"""Match Polymarket US game markets to ESPN sportsbook odds (Hiring, Dec 19).

Polymarket US game slugs look like aec-<league>-<team1>-<team2>-<YYYY-MM-DD>, and YES is team1.
Checked on aec-nba-por-cha-2026-12-19: YES (Portland, the away team) traded at 0.625 while DraftKings
had Portland at 0.616 no-vig. Only pro leagues are matched; college abbreviations differ between sites."""
import json
from pathlib import Path

ODDS = Path(__file__).resolve().parent.parent / "state" / "espn_odds.json"
LEAGUES = {"nba": "nba", "nfl": "nfl", "nhl": "nhl"}


def load(path=ODDS):
    try:
        return json.loads(Path(path).read_text()).get("games", [])
    except Exception:
        return []


def fair_yes(slug, games):
    """Book no-vig probability that YES (team1 in the slug) wins, or None if no confident match."""
    parts = (slug or "").split("-")
    if len(parts) < 7 or parts[0] != "aec" or parts[1] not in LEAGUES:
        return None
    lg, t1, t2 = LEAGUES[parts[1]], parts[2].upper(), parts[3].upper()
    for g in games:
        if g.get("league") != lg or g.get("status") not in (None, "pre"):
            continue
        h, a = (g.get("home_abbr") or "").upper(), (g.get("away_abbr") or "").upper()
        if {h, a} == {t1, t2}:
            return g["home_p"] if t1 == h else g["away_p"]
    return None
