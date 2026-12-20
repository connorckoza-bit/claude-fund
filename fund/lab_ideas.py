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


def favorite_late_drift(s):
    """Buy a 55-75c favorite 30 min before start if it rose 3+ pts over the prior 3h."""
    i = A.snapshot_entry(s, 30, 0.55, 0.75)
    if i is None:
        return None
    b = A.at(s["T"], s["P"], 180)[i]
    return i if not np.isnan(b) and s["P"][i] - b >= 0.03 else None


def longshot_10_20(s):
    """Buy a 10-20c longshot 4h before start (NHL/NFL/tennis skipped)."""
    if s["tag"] in ("nhl", "nfl", "tennis"):
        return None
    return A.snapshot_entry(s, 240, 0.10, 0.20)


def underdog_late_20_35(s):
    """Buy a 20-35c side 45 min before start (later entry, sharper price) (NHL/NFL/tennis skipped)."""
    if s["tag"] in ("nhl", "nfl", "tennis"):
        return None
    return A.snapshot_entry(s, 45, 0.20, 0.35)
