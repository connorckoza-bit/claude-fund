"""Claude Fund dashboard. Reads the bot's state files from this repo; redeploys on every bot commit."""
import json
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

ROOT = Path(__file__).parent
FLOOR, START = 70.0, 100.0
BLUE, RED, MUTED = "#257de0", "#d03b3b", "#666666"

st.set_page_config(page_title="Claude Fund", page_icon="📈", layout="centered")
st.markdown("""<style>
#MainMenu, footer, header {visibility: hidden;}
.block-container {padding-top: 2rem; max-width: 880px;}
[data-testid="stMetricValue"] {font-size: 1.7rem;}
[data-testid="stMetric"] {background: #f6f6f4; border-radius: 10px; padding: 12px 16px;}
.pill {display:inline-block;padding:4px 12px;border-radius:999px;font-size:0.85rem;font-weight:600;}
</style>""", unsafe_allow_html=True)


def load(account: str, name: str, default):
    p = ROOT / "state" / ("" if account == "live" else account) / name
    try:
        return json.loads(p.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return default


st.markdown("## Claude Fund")
account = st.segmented_control("Account", ["Tournament", "Real money"], default="Tournament",
                               label_visibility="collapsed") or "Real money"

DESCRIPTIONS = {
    "trend_etf": "Trend-following ETF rotation: the 2 strongest of SPY, QQQ, IWM, EFA, EEM, TLT, GLD, VNQ above their 200-day average, otherwise T-bills.",
    "aggressive": "Aggressive momentum: the 3 strongest large-cap stocks or sector ETFs over 3 months (above their 50-day average), boosted by recent insider cluster buying. Moves to T-bills when SPY falls below its 200-day average.",
    "aggressive_5": "Momentum, top 5: the 5 strongest large-cap stocks or sector ETFs over 3 months (above their 50-day average), boosted by insider cluster buying, half to T-bills in very volatile markets, all to T-bills when SPY is below its 200-day average.",
    "concentrated": "Concentrated momentum: the single strongest large-cap stock or sector ETF.",
    "lev_rotation": "3x ETF rotation: the strongest of TQQQ, SOXL, UPRO, TECL, FAS, TNA while SPY is above its 200-day average.",
    "day_trader_fixed": "A/B control for the Day trader: identical entries and -1.2% stop, but sells at a hard +3% instead of trailing. Whichever earns more decides the rule.",
    "day_trader": "Ghost day trader v2: buys volatile stocks up 2-8% today, but only when the S&P 500 is green. Cuts losers at -1.2% or after 2 checks; winners have no cap: once +2%, a trailing stop follows 1% behind the peak. Holds strong winners overnight.",
    "polymarket": "Ghost prediction-market bettor: backs strong favorites (priced 80-95%) in liquid Polymarket markets that resolve in 1-7 days, 10% of its bankroll per bet, up to 8 bets. Priced from real Polymarket odds; no real bets.",
    "pm_sure_thing": "Ghost: backs 95-99% favorites that settle within 2-48 hours. Small, steady wins; one upset hurts.",
    "pm_underdog": "Ghost contrarian: backs 10-30% underdogs with small 5% bets (up to 15), testing whether long shots are underpriced.",
    "regime_switcher": "Hybrid: reads the market's mood every hour. Calm uptrend: breakout + momentum. Choppy: dip buying. Downtrend: strongest sectors + half T-bills. Panic: sits out completely.",
    "pm_objective": "Ghost value bettor: prices each market itself (crypto from live prices and volatility, sports from the sportsbook consensus) and bets only when the crowd is off by 6+ points. Bets rarely but big: half-Kelly sizing, up to 30% of its bankroll on one bet.",
    "pm_momentum": "Ghost: follows markets whose odds moved 5+ points in the last 24 hours, betting the move continues.",
    "mega_day_trader": "Ghost, maximum aggression: up to 6 of the hottest movers (up 2-20% today, incl. 3x ETFs and meme stocks), +2% target, -1% stop, out by the next check either way, re-buys the same names freely, all money in play. Trades every half hour and holds winners overnight when they're up 1%+.",
    "core_satellite": "70% always in the S&P 500 and Nasdaq, 30% in the momentum top-5 sleeve. The most realistic hands-off setup.",
    "dual_momentum": "Owns US or international stocks, whichever did better over 12 months, and switches to bonds when stocks lag T-bills. Trades a few times a year.",
    "all_weather": "Fixed mix built to hold up in any economy: 30% stocks, 55% bonds, 7.5% gold, 7.5% commodities.",
    "qqq_hold": "Benchmark: just holds the Nasdaq 100. Any bot worth promoting has to beat this.",
    "dip_buyer": "Mean reversion: buys the 5 large caps that fell hardest in the last 5 days and sells once they recover their 10-day average. No market filter.",
    "low_vol_defensive": "Defensive: the 5 calmest names among staples, utilities, health care, gold and bonds. Always invested.",
    "sector_rotation": "Holds the 3 strongest S&P sectors over the last month, whatever the market is doing.",
    "breakout": "Buys stocks hitting a new 20-day high and sells when they drop below their 10-day low.",
    "lev_rotation_free": "Holds the strongest trending 3x ETF (TQQQ, SOXL, UPRO, TECL, FAS, TNA), no market filter.",
    "lev_trend": "Leveraged Nasdaq trend: 50% TQQQ + 50% QQQ while QQQ is above its 200-day average, otherwise T-bills.",
}
NAMES = {"dip_buyer": "Dip buyer", "low_vol_defensive": "Defensive low-volatility", "sector_rotation": "Sector rotation",
         "breakout": "Breakout hunter", "lev_rotation_free": "3x ETF rotation (no market filter)", "day_trader": "Day trader", "day_trader_fixed": "Day trader (fixed +3% control)", "polymarket": "Polymarket favorites", "pm_sure_thing": "Polymarket near-certainties",
         "pm_underdog": "Polymarket underdogs", "pm_momentum": "Polymarket momentum", "pm_objective": "Polymarket objective pricer", "regime_switcher": "Hybrid regime switcher", "core_satellite": "Core + satellite", "dual_momentum": "Dual momentum",
         "all_weather": "All-weather", "qqq_hold": "Nasdaq buy & hold (benchmark)", "mega_day_trader": "Mega day trader",
         "trend_etf": "ETF trend", "aggressive": "Aggressive momentum (top 3)", "aggressive_5": "Momentum (top 5)",
         "concentrated": "Concentrated (top 1 stock)", "lev_trend": "Leveraged Nasdaq", "lev_rotation": "3x ETF rotation", "hourly_scalper": "Hourly scalper (max 1h hold)"}
if account == "Tournament":
    lb = load("tournament", "leaderboard.json", {})
    prom = load("tournament", "promotion.json", {})
    books = load("tournament", "books.json", {})
    st.caption("The final five. Every bot checks the market every 10 minutes. Each runs on its own fake $100, priced with real market data every hour. No real orders. "
               "After 20 trading days the paper account switches to the leader if it is ahead by 3+ points. "
               "Ghost day traders are never promoted. Death of the losers: after 20 trading days, the last-place bot is cut "
               "if it trails the Nasdaq benchmark by more than 5 points (at most one per day).")
    if not lb.get("rows"):
        st.info("The tournament starts at the first market-hours run.")
        st.stop()
    st.dataframe(pd.DataFrame([{"Rank": i + 1, "Strategy": NAMES.get(r["strategy"], r["strategy"]), "Value": f"${r['value']:,.2f}",
                                "Return": f"{r['return']:+.1%}", "Worst drop": f"{r['worst_drop']:.1%}", "Trades": r["trades"],
                                "Holding": ", ".join(r["holding"])} for i, r in enumerate(lb["rows"])]),
                 hide_index=True, use_container_width=True)
    active = [r for r in lb["rows"] if not books.get(r["strategy"], {}).get("eliminated")]
    retired = [r for r in lb["rows"] if books.get(r["strategy"], {}).get("eliminated")]
    for i, r in enumerate(active):
        b = books.get(r["strategy"], {})
        with st.container(border=True):
            tag = ""
            st.markdown(f"##### #{i + 1} {NAMES.get(r['strategy'], r['strategy'])}{tag}")
            st.caption(DESCRIPTIONS.get(r["strategy"], ""))
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Value", f"${r['value']:,.2f}")
            m2.metric("Return", f"{r['return']:+.1%}")
            m3.metric("Worst drop", f"{r['worst_drop']:.1%}")
            m4.metric("Trades", r["trades"])
            st.markdown(f"**Holding now:** {'; '.join(r['holding']) or 'cash'}")
            h = b.get("history", [])
            if len(h) >= 2:
                df = pd.DataFrame(h); df["t"] = pd.to_datetime(df["t"]).dt.tz_convert("America/New_York")
                ch = alt.Chart(df).mark_line(color=BLUE, strokeWidth=2).encode(
                    x=alt.X("t:T", title=None, axis=alt.Axis(format="%b %d", grid=False)),
                    y=alt.Y("value:Q", title=None, scale=alt.Scale(zero=False), axis=alt.Axis(format="$,.0f", gridColor="#ececec")),
                    tooltip=[alt.Tooltip("t:T", format="%b %d %I:%M %p", title="Time"), alt.Tooltip("value:Q", format="$,.2f", title="Value")])
                st.altair_chart(ch.properties(height=160), use_container_width=True)
            log = b.get("log", [])
            if log:
                st.dataframe(pd.DataFrame([{"When (ET)": pd.Timestamp(e["t"]).tz_convert("America/New_York").strftime("%b %d %I:%M %p"),
                                            "Sold": ", ".join(e["sold"]) or "—", "Bought": ", ".join(e["bought"]) or "—",
                                            "Value": f"${e['value']:,.2f}", "Why": e["why"]} for e in reversed(log[-30:])]),
                             hide_index=True, use_container_width=True)
            else:
                st.caption("No trades yet.")
    if retired:
        with st.expander(f"Retired bots ({len(retired)})"):
            st.dataframe(pd.DataFrame([{"Bot": NAMES.get(r["strategy"], r["strategy"]), "Final value": f"${r['value']:,.2f}",
                                        "Why": books[r["strategy"]]["eliminated"]["why"]} for r in retired]), hide_index=True, use_container_width=True)
    st.stop()
acct = "live" if account == "Real money" else "paper"

journal = load(acct, "journal.json", [])
equity = load(acct, "equity.json", [])
halt = load(acct, "halt.json", {"halted": False})
armed = load(acct, "armed.json", {"armed": False})
last_run = journal[-1] if journal else None

if halt.get("halted"):
    st.markdown(f'<span class="pill" style="background:#fde8e8;color:{RED}">⛔ Stopped</span> '
                f'&nbsp;{halt["reason"]}. Everything was sold. Trading stays off until restarted.', unsafe_allow_html=True)
elif not journal:
    st.markdown('<span class="pill" style="background:#eee;color:#444">○ Not started</span> &nbsp;Waiting for the first run.',
                unsafe_allow_html=True)
elif not armed.get("armed"):
    st.markdown('<span class="pill" style="background:#fff4d6;color:#7a5600">● Waiting for deposit</span> '
                f'&nbsp;Account balance is ${last_run["equity"]:.2f}. Trading starts once it is funded.', unsafe_allow_html=True)
else:
    st.markdown(f'<span class="pill" style="background:#e3f4e6;color:#08661a">● Trading</span> '
                f'&nbsp;Auto-stop armed at ${FLOOR:.0f}.', unsafe_allow_html=True)
if last_run:
    st.caption(f"Last check: {pd.Timestamp(last_run['t']).tz_convert('America/New_York'):%b %d, %I:%M %p} ET · checks hourly in market hours")

value = equity[-1]["equity"] if equity else (last_run["equity"] if last_run else 0.0)
base = equity[0]["equity"] if equity else START
pnl = value - base if equity else 0.0
trades = sum(len(e.get("orders", [])) for e in journal)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Account value", f"${value:,.2f}")
c2.metric("Profit / loss", f"{'+' if pnl >= 0 else '−'}${abs(pnl):,.2f}",
          f"{pnl / base:+.1%}" if equity and base else None)
c3.metric("Room above stop", f"${max(value - FLOOR, 0):,.2f}" if armed.get("armed") else "—")
c4.metric("Trades", trades)

st.markdown("#### Account value")
if len(equity) >= 2:
    df = pd.DataFrame(equity)
    df["t"] = pd.to_datetime(df["t"]).dt.tz_convert("America/New_York")
    lo = min(df["equity"].min(), FLOOR) * 0.97
    hi = df["equity"].max() * 1.02
    line = alt.Chart(df).mark_line(color=BLUE, strokeWidth=2).encode(
        x=alt.X("t:T", title=None, axis=alt.Axis(format="%b %d", grid=False)),
        y=alt.Y("equity:Q", title=None, scale=alt.Scale(domain=[lo, hi]), axis=alt.Axis(format="$,.0f", gridColor="#ececec")),
    )
    hover = alt.selection_point(fields=["t"], nearest=True, on="pointerover", empty=False)
    points = alt.Chart(df).mark_point(size=60, filled=True, color=BLUE, stroke="white", strokeWidth=2).encode(
        x="t:T", y="equity:Q", opacity=alt.condition(hover, alt.value(1), alt.value(0)),
        tooltip=[alt.Tooltip("t:T", title="Time", format="%b %d %I:%M %p"), alt.Tooltip("equity:Q", title="Value", format="$,.2f")],
    ).add_params(hover)
    floor = alt.Chart(pd.DataFrame({"y": [FLOOR]})).mark_rule(color=RED, strokeDash=[4, 4]).encode(y="y:Q")
    label = alt.Chart(pd.DataFrame({"y": [FLOOR], "txt": [f"Auto-stop ${FLOOR:.0f}"]})).mark_text(
        align="left", dx=4, dy=-6, color=MUTED, fontSize=11).encode(y="y:Q", text="txt:N", x=alt.value(0))
    st.altair_chart((line + points + floor + label).properties(height=260), use_container_width=True)
else:
    st.info("The chart appears after the account is funded and has been checked twice.")

target_run = next((e for e in reversed(journal) if e.get("targets")), None)
st.markdown("#### What it holds and why")
if target_run:
    rows = [{"Asset": s, "Target": f"{target_run['targets'][s]:.0%}", "Reason": target_run["reasons"].get(s, "")}
            for s in target_run["targets"]]
    st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
    with st.expander("Everything it considered"):
        st.dataframe(pd.DataFrame([{"Asset": s, "Signal": r} for s, r in target_run["reasons"].items()]),
                     hide_index=True, use_container_width=True)
else:
    st.caption("No positions yet.")

st.markdown("#### Recent activity")
acts = [{"When (ET)": pd.Timestamp(e["t"]).tz_convert("America/New_York").strftime("%b %d %I:%M %p"),
         "Value": f"${e['equity']:,.2f}", "What happened": e.get("note", ""),
         "Orders": ", ".join(f"{o['side'].title()} {o['symbol']} ${o['usd']:.2f}" for o in e.get("orders", [])) or "—"}
        for e in reversed(journal[-50:]) if e.get("orders") or "HALT" in e.get("note", "") or "ERROR" in e.get("note", "")]
if acts:
    st.dataframe(pd.DataFrame(acts), hide_index=True, use_container_width=True)
else:
    st.caption("No trades yet.")

news = load("live", "news.json", {})
if news.get("items"):
    st.markdown("#### Market headlines")
    st.caption("From free WSJ and Google News feeds, last 3 days. For context only: the bot's trades follow its rules, not headlines.")
    for h in news["items"][:6]:
        st.markdown(f"- [{h['title']}]({h['link']})")

strat = next((e["strategy"] for e in reversed(journal) if e.get("strategy")), "aggressive_5" if acct == "paper" else "trend_etf")
st.caption(f"Strategy: {DESCRIPTIONS.get(strat, strat)} Not investment advice; losses are possible.")
