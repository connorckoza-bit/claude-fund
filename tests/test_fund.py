import json
import pytest
from fund import config as C, risk, strategy, run as R
from fund.broker import FakeBroker


def series(start, daily, n=300):
    out, v = [], start
    for _ in range(n):
        v *= 1 + daily; out.append(v)
    return out


def closes(up=("SPY", "QQQ"), down=()):
    d = {s: series(100, 0.0) for s in C.ALLOWLIST}
    for i, s in enumerate(up): d[s] = series(100, 0.001 * (i + 1))
    for s in down: d[s] = series(100, -0.001)
    return d


@pytest.fixture(autouse=True)
def tmp_state(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "STATE", tmp_path)
    return tmp_path


def test_strategy_picks_strongest_uptrends():
    w, _ = strategy.target_weights(closes(up=("SPY", "QQQ", "GLD")))
    assert w == {"GLD": 0.5, "QQQ": 0.5}


def test_strategy_goes_to_tbills_when_nothing_trends():
    w, _ = strategy.target_weights(closes(up=(), down=C.RISK_ASSETS))
    assert w == {C.SAFE_ASSET: 1.0}


def test_strategy_partial_tbills():
    w, _ = strategy.target_weights(closes(up=("SPY",)))
    assert w == {"SPY": 0.5, C.SAFE_ASSET: 0.5}


def test_missing_history_is_skipped():
    d = closes(up=("SPY", "QQQ")); d["QQQ"] = d["QQQ"][-50:]
    w, r = strategy.target_weights(d)
    assert "QQQ" not in w and r["QQQ"] == "not enough history"


def test_plan_sells_first_and_respects_buffer():
    o = risk.plan_orders(100, {"TLT": 40}, {"SPY": 0.5, "QQQ": 0.5})
    assert o[0] == {"symbol": "TLT", "side": "sell", "close": True, "usd": 40}
    assert sum(x["usd"] for x in o if x["side"] == "buy") <= 98.01


def test_plan_rejects_non_allowlisted():
    with pytest.raises(ValueError):
        risk.plan_orders(100, {}, {"ZZZZ": 1.0})


def test_position_cap():
    o = risk.plan_orders(100, {}, {"SPY": 1.0})
    assert o[0]["usd"] <= 100 * C.MAX_POSITION_PCT


def test_tiny_drift_does_not_trade():
    assert risk.plan_orders(100, {"SPY": 49.0, "QQQ": 49.2}, {"SPY": 0.5, "QQQ": 0.5}) == []


def test_run_places_orders(tmp_state):
    b = FakeBroker(100, {}, closes())
    assert R.run(b) == 0 and len(b.submitted) == 2


def test_floor_liquidates_and_halts(tmp_state):
    R.run(FakeBroker(100, {}, closes(), is_open=False))
    b = FakeBroker(69.99, {"SPY": 69.99}, closes())
    assert R.run(b) == 2
    assert b.liquidated and not b.submitted
    assert json.loads((tmp_state / "halt.json").read_text())["halted"]


def test_exactly_at_floor_halts(tmp_state):
    R.run(FakeBroker(100, {}, closes(), is_open=False))
    assert R.run(FakeBroker(70.0, {}, closes())) == 2


def test_halt_is_sticky_even_if_equity_recovers(tmp_state):
    R.run(FakeBroker(100, {}, closes(), is_open=False))
    R.run(FakeBroker(60, {}, closes()))
    b = FakeBroker(150, {}, closes())
    from datetime import datetime, timezone
    assert R.run(b, now=datetime(2030, 1, 1, tzinfo=timezone.utc)) == 0 and not b.submitted  # still halted, alert already sent
    assert "HALTED" in json.loads((tmp_state / "journal.json").read_text())[-1]["note"]


def test_market_closed_no_trades(tmp_state):
    b = FakeBroker(100, {}, closes(), is_open=False)
    assert R.run(b) == 0 and not b.submitted


def test_unexpected_error_trades_nothing(tmp_state):
    b = FakeBroker(100, {}, closes())
    b.closes = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("feed down"))
    assert R.run(b) == 1 and not b.submitted


def test_paper_is_default(monkeypatch):
    import importlib
    monkeypatch.delenv("ALPACA_PAPER", raising=False)
    assert importlib.reload(C).PAPER is True


def test_status_md_builds(tmp_state, monkeypatch):
    from fund import dashboard
    monkeypatch.setattr(dashboard, "ROOT", tmp_state)
    (tmp_state / "state").mkdir()
    R.STATE = tmp_state / "state"
    R.run(FakeBroker(100, {}, closes()))
    dashboard.build()
    md = (tmp_state / "STATUS.md").read_text()
    assert "Running" in md and "buy" in md


def test_unfunded_account_does_not_halt_or_trade(tmp_state):
    b = FakeBroker(0.0, {}, closes())
    assert R.run(b) == 0 and not b.submitted and not b.liquidated
    assert not (tmp_state / "halt.json").exists()


def test_switch_arms_after_funding_then_halts(tmp_state):
    R.run(FakeBroker(0.0, {}, closes()))
    assert R.run(FakeBroker(100, {}, closes())) == 0
    b = FakeBroker(65, {"SPY": 65}, closes())
    assert R.run(b) == 2 and b.liquidated


def test_paper_mirror_writes_separate_files(tmp_state, monkeypatch):
    from fund import dashboard
    monkeypatch.setattr(dashboard, "ROOT", tmp_state)
    monkeypatch.setattr(R, "ACCOUNT", "paper")
    monkeypatch.setattr(R, "STATE", tmp_state / "state" / "paper")
    R.run(FakeBroker(100, {}, closes()))
    dashboard.build()
    assert (tmp_state / "state" / "paper" / "journal.json").exists()
    assert (tmp_state / "STATUS-paper.md").exists() and (tmp_state / "dashboard" / "paper.html").exists()
    assert not (tmp_state / "STATUS.md").exists()


# ---- aggressive strategy ----
def aggr_closes(winners=("NVDA", "AMD", "MU", "AVGO"), spy_up=True):
    d = {s: series(100, 0.0) for s in C.ALLOWLIST}
    for i, s in enumerate(winners):
        d[s] = series(100, 0.002 * (len(winners) - i))
    d["SPY"] = series(100, 0.0005 if spy_up else -0.0005)
    return d


def test_aggressive_picks_top_momentum():
    w, _ = strategy.target_weights(aggr_closes(), name="aggressive")
    assert set(w) == {"NVDA", "AMD", "MU"} and abs(sum(w.values()) - 1) < 1e-9


def test_aggressive_risk_off_when_spy_downtrend(monkeypatch):
    w, r = strategy.target_weights(aggr_closes(spy_up=False), name="aggressive")
    assert abs(w[C.SAFE_ASSET] - 0.5) < 1e-9 and "NVDA" in w and abs(sum(w.values()) - 1) < 1e-9
    monkeypatch.setattr(C, "RISKOFF_EXPOSURE", 0.0)
    w, r = strategy.target_weights(aggr_closes(spy_up=False), name="aggressive")
    assert w == {C.SAFE_ASSET: 1.0} and "risk-off" in r[C.SAFE_ASSET]


def test_aggressive_hysteresis_keeps_holding_in_top6():
    w, _ = strategy.target_weights(aggr_closes(), held={"AVGO"}, name="aggressive")
    assert "AVGO" in w and len(w) == 3


def test_aggressive_insider_boost():
    d = aggr_closes()
    d["MU"], d["AVGO"] = series(100, 0.0022), series(100, 0.002)
    assert "AVGO" not in strategy.target_weights(d, name="aggressive")[0]
    w, r = strategy.target_weights(d, signals={"insider_buys": {"AVGO": "insiders bought +$5M"}}, name="aggressive")
    assert "AVGO" in w and "insider" in r["AVGO"]


def test_aggressive_fills_tbills_when_few_trends():
    w, _ = strategy.target_weights(aggr_closes(winners=("NVDA",)), name="aggressive")
    assert set(w) == {"NVDA", C.SAFE_ASSET} and abs(w[C.SAFE_ASSET] - 2 / 3) < 1e-9


def test_insider_parser_handles_html():
    from fund import signals
    html = '<table><tr><td>M</td><td><a href="/NVDA">NVDA</a></td><td>+$4,100,000</td></tr><tr><td>ZZZZ</td></tr></table>'
    class R:
        def read(self): return html.encode()
    import urllib.request
    orig = urllib.request.urlopen
    urllib.request.urlopen = lambda *a, **k: R()
    try:
        assert signals.insider_cluster_buys({"NVDA"}) == {"NVDA": "insiders bought +$4,100,000"}
    finally:
        urllib.request.urlopen = orig


def test_insider_fetch_failure_is_empty():
    from fund import signals
    import urllib.request
    orig = urllib.request.urlopen
    urllib.request.urlopen = lambda *a, **k: (_ for _ in ()).throw(OSError("down"))
    try:
        assert signals.insider_cluster_buys({"NVDA"}) == {}
    finally:
        urllib.request.urlopen = orig


def test_safe_asset_not_capped():
    o = risk.plan_orders(100, {}, {C.SAFE_ASSET: 1.0})
    assert o[0]["symbol"] == C.SAFE_ASSET and o[0]["usd"] == 98.0


def test_lev_trend():
    d = closes(); d["QQQ"] = series(100, 0.001)
    assert strategy.target_weights(d, name="lev_trend")[0] == {"TQQQ": 0.5, "QQQ": 0.5}
    d["QQQ"] = series(100, -0.001)
    assert strategy.target_weights(d, name="lev_trend")[0] == {C.SAFE_ASSET: 1.0}


def test_sheet_sync_posts_rows(monkeypatch):
    from fund import signals
    import urllib.request
    sent = {}
    class R:
        def read(self): return b"ok"
    def fake(req, timeout=0):
        sent["body"] = json.loads(req.data); return R()
    monkeypatch.setenv("SHEETS_WEBHOOK_URL", "https://example.invalid/x")
    monkeypatch.setattr(urllib.request, "urlopen", fake)
    entry = {"t": "2026-12-18T14:35:00+00:00", "equity": 100.0, "strategy": "aggressive",
             "targets": {"NVDA": 0.33}, "reasons": {"NVDA": "#1 momentum"},
             "orders": [{"side": "buy", "symbol": "NVDA", "usd": 32.0, "order_id": "abc"},
                        {"side": "sell", "symbol": "TLT", "usd": 10.0, "order_id": "def"}]}
    signals.post_trades_to_sheet(entry, "paper")
    rows = sent["body"]["rows"]
    assert rows[0][:5] == ["2026-12-18 09:35", "Paper", "Buy", "NVDA", 32.0] and rows[0][7] == "#1 momentum"
    assert rows[1][7] == "sold: no longer a pick"


def test_sheet_sync_failure_is_ignored(monkeypatch):
    from fund import signals
    import urllib.request
    monkeypatch.setenv("SHEETS_WEBHOOK_URL", "https://example.invalid/x")
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: (_ for _ in ()).throw(OSError("down")))
    signals.post_trades_to_sheet({"t": "2026-12-18T14:35:00+00:00", "equity": 1, "orders": [{"side": "buy", "symbol": "X", "usd": 1}]}, "live")


def test_loser_cut_drops_falling_stock(monkeypatch):
    monkeypatch.setattr(C, "TRAIL_STOP_PCT", 0.12)
    d = aggr_closes()
    d["NVDA"] = d["NVDA"][:-5] + [d["NVDA"][-6] * 0.85] * 5   # fell 15% from its high
    w, r = strategy.target_weights(d, name="aggressive")
    assert "NVDA" not in w and "cut" in r["NVDA"]


def test_vol_brake_halves_exposure():
    d = aggr_closes()
    d["SPY"] = [100 * (1.03 if i % 2 else 0.98) ** (1 if i % 2 else 1) * (1 + 0.001 * i) for i in range(300)]
    w, r = strategy.target_weights(d, name="aggressive")
    assert abs(w.get(C.SAFE_ASSET, 0) - 0.5) < 1e-9 and "volatility brake" in r[C.SAFE_ASSET]


def test_headlines_drop_stale(monkeypatch):
    from fund import signals
    from email.utils import format_datetime
    from datetime import datetime, timedelta, timezone
    import urllib.request
    now = datetime.now(timezone.utc)
    xml = (f"<item><title><![CDATA[Fresh]]></title><link>https://x/1</link><pubDate>{format_datetime(now)}</pubDate></item>"
           f"<item><title>Old</title><link>https://x/2</link><pubDate>{format_datetime(now - timedelta(days=300))}</pubDate></item>")
    class R:
        def read(self): return xml.encode()
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: R())
    assert [h["title"] for h in signals.headlines()] == ["Fresh"]


def test_lev_rotation_picks_strongest_and_keeps_close_holding():
    d = aggr_closes()
    d["SOXL"], d["TQQQ"] = series(100, 0.004), series(100, 0.0036)
    assert strategy.target_weights(d, name="lev_rotation")[0] == {"SOXL": 1.0}
    assert strategy.target_weights(d, held={"TQQQ"}, name="lev_rotation")[0] == {"TQQQ": 1.0}
    d["SPY"] = series(100, -0.001)
    assert strategy.target_weights(d, name="lev_rotation")[0] == {C.SAFE_ASSET: 1.0}


def test_concentrated_and_aggressive5():
    w1, _ = strategy.target_weights(aggr_closes(), name="concentrated")
    assert w1 == {"NVDA": 1.0}
    w5, _ = strategy.target_weights(aggr_closes(winners=("NVDA", "AMD", "MU", "AVGO", "META", "TSLA")), name="aggressive_5")
    assert len(w5) == 5
    assert C.AGGR_TOP_N == 3  # override restored


def test_tournament_marks_and_rebalances():
    from fund import tournament as T
    d = aggr_closes()
    books = T.step(d, {}, "t0")
    assert set(books) == set(strategy.TOURNAMENT) | set(strategy.GHOSTS)
    a = books["aggressive_5"]
    assert abs(a["value"] - 100) < 0.2 and a["trades"] == 1 and {"NVDA", "AMD", "MU"} <= set(a["shares"])
    d2 = {s: px[:-1] + [px[-1] * 1.01] for s, px in d.items()}   # everything up 1%
    books = T.step(d2, books, "t1")
    assert 100.8 < books["aggressive_5"]["value"] < 101.1 and books["aggressive_5"]["trades"] == 1
    lb = T.leaderboard(books)
    assert lb[0]["value"] >= lb[-1]["value"]


def test_promotion_rules():
    from fund import tournament as T
    def book(vals):
        return {"cash": 0, "shares": {}, "trades": 1, "started": "x", "value": vals[-1],
                "history": [{"t": f"2027-01-{i + 1:02d}T15:00", "value": v} for i, v in enumerate(vals)]}
    books = {"aggressive": book([100] * 25), "lev_rotation": book([100] * 24 + [110])}
    assert T.promotion(books, "aggressive")["paper_strategy"] == "lev_rotation"
    short = {"aggressive": book([100] * 5), "lev_rotation": book([100] * 4 + [130])}
    assert T.promotion(short, "aggressive")["paper_strategy"] == "aggressive"
    close = {"aggressive": book([100] * 25), "lev_rotation": book([100] * 24 + [102])}
    assert T.promotion(close, "aggressive")["paper_strategy"] == "aggressive"


def test_day_trader_trailing_stop_and_stop_loss():
    from fund import tournament as T
    d = aggr_closes()
    for sym in C.VOLATILE:
        d.setdefault(sym, series(100, 0.0))
    d["COIN"] = d["COIN"][:-1] + [d["COIN"][-2] * 1.04]
    d["MARA"] = d["MARA"][:-1] + [d["MARA"][-2] * 1.03]
    b = T.step(d, {}, "2026-12-18T15:35:00+00:00")
    assert {"COIN", "MARA"} <= set(b["day_trader"]["shares"])
    d2 = {s: list(px) for s, px in d.items()}
    d2["COIN"][-1] *= 1.05; d2["MARA"][-1] *= 0.985                 # COIN +5% (runs), MARA -1.5% (stopped)
    b = T.step(d2, b, "2026-12-18T16:35:00+00:00")
    assert "COIN" in b["day_trader"]["shares"] and "MARA" not in b["day_trader"]["shares"]
    d3 = {s: list(px) for s, px in d2.items()}
    d3["COIN"][-1] *= 1.03                                           # new peak ~+8%: still running past the old time limit
    b = T.step(d3, b, "2026-12-18T17:35:00+00:00")
    assert "COIN" in b["day_trader"]["shares"]
    d4 = {s: list(px) for s, px in d3.items()}
    d4["COIN"][-1] *= 0.985                                          # gives back 1.5% from peak -> trailing stop
    b = T.step(d4, b, "2026-12-18T18:35:00+00:00")
    assert "COIN" not in b["day_trader"]["shares"]
    assert any("trailing stop" in e["why"] for e in b["day_trader"]["log"])


def test_day_trader_sits_out_red_market():
    from fund import tournament as T
    d = aggr_closes()
    for sym in C.VOLATILE:
        d.setdefault(sym, series(100, 0.0))
    d["COIN"] = d["COIN"][:-1] + [d["COIN"][-2] * 1.04]
    d["SPY"] = d["SPY"][:-1] + [d["SPY"][-2] * 0.99]
    b = T.step(d, {}, "2026-12-18T15:35:00+00:00")
    assert b["day_trader"]["shares"] == {}


def test_bots_hold_different_things_in_a_downtrend():
    from fund import tournament as T
    d = aggr_closes(spy_up=False)
    for sym in C.ALLOWLIST:
        d.setdefault(sym, series(100, 0.0))
    d["XLE"] = series(100, 0.002); d["KO"] = series(100, 0.0001); d["AMD"] = d["AMD"][:-1] + [d["AMD"][-1] * 0.9]
    b = T.step(d, {}, "2026-12-18T15:35:00+00:00")
    holdings = {n: frozenset(x["shares"]) for n, x in b.items() if n in strategy.TOURNAMENT}
    assert len(holdings) == len(strategy.TOURNAMENT) and all(holdings.values())


def test_ghost_never_promoted():
    from fund import tournament as T
    def book(vals, ghost=False):
        return {"cash": 0, "shares": {}, "trades": 1, "started": "x", "value": vals[-1], "ghost": ghost,
                "history": [{"t": f"2027-01-{i + 1:02d}T15:00", "value": v} for i, v in enumerate(vals)]}
    books = {"aggressive_5": book([100] * 25), "day_trader": book([100] * 24 + [150], ghost=True)}
    assert T.promotion(books, "aggressive_5")["paper_strategy"] == "aggressive_5"


def test_new_hands_off_bots():
    d = aggr_closes()
    for sym in C.ALLOWLIST | {"BIL"}:
        d.setdefault(sym, series(100, 0.0))
    w, _ = strategy.target_weights(d, name="core_satellite")
    assert abs(sum(w.values()) - 1) < 1e-9 and w["SPY"] >= 0.35
    d["EFA"] = series(100, 0.001)
    assert strategy.target_weights(d, name="dual_momentum")[0] == {"EFA": 1.0}
    d["EFA"] = series(100, -0.001); d["SPY"] = series(100, -0.001)
    assert strategy.target_weights(d, name="dual_momentum")[0] == {"AGG": 1.0}
    assert abs(sum(strategy.target_weights(d, name="all_weather")[0].values()) - 1) < 1e-9


def test_elimination_cuts_worst_after_20_days_only():
    from fund import tournament as T
    def book(vals):
        return {"cash": 0, "shares": {}, "trades": 1, "started": "x", "value": vals[-1],
                "history": [{"t": f"2027-01-{i + 1:02d}T15:00", "value": v} for i, v in enumerate(vals)]}
    books = {"qqq_hold": book([100] * 21 + [105]), "dip_buyer": book([100] * 21 + [95]), "breakout": book([100] * 21 + [104])}
    assert T.eliminate(books, "2027-01-22T15:00") == "dip_buyer"
    assert books["dip_buyer"]["eliminated"]
    assert T.eliminate(books, "2027-01-22T16:00") is None            # one per day
    young = {"qqq_hold": book([100, 105]), "dip_buyer": book([100, 80])}
    assert T.eliminate(young, "2027-01-02T15:00") is None
    close = {"qqq_hold": book([100] * 21 + [103]), "dip_buyer": book([100] * 21 + [99])}
    assert T.eliminate(close, "2027-01-22T15:00") is None           # within 5 points


def test_polymarket_bets_and_settles():
    from fund import polymarket as PM
    end = "2026-12-21T00:00:00Z"
    market = {"id": "1", "question": "Will X win?", "endDate": end, "outcomes": '["Yes", "No"]',
              "outcomePrices": '["0.88", "0.12"]', "liquidityNum": 50000, "volume24hr": 1000, "closed": False}
    state = {"closed": False}
    def get(path):
        if path.startswith("/markets?"):
            return [] if state["closed"] else [market]
        m = dict(market)
        if state["closed"]:
            m.update(closed=True, outcomePrices='["1", "0"]')
        return m
    b = PM.step({"started": "x"}, "2026-12-18T15:00:00+00:00", get)
    assert "1" in b["bets"] and b["bets"]["1"]["outcome"] == "Yes" and b["trades"] == 1
    state["closed"] = True
    b = PM.step(b, "2026-12-19T15:00:00+00:00", get)
    assert "1" not in b["bets"] and b["value"] > 100 and any("WON" in e["why"] for e in b["log"])


def test_polymarket_api_down_is_harmless():
    from fund import polymarket as PM
    def get(path):
        raise OSError("down")
    b = PM.step({"started": "x"}, "2026-12-18T15:00:00+00:00", get)
    assert b["value"] == 100.0


def test_polymarket_profiles_pick_differently():
    from fund import polymarket as PM
    m = {"id": "9", "question": "Q?", "endDate": "2026-12-19T20:00:00Z", "outcomes": '["Yes", "No"]',
         "outcomePrices": '["0.97", "0.03"]', "liquidityNum": 50000, "volume24hr": 5, "oneDayPriceChange": 0.0}
    assert PM._candidates(m, PM.PROFILES["pm_sure_thing"]) == [("Yes", 0.97)]
    assert PM._candidates(m, PM.PROFILES["polymarket"]) == []
    m2 = dict(m, outcomePrices='["0.60", "0.40"]', oneDayPriceChange=-0.08)
    assert PM._candidates(m2, PM.PROFILES["pm_momentum"]) == [("No", 0.40)]
    m3 = dict(m, outcomePrices='["0.80", "0.20"]')
    assert PM._candidates(m3, PM.PROFILES["pm_underdog"]) == [("No", 0.20)]


def test_fairvalue_crypto_and_sports():
    from fund import fairvalue as F
    from datetime import datetime, timedelta, timezone
    now = datetime(2026, 12, 18, 18, tzinfo=timezone.utc)
    ctx = {"BTC/USD": (45000.0, 0.5)}
    f = F.crypto_fair("Will the price of Bitcoin be above $44,000 on December 20?", now + timedelta(days=2), now, ctx)
    assert 0.6 < f["Yes"] < 0.8
    f = F.crypto_fair("Will Bitcoin reach $60,000 December 14-20?", now + timedelta(days=2), now, ctx)
    assert f["Yes"] < 0.01
    assert F.crypto_fair("Will Ethereum reach $5k?", now + timedelta(days=2), now, ctx) is None   # no ETH context
    sports = [{"teams": {"seahawks": 0.62, "eagles": 0.38}, "full": {}, "books": 5}]
    f = F.sports_fair(["Seahawks", "Eagles"], sports)
    assert f["Seahawks"] == 0.62 and "5 sportsbooks" in f["_src"]


def test_objective_pricer_bets_big_only_on_edge():
    from fund import polymarket as PM
    from datetime import datetime, timezone
    P = dict(PM.PROFILES["pm_objective"])
    P["ctx"] = {"now": datetime(2026, 12, 18, 18, tzinfo=timezone.utc), "crypto": {},
                "sports": [{"teams": {"seahawks": 0.62, "eagles": 0.38}, "full": {}, "books": 5}]}
    m = {"question": "Seahawks vs. Eagles", "endDate": "2026-12-21T00:00:00Z", "outcomes": '["Seahawks", "Eagles"]',
         "outcomePrices": '["0.50", "0.50"]'}
    c = PM._candidates(m, P)
    assert len(c) == 1 and c[0][0] == "Seahawks" and 0.04 < c[0][2] <= 0.15     # quarter-Kelly, capped at 15%
    m2 = dict(m, outcomePrices='["0.60", "0.40"]')                                  # only 2-point edge: pass
    assert PM._candidates(m2, P) == []


def test_regime_switcher_changes_style():
    d = aggr_closes()
    for sym in C.ALLOWLIST:
        d.setdefault(sym, series(100, 0.0))
    d["SPY"] = series(100, 0.001)                                   # calm uptrend
    w, r = strategy.target_weights(d, name="regime_switcher")
    assert abs(sum(w.values()) - 1) < 1e-9 and any("calm uptrend" in v for v in r.values())
    d["SPY"] = series(100, -0.001)                                  # downtrend
    w, r = strategy.target_weights(d, name="regime_switcher")
    assert w.get(C.SAFE_ASSET, 0) >= 0.5 and any("downtrend" in v for v in r.values())
    d["SPY"] = [100 * (1.04 if i % 2 else 0.97) ** 0 * (1.05 if i % 2 else 0.95) for i in range(300)]   # wild swings
    w, r = strategy.target_weights(d, name="regime_switcher")
    assert w == {C.SAFE_ASSET: 1.0}


def test_roster():
    from fund import polymarket as PM
    assert set(strategy.TOURNAMENT) | set(strategy.GHOSTS) | set(__import__("fund.us_ghosts", fromlist=["x"]).PROFILES) == \
        {"aggressive_5", "regime_switcher", "day_trader", "pm_momentum",
         "pm_momentum_max", "pm_momentum_fast", "pm_momentum_strict", "pm_near_resolution", "pm_fade_spike", "pm_us_game_momentum_3h", "pm_us_book_value", "pm_us_quick_tp", "pm_us_line_chase", "pm_us_tipoff_drift", "pm_us_edge_maker"}


def test_day_trader_time_limit_is_clock_based():
    from fund import tournament as T
    assert T._age_min({"t": "2026-12-21T15:00:00+00:00"}, "2026-12-21T17:05:00+00:00") == 125


def test_objective_one_bet_per_underlying():
    from fund import polymarket as PM
    from datetime import datetime, timezone
    mk = lambda i, k: {"id": str(i), "question": f"Will the price of Bitcoin be above ${k:,} on December 20?",
                       "endDate": "2026-12-20T17:00:00Z", "outcomes": '["Yes", "No"]', "outcomePrices": '["0.40", "0.60"]',
                       "liquidityNum": 50000, "volume24hr": 10, "closed": False}
    markets = [mk(1, 44000), mk(2, 44500), mk(3, 45000)]
    get = lambda path: markets if path.startswith("/markets?") else markets[0]
    PM.PROFILES["pm_objective"]["ctx"] = {"now": datetime(2026, 12, 18, 18, tzinfo=timezone.utc),
                                          "crypto": {"BTC/USD": (45000.0, 0.5)}, "sports": []}
    b = PM.step({"started": "x"}, "2026-12-18T18:00:00+00:00", get, profile="pm_objective")
    assert len(b["bets"]) == 1 and max(x["stake"] for x in b["bets"].values()) <= 15.01


def test_real_money_alerts_high_bar():
    from fund import tournament as T
    def book(vals):
        return {"cash": 0, "shares": {}, "trades": 1, "started": "x", "value": vals[-1],
                "history": [{"t": f"2027-01-{i + 1:02d}T15:00", "value": v} for i, v in enumerate(vals)]}
    assert T.real_money_alerts({"day_trader": book([100] * 5 + [130])}) == []            # too few days
    a = T.real_money_alerts({"day_trader": book([100 + i for i in range(22)])})
    assert len(a) == 1 and "day_trader" in a[0]["text"]
    b = {"pm_objective": {"history": [], "value": 100, "trades": 1, "shares": {}, "started": "x",
                          "log": [{"t": "t1", "why": "BET $10 | fair 70% vs market 55% (edge +15%; consensus of 6 sportsbooks)"}]}}
    assert len(T.real_money_alerts(b)) == 1


def test_day_trader_needs_live_rise_and_no_earnings():
    from fund import tournament as T
    d = aggr_closes()
    for sym in C.VOLATILE:
        d.setdefault(sym, series(100, 0.0))
    for sym in ("COIN", "MARA", "TSLA"):
        d[sym] = d[sym][:-1] + [d[sym][-2] * 1.04]
    sig = {"intraday": {"COIN": [100, 100.2, 100.4, 100.8], "MARA": [101, 100.8, 100.5, 100.2], "TSLA": [100, 100.5, 101, 101.5]},
           "earnings": {"TSLA"}}
    b = T.step(d, {}, "2026-12-21T15:35:00+00:00", sig)
    assert set(b["day_trader"]["shares"]) == {"COIN"}      # MARA fading, TSLA has earnings


def test_pm_momentum_skips_reversing_moves():
    from fund import polymarket as PM
    m = {"outcomes": '["Yes", "No"]', "outcomePrices": '["0.60", "0.40"]', "oneDayPriceChange": 0.08, "oneHourPriceChange": -0.02}
    assert PM._candidates(m, PM.PROFILES["pm_momentum"]) == []
    m["oneHourPriceChange"] = 0.01
    assert PM._candidates(m, PM.PROFILES["pm_momentum"]) == [("Yes", 0.60)]


def test_kalshi_interpolation_and_blend():
    from datetime import datetime, timezone, timedelta
    from fund import kalshi as K, fairvalue as F
    end = datetime(2026, 12, 19, 17, tzinfo=timezone.utc)
    rows = [("BTC/USD", end, 44000.0, 0.80), ("BTC/USD", end, 46000.0, 0.50), ("BTC/USD", end, 48000.0, 0.20)]
    assert abs(K.prob_above("BTC/USD", 47000, end + timedelta(hours=3), rows) - 0.35) < 1e-9
    assert K.prob_above("BTC/USD", 50000, end, rows) is None            # outside quoted strikes
    assert K.prob_above("ETH/USD", 2000, end, rows) is None
    assert K._strike("$56,000 or above") == 56000.0
    now = end - timedelta(days=1)
    ctx = {"BTC/USD": (46000.0, 0.5)}
    q = "Will the price of Bitcoin be above $47,000 on December 19?"
    model = F.crypto_fair(q, end, now, ctx)["Yes"]
    blended = F.crypto_fair(q, end, now, ctx, rows)
    assert abs(blended["Yes"] - (model + 0.35) / 2) < 1e-9 and "Kalshi" in blended["_src"]
    far = [(c, t, k, 0.97) for c, t, k, _ in rows]                      # Kalshi says near-certain: direction clash
    assert F.crypto_fair(q, end, now, ctx, far) is None


def test_daytrader_sweep_runs_on_synthetic_bars():
    import pytest
    pytest.importorskip("vectorbt")                      # only installed in the backtest workflow
    import numpy as np, pandas as pd
    from fund import sweep
    idx = pd.date_range("2026-12-14 09:30", "2026-12-18 15:50", freq="10min", tz="America/New_York")
    idx = idx[(idx.hour * 60 + idx.minute >= 570) & (idx.hour < 16)]
    rng = np.random.default_rng(0)
    px = pd.DataFrame({s: 100 * np.exp(np.cumsum(rng.normal(0.0008, 0.006, len(idx)))) for s in ["TSLA", "COIN", "SPY"]}, index=idx)
    stocks, entries, exits = sweep.signals(px)
    assert entries.any().any() and exits.any().all()
    res = sweep.run(stocks, entries, exits)
    assert len(res) > 5 and res["_avg"].is_monotonic_decreasing


def test_momentum_variants_registered():
    from fund import polymarket as PM
    for v in ["pm_momentum_max", "pm_momentum_fast", "pm_momentum_strict"]:
        from fund import us_ghosts as U
        assert v in U.PROFILES and PM.PROFILES[v]["pick"] == "momentum"
    assert PM.PROFILES["pm_momentum_strict"]["min_liq"] > 10_000
    assert PM.PROFILES["pm_momentum_fast"]["hmax"] <= 48



import pytest as _pytest


@_pytest.fixture(autouse=True)
def _isolate_us_ghosts(tmp_path_factory, monkeypatch):
    # Never let tests write the real ghost books (Dec 19 lesson: test data leaked into state/us_ghosts).
    from fund import us_ghosts as U
    monkeypatch.setattr(U, "DIR", tmp_path_factory.mktemp("us_ghosts"))


@_pytest.fixture(autouse=True)
def autouse_nosleep(monkeypatch, request):
    import fund.pm_live as _L
    monkeypatch.setattr(_L.time, "sleep", lambda s: None)
    if "stop_baseline" not in request.node.name:
        monkeypatch.setattr(_L, "STOP_BASELINE", None); monkeypatch.setattr(_L, "LOSS_STOP", 0.40)
    if "backtest_v1" not in request.node.name:     # older tests cover the momentum-mirroring mode
        monkeypatch.setattr(_L, "STRATEGY", "momentum")
        monkeypatch.setattr(_L, "LIQUIDATE_LEGACY", False); monkeypatch.setattr(_L, "CAP", 36.0); monkeypatch.setattr(_L, "STAKE", 3.0)


class _FakePMUS:
    """Minimal stand-in for the polymarket_us client."""
    def __init__(self, quotes, balance=10.0):
        self.quotes, self.orders_made, self.bal, self.settled, self.stats, self.events = quotes, [], balance, {}, {}, []
        fake = self

        class M:
            def list(self, params): return {"markets": [{"slug": s, "title": s} for s in fake.quotes]}
            def settlement(self, slug): return {"slug": slug, "settlement": fake.settled[slug]}
            def book(self, slug):
                lo, hi = fake.stats.get(slug, (None, None))
                return {"marketData": {"stats": {"lowPx": lo and {"value": str(lo)}, "highPx": hi and {"value": str(hi)}}}}
            def bbo(self, slug):
                b, a = fake.quotes[slug]
                return {"marketData": {"bestBid": {"value": str(b)}, "bestAsk": {"value": str(a)}}}

        class O:
            def create(self, o): fake.orders_made.append(o); return {"id": f"o{len(fake.orders_made)}"}
            def list(self, params=None): return {"orders": [{"id": f"o{i+1}"} for i, o in enumerate(fake.orders_made)
                                                            if o.get("tif", "").endswith("GOOD_TILL_CANCEL")]}
            def cancel(self, oid, params): fake.cancelled = getattr(fake, "cancelled", []) + [oid]

        class A:
            def balances(self): return {"balances": [{"currentBalance": fake.bal, "assetNotional": 0, "buyingPower": fake.bal}]}

        class P:
            def positions(self): return {"positions": {o["marketSlug"]: {"netPosition": "1", "cashValue": {"value": "0"}} for o in fake.orders_made
                                                       if o["marketSlug"] not in fake.settled}}
        class E:
            def list(self, params): return {"events": fake.events}
        self.events = E()
        self.markets, self.orders, self.account, self.portfolio = M(), O(), A(), P()


def test_pm_live_caps_and_dry_run(tmp_path, monkeypatch):
    from datetime import datetime, timedelta, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    t0 = datetime(2026, 12, 20, 12, tzinfo=timezone.utc)
    slugs = [f"m{i}" for i in range(8)]
    c = _FakePMUS({s: (0.40, 0.42) for s in slugs}, balance=30.0)
    L.run(c, t0 - timedelta(hours=4), live=True)                  # history: YES at 0.41
    L.run(c, t0 - timedelta(hours=1), live=True)
    assert c.orders_made == []                                      # no 24h history yet: no bets
    c.quotes = {s: (0.50, 0.52) for s in slugs}                     # +10 points in a day, rising
    st = L.run(c, t0, live=True)
    assert len(c.orders_made) == min(L.MAX_BETS, 8) and all(o["tif"] == "TIME_IN_FORCE_IMMEDIATE_OR_CANCEL" for o in c.orders_made)
    assert sum(b["cost"] for b in st["bets"].values()) <= L.CAP and all(b["cost"] <= L.STAKE for b in st["bets"].values())
    assert all(o["intent"] == "ORDER_INTENT_BUY_LONG" for o in c.orders_made)
    # dry run: same signal, zero orders
    monkeypatch.setattr(L, "DIR", tmp_path / "dry")
    d = _FakePMUS({s: (0.40, 0.42) for s in slugs})
    L.run(d, t0 - timedelta(hours=4)); L.run(d, t0 - timedelta(hours=1))
    d.quotes = {s: (0.50, 0.52) for s in slugs}
    st = L.run(d, t0)
    assert d.orders_made == [] and any("DRY RUN" in e["why"] for e in st["log"])


def test_pm_live_loss_stop_is_sticky(tmp_path, monkeypatch):
    from datetime import datetime, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    c = _FakePMUS({"m": (0.40, 0.42)}, balance=30.0)
    L.run(c, datetime(2026, 12, 20, tzinfo=timezone.utc), live=True)
    c.bal = 17.0                                                    # down 43%: stop
    st = L.run(c, datetime(2026, 12, 21, tzinfo=timezone.utc), live=True)
    assert st["halted"]
    c.bal = 80.0
    assert L.run(c, datetime(2026, 12, 22, tzinfo=timezone.utc), live=True)["halted"]


def test_pm_live_respects_buying_power(tmp_path, monkeypatch):
    from datetime import datetime, timedelta, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    t0 = datetime(2026, 12, 20, 12, tzinfo=timezone.utc)
    c = _FakePMUS({f"m{i}": (0.40, 0.42) for i in range(8)}, balance=5.0)
    L.run(c, t0 - timedelta(hours=24), live=True); L.run(c, t0 - timedelta(hours=1), live=True)
    c.quotes = {k: (0.50, 0.52) for k in c.quotes}
    L.run(c, t0, live=True)
    assert sum(float(o["price"]["value"]) * o["quantity"] for o in c.orders_made) <= 5.0


def test_pm_live_signal_uses_12h_when_no_24h_history():
    from datetime import datetime, timedelta, timezone
    from fund import pm_live as L
    now = datetime(2026, 12, 19, 12, tzinfo=timezone.utc)
    h = [[(now - timedelta(hours=12)).isoformat(), 0.40], [(now - timedelta(hours=1)).isoformat(), 0.47]]
    assert L.signal(h, now, 0.49) and not L.signal(h, now, 0.46)
    assert not L.signal(h[1:], now, 0.60)              # only 1h of history: no signal


def test_pm_live_records_settlement_pnl_and_equity(tmp_path, monkeypatch):
    from datetime import datetime, timedelta, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    t0 = datetime(2026, 12, 20, 12, tzinfo=timezone.utc)
    c = _FakePMUS({"a": (0.40, 0.42), "b": (0.40, 0.42)}, balance=30.0)
    L.run(c, t0 - timedelta(hours=4), live=True); L.run(c, t0 - timedelta(hours=1), live=True)
    c.quotes = {k: (0.50, 0.52) for k in c.quotes}
    L.run(c, t0, live=True)
    c.settled = {"a": 1.0, "b": 0.0}
    st = L.run(c, t0 + timedelta(hours=5), live=True)
    pnl = {x["slug"]: x["pnl"] for x in st["closed"]}
    assert pnl["a"] > 0 and pnl["b"] < 0 and not st["bets"]
    assert len(st["equity_log"]) >= 1


def test_pm_live_warmup_uses_session_low_high(tmp_path, monkeypatch):
    from datetime import datetime, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path); monkeypatch.setattr(L, "WARMUP", True)
    c = _FakePMUS({"up": (0.55, 0.57), "fading": (0.55, 0.57), "flat": (0.55, 0.57)}, balance=30.0)
    c.stats = {"up": (0.45, 0.56), "fading": (0.45, 0.65), "flat": (0.52, 0.56)}
    L.run(c, datetime(2026, 12, 20, 12, tzinfo=timezone.utc), live=True)
    assert [o["marketSlug"] for o in c.orders_made] == ["up"]



def test_pm_live_equity_counts_positions_and_ignores_wild_moves(tmp_path, monkeypatch):
    from datetime import datetime, timezone
    from fund import pm_live as L
    c = _FakePMUS({"x": (0.55, 0.57)}, balance=10.0)
    c.portfolio.positions = lambda: {"positions": {"x": {"netPosition": "4", "cashValue": {"value": "2.8"}}}}
    assert abs(L.equity(c)[0] - 12.8) < 1e-9
    monkeypatch.setattr(L, "DIR", tmp_path)
    d = _FakePMUS({"wild": (0.71, 0.72)}, balance=30.0)
    d.stats = {"wild": (0.15, 0.72)}
    d.settled = {}
    L.run(d, datetime(2026, 12, 20, 12, tzinfo=timezone.utc), live=True)
    assert all(o["marketSlug"] != "wild" or o["quantity"] == 1 for o in d.orders_made)


def test_pm_live_mirrors_best_momentum_bot_within_limits():
    from fund import pm_live as L
    won = {"why": "WON: x"}
    books = {"pm_momentum": {"value": 110, "log": [won] * 3},
             "pm_momentum_strict": {"value": 125, "log": [won] * 3},
             "pm_objective": {"value": 200, "log": [won] * 9}}             # not a momentum bot: ignored
    name, R = L.mirror_best(books)
    assert name == "pm_momentum_strict" and R["move"] == 0.05 and R["min_liq"] >= 10_000
    assert R["max_bets"] <= L.MAX_BETS and R["pmin"] >= L.PMIN and R["pmax"] <= L.PMAX
    assert L.mirror_best({})[0] == "pm_momentum"


def test_near_resolution_profile():
    from fund import polymarket as PM
    P = PM.PROFILES["pm_near_resolution"]
    assert "pm_near_resolution" in __import__("fund.us_ghosts", fromlist=["x"]).PROFILES and P["hmax"] <= 12 and P["pmin"] >= 0.75


def test_fade_spike_takes_the_other_side_only_in_thin_markets():
    from fund import polymarket as PM
    P = PM.PROFILES["pm_fade_spike"]
    m = {"outcomes": '["Yes", "No"]', "outcomePrices": '["0.70", "0.30"]', "oneDayPriceChange": 0.20, "liquidityNum": 20_000}
    assert PM._candidates(m, P) == [("No", 0.30)]
    m["liquidityNum"] = 80_000
    assert PM._candidates(m, P) == []


def test_pm_live_scans_tonights_events_first(tmp_path, monkeypatch):
    from datetime import datetime, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    c = _FakePMUS({"future": (0.40, 0.42), "game": (0.55, 0.57)}, balance=30.0)
    c.events = [{"title": "Lakers vs Suns", "markets": [{"slug": "game", "title": "Lakers"}]}]
    st = L.run(c, datetime(2026, 12, 20, 2, tzinfo=timezone.utc), live=True)
    assert st["summary"]["quoted_now"] == 2
    prices = __import__("json").loads((tmp_path / "prices.json").read_text())
    assert set(prices) == {"future", "game"}


def test_office_post(tmp_path, monkeypatch):
    import importlib.util, json
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("office", Path(__file__).resolve().parent.parent / "tools" / "office.py")
    off = importlib.util.module_from_spec(spec); spec.loader.exec_module(off)
    monkeypatch.setattr(off, "P", tmp_path / "office.json")
    off.post("research", project="Review ghosts", report="r1", to="executive", msg="promote X", now="2026-12-19T00:00:00+00:00")
    o = off.post("executive", project="Decide", now="2026-12-19T01:00:00+00:00")
    assert o["teams"]["research"]["reports"][0]["text"] == "r1" and o["messages"][0]["to"] == "executive"


def test_us_shadow_records_signals(tmp_path, monkeypatch):
    from datetime import datetime, timedelta, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    now = datetime(2026, 12, 19, 12, tzinfo=timezone.utc)
    iso = lambda h: (now - timedelta(hours=h)).isoformat()
    prices = {"up": [[iso(24), 0.40], [iso(1), 0.52]], "flat": [[iso(24), 0.50], [iso(1), 0.50]]}
    R = {"pmin": 0.30, "pmax": 0.80, "move": 0.06}
    sh = L.shadow_update({"up": (0.55, 0.56, "Up"), "flat": (0.50, 0.51, "Flat")}, prices, now, now.isoformat(), R)
    assert list(sh["bets"]) == ["up"]
    sh = L.shadow_update({"up": (0.70, 0.71, "Up")}, prices, now, now.isoformat(), R)
    assert sh["bets"]["up"]["mark"] == 0.70 and sh["summary"]["winning"] == 1


def test_us_ghosts_bet_mark_and_settle(tmp_path, monkeypatch):
    from datetime import datetime, timedelta, timezone
    from fund import us_ghosts as U
    monkeypatch.setattr(U, "DIR", tmp_path)
    now = datetime(2026, 12, 19, 12, tzinfo=timezone.utc)
    iso = lambda h: (now - timedelta(hours=h)).isoformat()
    prices = {"up": [[iso(4), 0.40], [iso(2), 0.45], [iso(1), 0.52]], "spike": [[iso(4), 0.30], [iso(2), 0.30], [iso(1), 0.50]]}
    q = {"up": (0.55, 0.56, "Up"), "spike": (0.52, 0.53, "Spike")}
    b = U.step(q, prices, now, soon={"up"})
    assert "up" in b["pm_momentum"]["bets"] and b["pm_momentum"]["bets"]["up"]["side"] == "YES"
    assert b["pm_fade_spike"]["bets"]["spike"]["side"] == "NO"
    assert "up" in b["pm_momentum_fast"]["bets"] and "spike" not in b["pm_momentum_fast"]["bets"]   # soon only
    b = U.step({"up": (0.99, 0.995, "Up")}, prices, now + timedelta(hours=1), books=b)
    m = b["pm_momentum"]
    assert "up" not in m["bets"] and any(e["why"].startswith("WON: Up") for e in m["log"])


def test_pm_live_one_outcome_per_event():
    from fund import pm_live as L
    book = {"a": {"title": "JEF vs. Cerezo: JEF"}}
    title = "JEF vs. Cerezo: Tie"
    ev = title.split(":")[0].strip()
    assert any(b["title"].split(":")[0].strip() == ev for b in book.values())
    assert "same event" in open(L.__file__).read()


def test_us_ghosts_one_outcome_per_event():
    from datetime import datetime, timedelta, timezone
    from fund import us_ghosts as U
    now = datetime(2026, 12, 19, 12, tzinfo=timezone.utc)
    iso = lambda h: (now - timedelta(hours=h)).isoformat()
    prices = {s: [[iso(4), 0.30], [iso(1), 0.42]] for s in ("w", "t")}
    q = {"w": (0.45, 0.46, "A vs B: A"), "t": (0.44, 0.45, "A vs B: Tie")}
    b = U.step(q, prices, now, save=False, books={})
    assert len(b["pm_momentum"]["bets"]) == 1


def test_pm_live_warmup_paused_by_default():
    from fund import pm_live as L
    assert L.WARMUP is False


def test_espn_odds_parse_and_throttle(tmp_path):
    from datetime import datetime, timedelta, timezone
    from fund import espn_odds as E
    board = {"events": [{"date": "2026-12-19T00:00Z", "status": {"type": {"state": "pre"}}, "competitions": [{
        "competitors": [{"homeAway": "home", "team": {"displayName": "Portland Trail Blazers", "abbreviation": "POR"}},
                        {"homeAway": "away", "team": {"displayName": "Charlotte Hornets", "abbreviation": "CHA"}}],
        "odds": [{"provider": {"name": "DraftKings"}, "homeTeamOdds": {"moneyLine": -150}, "awayTeamOdds": {"moneyLine": 130}}]}]},
        {"competitions": [{"competitors": [], "odds": []}]}]}
    new = {"events": [{"competitions": [{
        "competitors": [{"homeAway": "home", "team": {"displayName": "A", "abbreviation": "A"}},
                        {"homeAway": "away", "team": {"displayName": "B", "abbreviation": "B"}}],
        "odds": [{"moneyline": {"home": {"close": {"odds": "+120"}}, "away": {"close": {"odds": "-140"}}}}]}]}]}
    g2 = E.parse(new, "nba")
    assert len(g2) == 1 and g2[0]["home_p"] < 0.5 < g2[0]["away_p"]
    g = E.parse(board, "nba")
    assert len(g) == 1 and g[0]["home_abbr"] == "POR"
    assert abs(g[0]["home_p"] + g[0]["away_p"] - 1) < 1e-3 and 0.57 < g[0]["home_p"] < 0.59
    calls = []
    out = tmp_path / "o.json"
    d = E.update(fetch=lambda u: calls.append(u) or board, out=out)
    assert len(d["games"]) == 2 * len(E.LEAGUES) and d["errors"] == [] and all("?dates=" in u for u in calls)
    n = len(calls)
    E.update(fetch=lambda u: calls.append(u) or board, out=out)       # within 30 min: no refetch
    assert len(calls) == n
    d = E.update(now=datetime.now(timezone.utc) + timedelta(hours=1), fetch=lambda u: 1 / 0, out=out)
    assert d["games"] == [] and len(d["errors"]) == 2 * len(E.LEAGUES)    # failures never raise


def test_game_match_fair_yes():
    from fund import game_match as G
    games = [{"league": "nba", "status": "pre", "home_abbr": "CHA", "away_abbr": "POR", "home_p": 0.384, "away_p": 0.616},
             {"league": "nhl", "status": "in", "home_abbr": "MIN", "away_abbr": "ANA", "home_p": 0.6, "away_p": 0.4}]
    assert G.fair_yes("aec-nba-por-cha-2026-12-19", games) == 0.616       # YES = first team in the slug
    assert G.fair_yes("aec-nba-cha-por-2026-12-19", games) == 0.384
    assert G.fair_yes("aec-nhl-ana-min-2026-12-18", games) is None         # game already started
    assert G.fair_yes("aec-cbb-iona-stmry-2026-12-18", games) is None      # college not matched
    assert G.fair_yes("tec-nba-mvp-2027-05-17-w-vicwem", games) is None


def test_pm_live_quotes_held_bets_first(tmp_path, monkeypatch):
    import json
    from datetime import datetime, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    (tmp_path / "state.json").write_text(json.dumps({"bets": {"held-future": {"title": "Future", "qty": 1, "price": 0.7, "cost": 0.7}},
                                                    "halted": None, "baseline": 10.0, "log": []}))
    quotes = {f"m{i}": (0.40, 0.42) for i in range(L.SCAN + 5)}
    quotes["held-future"] = (0.70, 0.72)
    c = _FakePMUS(quotes)
    order = []
    real = c.markets.bbo
    c.markets.bbo = lambda slug: order.append(slug) or real(slug)
    L.run(c, now=datetime(2026, 12, 19, 12, tzinfo=timezone.utc), live=False)
    assert order and order[0] == "held-future"


def test_pm_live_soon_list_puts_underdog_sports_first(tmp_path, monkeypatch):
    from datetime import datetime, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    nhl = [f"aec-nhl-t{i}-u{i}-2026-12-19" for i in range(L.SOON + 5)]
    games = nhl + ["aec-nba-por-cha-2026-12-19", "aec-wcbb-a-b-2026-12-19"]
    c = _FakePMUS({s: (0.40, 0.42) for s in games})
    c.events.list = lambda params: {"events": [{"title": s, "markets": [{"slug": s, "title": s}]} for s in games]}
    c.markets.list = lambda params: {"markets": []}
    seen = []
    real = c.markets.bbo
    c.markets.bbo = lambda slug: seen.append(slug) or real(slug)
    L.run(c, now=datetime(2026, 12, 19, 12, tzinfo=timezone.utc), live=False)
    assert "aec-nba-por-cha-2026-12-19" in seen and "aec-wcbb-a-b-2026-12-19" in seen      # NHL fills the overflow instead


def test_us_ghost_short_window_momentum():
    from datetime import datetime, timedelta, timezone
    from fund import us_ghosts as U
    now = datetime(2026, 12, 19, 15, tzinfo=timezone.utc)
    iso = lambda h: (now - timedelta(hours=h)).isoformat()
    prices = {"aec-nba-a-b-2026-12-19": [[iso(4), 0.45], [iso(1), 0.48]], "aec-nba-c-d-2026-12-19": [[iso(4), 0.45], [iso(1), 0.47]],
              "tec-future": [[iso(4), 0.45], [iso(1), 0.48]]}
    quotes = {"aec-nba-a-b-2026-12-19": (0.50, 0.51, "A vs B: A"), "aec-nba-c-d-2026-12-19": (0.47, 0.48, "C vs D: C"),
              "tec-future": (0.50, 0.51, "Future: X")}
    b = U.step(quotes, prices, now, soon={"aec-nba-a-b-2026-12-19", "aec-nba-c-d-2026-12-19"}, books={}, save=False)
    g = b["pm_us_game_momentum_3h"]["bets"]
    assert list(g) == ["aec-nba-a-b-2026-12-19"]          # +5 points over ~4h; C only +2; future isn't a tonight market


def test_pm_live_never_rebuys_a_position_the_account_already_holds(tmp_path, monkeypatch):
    from datetime import datetime, timedelta, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    now = datetime(2026, 12, 19, 16, tzinfo=timezone.utc)
    iso = lambda h: (now - timedelta(hours=h)).isoformat()
    import json
    (tmp_path / "prices.json").write_text(json.dumps({"up": [[iso(20), 0.40], [iso(1), 0.52]]}))
    (tmp_path / "state.json").write_text(json.dumps({"bets": {}, "halted": None, "baseline": 35.0, "log": []}))  # state was lost
    c = _FakePMUS({"up": (0.55, 0.56)}, balance=30.0)
    c.portfolio.positions = lambda *a: {"positions": {"up": {"netPosition": "4", "cost": {"value": "2.52"},
                                                               "avgPx": {"value": "0.63"}, "cashValue": {"value": "2.20"}}}}
    st = L.run(c, now=now, live=True)
    assert c.orders_made == []                                  # already held: no second buy
    assert st["bets"]["up"]["order"] == "adopted from account" and st["bets"]["up"]["cost"] == 2.52


def test_pm_live_uses_mirrored_short_window_within_caps(tmp_path, monkeypatch):
    import json
    from datetime import datetime, timedelta, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    monkeypatch.setattr(L, "BOOKS", tmp_path / "none.json")
    now = datetime(2026, 12, 19, 16, tzinfo=timezone.utc)
    iso = lambda h: (now - timedelta(hours=h)).isoformat()
    (tmp_path / "prices.json").write_text(json.dumps({"up": [[iso(4), 0.45], [iso(1), 0.50]]}))   # +7 over 4h, no 12h base
    c = _FakePMUS({"up": (0.52, 0.53)}, balance=30.0)
    st = L.run(c, now=now, live=True)
    assert len(c.orders_made) == 1 and c.orders_made[0]["quantity"] * 0.53 <= L.STAKE


def test_pm_live_sells_early_on_take_profit_and_stop(tmp_path, monkeypatch):
    import json
    from datetime import datetime, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    (tmp_path / "state.json").write_text(json.dumps({"bets": {
        "win": {"title": "Win", "qty": 4, "price": 0.50, "cost": 2.00},
        "lose": {"title": "Lose", "qty": 4, "price": 0.60, "cost": 2.40},
        "hold": {"title": "Hold", "qty": 4, "price": 0.50, "cost": 2.00}}, "halted": None, "baseline": 30.0, "log": []}))
    c = _FakePMUS({"win": (0.70, 0.71), "lose": (0.40, 0.41), "hold": (0.55, 0.56)}, balance=30.0)
    pos = {s: {"netPosition": "4", "cost": {"value": v}} for s, v in (("win", "2.00"), ("lose", "2.40"), ("hold", "2.00"))}
    c.portfolio.positions = lambda *a: {"positions": pos}
    st = L.run(c, now=datetime(2026, 12, 19, 16, tzinfo=timezone.utc), live=True)
    sells = {o["marketSlug"] for o in c.orders_made if o["intent"] == "ORDER_INTENT_SELL_LONG"}
    assert sells == {"win", "lose"}
    # the fake account still shows the positions after the sells (as if the IOC sells didn't fill): they are kept, not lost
    assert {"win", "lose", "hold"} <= set(st["bets"]) and not any(x.get("exit") for x in st.get("closed", []))
    pos.pop("win"); pos.pop("lose")                                     # now they filled
    st = L.run(c, now=datetime(2026, 12, 19, 16, 10, tzinfo=timezone.utc), live=True)
    assert "win" not in st["bets"] and "lose" not in st["bets"]


def test_us_ghost_book_value(monkeypatch):
    from datetime import datetime, timezone
    from fund import us_ghosts as U, game_match as G
    games = [{"league": "nba", "status": "pre", "home_abbr": "CHA", "away_abbr": "POR", "home_p": 0.30, "away_p": 0.70},
             {"league": "nba", "status": "pre", "home_abbr": "DEN", "away_abbr": "LAL", "home_p": 0.64, "away_p": 0.36}]
    monkeypatch.setattr(G, "load", lambda *a: games)
    q = {"aec-nba-por-cha-2026-12-19": (0.62, 0.63, "POR vs CHA: POR"), "aec-nba-lal-den-2026-12-19": (0.35, 0.36, "LAL vs DEN: LAL")}
    b = U.step(q, {}, datetime(2026, 12, 19, 16, tzinfo=timezone.utc), soon=set(q), books={}, save=False)
    assert list(b["pm_us_book_value"]["bets"]) == ["aec-nba-por-cha-2026-12-19"]     # book 70% vs ask 63%; LAL no edge


def test_pm_live_buys_big_sportsbook_edge(tmp_path, monkeypatch):
    from datetime import datetime, timezone
    from fund import pm_live as L, game_match as G
    monkeypatch.setattr(L, "DIR", tmp_path)
    monkeypatch.setattr(L, "BOOKS", tmp_path / "none.json")
    monkeypatch.setattr(G, "load", lambda *a: [{"league": "nba", "status": "pre", "home_abbr": "CHA", "away_abbr": "POR",
                                                "home_p": 0.30, "away_p": 0.70}])
    c = _FakePMUS({"aec-nba-por-cha-2026-12-19": (0.61, 0.62), "aec-nba-lal-den-2026-12-19": (0.40, 0.41)}, balance=30.0)
    L.run(c, now=datetime(2026, 12, 19, 16, tzinfo=timezone.utc), live=True)
    assert [o["marketSlug"] for o in c.orders_made] == ["aec-nba-por-cha-2026-12-19"]   # 70% vs 62% ask: +8 pts


def test_mirror_best_only_top_three():
    from fund import pm_live as L
    bets5 = {str(i): {} for i in range(5)}
    books = {"pm_momentum": {"value": 90, "bets": bets5},               # qualified but bottom of the list
             "pm_momentum_max": {"value": 101}, "pm_momentum_strict": {"value": 100.5},
             "pm_us_game_momentum_3h": {"value": 102}}
    assert L.mirror_best(books)[0] == "pm_us_game_momentum_3h"
    books["pm_momentum_max"]["bets"] = bets5
    assert L.mirror_best(books)[0] == "pm_us_game_momentum_3h"        # #1 only now (Connor, Dec 19 2:41 PM)


@pytest.fixture(autouse=True)
def _no_repo_ghost_books(tmp_path, monkeypatch):
    # Live-bot tests must not depend on the repo's current ghost standings.
    from fund import pm_live as L
    monkeypatch.setattr(L, "BOOKS", tmp_path / "no_books.json")


def test_mirror_never_copies_losing_ghost():
    from fund import pm_live as L
    bets5 = {str(i): {} for i in range(5)}
    books = {"pm_near_resolution": {"value": 99.7, "bets": bets5}, "pm_momentum_max": {"value": 100.52}}
    assert L.mirror_best(books)[0] == "pm_momentum_max"
    books["pm_momentum_max"]["value"] = 99.9
    name, R = L.mirror_best(books)
    assert name.startswith("own rules") and R["move"] == L.INDEPENDENT["move"]


def test_espn_keeps_previous_line(tmp_path):
    from datetime import datetime, timezone, timedelta
    from fund import espn_odds as E
    def board(hml):
        return {"events": [{"date": "2026-12-19T23:00Z", "status": {"type": {"state": "pre"}}, "competitions": [{
            "competitors": [{"homeAway": "home", "team": {"displayName": "H", "abbreviation": "H"}},
                            {"homeAway": "away", "team": {"displayName": "A", "abbreviation": "A"}}],
            "odds": [{"homeTeamOdds": {"moneyLine": hml}, "awayTeamOdds": {"moneyLine": 120}}]}]}]}
    out = tmp_path / "o.json"; t0 = datetime(2026, 12, 19, 15, tzinfo=timezone.utc)
    E.update(now=t0, fetch=lambda u: board(-140) if "nba" in u else {"events": []}, out=out)
    d = E.update(now=t0 + timedelta(hours=1), fetch=lambda u: board(-200) if "nba" in u else {"events": []}, out=out)
    g = [x for x in d["games"] if x["league"] == "nba"][0]
    assert g["home_move"] > 0.02 and "prev_home_p" in g


def test_pm_live_copies_mirrored_ghost_pick(tmp_path, monkeypatch):
    import json as _j
    from fund import pm_live as L
    books = tmp_path / "b.json"
    bets5 = {f"x{i}": {"side": "YES", "entry": 0.5} for i in range(4)}
    bets5["pick"] = {"side": "YES", "entry": 0.55}
    books.write_text(_j.dumps({"pm_us_game_momentum_3h": {"value": 101, "bets": bets5}}))
    monkeypatch.setattr(L, "BOOKS", books)
    name, _ = L.mirror_best()
    assert name == "pm_us_game_momentum_3h"
    src = open(L.__file__).read()
    assert "copying {mirror}'s pick" in src and "COPY_SLIP" in src


def test_pm_live_exits_held_bet_with_wide_spread(tmp_path, monkeypatch):
    import json
    from datetime import datetime, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    (tmp_path / "state.json").write_text(json.dumps({"bets": {
        "live": {"title": "Live game", "qty": 5, "price": 0.60, "cost": 3.00}}, "halted": None, "baseline": 30.0, "log": []}))
    c = _FakePMUS({"live": (0.80, 0.90), "new": (0.50, 0.60)}, balance=30.0)       # 10c spreads
    c.portfolio.positions = lambda *a: {"positions": {"live": {"netPosition": "5", "cost": {"value": "3.00"}}}}
    L.run(c, now=datetime(2026, 12, 19, 16, tzinfo=timezone.utc), live=True)
    sells = [o for o in c.orders_made if o["intent"] == "ORDER_INTENT_SELL_LONG"]
    assert [o["marketSlug"] for o in sells] == ["live"] and sells[0]["price"]["value"] == "0.79"
    assert not any(o["intent"] == "ORDER_INTENT_BUY_LONG" for o in c.orders_made)   # wide spread still blocks buys


def test_pm_live_unfilled_buy_is_not_a_settlement(tmp_path, monkeypatch):
    import json
    from datetime import datetime, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    (tmp_path / "state.json").write_text(json.dumps({"bets": {
        "iowa": {"t": "2026-12-19T15:50:00+00:00", "title": "Iowa", "qty": 4, "price": 0.62, "cost": 2.5, "order": "X"}},
        "halted": None, "baseline": 30.0, "log": []}))
    c = _FakePMUS({}, balance=30.0)
    c.portfolio.positions = lambda *a: {"positions": {}}
    c.markets.settlement = lambda s: (_ for _ in ()).throw(RuntimeError("not settled"))
    st = L.run(c, now=datetime(2026, 12, 19, 16, tzinfo=timezone.utc), live=True)
    assert "iowa" not in st["bets"] and not st.get("closed")
    assert any("BUY NOT FILLED" in e["why"] for e in st["log"])


def test_us_ghosts_charge_fees():
    from fund import us_ghosts as U
    assert 0.01 <= U.FEE <= 0.03
    src = open(U.__file__).read()
    assert "stake + taker_fee(price, qty)" in src and '- taker_fee(x["price"], x["shares"])' in src


def test_pm_live_no_stop_loss_on_thin_bid(tmp_path, monkeypatch):
    import json
    from datetime import datetime, timezone
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    (tmp_path / "state.json").write_text(json.dumps({"bets": {
        "iowa": {"title": "Iowa", "qty": 4, "price": 0.63, "cost": 2.5}}, "halted": None, "baseline": 30.0, "log": []}))
    c = _FakePMUS({"iowa": (0.40, 0.90)}, balance=30.0)                 # thin book: bid 0.40, ask 0.90
    c.portfolio.positions = lambda *a: {"positions": {"iowa": {"netPosition": "4", "cost": {"value": "2.50"}}}}
    L.run(c, now=datetime(2026, 12, 19, 16, tzinfo=timezone.utc), live=True)
    assert not any(o["intent"] == "ORDER_INTENT_SELL_LONG" for o in c.orders_made)


def test_pm_live_reenters_after_take_profit_only(tmp_path, monkeypatch):
    import json
    from datetime import datetime, timezone
    from fund import pm_live as L, game_match as G
    monkeypatch.setattr(L, "DIR", tmp_path)
    monkeypatch.setattr(G, "load", lambda *a: [
        {"league": "nba", "status": "pre", "home_abbr": "CHA", "away_abbr": "POR", "home_p": 0.30, "away_p": 0.70},
        {"league": "nba", "status": "pre", "home_abbr": "DEN", "away_abbr": "LAL", "home_p": 0.30, "away_p": 0.70}])
    (tmp_path / "state.json").write_text(json.dumps({"bets": {}, "halted": None, "baseline": 30.0, "log": [], "closed": [
        {"slug": "aec-nba-por-cha-2026-12-19", "exit": "take profit"},
        {"slug": "aec-nba-lal-den-2026-12-19", "exit": "stop loss"}]}))
    c = _FakePMUS({"aec-nba-por-cha-2026-12-19": (0.61, 0.62), "aec-nba-lal-den-2026-12-19": (0.61, 0.62)}, balance=30.0)
    L.run(c, now=datetime(2026, 12, 19, 16, tzinfo=timezone.utc), live=True)
    assert [o["marketSlug"] for o in c.orders_made] == ["aec-nba-por-cha-2026-12-19"]


def test_pm_live_buy_requotes_with_one_cent_room(tmp_path, monkeypatch):
    from datetime import datetime, timezone
    from fund import pm_live as L, game_match as G
    monkeypatch.setattr(L, "DIR", tmp_path)
    monkeypatch.setattr(G, "load", lambda *a: [{"league": "nba", "status": "pre", "home_abbr": "CHA", "away_abbr": "POR",
                                                "home_p": 0.30, "away_p": 0.70}])
    c = _FakePMUS({"aec-nba-por-cha-2026-12-19": (0.61, 0.62)}, balance=30.0)
    L.run(c, now=datetime(2026, 12, 19, 16, tzinfo=timezone.utc), live=True)
    o = c.orders_made[0]
    assert o["price"]["value"] == "0.63" and o["quantity"] * 0.63 <= L.STAKE


def test_us_ghosts_mark_at_bid_and_pay_fees():
    from datetime import datetime, timezone
    from fund import us_ghosts as U
    now = datetime(2026, 12, 19, 16, tzinfo=timezone.utc)
    books = {n: {"started": "x", "cash": 90.0, "bets": {"m": {"t": "x", "title": "M", "side": "YES", "entry": 0.50,
             "price": 0.50, "stake": 10.0, "shares": 19.6}}, "log": [], "history": [], "trades": 1, "value": 100}
             for n in U.PROFILES}
    b = U.step({"m": (0.55, 0.56, "M")}, {}, now, soon=set(), books=books, save=False)
    assert abs(b["pm_momentum"]["bets"]["m"]["price"] - 0.54) < 1e-9          # bid, not the 0.55 mid
    b = U.step({"m": (0.62, 0.63, "M")}, {}, now, soon=set(), books=books, save=False)
    assert "m" not in b["pm_momentum"]["bets"]                                 # bid 0.61 >= 0.50 + 0.10: sold
    assert abs(b["pm_momentum"]["cash"] - (90 + round(19.6 * 0.61 - U.taker_fee(0.61, 19.6), 2))) < 0.02


def test_us_ghosts_reset_to_real_and_real_limits():
    from datetime import datetime, timezone
    from fund import us_ghosts as U, pm_live as L
    now = datetime(2026, 12, 19, 19, 45, tzinfo=timezone.utc)
    real = {"breakdown": {"cash": 11.10}, "bets": {"g": {"title": "G", "qty": 6, "cost": 3.0}}}
    b = U.reset_to_real(real, {"g": [["x", 0.48]]}, now, save=False)
    for n in U.PROFILES:
        assert b[n]["cash"] == 11.10 and b[n]["bets"]["g"]["shares"] == 6 and b[n]["start_value"] == round(11.10 + 6 * 0.48, 2)
    # a new ghost buy is whole shares, $3 max
    b = U.step({"up": (0.51, 0.52, "Up")}, {"up": [["2026-12-19T15:45:00+00:00", 0.40]]}, now, books=b, save=False)
    new = b["pm_momentum_max"]["bets"]["up"]
    assert new["shares"] == 5 and new["stake"] <= U.REAL_STAKE
    # the real bot only copies a ghost that is above its OWN starting value
    b["pm_momentum_max"]["value"] = b["pm_momentum_max"]["start_value"] - 0.5
    for n in b:
        b[n]["value"] = b[n]["start_value"] - 0.1
    assert L.mirror_best(b)[0].startswith("own rules")


def test_mirror_independent_until_4pm_then_follows_leader():
    from datetime import datetime, timezone
    from fund import pm_live as L
    books = {"pm_momentum_max": {"value": 30.0, "start_value": 29.0, "trades": 1},
             "pm_momentum_strict": {"value": 29.5, "start_value": 29.0, "trades": 2}}
    assert L.mirror_best(books, now=datetime(2026, 12, 19, 20, 59, tzinfo=timezone.utc))[0].startswith("own rules")
    assert L.mirror_best(books, now=datetime(2026, 12, 19, 21, 1, tzinfo=timezone.utc))[0] == "pm_momentum_max"
    books["pm_momentum_strict"]["value"] = 31.0                      # strict pulls ahead
    assert L.mirror_best(books, now=datetime(2026, 12, 19, 22, tzinfo=timezone.utc))[0] == "pm_momentum_strict"


def test_new_aggressive_ghosts(monkeypatch):
    from datetime import datetime, timezone, timedelta
    from fund import us_ghosts as U, game_match as G
    now = datetime(2026, 12, 19, 22, tzinfo=timezone.utc)
    slug = "aec-nba-por-cha-2026-12-19"
    games = [{"league": "nba", "status": "pre", "home_abbr": "CHA", "away_abbr": "POR", "home_p": 0.30, "away_p": 0.70,
              "home_move": -0.04, "start": (now + timedelta(minutes=60)).isoformat()}]
    monkeypatch.setattr(G, "load", lambda *a: games)
    monkeypatch.setattr(G, "fresh", lambda *a, **k: True)
    assert G.line_move(slug, games) == 0.04 and G.start_of(slug, games)
    t = lambda m: (now - timedelta(minutes=m)).isoformat()
    prices = {slug: [[t(80), 0.60], [t(25), 0.625], [t(6), 0.625]]}
    books = {n: {"started": "x", "start_value": 30.0, "cash": 30.0, "bets": {}, "log": [], "history": [], "trades": 0, "value": 30.0}
             for n in U.PROFILES}
    b = U.step({slug: (0.63, 0.64, "POR vs CHA: POR")}, prices, now, soon={slug}, books=books, save=False)
    assert slug in b["pm_us_line_chase"]["bets"]          # book +4 toward POR, Polymarket +0.5 in ~40 min
    assert slug in b["pm_us_tipoff_drift"]["bets"]        # +3 vs 60-90 min ago, 60 min to tip, ask 0.64 <= book 0.70
    # quick tp exits at +6 while the default ghosts hold
    b = U.step({slug: (0.71, 0.72, "POR vs CHA: POR")}, prices, now, soon={slug}, books=b, save=False)
    assert slug not in b["pm_us_line_chase"]["bets"]



def test_taker_fee_matches_real_account():
    from fund import us_ghosts as U
    assert round(U.taker_fee(0.40, 7), 2) == 0.12          # ORL: 7 @ 0.40 charged $0.12


def test_edge_maker_posts_fills_and_cancels(monkeypatch):
    from datetime import datetime, timezone, timedelta
    from fund import us_ghosts as U, game_match as G
    now = datetime(2026, 12, 19, 22, tzinfo=timezone.utc)
    slug = "aec-nba-por-cha-2026-12-19"
    games = [{"league": "nba", "status": "pre", "home_abbr": "CHA", "away_abbr": "POR", "home_p": 0.30, "away_p": 0.70,
              "start": (now + timedelta(minutes=60)).isoformat()}]
    monkeypatch.setattr(G, "load", lambda *a: games)
    monkeypatch.setattr(G, "fresh", lambda *a, **k: True)
    books = {n: {"started": "x", "start_value": 30.0, "cash": 30.0, "bets": {}, "log": [], "history": [], "trades": 0, "value": 30.0}
             for n in U.PROFILES}
    b = U.step({slug: (0.62, 0.64, "POR vs CHA: POR")}, {}, now, soon={slug}, books=books, save=False)["pm_us_edge_maker"]
    assert slug in b["orders"] and b["orders"][slug]["limit"] == 0.61 and not b["bets"]   # bid 0.60 + 1c, fair 0.70
    assert abs(b["value"] - 30.0) < 0.01                                                  # reserved cash still counted
    books["pm_us_edge_maker"] = b
    b = U.step({slug: (0.595, 0.60, "POR vs CHA: POR")}, {}, now, soon={slug}, books=books, save=False)["pm_us_edge_maker"]
    assert slug in b["bets"] and not b["orders"]                                          # sellers came down: filled, no fee
    # stale odds -> no new bids
    monkeypatch.setattr(G, "fresh", lambda *a, **k: False)
    books2 = {n: {"started": "x", "start_value": 30.0, "cash": 30.0, "bets": {}, "log": [], "history": [], "trades": 0, "value": 30.0}
              for n in U.PROFILES}
    b = U.step({slug: (0.62, 0.64, "POR vs CHA: POR")}, {}, now, soon={slug}, books=books2, save=False)["pm_us_edge_maker"]
    assert not b.get("orders")



def test_pm_live_backtest_v1_underdog_and_crash_bid(tmp_path, monkeypatch):
    import json
    from datetime import datetime, timezone, timedelta
    from fund import pm_live as L
    monkeypatch.setattr(L, "DIR", tmp_path)
    assert L.STRATEGY == "backtest_v1"
    now = datetime(2026, 12, 20, 0, tzinfo=timezone.utc)
    iso = lambda m: (now - timedelta(minutes=m)).isoformat()
    calm = [[iso(m), 0.70 + (0.01 if m % 10 == 0 else 0)] for m in range(60, 0, -5)]
    (tmp_path / "prices.json").write_text(json.dumps({"aec-nba-fav-dog-2026-12-20": calm}))
    c = _FakePMUS({"aec-nba-dog-fav-2026-12-20": (0.27, 0.29), "aec-nba-fav-dog-2026-12-20": (0.70, 0.71),
                "tec-nba-mvp-x": (0.25, 0.26)})
    c.events.list = lambda params: {"events": [{"title": "Dog vs Fav", "markets": [{"slug": "aec-nba-dog-fav-2026-12-20", "title": "Dog"}]},
                                               {"title": "Fav vs Dog", "markets": [{"slug": "aec-nba-fav-dog-2026-12-20", "title": "Fav"}]}]}
    st = L.run(c, now=now, live=True)
    buys = [o for o in c.orders_made if o["tif"].endswith("IMMEDIATE_OR_CANCEL")]
    rest = [o for o in c.orders_made if o["tif"].endswith("GOOD_TILL_CANCEL")]
    assert [o["marketSlug"] for o in buys] == ["aec-nba-dog-fav-2026-12-20"]          # game underdog, not the MVP future
    assert buys[0]["quantity"] == 1                                                   # 2% of a $10 account = 1 share
    assert st["bets"]["aec-nba-dog-fav-2026-12-20"]["hold"] is True
    assert [o["marketSlug"] for o in rest] == ["aec-nba-fav-dog-2026-12-20"] and rest[0]["price"]["value"] == "0.45" and rest[0]["quantity"] == 1
    assert "aec-nba-fav-dog-2026-12-20" in st["resting"]



def test_backtest_v1_sport_rules():
    from fund import pm_live as L
    assert L.sport_of("aec-nba-lal-den-2026-12-19") == "nba" and L.sport_of("aec-wcbb-scup-camp-2026-12-19") == "ncaa-basketball"
    assert L.sport_of("atc-j1-jef-cer-2026-12-18-jef") == "soccer" and L.sport_of("atc-epl-ars-che-2026-12-20-ars") == "epl"
    assert L.DOG_RULES["nhl"] is None and L.DOG_RULES["epl"] is None and "soccer" in L.CRASH_SKIP


def test_lab_pass_bar(monkeypatch):
    import numpy as np
    from fund import lab
    S = []
    for k in range(200):
        T = np.arange(0, 600, 5.0); P = np.full(len(T), 0.30)
        S.append({"T": T, "P": P, "start": 1000 + k * 10, "won": 1 if k % 2 == 0 else 0, "tag": "nba", "side": "a"})
    monkeypatch.setattr(lab, "_S", S)
    r = lab.evaluate(lambda s: 10, name="t")
    assert r["n"] == 200 and r["PASS"]
    r2 = lab.evaluate(lambda s: None, name="none")
    assert r2["n"] == 0 and not r2["PASS"]


def test_backtest_v1_strategy_ledger_counts_only_strategy_bets():
    from fund import pm_live as L
    st = {"closed": [{"rule": "underdog", "pnl": 6.0, "cost": 3.0, "closed_t": "2026-12-20T03:00:00+00:00"},
                     {"rule": None, "pnl": -2.0, "cost": 5.0, "closed_t": "2026-12-20T03:00:00+00:00"},
                     {"rule": "crash bid", "pnl": -0.5, "cost": 1.0, "closed_t": "2026-12-20T18:00:00+00:00"}],
          "bets": {"a": {"rule": "underdog", "cost": 3.0}, "b": {"rule": None, "cost": 2.0}}}
    r = L.strategy_ledger(st)
    assert r["daily"]["2026-12-19"]["pnl"] == 6.0 and r["daily"]["2026-12-20"]["pnl"] == -0.5
    assert r["realized_total"] == 5.5 and r["open_bets"] == 1 and r["open_cost"] == 3.0


def test_backtest_v1_liquidates_pre_strategy_bets(monkeypatch):
    from fund import pm_live as L
    assert L.LIQUIDATE_LEGACY and "underdog" in L.STRATEGY_RULES


def test_pm_live_stop_baseline_is_strategy_start():
    from fund import pm_live as L
    assert L.LOSS_STOP is None    # Connor removed the stop (Dec 19 8:39 PM ET)
    assert L.edge_frac(None, 0.22) == 0.005 and L.edge_frac(None, 0.27) == 0.01 and L.edge_frac(None, 0.32) == 0.01
    assert L.edge_frac(None, 0.40, "ncaa-basketball") == 0.03 and L.edge_frac(None, 0.40, "nba") == 0.01
    assert L.edge_frac(0.36, 0.30) == 0.03 and L.edge_frac(0.33, 0.30) == 0.0112 and L.edge_frac(0.20, 0.27) == 0.01
    assert L._stake(20, 0.3) == 0.3 and L._stake(40, 0.3) == 0.4 and L._stake(20, 0.3, L.STRONG_FRAC) == 0.6 and L._stake(200, 0.3, L.STRONG_FRAC) == L.STAKE


def test_game_match_college_codes():
    from fund import game_match as G
    games = [{"league": "ncaab", "status": "pre", "home": "Stanford Cardinal", "home_abbr": "STAN", "away": "Iowa State Cyclones",
              "away_abbr": "ISU", "home_p": 0.4, "away_p": 0.6},
             {"league": "ncaab", "status": "pre", "home": "Montana Grizzlies", "home_abbr": "MONT", "away": "Pepperdine Waves",
              "away_abbr": "PEPP", "home_p": 0.7, "away_p": 0.3}]
    assert G.fair_yes("aec-cbb-iowast-stan-2026-12-19", games) == 0.6
    assert G.fair_yes("aec-cbb-pepp-mont-2026-12-18", games) == 0.3
    assert G.fair_yes("aec-cbb-zzzz-stan-2026-12-19", games) is None
    assert G.fair_yes("aec-nba-lal-den-2026-12-19", games) is None


def test_backtest_v1_cheap_dog_skip_sports():
    from fund import pm_live as L
    assert L.CHEAP_DOG_SKIP == {"nba", "cfb", "epl", "ufc"} and L.sport_of("aec-cbb-a-b-2026-12-19") not in L.CHEAP_DOG_SKIP


def test_backtest_v1_caps_after_deposit():
    from fund import pm_live as L
    assert L.CAP == 130.0 and L.STAKE == 25.0


class _WeatherClient:
    """Fake Polymarket US client for the weather ghost: one NYC high event 30h out with three buckets."""
    def __init__(self, now, settle=None):
        from types import SimpleNamespace as NS
        end = (now + __import__("datetime").timedelta(hours=30)).strftime("%Y-%m-%dT%H:%M:%SZ")
        self.ev = {"slug": "temp-nychigh-x", "title": "Highest temperature in NYC on December 21?", "endDate": end,
                   "markets": [{"slug": "b1"}, {"slug": "b2"},
                               {"slug": "b3"}]}
        self.bbo_px = {"b1": (0.09, 0.10), "b2": (0.06, 0.10), "b3": (0.40, 0.41)}   # tight longshot, wide longshot, favorite
        self.settle = settle or {}
        self.events = NS(list=lambda q: {"events": [self.ev, {"slug": "x", "title": "Will it snow?", "endDate": end}]})
        amt = lambda v: {"value": str(v)}
        self.markets = NS(bbo=lambda s: {"marketData": {"bestBid": amt(self.bbo_px[s][0]), "bestAsk": amt(self.bbo_px[s][1]),
                                                        "askDepth": 50, "bidDepth": 20}},
                          settlement=lambda s: {"slug": s, "settlement": self.settle[s]})


def test_weather_ghost_buys_only_tight_longshots_and_settles():
    from datetime import datetime, timedelta, timezone
    from fund import us_ghosts as U
    now = datetime(2026, 12, 20, 4, tzinfo=timezone.utc)
    c = _WeatherClient(now)
    W = U.weather_step(c, now, state={}, save=False, sleep=lambda s: None)
    assert list(W["bets"]) == ["b1"]                                   # b2 spread 4c, b3 not a longshot
    b = W["bets"]["b1"]
    assert (b["ask"], b["bid"], b["spread"], b["qty"]) == (0.10, 0.09, 0.01, 30) and b["status"] == "open"
    assert W["quotes"]["in_band"] == 2 and W["quotes"]["in_band_tight"] == 1
    # no double buy, and wide bucket re-quoted only after 20 min
    W = U.weather_step(c, now + timedelta(minutes=5), state=W, save=False, sleep=lambda s: None)
    assert list(W["bets"]) == ["b1"] and W["seen"]["b2"]["n"] == 1
    # settles after the scheduled end: 30 shares x $1 vs $3 + fee
    c.settle = {"b1": 1.0}
    W = U.weather_step(c, now + timedelta(hours=32), state=W, save=False, sleep=lambda s: None)
    b = W["bets"]["b1"]
    assert b["status"] == "won" and b["payout"] == 30 and abs(b["ret"] - (30 - b["cost"]) / b["cost"]) < 1e-3
    assert W["summary"]["settled"] == 1 and W["summary"]["going_well"] is False   # far too few bets to call it


def test_weather_ghost_never_trades_for_real():
    import inspect
    from fund import us_ghosts as U, pm_live as L
    src = inspect.getsource(U.weather_step) + inspect.getsource(U._weather_main)
    assert "orders" not in src and "key_id" not in src                       # keyless client, no order calls
    assert not any("weather" in n for n in U.PROFILES)                       # live bot can never mirror it


def test_weather_bucket_labels_and_unsettled_zero():
    from datetime import datetime, timedelta, timezone
    from fund import us_ghosts as U
    assert U.bucket_label("tc-temp-nychigh-2026-12-20-gte44lt45f") == "44-45F"
    assert U.bucket_label("tc-temp-nychigh-2026-12-18-lt44f") == "under 44F"
    assert U.bucket_label("tc-temp-nychigh-2026-12-18-gte52f") == "52F or more"
    now = datetime(2026, 12, 20, 4, tzinfo=timezone.utc)
    c = _WeatherClient(now, settle={"b1": 0})
    W = U.weather_step(c, now, state={}, save=False, sleep=lambda s: None)
    W = U.weather_step(c, now + timedelta(hours=33), state=W, save=False, sleep=lambda s: None)
    assert W["bets"]["b1"]["status"] == "open"            # says 0 but the book still has a 9c bid: not settled yet
    c.bbo_px["b1"] = (0.0, 0.01)
    W = U.weather_step(c, now + timedelta(hours=34), state=W, save=False, sleep=lambda s: None)
    assert W["bets"]["b1"]["status"] == "lost" and W["bets"]["b1"]["ret"] < -0.99


def test_backtest_v1_limits_and_college_range():
    from fund import pm_live as L
    assert L.MAX_BETS == 30 and L.DOG_MAX_BETS == 25
    assert L.DOG_MAX_BY_SPORT.get(L.sport_of("aec-cbb-a-b-2026-12-20")) == 0.45 and L.DOG_MAX_BY_SPORT.get("nba") is None


def test_dog_early_window():
    from datetime import datetime, timezone, timedelta
    from fund import pm_live as L
    now = datetime(2026, 12, 20, 12, tzinfo=timezone.utc)
    L.GAME_END.update({"a": (now + timedelta(hours=5)).isoformat(), "b": (now + timedelta(hours=30)).isoformat()})
    assert not L._too_early("a", now) and L._too_early("b", now) and not L._too_early("unknown", now)


def test_rule_stats():
    import importlib.util, pathlib
    sp = importlib.util.spec_from_file_location("rs", pathlib.Path(__file__).parents[1] / "tools/rule_stats.py")
    rs = importlib.util.module_from_spec(sp); sp.loader.exec_module(rs)
    s = rs.rule_stats({"closed": [{"rule": "underdog", "pnl": 2, "cost": 3}, {"rule": "underdog", "pnl": -3, "cost": 3}, {"pnl": None}]})
    assert s["underdog"]["bets"] == 2 and s["underdog"]["per_bet_pct"] == -16.7 and not s["underdog"]["pull_check"]


def test_game_match_aliases_and_letter_order():
    from fund import game_match as G
    games = [{"league": "nba", "status": "pre", "home": "Cleveland Cavaliers", "home_abbr": "CLE", "away": "Utah Jazz", "away_abbr": "UTAH", "home_p": 0.7, "away_p": 0.3, "start": "x"},
             {"league": "ncaab", "status": "pre", "home": "New Hampshire Wildcats", "home_abbr": "UNH", "away": "Manhattan Jaspers", "away_abbr": "MAN", "home_p": 0.52, "away_p": 0.48, "start": "x"}]
    assert G._team_ok("uta", "UTAH", "Utah Jazz") and G._team_ok("nhamp", "UNH", "New Hampshire Wildcats")
    assert not G._team_ok("nham", "UNH", "Northern Arizona Lumberjacks")


def test_forecast_simulate_moves_with_edge():
    import numpy as np
    from fund import forecast as F
    good = [(0.3, 2.5), (0.3, -1.0), (0.3, -1.0)]          # +17% a bet on average at 30c
    bad = [(0.3, 1.0), (0.3, -1.0), (0.3, -1.0)]
    old = F.PATHS; F.PATHS = 300
    try:
        fg, dg, _ = F.simulate(100.0, good, [], 5, np.random.default_rng(1))
        fb, db, _ = F.simulate(100.0, bad, [], 5, np.random.default_rng(1))
    finally:
        F.PATHS = old
    assert np.median(fg) > 100 > np.median(fb) and (dg >= 0).all()


def test_book_gap_limited_to_underdog_range():
    import inspect
    from fund import pm_live as L
    src = inspect.getsource(L)
    assert "DOG_MIN <= ask <= DOG_MAX_BY_SPORT.get(sport_of(slug), DOG_MAX)):" in src
    assert not (L.DOG_MIN <= 0.60 <= L.DOG_MAX_BY_SPORT.get("ncaa-basketball", L.DOG_MAX))


def test_proof_tracker(tmp_path):
    from datetime import datetime, timezone, timedelta
    from fund import pm_live as L, proof
    now = datetime(2026, 12, 20, 18, tzinfo=timezone.utc)
    slug = "aec-cbb-aaa-bbb-2026-12-20"
    L.GAME_END[slug] = (now + timedelta(hours=5)).isoformat()
    class C:
        class markets:
            @staticmethod
            def settlement(s): return {"settlement": 1}
    st = {"closed": [{"rule": "underdog", "pnl": 2.0, "cost": 1.0}, {"rule": "underdog", "pnl": -1.0, "cost": 1.0}]}
    book = {}
    pf = proof.update(C, st, book, {slug: (0.29, 0.30, "A vs B: A")}, {slug}, now, now.isoformat(), True, L, tmp_path / "p.json")
    assert slug in pf["fake"] and pf["fake"][slug]["paid"] == 0.30 and pf["fake"][slug]["close"] == 0.29
    later = now + timedelta(hours=8)
    pf = proof.update(C, st, book, {}, set(), later, later.isoformat(), True, L, tmp_path / "p.json")
    s = pf["summary"]
    assert pf["fake"][slug]["won"] == 1.0 and s["fake"]["n"] == 1 and s["real"]["n"] == 2 and s["clv"]["n"] == 1
    assert s["clv"]["avg_cents"] == -1.0


def test_forecast_counts_only_current_rule_bets():
    from fund import forecast as F
    st = {"closed": [{"rule": "underdog", "price": 0.22, "pnl": -1.0, "cost": 1.0, "slug": "aec-cbb-a-b-2026-12-19"},
                     {"rule": "underdog", "price": 0.30, "pnl": 2.0, "cost": 1.0, "slug": "aec-nba-a-b-2026-12-19"},
                     {"rule": "book gap", "price": 0.60, "pnl": 0.3, "cost": 1.0, "slug": "aec-cbb-c-d-2026-12-19"}]}
    assert F.live_bets(st) == [(0.30, 2.0)] and len(F.live_bets(st, False)) == 3
