"""Claude Fund dashboard (dark): the five bots in the tournament, each in its own panel.
Reads the bots' state files from this repo; redeploys on every bot commit."""
import json
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

ROOT = Path(__file__).parent / "state" / "tournament"
SURFACE, PLANE, INK, INK2, GRID, AXIS = "#191919", "#0b0b0b", "#efefef", "#9c9c9c", "#303030", "#474747"
UP, DOWN = "#53c556", "#eb6263"

# The final five, in a fixed order; each bot keeps its own color everywhere.
BOTS = {
    "pm_momentum": ("Polymarket momentum", "#338ced",
                    "Follows Polymarket markets whose odds moved 5+ points in the last day, once the last hour confirms the move is still going."),
    "day_trader": ("Day trader", "#e76624",
                   "Buys volatile stocks up 2-8% today while the S&P 500 is green and the stock is still rising. Cuts losers at -1.2%; winners ride a trailing stop 1% behind the peak. Skips stocks with earnings due."),
    "regime_switcher": ("Hybrid regime switcher", "#00a888",
                        "Reads the market's mood. Calm uptrend: breakout + momentum. Choppy: dip buying. Downtrend: strongest sectors + half T-bills. Panic: sits out."),
    "aggressive_5": ("Momentum top 5", "#d28e05",
                     "Holds the 5 strongest large-cap stocks or sector ETFs, boosted by insider buying. Keeps half in the market during downtrends."),
    "pm_momentum_max": ("Polymarket momentum MAX", "#e24d8b",
                        "Same signal as Polymarket momentum, dialed up: 20% of its bankroll per bet and up to 10 bets open."),
    "pm_momentum_fast": ("Polymarket momentum fast", "#0aac23",
                         "Same signal, but only markets that settle within 2 days, so it gets feedback (and compounds) faster."),
    "pm_momentum_strict": ("Polymarket momentum strict", "#eb6263",
                           "Only big moves (10+ points in a day) in very liquid markets ($50k+), 15% per bet, up to 6 bets."),
    "pm_near_resolution": ("Polymarket near resolution", "#f18a59",
                           "Markets settling in 2-12 hours where the leader (75-90¢) gained 3+ points today and is still rising. Fast feedback."),
    "pm_fade_spike": ("Polymarket spike fader", "#fbb315",
                      "Control for momentum: when a thin market (under $50k) jumps 15+ points in a day, it bets the jump reverses."),
    "pm_objective": ("Polymarket objective pricer", "#9887ef",
                     "Works out its own odds (crypto from live prices and volatility, sports from sportsbook consensus) and bets only when the crowd is off by 8+ points. One bet per coin, quarter-Kelly sizing."),
}

st.set_page_config(page_title="Claude Fund", page_icon="📈", layout="centered")
st.markdown(f"""<style>
#MainMenu, footer, header {{visibility: hidden;}}
.stApp {{background: {PLANE};}}
.block-container {{padding-top: 2rem; max-width: 900px;}}
[data-testid="stMetricValue"] {{font-size: 1.5rem; color: {INK};}}
[data-testid="stMetricLabel"] {{color: {INK2};}}
[data-testid="stMetric"] {{background: {PLANE}; border: 1px solid rgba(255,255,255,0.10); border-radius: 10px; padding: 10px 14px;}}
[data-testid="stVerticalBlockBorderWrapper"] {{background: {SURFACE}; border-color: rgba(255,255,255,0.10) !important; border-radius: 14px;}}
.dot {{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:8px;vertical-align:middle;}}
.sub {{color:{INK2};font-size:0.9rem;}}
.up {{color:{UP};font-weight:600;}} .down {{color:{DOWN};font-weight:600;}}
</style>""", unsafe_allow_html=True)


def pct(x):
    return f"{0.0 if abs(x) < 0.0005 else x:+.1%}"


def load(name, default):
    try:
        return json.loads((ROOT / name).read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return default


lb, books = load("leaderboard.json", {}), load("books.json", {})
rows = {r["strategy"]: r for r in lb.get("rows", []) if r["strategy"] in BOTS}

st.markdown("## Claude Fund")
page = st.segmented_control("Page", ["Polymarket bots", "Real money: Polymarket", "Stocks (side project)"],
                            default="Polymarket bots", label_visibility="collapsed") or "Polymarket bots"

if page == "Real money: Polymarket":
    live = json.loads((Path(__file__).parent / "state" / "pm_live" / "state.json").read_text()) \
        if (Path(__file__).parent / "state" / "pm_live" / "state.json").exists() else {}
    sm = live.get("summary", {})
    mode = "LIVE" if (sm.get("live") or sm.get("switch") == "on") else "DRY RUN (no real bets yet)"
    halted = live.get("halted")
    color = DOWN if halted else (UP if (sm.get("live") or sm.get("switch") == "on") else INK2)
    status = f"STOPPED: {halted['why']}" if halted else mode
    st.markdown(f"<div style='margin:6px 0 14px'><span style='border:1px solid {color};color:{color};border-radius:999px;padding:4px 12px;font-weight:600;font-size:0.85rem'>{status}</span></div>",
                unsafe_allow_html=True)
    st.markdown(f"<div class='sub'>Real money on Polymarket US. Momentum strategy with a strict bar: YES up 6+ points in 12-24 hours and still rising, "
                f"$10k+ liquidity, spread of 3 cents or less. Limits: up to the full balance in open bets, $3 per bet, 10 bets at once, "
                f"and it stops for good if the account falls 40% below its starting value. It needs about 24 hours of price history before its first bet.</div>",
                unsafe_allow_html=True)
    st.write("")
    with st.container(border=True):
        acct = sm.get("keys", "")
        val = acct.split("$")[1].split(",")[0] if acct.startswith("OK") else "—"
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Account value", f"${val}" if val != "—" else val)
        m2.metric("Open bets", sm.get("open_bets", 0))
        m3.metric("In open bets", f"${sm.get('open_cost', 0):,.2f}")
        m4.metric("Markets watched", sm.get("markets_tracked", 0))
        if live.get("baseline"):
            st.caption(f"Starting value when it went live: ${live['baseline']:,.2f}")
        bets = live.get("bets", {})
        st.markdown("**Open bets**")
        if bets:
            st.dataframe(pd.DataFrame([{"Placed (ET)": pd.Timestamp(b["t"]).tz_convert("America/New_York").strftime("%b %d %I:%M %p"),
                                        "Market": b["title"], "YES shares": b["qty"], "Price": f"{b['price']:.2f}", "Cost": f"${b['cost']:.2f}"}
                                       for b in bets.values()]), hide_index=True, width="stretch")
        else:
            st.caption("None yet.")
        st.markdown("**Activity**")
        lg = live.get("log", [])
        if lg:
            st.dataframe(pd.DataFrame([{"When (ET)": pd.Timestamp(e["t"]).tz_convert("America/New_York").strftime("%b %d %I:%M %p"),
                                        "Mode": "live" if e.get("live") else "dry run", "What": e["why"]} for e in reversed(lg[-50:])]),
                         hide_index=True, width="stretch")
        else:
            st.caption("No signals yet. It's building price history.")
        if sm.get("last_error"):
            st.warning(f"Last attempt {pd.Timestamp(sm['last_error']['t']).tz_convert('America/New_York'):%b %d %I:%M %p} ET was skipped: "
                       f"{sm['last_error']['why']}. No orders are placed on a skipped run; it retries on the next one.")
        if sm.get("t"):
            st.caption(f"Last check: {pd.Timestamp(sm['t']).tz_convert('America/New_York'):%b %d, %I:%M %p} ET")
    st.stop()

upd = f" · updated {pd.Timestamp(lb['t']).tz_convert('America/New_York'):%b %d, %I:%M %p} ET" if lb.get("t") else ""
stocks = page == "Stocks (side project)"
rows = {k: v for k, v in rows.items() if k.startswith("pm_") != stocks}
st.markdown(f"<div class='sub'>" + ("Side project: stock bots on fake $100 each, checked every 30 minutes in market hours. "
            if stocks else "Polymarket bots, each on its own fake $100 priced with real odds, checked every 5 minutes around the clock. ")
            + f"{upd}</div>", unsafe_allow_html=True)
if not rows:
    st.info("Waiting for the first run.")
    st.stop()

ranked = sorted(rows.values(), key=lambda r: -r["value"])

# Standings: one compact line per bot (no shared chart).
st.write("")
for i, r in enumerate(ranked):
    name, color, _ = BOTS[r["strategy"]]
    cls = "up" if r["return"] >= 0.0005 else "down" if r["return"] <= -0.0005 else "sub"
    st.markdown(f"<div style='display:flex;justify-content:space-between;padding:6px 2px;border-bottom:1px solid {GRID};'>"
                f"<span><span class='sub'>#{i + 1}</span>&nbsp;&nbsp;<span class='dot' style='background:{color}'></span>{name}</span>"
                f"<span>${r['value']:,.2f}&nbsp;&nbsp;<span class='{cls}'>{pct(r['return'])}</span></span></div>",
                unsafe_allow_html=True)
st.write("")

for i, r in enumerate(ranked):
    key = r["strategy"]
    name, color, desc = BOTS[key]
    b = books.get(key, {})
    with st.container(border=True):
        st.markdown(f"#### <span class='dot' style='background:{color}'></span>#{i + 1} {name}", unsafe_allow_html=True)
        st.markdown(f"<div class='sub'>{desc}</div>", unsafe_allow_html=True)
        st.write("")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Value", f"${r['value']:,.2f}")
        m2.metric("Return", pct(r["return"]))
        m3.metric("Worst drop", f"{r['worst_drop']:.1%}")
        m4.metric("Trades", r["trades"])
        hold = r["holding"]
        if len(hold) <= 3:
            st.markdown(f"**Holding now:** {', '.join(hold) or 'cash'}")
        else:
            with st.expander(f"Holding now ({len(hold)} positions)"):
                st.markdown("\n".join(f"- {x}" for x in hold))
        h = b.get("history", [])
        if len(h) >= 2:
            df = pd.DataFrame(h)
            df["t"] = pd.to_datetime(df["t"]).dt.tz_convert("America/New_York").dt.tz_localize(None)  # show ET in any browser
            xfmt = "%-I:%M %p" if df["t"].max() - df["t"].min() < pd.Timedelta(days=2) else "%b %d"
            ch = alt.Chart(df).mark_line(color=color, strokeWidth=2).encode(
                x=alt.X("t:T", title=None, axis=alt.Axis(format=xfmt, tickCount=6, labelAngle=0, grid=False, labelColor=INK2, domainColor=AXIS, tickColor=AXIS)),
                y=alt.Y("value:Q", title=None, scale=alt.Scale(zero=False),
                        axis=alt.Axis(format="$,.2f", tickCount=4, gridColor=GRID, labelColor=INK2, domainColor=AXIS, tickColor=AXIS)),
                tooltip=[alt.Tooltip("t:T", format="%b %d %I:%M %p", title="Time"), alt.Tooltip("value:Q", format="$,.2f", title="Value")])
            st.altair_chart(ch.properties(height=170, background=SURFACE).configure_view(stroke=None), width='stretch')
        log = b.get("log", [])
        if log:
            with st.expander(f"Trade log ({len(log)})"):
                st.dataframe(pd.DataFrame([{"When (ET)": pd.Timestamp(e["t"]).tz_convert("America/New_York").strftime("%b %d %I:%M %p"),
                                            "Sold": ", ".join(e.get("sold", [])) or "—", "Bought": ", ".join(e.get("bought", [])) or "—",
                                            "Value": f"${e['value']:,.2f}", "Why": e.get("why", "")} for e in reversed(log[-50:])]),
                             hide_index=True, width='stretch')
        else:
            st.caption("No trades yet.")

st.caption("Fake money only; no real orders. Past results don't guarantee future returns.")
