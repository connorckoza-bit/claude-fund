"""Strategy Lab ideas. Each function takes one price series s (keys: T minutes, P prices, start minute, won, tag, side)
and returns the index to buy at, or None. Brainstorm adds new ideas here; `python -m fund.lab <name> [tp] [sl]` tests one.
"""
import numpy as np

from . import pm_analyze as A


def underdog_20_35(s):
    """Live rule: buy a 20-35c side 4h before start (NHL/NFL/tennis skipped)."""
    if s["tag"] in ("nhl", "nfl", "tennis"):
        return None
    return A.snapshot_entry(s, 240, 0.20, 0.35)


def ncaab_side_35_45(s):
    """College basketball side priced 35-45c, 4h before start (live since Dec 20 via the favorites study)."""
    if s["tag"] != "ncaa-basketball":
        return None
    return A.snapshot_entry(s, 240, 0.35, 0.45)


def home_dog_20_35(s):
    """Underdog 20-35c 4h before start, only when it is the second team in the slug (home side)."""
    if s["tag"] in ("nhl", "nfl", "tennis") or s.get("side") not in (1, "home", "b"):
        return None
    return A.snapshot_entry(s, 240, 0.20, 0.35)


def underdog_early_20_35(s):
    """Underdog 20-35c bought 12h before start (earlier, possibly softer price) (NHL/NFL/tennis skipped)."""
    if s["tag"] in ("nhl", "nfl", "tennis"):
        return None
    return A.snapshot_entry(s, 720, 0.20, 0.35)


def dog_drifted_down(s):
    """Underdog 20-35c at T-4h that fell 4+ pts over the prior 8h (overreaction fade)."""
    if s["tag"] in ("nhl", "nfl", "tennis"):
        return None
    i = A.snapshot_entry(s, 240, 0.20, 0.35)
    if i is None:
        return None
    b = A.at(s["T"], s["P"], 480)[i]
    return i if not np.isnan(b) and b - s["P"][i] >= 0.04 else None


def dog_steamed_up(s):
    """Underdog 20-35c at T-4h that rose 3+ pts over the prior 8h (money coming in on the dog)."""
    if s["tag"] in ("nhl", "nfl", "tennis"):
        return None
    i = A.snapshot_entry(s, 240, 0.20, 0.35)
    if i is None:
        return None
    b = A.at(s["T"], s["P"], 480)[i]
    return i if not np.isnan(b) and s["P"][i] - b >= 0.03 else None


def soft_fav_40_50(s):
    """Near coin-flip side 40-50c at T-4h in sports where dogs held up (college bb, soccer, NBA, CFB)."""
    if s["tag"] in ("nhl", "nfl", "tennis"):
        return None
    return A.snapshot_entry(s, 240, 0.40, 0.50)


def soccer_side_35_45(s):
    """Soccer side 35-45c at T-4h (soccer dogs were +29% at 20-35c; does the bias extend up the range?)."""
    if s["tag"] not in ("soccer", "epl"):
        return None
    return A.snapshot_entry(s, 240, 0.35, 0.45)


def ncaab_dog_15_20(s):
    """College basketball longshot 15-20c at T-4h (college dogs were the strongest group at 20-45c)."""
    if s["tag"] != "ncaa-basketball":
        return None
    return A.snapshot_entry(s, 240, 0.15, 0.20)


def underdog_25_35_live(s):
    """Current live rule (Dec 20 card): 25-35c side 4h before start, NHL/NFL/tennis/EPL skipped."""
    if s["tag"] in ("nhl", "nfl", "tennis", "epl"):
        return None
    return A.snapshot_entry(s, 240, 0.25, 0.35)


def away_dog_25_35(s):
    """Away-side (first team in the slug) underdog 25-35c 4h before start: is the dog edge an away-team bias?"""
    if s["tag"] in ("nhl", "nfl", "tennis", "epl") or s.get("side") not in (0, "away", "a"):
        return None
    return A.snapshot_entry(s, 240, 0.25, 0.35)
