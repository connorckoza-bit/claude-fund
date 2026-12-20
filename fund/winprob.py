"""Our own pregame win probability for a game (Dec 20, Connor: "compare Polymarket to your expected chance of winning,
based on injuries, team history, home or away, everything you can think of").

Built only from what was known before each game, from ESPN history (tools/espn_history.py):
- strength: margin-of-victory Elo over last season and this one (pulled 1/4 back to average each new season)
- home court / ice / field (0 on a neutral site), rest days and back-to-backs, last-10 scoring margin
- who is missing: basketball, the share of the team's points from regulars (12+ min in 3+ of the last 10 games) who
  don't play; hockey, the share of skater ice time missing plus the starting goalie's shrunk save % vs league;
  football, whether the usual quarterback isn't the one throwing
A logistic regression turns these into a probability, refit every week on earlier games only (walk-forward).
Caveat: "who plays" comes from the box score, i.e. the final lineup, which the bot would see on injury reports and
lineups before tip-off but not always 4 hours before."""
import gzip
import json
import math
from collections import defaultdict, deque
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parent.parent / "backtests"
CFG = {   # Elo K, home edge in Elo points, new-season month
    "nba": (20, 70, 9), "nhl": (8, 30, 9), "nfl": (20, 50, 8), "cfb": (25, 70, 7), "ncaa-basketball": (25, 90, 10)}
FEATS = ["elo", "home", "rest", "b2b", "form", "missing", "goalie", "qb"]


def _mins(v):
    try:
        if ":" in str(v):
            m, s = str(v).split(":")
            return int(m) + int(s) / 60
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def _num(v):
    try:
        return float(str(v).replace("+", ""))
    except (TypeError, ValueError):
        return 0.0


def load(league):
    with gzip.open(DATA / f"espn_{league}.json.gz", "rt") as f:
        return json.load(f)


def _who(league, rows):
    """Per player this game: (minutes or ice time, points) for those who played; plus goalie and QB."""
    played, goalie, qb = {}, None, None
    best_g, best_att = 0, 0
    for r in rows or []:
        s = r.get("s") or {}
        if league in ("nba", "ncaa-basketball"):
            m = _mins(s.get("min"))
            if m > 0:
                played[r["id"]] = (m, _num(s.get("pts")))
        elif league == "nhl":
            if r.get("g") == "goalies":
                t = _mins(s.get("toi"))
                if t > best_g:
                    best_g, goalie = t, (r["id"], _num(s.get("sa")), _num(s.get("sv")))
            else:
                t = _mins(s.get("toi"))
                if t > 0:
                    played[r["id"]] = (t, 0.0)
        else:
            if r.get("g") == "passing":
                att = _num(str(s.get("c/att", "0/0")).split("/")[-1])
                if att > best_att:
                    best_att, qb = att, r["id"]
    return played, goalie, qb


def features(league):
    """[(game, home-minus-away feature dict, home_won)] in date order; features use earlier games only."""
    K, HFA, new_month = CFG[league]
    elo = defaultdict(lambda: 1500.0)
    last = {}
    margins = defaultdict(lambda: deque(maxlen=10))
    hist = defaultdict(lambda: deque(maxlen=10))     # team -> recent games' {player: (min, pts)}
    qbs = defaultdict(lambda: deque(maxlen=3))
    gstats = defaultdict(lambda: [0.0, 0.0])          # goalie -> [shots, saves]
    lg_sv = [0.0, 0.0]
    season = None
    out = []
    for g in load(league):
        d = datetime.fromisoformat(g["date"].replace("Z", "+00:00"))
        s = d.year if d.month >= new_month else d.year - 1
        if season is not None and s != season:
            for t in list(elo):
                elo[t] = 1500 + 0.75 * (elo[t] - 1500)
            last.clear()
        season = s
        h, a = g["home_id"], g["away_id"]
        box = g.get("box") or {}
        f = {}
        hfa = 0 if g.get("neutral") else HFA
        f["elo"] = (elo[h] + hfa - elo[a]) / 100
        f["home"] = 0.0 if g.get("neutral") else 1.0
        rest = {t: min(4.0, (d - last[t]).total_seconds() / 86400) if t in last else 4.0 for t in (h, a)}
        f["rest"] = rest[h] - rest[a]
        f["b2b"] = float(rest[h] < 1.5) - float(rest[a] < 1.5)
        f["form"] = ((np.mean(margins[h]) if margins[h] else 0) - (np.mean(margins[a]) if margins[a] else 0)) / 10
        miss, gq, qbx, who = {}, {}, {}, {}
        for t in (h, a):
            played, goalie, qb = _who(league, box.get(t))
            who[t] = (played, goalie, qb)
            past = hist[t]
            m = 0.0
            if box.get(t) and len(past) >= 3 and league in ("nba", "ncaa-basketball", "nhl"):
                tot = defaultdict(lambda: [0, 0.0, 0.0])
                for gm in past:
                    for p, (mn, pt) in gm.items():
                        tot[p][0] += 1; tot[p][1] += mn; tot[p][2] += pt
                key = 2 if league != "nhl" else 1
                team_total = sum(v[key] for v in tot.values()) / len(past) or 1
                m = sum(v[key] / len(past) for p, v in tot.items()
                        if v[0] >= 3 and v[1] / v[0] >= 12 and p not in played) / team_total
            miss[t] = m
            if goalie:
                sh, sv = gstats[goalie[0]]
                base = lg_sv[1] / lg_sv[0] if lg_sv[0] else 0.9
                gq[t] = ((sv + 300 * base) / (sh + 300) - base) * 100
            else:
                gq[t] = 0.0
            qbx[t] = float(bool(qb) and len(qbs[t]) >= 2 and qb not in qbs[t])
        f["missing"] = miss[h] - miss[a]
        f["goalie"] = gq[h] - gq[a]
        f["qb"] = qbx[h] - qbx[a]
        won = 1.0 if g["home_score"] > g["away_score"] else 0.0 if g["home_score"] < g["away_score"] else 0.5
        out.append((g, f, won))
        # update state after the game
        mov = g["home_score"] - g["away_score"]
        e = 1 / (1 + 10 ** (-(elo[h] + hfa - elo[a]) / 400))
        wd = (elo[h] + hfa - elo[a]) if mov > 0 else (elo[a] - elo[h] - hfa)
        mult = math.log(abs(mov) + 1) * 2.2 / (wd * 0.001 + 2.2) if mov else 1.0
        delta = K * mult * (won - e)
        elo[h] += delta; elo[a] -= delta
        margins[h].append(mov); margins[a].append(-mov)
        for t in (h, a):
            last[t] = d
            played, goalie, qb = who[t]
            if played:
                hist[t].append(played)
            if qb:
                qbs[t].append(qb)
            if goalie:
                gstats[goalie[0]][0] += goalie[1]; gstats[goalie[0]][1] += goalie[2]
                lg_sv[0] += goalie[1]; lg_sv[1] += goalie[2]
    return out


def walk_forward(league, start="2026-10-01", refit_days=7):
    """{espn game id: P(home wins)} for games from `start`, each from a model fit only on earlier games."""
    from sklearn.linear_model import LogisticRegression
    rows = features(league)
    X = np.array([[f[k] for k in FEATS] for _, f, _ in rows])
    y = np.array([w for *_, w in rows])
    dates = [datetime.fromisoformat(g["date"].replace("Z", "+00:00")) for g, _, _ in rows]
    first = dates[0] + timedelta(days=30)                     # let Elo warm up before training on a game
    keep = np.array([dt >= first and w != 0.5 for dt, w in zip(dates, y)])
    out, model, fit_at = {}, None, None
    for i, (g, _, _) in enumerate(rows):
        if g["date"] < start:
            continue
        if model is None or (dates[i] - fit_at).days >= refit_days:
            tr = keep & np.array([dt < dates[i].replace(hour=0, minute=0) for dt in dates])
            model = LogisticRegression(max_iter=1000).fit(X[tr], y[tr])
            fit_at = dates[i]
        out[g["id"]] = float(model.predict_proba(X[i:i + 1])[0, 1])
    return out, rows, model
