"""Free sportsbook fair odds from ESPN's public scoreboard (no key). Hiring, Dec 19.

ESPN's scoreboard JSON embeds a sportsbook moneyline for most upcoming NBA/NFL/NHL/college games.
We convert each pair of moneylines into no-vig win probabilities and save them to state/espn_odds.json,
so a US objective-pricer ghost can compare Polymarket US game prices with bookmaker consensus.
Runs inside the Polymarket job at most every 30 minutes; any failure is ignored."""
import json
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "state" / "espn_odds.json"
LEAGUES = {"nba": "basketball/nba", "nfl": "football/nfl", "nhl": "hockey/nhl",
           "ncaab": "basketball/mens-college-basketball", "ncaaf": "football/college-football"}
URL = "https://site.api.espn.com/apis/site/v2/sports/{}/scoreboard"


def implied(ml):
    ml = float(ml)
    return 100 / (ml + 100) if ml > 0 else -ml / (-ml + 100)


def parse(board, league):
    games = []
    for ev in board.get("events", []) or []:
        comp = (ev.get("competitions") or [{}])[0]
        teams = {c.get("homeAway"): (c.get("team") or {}) for c in comp.get("competitors", []) or []}
        odds = (comp.get("odds") or [{}])[0] or {}
        hml = (odds.get("homeTeamOdds") or {}).get("moneyLine")
        aml = (odds.get("awayTeamOdds") or {}).get("moneyLine")
        ml = odds.get("moneyline") or {}                   # newer ESPN shape: moneyline.home.close.odds = "-150"
        if hml in (None, "") and ml:
            pick = lambda side: ((ml.get(side) or {}).get("close") or (ml.get(side) or {}).get("open") or {}).get("odds")
            hml, aml = pick("home"), pick("away")
        if isinstance(hml, str):
            hml = hml.replace("+", "").strip() if hml.strip().upper() != "EVEN" else "100"
        if isinstance(aml, str):
            aml = aml.replace("+", "").strip() if aml.strip().upper() != "EVEN" else "100"
        if "home" not in teams or "away" not in teams or hml in (None, "") or aml in (None, ""):
            continue
        try:
            ph, pa = implied(hml), implied(aml)
        except (TypeError, ValueError):
            continue
        tot = ph + pa
        games.append({"league": league, "start": ev.get("date"), "status": ((ev.get("status") or {}).get("type") or {}).get("state"),
                      "home": teams["home"].get("displayName"), "home_abbr": teams["home"].get("abbreviation"),
                      "away": teams["away"].get("displayName"), "away_abbr": teams["away"].get("abbreviation"),
                      "home_p": round(ph / tot, 4), "away_p": round(pa / tot, 4), "book": (odds.get("provider") or {}).get("name")})
    return games


def update(now=None, fetch=None, out=OUT):
    now = now or datetime.now(timezone.utc)
    try:
        old = json.loads(out.read_text())
        if now - datetime.fromisoformat(old["t"]) < timedelta(minutes=15):   # Hiring Dec 19 3:48 PM: 15 min so line chase sees moves sooner
            return old
    except Exception:
        pass
    fetch = fetch or (lambda u: json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "claude-fund"}), timeout=15).read()))
    # Hiring, Dec 19 3:48 AM: the default scoreboard showed last night's finished games (no odds) overnight,
    # so ask for today and tomorrow (US Eastern dates) explicitly.
    et = now - timedelta(hours=5)
    days = [(et + timedelta(days=k)).strftime("%Y%m%d") for k in (0, 1)]
    games, errors, seen, sample = [], [], 0, None
    for lg, path in LEAGUES.items():
        for day in days:
            try:
                # Hiring, Dec 20: the plain college scoreboard lists only ranked games (5 a night); groups=50 (all of
                # Division I basketball) / groups=80 (FBS football) with limit=400 returns every game with odds.
                extra = {"ncaab": "&groups=50&limit=400", "ncaaf": "&groups=80&limit=400"}.get(lg, "")
                board = fetch(URL.format(path) + f"?dates={day}" + extra)
                seen += len(board.get("events", []) or [])
                games += parse(board, lg)
                if sample is None:                      # keep one raw odds object so an empty feed can be diagnosed
                    for ev in board.get("events", []) or []:
                        o = ((ev.get("competitions") or [{}])[0].get("odds") or [None])[0]
                        if o:
                            sample = json.dumps(o)[:1500]; break
            except Exception as e:
                errors.append(f"{lg} {day}: {str(e)[:80]}")
    # Hiring, Dec 19 11:48 AM: keep each game's previous line so a line-move signal (Brainstorm's pm_us_line_chase)
    # can see how far the book moved between pulls. key = league|home|away|start.
    try:
        prior = {f"{g['league']}|{g['home']}|{g['away']}|{g['start']}": g for g in json.loads(out.read_text()).get("games", [])}
        prior_t = json.loads(out.read_text()).get("t")
    except Exception:
        prior, prior_t = {}, None
    for g in games:
        p0 = prior.get(f"{g['league']}|{g['home']}|{g['away']}|{g['start']}")
        if p0:
            g["prev_home_p"], g["prev_t"] = p0["home_p"], prior_t
            g["home_move"] = round(g["home_p"] - p0["home_p"], 4)
    data = {"t": now.isoformat(timespec="seconds"), "events_seen": seen, "odds_sample": sample, "games": games, "errors": errors}
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=1))
    return data
