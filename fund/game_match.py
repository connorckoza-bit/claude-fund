"""Match Polymarket US game markets to ESPN sportsbook odds (Hiring, Dec 19).

Polymarket US game slugs look like aec-<league>-<team1>-<team2>-<YYYY-MM-DD>, and YES is team1.
Checked on aec-nba-por-cha-2026-12-19: YES (Portland, the away team) traded at 0.625 while DraftKings
had Portland at 0.616 no-vig. Only pro leagues are matched; college abbreviations differ between sites."""
import json
from pathlib import Path

ODDS = Path(__file__).resolve().parent.parent / "state" / "espn_odds.json"
LEAGUES = {"nba": "nba", "nfl": "nfl", "nhl": "nhl", "cbb": "ncaab", "cfb": "ncaaf"}
# Hiring, Dec 20: college slugs use Polymarket's own team codes (iowast, stan, pepp), not ESPN abbreviations, so a code
# also matches when ESPN's team name, squashed to letters, starts with it. A game counts only if exactly one ESPN game
# matches both teams.


# Hiring, Dec 20 8:50 AM ET: 3 of 10 NBA games and 11 of 14 college games tonight had sportsbook odds but no match.
# NBA: Polymarket uses was/pho/uta where ESPN uses WSH/PHX/UTAH. College: codes like nhamp, flst, maslow are the
# name's letters in order, not a prefix. Both teams must still match exactly one game.
ALIAS = {"was": "wsh", "pho": "phx", "uta": "utah", "nop": "no", "sas": "sa", "gsw": "gs", "nyk": "ny"}


def _subseq(code, n):
    """Letters of code in order within the first 2*len+2 letters of the name (nhamp in newhampshire, not in
    northernarizonalumberjacks)."""
    it = iter(n[:2 * len(code) + 2])
    return all(ch in it for ch in code)


def _team_ok(code, abbr, name):
    code = code.lower()
    if code == (abbr or "").lower() or ALIAS.get(code) == (abbr or "").lower():
        return True
    n = "".join(ch for ch in (name or "").lower() if ch.isalpha())
    n2 = n.replace("state", "st")
    if len(code) < 4:
        return False
    return n.startswith(code) or n2.startswith(code) or (code[0] == n[:1] and _subseq(code, n))


def _match(lg, t1, t2, games):
    hits = []
    for g in games:
        if g.get("league") != lg or g.get("status") not in (None, "pre"):
            continue
        h, a = g.get("home_abbr"), g.get("away_abbr")
        if _team_ok(t1, h, g.get("home")) and _team_ok(t2, a, g.get("away")):
            hits.append((g, True))
        elif _team_ok(t1, a, g.get("away")) and _team_ok(t2, h, g.get("home")):
            hits.append((g, False))
    return hits[0] if len(hits) == 1 else (None, None)


MAX_AGE_MIN = 16   # Dec 19 (research: a public de-vig bot died on stale odds). Our free ESPN feed refreshes every 15
                   # min on 5-min runs, so ~16 min is the freshest we can guarantee; anything older is ignored.


def fresh(now, path=ODDS):
    """True if the sportsbook odds file was pulled within MAX_AGE_MIN minutes of `now`."""
    from datetime import datetime, timedelta
    try:
        t = datetime.fromisoformat(json.loads(Path(path).read_text())["t"])
        return now - t <= timedelta(minutes=MAX_AGE_MIN)
    except Exception:
        return False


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
    g, t1_home = _match(LEAGUES[parts[1]], parts[2], parts[3], games)
    if g is None:
        return None
    return g["home_p"] if t1_home else g["away_p"]


def _game(slug, games):
    parts = (slug or "").split("-")
    if len(parts) < 7 or parts[0] != "aec" or parts[1] not in LEAGUES:
        return None, None
    return _match(LEAGUES[parts[1]], parts[2], parts[3], games)


def line_move(slug, games):
    """How far the sportsbook moved toward YES (team1) since its previous pull (about 30 min), or None."""
    g, yes_home = _game(slug, games)
    if not g or g.get("home_move") is None:
        return None
    return g["home_move"] if yes_home else -g["home_move"]


def start_of(slug, games):
    """Game start time (ISO string from ESPN) for a matched pre-game market, or None."""
    g, _ = _game(slug, games)
    return (g or {}).get("start")
