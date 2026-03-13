"""HTML section renderers and CSS for the DeFi ecosystem report. Used by generate script."""

REPORT_CSS = """
:root{--bg:#0a0a0f;--card:#12121a;--border:#1e1e2e;--green:#00d4a0;--red:#ff4d6d;
--orange:#ff8c42;--blue:#4d9eff;--text:#e8e8f0;--muted:#8888a8;--purple:#9d4eff;--teal:#00b4d4}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--bg);color:var(--text);font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;padding:24px 16px}
.report{max-width:900px;margin:0 auto}
.report-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:32px;padding-bottom:16px;border-bottom:1px solid var(--border)}
.chain-badge{background:var(--blue);color:#fff;padding:4px 12px;border-radius:4px;font-weight:700;font-size:18px;margin-right:10px}
.report-label{color:var(--muted);font-size:14px}
.gen-time{color:var(--muted);font-size:12px}
h2{font-size:16px;font-weight:600;margin-bottom:16px;color:var(--text)}
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:32px}
.card{background:var(--card);border:1px solid var(--border);border-radius:8px;padding:16px}
.card-label{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.05em;margin-bottom:8px}
.card-value{font-size:22px;font-weight:700;margin-bottom:4px}
.card-sub{font-size:12px;color:var(--muted)}
.positive{color:var(--green)}.negative{color:var(--red)}.neutral{color:var(--text)}
section{background:var(--card);border:1px solid var(--border);border-radius:8px;padding:20px;margin-bottom:20px}
.chart-wrap{position:relative;margin-top:8px}
.tvl-chart{width:100%;height:auto;display:block}
.grid-line{stroke:var(--border);stroke-width:1}
.chart-area{fill:rgba(77,158,255,.1)}
.chart-line{fill:none;stroke:var(--blue);stroke-width:2}
.chart-dot{fill:var(--muted)}.chart-dot-end{fill:var(--green)}
.y-labels{display:flex;flex-direction:column;justify-content:space-between;position:absolute;right:0;top:0;bottom:0;font-size:11px;color:var(--muted);text-align:right;padding:4px 0}
table{width:100%;border-collapse:collapse;font-size:13px}
th{text-align:left;padding:8px 10px;color:var(--muted);font-weight:500;border-bottom:1px solid var(--border)}
td{padding:8px 10px;border-bottom:1px solid #16161f}
.rank{color:var(--muted);width:32px}.tvl-val{font-weight:600}
.bar-wrap{display:flex;align-items:center;gap:8px}
.bar-bg{background:#1e1e2e;border-radius:3px;height:6px;flex:1;max-width:120px}
.bar-fill{background:var(--blue);height:6px;border-radius:3px}
.cat{padding:2px 8px;border-radius:3px;font-size:11px;font-weight:600}
.cat-DEX{background:rgba(77,158,255,.2);color:var(--blue)}
.cat-Lending{background:rgba(157,78,255,.2);color:var(--purple)}
.cat-Bridge{background:rgba(255,140,66,.2);color:var(--orange)}
.cat-Yield{background:rgba(0,212,160,.2);color:var(--green)}
.cat-Staking{background:rgba(0,180,212,.2);color:var(--teal)}
.cat-Derivatives{background:rgba(255,77,109,.2);color:var(--red)}
.cat-Other{background:#1e1e2e;color:var(--muted)}
.warning{background:rgba(255,77,109,.1);border:1px solid rgba(255,77,109,.3);border-radius:6px;padding:10px 14px;margin-top:14px;font-size:13px;color:var(--red)}
.dex-cards{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-bottom:16px}
.signals{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.signal{background:rgba(77,158,255,.1);border:1px solid rgba(77,158,255,.3);color:var(--blue);padding:4px 12px;border-radius:20px;font-size:12px}
.narrative{font-size:14px;line-height:1.7;color:var(--text)}
footer{margin-top:24px;padding:16px;text-align:center;font-size:12px;color:var(--muted);border-top:1px solid var(--border)}
footer a{color:var(--blue);text-decoration:none}
@media(max-width:600px){.cards,.dex-cards{grid-template-columns:repeat(2,1fr)}}
"""


def _pct_class(pct):
    if pct is None: return "neutral"
    if pct > 2: return "positive"
    if pct < -2: return "negative"
    return "neutral"


def _pct_str(pct):
    if pct is None: return "N/A"
    sign = "+" if pct > 0 else ""
    return f"{sign}{pct:.2f}%"


def render_header(d):
    chain = d["chain"]
    ts = d["generated_at"][:10]
    return f"""<header class="report-header">
  <div><span class="chain-badge">{chain}</span><span class="report-label">DeFi Ecosystem Report</span></div>
  <time class="gen-time">Generated: {d["generated_at"]} UTC</time>
</header>"""


def render_overview_cards(d):
    tvl = d["tvl"]
    proto = d["protocols"]
    c7 = _pct_class(tvl["change_7d_pct"])
    c30 = _pct_class(tvl["change_30d_pct"])
    return f"""<section><h2>Chain Overview</h2><div class="cards">
  <div class="card"><div class="card-label">Total Value Locked</div>
    <div class="card-value">{tvl["current_formatted"]}</div>
    <div class="card-sub">Rank #{tvl["global_rank"]} globally</div></div>
  <div class="card"><div class="card-label">7-Day Change</div>
    <div class="card-value {c7}">{_pct_str(tvl["change_7d_pct"])}</div>
    <div class="card-sub">{tvl["trend_signal"]}</div></div>
  <div class="card"><div class="card-label">30-Day Change</div>
    <div class="card-value {c30}">{_pct_str(tvl["change_30d_pct"])}</div></div>
  <div class="card"><div class="card-label">Active Protocols</div>
    <div class="card-value">{proto["total_count"]}</div>
    <div class="card-sub">{proto["diversification_signal"][:25]}...</div></div>
</div></section>"""


def render_protocols_table(d):
    rows = ""
    for i, p in enumerate(d["protocols"]["top_10"], 1):
        dom = min(p["dominance_pct"], 100)
        rows += f"""<tr><td class="rank">{i}</td><td><strong>{p["name"]}</strong></td>
  <td class="tvl-val">{p["tvl_formatted"]}</td>
  <td><div class="bar-wrap"><div class="bar-bg"><div class="bar-fill" style="width:{dom}%"></div></div><span>{p["dominance_pct"]}%</span></div></td>
  <td><span class="cat cat-{p["category"]}">{p["category"]}</span></td></tr>"""
    warn = ""
    if d["protocols"]["top_protocol_dominance_pct"] > 50:
        top = d["protocols"]["top_10"][0]["name"] if d["protocols"]["top_10"] else "Top protocol"
        warn = f'<div class="warning">⚠ {top} controls {d["protocols"]["top_protocol_dominance_pct"]}% of chain TVL — {d["protocols"]["concentration_signal"]}</div>'
    return f"""<section><h2>Top Protocols by TVL</h2>
<table><thead><tr><th>#</th><th>Protocol</th><th>TVL</th><th>Chain Share</th><th>Category</th></tr></thead>
<tbody>{rows}</tbody></table>{warn}</section>"""


def render_dex_section(d):
    dex = d["dex"]
    ratio = f'{dex["volume_tvl_ratio"]:.2%}' if dex["volume_tvl_ratio"] else "N/A"
    rows = ""
    for p in dex["top_5_dexes"]:
        dom = min(p["dominance_pct"], 100)
        rows += f"""<tr><td><strong>{p["name"]}</strong></td><td>{p["volume_24h_formatted"]}</td>
  <td><div class="bar-wrap"><div class="bar-bg"><div class="bar-fill" style="width:{dom}%"></div></div><span>{p["dominance_pct"]}%</span></div></td></tr>"""
    if not rows:
        rows = '<tr><td colspan="3" style="color:var(--muted);text-align:center">No DEX activity tracked for this chain</td></tr>'
    return f"""<section><h2>DEX Trading Activity</h2><div class="dex-cards">
  <div class="card"><div class="card-label">24h Volume</div><div class="card-value">{dex["volume_24h_formatted"]}</div></div>
  <div class="card"><div class="card-label">7d Volume</div><div class="card-value">{dex["volume_7d_formatted"]}</div></div>
  <div class="card"><div class="card-label">Vol/TVL Ratio</div><div class="card-value">{ratio}</div>
    <div class="card-sub">{dex["activity_signal"][:22]}...</div></div>
  <div class="card"><div class="card-label">Active DEXs</div><div class="card-value">{dex["active_dex_count"]}</div></div>
</div>
<table><thead><tr><th>DEX</th><th>24h Volume</th><th>Dominance</th></tr></thead>
<tbody>{rows}</tbody></table></section>"""


def render_summary_section(d):
    chain = d["chain"]
    tvl = d["tvl"]
    proto = d["protocols"]
    dex = d["dex"]

    # Generate objective narrative from data (no LLM needed)
    top_name = proto["top_10"][0]["name"] if proto["top_10"] else "N/A"
    top_cat = proto["top_10"][0]["category"] if proto["top_10"] else "N/A"
    narrative = (
        f"{chain} DeFi ecosystem has {tvl['current_formatted']} TVL "
        f"(global rank #{tvl['global_rank']}). "
        f"7-day trend: {tvl['trend_signal'].lower()} ({_pct_str(tvl['change_7d_pct'])}). "
        f"Largest protocol: {top_name} ({top_cat}), "
        f"{proto['top_protocol_dominance_pct']}% chain dominance. "
        f"{proto['concentration_signal']}. "
        f"DEX 24h volume: {dex['volume_24h_formatted']}. "
        f"{dex['activity_signal']}."
    )
    signals_html = "".join(f'<span class="signal">{s}</span>' for s in d["health_signals"])
    return f"""<section><h2>Ecosystem Summary</h2>
<div class="narrative">{narrative}</div>
<div class="signals">{signals_html}</div>
</section>"""


def render_footer(d):
    return f"""<footer>
  Data sourced from <a href="https://defillama.com">DeFi Llama</a>.
  Last updated: {d["generated_at"]}.
  For informational purposes only. Not financial advice. Data may be delayed up to 30 minutes.
</footer>"""
