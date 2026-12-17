"""Builds a self-contained dashboard/index.html from the state files."""
import json
from pathlib import Path
from . import config as C

ROOT = Path(__file__).resolve().parent.parent


def build() -> Path:
    def load(n, d):
        from .run import STATE
        p = STATE / n
        return json.loads(p.read_text()) if p.exists() else d
    data = {"equity": load("equity.json", []), "journal": load("journal.json", [])[-60:],
            "halt": load("halt.json", {"halted": False}), "floor": C.EQUITY_FLOOR,
            "start": float(__import__("os").environ.get("START_EQUITY", "100"))}
    from .run import ACCOUNT
    live = ACCOUNT == "live"
    out = ROOT / "dashboard" / ("index.html" if live else f"{ACCOUNT}.html")
    out.parent.mkdir(exist_ok=True)
    out.write_text(TEMPLATE.replace("__DATA__", json.dumps(data)))
    (ROOT / ("STATUS.md" if live else f"STATUS-{ACCOUNT}.md")).write_text(status_md(data))
    return out


def status_md(d) -> str:
    j, eq, h = d["journal"], d["equity"], d["halt"]
    last = eq[-1]["equity"] if eq else d["start"]
    pnl = last - d["start"]
    mode = j[-1]["mode"] if j else "paper"
    lines = ["# Claude Fund status" + (" (real money)" if mode == "LIVE" else " (paper)"), ""]
    lines.append(f"**HALTED** since {h['since']}: {h['reason']}" if h.get("halted")
                 else f"Running. Kill switch at ${d['floor']:.2f}.")
    lines += ["", f"| Account value | Profit / loss | Distance to stop | Mode |", "|---|---|---|---|",
              f"| ${last:.2f} | {'+' if pnl >= 0 else '-'}${abs(pnl):.2f} ({pnl / d['start']:+.1%}) | ${last - d['floor']:.2f} | {(j[-1]['mode'] if j else 'paper')} |", ""]
    lt = next((e for e in reversed(j) if e.get("targets")), None)
    if lt:
        lines += ["## Holdings target", "", "| Asset | Target | Why |", "|---|---|---|"]
        lines += [f"| {s} | {lt['targets'].get(s, 0):.0%} | {r} |" for s, r in lt["reasons"].items()]
        lines.append("")
    lines += ["## Recent runs", "", "| When (UTC) | Value | What happened | Orders |", "|---|---|---|---|"]
    for e in reversed(j[-20:]):
        orders = "<br>".join(f"{o['side']} {o['symbol']} ${o['usd']:.2f}" for o in e.get("orders", [])) or "-"
        lines.append(f"| {e['t'][:16].replace('T', ' ')} | ${e['equity']:.2f} | {e.get('note', '')} | {orders} |")
    return "\n".join(lines) + "\n"


TEMPLATE = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Claude Fund</title>
<style>
.viz-root{color-scheme:light;--surface-1:#fff;--surface-2:#f6f6f4;--text-primary:#191919;--text-secondary:#666;--grid:#e6e6e6;--series-1:#257de0;--critical:#d03b3b;--good:#008a17}
@media (prefers-color-scheme:dark){.viz-root{color-scheme:dark;--surface-1:#191919;--surface-2:#222;--text-primary:#efefef;--text-secondary:#9c9c9c;--grid:#333;--series-1:#338ced;--critical:#ef5b5b;--good:#0aac23}}
body{margin:0}.viz-root{font:14px/1.45 system-ui,sans-serif;background:var(--surface-1);color:var(--text-primary);min-height:100vh;padding:24px;box-sizing:border-box}
.wrap{max-width:960px;margin:auto}h1{font-size:20px;margin:0 0 4px}.sub{color:var(--text-secondary);margin-bottom:20px}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-bottom:20px}
.tile{background:var(--surface-2);border-radius:10px;padding:14px}.tile .k{color:var(--text-secondary);font-size:12px}.tile .v{font-size:26px;font-weight:600}
.banner{border-radius:10px;padding:12px 14px;margin-bottom:16px;font-weight:600}.banner.bad{border:2px solid var(--critical)}.banner.ok{border:2px solid var(--good)}
.card{background:var(--surface-2);border-radius:10px;padding:14px;margin-bottom:20px;position:relative}
svg text{fill:var(--text-secondary);font-size:11px}table{width:100%;border-collapse:collapse;font-size:13px}
th,td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--grid);vertical-align:top}th{color:var(--text-secondary);font-weight:500}
#tip{position:absolute;pointer-events:none;background:var(--surface-1);border:1px solid var(--grid);border-radius:6px;padding:4px 8px;font-size:12px;display:none}
</style></head><body><div class="viz-root"><div class="wrap">
<h1>Claude Fund</h1><div class="sub" id="sub"></div><div id="banner"></div>
<div class="tiles" id="tiles"></div>
<div class="card"><b>Account value</b><div id="chart"></div><div id="tip"></div></div>
<div class="card"><b>Current targets and reasons</b><table id="targets"></table></div>
<div class="card"><b>Run journal (newest first)</b><table id="journal"></table></div>
</div></div>
<script>
const D=__DATA__, $=id=>document.getElementById(id), usd=v=>'$'+Number(v).toFixed(2);
const eq=D.equity, last=eq.length?eq[eq.length-1].equity:D.start, j=D.journal, lj=j[j.length-1]||{};
$('sub').textContent=`Mode: ${lj.mode||'paper'} · last run ${lj.t||'never'} · auto-stops at ${usd(D.floor)}`;
$('banner').innerHTML=D.halt.halted?`<div class="banner bad">⛔ HALTED since ${D.halt.since}: ${D.halt.reason}. All positions were sold. Trading stays off until a person clears it.</div>`
 :`<div class="banner ok">✅ Running. Kill switch armed at ${usd(D.floor)}.</div>`;
const pnl=last-D.start;
$('tiles').innerHTML=[['Account value',usd(last)],['Profit / loss',(pnl>=0?'+':'−')+usd(Math.abs(pnl))+` (${(pnl/D.start*100).toFixed(1)}%)`],
 ['Distance to stop',usd(last-D.floor)],['Trades placed',j.reduce((a,e)=>a+(e.orders||[]).length,0)]]
 .map(([k,v])=>`<div class="tile"><div class="k">${k}</div><div class="v">${v}</div></div>`).join('');
(function(){const W=900,H=240,P={l:48,r:12,t:10,b:24};if(eq.length<2){$('chart').innerHTML='<p class="sub">Chart appears after two runs.</p>';return}
 const ys=eq.map(e=>e.equity).concat([D.floor]),lo=Math.min(...ys)*0.98,hi=Math.max(...ys)*1.02;
 const x=i=>P.l+i*(W-P.l-P.r)/(eq.length-1),y=v=>P.t+(hi-v)*(H-P.t-P.b)/(hi-lo);
 let g='';for(let k=0;k<=4;k++){const v=lo+(hi-lo)*k/4;g+=`<line x1="${P.l}" x2="${W-P.r}" y1="${y(v)}" y2="${y(v)}" stroke="var(--grid)"/><text x="${P.l-6}" y="${y(v)+4}" text-anchor="end">${usd(v)}</text>`}
 g+=`<line x1="${P.l}" x2="${W-P.r}" y1="${y(D.floor)}" y2="${y(D.floor)}" stroke="var(--critical)" stroke-dasharray="4 4"/><text x="${W-P.r}" y="${y(D.floor)-4}" text-anchor="end">stop ${usd(D.floor)}</text>`;
 g+=`<text x="${P.l}" y="${H-6}">${eq[0].t.slice(0,10)}</text><text x="${W-P.r}" y="${H-6}" text-anchor="end">${eq[eq.length-1].t.slice(0,10)}</text>`;
 const path=eq.map((e,i)=>(i?'L':'M')+x(i)+' '+y(e.equity)).join('');
 $('chart').innerHTML=`<svg viewBox="0 0 ${W} ${H}" width="100%" role="img" aria-label="Account value over time">${g}<path d="${path}" fill="none" stroke="var(--series-1)" stroke-width="2"/><line id="xh" y1="${P.t}" y2="${H-P.b}" stroke="var(--text-secondary)" visibility="hidden"/><circle id="dot" r="4" fill="var(--series-1)" stroke="var(--surface-2)" stroke-width="2" visibility="hidden"/><rect x="${P.l}" y="0" width="${W-P.l-P.r}" height="${H}" fill="transparent" id="hit"/></svg>`;
 const svg=$('chart').firstChild,tip=$('tip');
 $('hit').onmousemove=ev=>{const r=svg.getBoundingClientRect(),px=(ev.clientX-r.left)*W/r.width,i=Math.max(0,Math.min(eq.length-1,Math.round((px-P.l)/(W-P.l-P.r)*(eq.length-1))));
  for(const id of['xh','dot'])$(id).setAttribute('visibility','visible');$('xh').setAttribute('x1',x(i));$('xh').setAttribute('x2',x(i));$('dot').setAttribute('cx',x(i));$('dot').setAttribute('cy',y(eq[i].equity));
  tip.style.display='block';tip.style.left=(x(i)*r.width/W+20)+'px';tip.style.top='40px';tip.textContent=`${eq[i].t.slice(0,16).replace('T',' ')} · ${usd(eq[i].equity)}`};
 $('hit').onmouseleave=()=>{tip.style.display='none';for(const id of['xh','dot'])$(id).setAttribute('visibility','hidden')};})();
const lt=[...j].reverse().find(e=>e.targets);
$('targets').innerHTML='<tr><th>Asset</th><th>Target</th><th>Why</th></tr>'+(lt?Object.entries(lt.reasons).map(([s,r])=>`<tr><td>${s}</td><td>${lt.targets[s]?(lt.targets[s]*100).toFixed(0)+'%':'—'}</td><td>${r}</td></tr>`).join(''):'<tr><td colspan=3>No signals yet.</td></tr>');
$('journal').innerHTML='<tr><th>When</th><th>Value</th><th>What happened</th><th>Orders</th></tr>'+[...j].reverse().map(e=>`<tr><td>${e.t.slice(0,16).replace('T',' ')}</td><td>${usd(e.equity)}</td><td>${e.note||''}</td><td>${(e.orders||[]).map(o=>`${o.side} ${o.symbol} ${usd(o.usd)}`).join('<br>')||'—'}</td></tr>`).join('');
</script></body></html>"""
