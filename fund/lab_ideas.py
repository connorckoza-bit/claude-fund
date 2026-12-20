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
