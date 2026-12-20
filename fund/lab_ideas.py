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
