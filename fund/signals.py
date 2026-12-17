"""External 'smart money' signals. Every fetch is best-effort: a failure returns nothing
and the strategy simply runs without the boost."""
import re
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (claude-fund research bot)"}


def insider_cluster_buys(universe) -> dict[str, str]:
    """Recent open-market insider cluster buys (2+ insiders, Form 4) from OpenInsider."""
    url = "http://openinsider.com/latest-cluster-buys"
    try:
        html = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20).read().decode("utf-8", "ignore")
    except Exception:
        return {}
    out = {}
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", html, re.S):
        cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)]
        tick = next((c for c in cells if c in universe), None)
        if tick and tick not in out:
            value = next((c for c in cells if c.startswith("+$")), "")
            out[tick] = f"insiders bought {value}".strip()
    return out
