#!/usr/bin/env python3
"""Generate self-contained HTML forensic report from wallet analysis JSON."""
import argparse
import json
import os
import sys
from datetime import datetime, timezone


def load_analysis(filepath):
    """Load analysis JSON from analyze step."""
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: File not found: {filepath}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in {filepath}", file=sys.stderr)
        sys.exit(1)


def safe(data, *keys, default="Data unavailable"):
    """Safely navigate nested dict keys with fallback."""
    val = data
    for k in keys:
        if isinstance(val, dict):
            val = val.get(k, None)
        else:
            return default
        if val is None:
            return default
    return val


def fmt_eth(val):
    """Format ETH value."""
    try:
        return f"{float(val):,.4f}"
    except (ValueError, TypeError):
        return "0.0000"


def truncate_addr(addr):
    """Truncate address to 0x1234...5678 format."""
    if len(addr) >= 10:
        return f"{addr[:6]}...{addr[-4:]}"
    return addr


def render_overview(data):
    """Section 1: Wallet Overview."""
    addr = data.get("address", "")
    balance = fmt_eth(data.get("balance_eth", 0))
    age = safe(data, "wallet_age", "days", default=0)
    tx_count = data.get("tx_count", 0)
    risk = data.get("risk_score", {})
    score = risk.get("score", 0)
    tier = risk.get("tier", "Unknown")
    color = risk.get("color", "#888899")
    notes = risk.get("notes", [])
    note_text = f' <span class="muted">({", ".join(notes)})</span>' if notes else ""
    age_cls = ' class="danger"' if isinstance(age, int) and age < 30 else ""
    score_display = f"{score}/100" if isinstance(score, int) else str(score)
    bar_width = score if isinstance(score, int) else 0

    return f"""<section class="card overview">
<h2>Wallet Overview</h2>
<div class="addr-row"><code id="addr">{addr}</code>
<button onclick="navigator.clipboard.writeText('{addr}')">Copy</button>
<span class="muted">Ethereum Mainnet</span></div>
<div class="stats">
<div><span class="label">ETH Balance</span><span class="value">{balance} ETH</span></div>
<div><span class="label">Wallet Age</span><span{age_cls}>{age} days</span></div>
<div><span class="label">Total Txs</span><span>{tx_count:,}</span></div>
</div>
<div class="risk-bar-wrap"><span class="label">Risk Score</span>
<div class="risk-bar"><div class="risk-fill" style="width:{bar_width}%;background:{color}"></div></div>
<span style="color:{color}">{score_display} {tier}{note_text}</span></div>
</section>"""


def render_timeline(data):
    """Section 2: Transaction Timeline."""
    monthly = data.get("monthly_activity", [])
    if not monthly:
        return '<section class="card"><h2>Transaction Timeline</h2><p class="muted">No transactions found — this wallet has no on-chain activity.</p></section>'

    max_count = max((m["tx_count"] for m in monthly), default=1)
    bars = ""
    for m in monthly[-24:]:  # last 24 months
        h = int((m["tx_count"] / max(max_count, 1)) * 100)
        label = m["month"][-5:]  # "YY-MM"
        bars += f'<div class="bar-col"><div class="bar" style="height:{h}px" title="{m["month"]}: {m["tx_count"]} txs"></div><span>{label}</span></div>'

    # Recent 20 transactions from raw data — use monthly as proxy
    return f"""<section class="card"><h2>Transaction Timeline</h2>
<p class="muted">Monthly activity (last 24 months)</p>
<div class="bar-chart">{bars}</div></section>"""


def render_counterparties(data):
    """Section 3: Top Counterparties."""
    peers = safe(data, "fund_flow", "top_counterparties", default=[])
    if not peers:
        return '<section class="card"><h2>Top Counterparties</h2><p class="muted">No transactions found — no counterparty data available.</p></section>'

    rows = ""
    for p in peers:
        addr = p.get("address", "")
        label = p.get("label", "Unknown")
        is_tc = "Tornado" in label
        row_cls = ' class="danger-row"' if is_tc else ""
        warn = " &#9888;" if is_tc else ""
        link = f'https://etherscan.io/address/{addr}'
        rows += f"""<tr{row_cls}><td><a href="{link}" target="_blank">{truncate_addr(addr)}</a></td>
<td>{label}{warn}</td><td>{fmt_eth(p.get('eth_in', 0))}</td>
<td>{fmt_eth(p.get('eth_out', 0))}</td><td>{p.get('tx_count', 0)}</td></tr>"""

    flow = data.get("fund_flow", {})
    return f"""<section class="card"><h2>Top Counterparties &amp; Fund Flow</h2>
<div class="stats" style="margin-bottom:12px">
<div><span class="label">Total ETH In</span><span class="value">{fmt_eth(flow.get('total_eth_in', 0))}</span></div>
<div><span class="label">Total ETH Out</span><span class="value">{fmt_eth(flow.get('total_eth_out', 0))}</span></div>
<div><span class="label">Net Position</span><span class="value">{fmt_eth(flow.get('net_position', 0))}</span></div>
</div>
<table><thead><tr><th>Address</th><th>Label</th><th>ETH In</th><th>ETH Out</th><th>Txs</th></tr></thead>
<tbody>{rows}</tbody></table></section>"""


def render_holdings(data):
    """Section 4: Token Holdings."""
    tp = data.get("token_profile", {})
    holdings = tp.get("holdings", [])
    diversity = tp.get("diversity_score", 0)

    if not holdings:
        return f'<section class="card"><h2>Token Holdings</h2><p>Diversity Score: {diversity}/100</p><p class="muted">No tokens held</p></section>'

    cards = ""
    for t in holdings[:20]:
        contract_short = truncate_addr(t.get("contract", ""))
        cards += f"""<div class="token-card"><div class="token-symbol">{t.get('symbol', '???')}</div>
<div>Name: {t.get('name', 'Unknown')}</div>
<div>Balance: {t['balance']:,.6f}</div>
<div class="muted">Contract: {contract_short}</div></div>"""

    return f"""<section class="card"><h2>Token Holdings</h2>
<p>Diversity Score: {diversity}/100 | Unique tokens: {tp.get('unique_tokens', 0)}</p>
<div class="token-grid">{cards}</div></section>"""


def render_risk(data):
    """Section 5: Risk Assessment."""
    flags = data.get("red_flags", [])
    risk = data.get("risk_score", {})
    score = risk.get("score", 0)
    tier = risk.get("tier", "Unknown")
    c_count = risk.get("critical_count", 0)
    w_count = risk.get("warning_count", 0)

    flag_items = ""
    if flags:
        for f in flags:
            sev = f.get("severity", "")
            icon = "&#128308;" if sev == "critical" else "&#128992;"
            label = "CRITICAL" if sev == "critical" else "WARNING"
            flag_items += f'<div class="flag-item {sev}"><span>{icon} {label}</span> {f.get("flag", "")}</div>'
    else:
        flag_items = '<div class="flag-item clear"><span>&#9989; CLEAR</span> No red flags detected</div>'

    # Checks that passed (no flag)
    all_checks = [
        "Tornado Cash interaction", "Wash trading pattern",
        "Fresh wallet + large balance", "High outflow ratio",
        "Single counterparty dominance", "Rapid address cycling",
    ]
    flagged_names = [f.get("flag", "") for f in flags]
    for check in all_checks:
        if not any(check.lower()[:15] in fn.lower() for fn in flagged_names):
            flag_items += f'<div class="flag-item clear"><span>&#9989; CLEAR</span> No {check.lower()} detected</div>'

    return f"""<section class="card"><h2>Risk Assessment</h2>
<div class="risk-layout"><div class="risk-flags"><h3>Red Flags Found</h3>{flag_items}</div>
<div class="risk-breakdown"><h3>Score Breakdown</h3>
<pre>Base Score:        100
Critical flags:    -{c_count * 25}  (x{c_count})
Warning flags:     -{w_count * 10}  (x{w_count})
---------------------
Final Score:       {score}  {tier}</pre></div></div></section>"""


def build_html(data):
    """Build complete self-contained HTML report."""
    addr = data.get("address", "unknown")
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    sections = [
        render_overview(data),
        render_timeline(data),
        render_counterparties(data),
        render_holdings(data),
        render_risk(data),
    ]

    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Wallet Forensics: {truncate_addr(addr)}</title>
<style>
:root{{--bg:#0f0f23;--surface:#1a1a35;--accent:#00ff41;--warn:#ffaa00;--danger:#ff4444;--text:#e0e0e0;--muted:#888899;--border:#2a2a4a}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:var(--bg);color:var(--text);font-family:'Courier New',monospace;padding:20px;max-width:1100px;margin:0 auto}}
h1{{color:var(--accent);font-size:1.4em;margin-bottom:20px;border-bottom:1px solid var(--border);padding-bottom:10px}}
h2{{color:var(--accent);font-size:1.1em;margin-bottom:12px}}
h3{{color:var(--text);font-size:0.95em;margin-bottom:8px}}
.card{{background:var(--surface);border:1px solid var(--border);border-radius:8px;padding:16px;margin-bottom:16px}}
.muted{{color:var(--muted);font-size:0.85em}}
.danger{{color:var(--danger)}}
.addr-row{{display:flex;align-items:center;gap:10px;margin-bottom:12px;flex-wrap:wrap}}
.addr-row code{{color:var(--accent);font-size:0.95em;word-break:break-all}}
.addr-row button{{background:var(--border);color:var(--text);border:none;padding:4px 10px;border-radius:4px;cursor:pointer;font-family:inherit;font-size:0.8em}}
.addr-row button:hover{{background:var(--accent);color:var(--bg)}}
.stats{{display:flex;gap:24px;flex-wrap:wrap}}
.stats div{{display:flex;flex-direction:column;gap:2px}}
.stats .label{{color:var(--muted);font-size:0.8em;text-transform:uppercase}}
.stats .value{{font-size:1.1em}}
.risk-bar-wrap{{margin-top:12px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}}
.risk-bar{{width:200px;height:12px;background:var(--border);border-radius:6px;overflow:hidden}}
.risk-fill{{height:100%;border-radius:6px;transition:width 0.3s}}
.bar-chart{{display:flex;align-items:flex-end;gap:3px;height:120px;padding:10px 0;overflow-x:auto}}
.bar-col{{display:flex;flex-direction:column;align-items:center;min-width:20px}}
.bar-col .bar{{width:16px;background:var(--accent);border-radius:2px 2px 0 0;min-height:2px}}
.bar-col span{{font-size:0.55em;color:var(--muted);margin-top:4px;writing-mode:vertical-rl;transform:rotate(180deg);height:40px}}
table{{width:100%;border-collapse:collapse;font-size:0.85em}}
th{{text-align:left;color:var(--muted);border-bottom:1px solid var(--border);padding:6px 8px;text-transform:uppercase;font-size:0.8em}}
td{{padding:6px 8px;border-bottom:1px solid var(--border)}}
tr:hover{{background:rgba(0,255,65,0.05)}}
.danger-row{{background:rgba(255,68,68,0.15)!important}}
a{{color:var(--accent);text-decoration:none}}
a:hover{{text-decoration:underline}}
.token-grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}}
.token-card{{background:var(--bg);border:1px solid var(--border);border-radius:6px;padding:10px;font-size:0.85em}}
.token-symbol{{color:var(--accent);font-weight:bold;font-size:1em;margin-bottom:4px}}
.risk-layout{{display:flex;gap:16px}}
.risk-flags{{flex:0.6}}.risk-breakdown{{flex:0.4}}
.risk-breakdown pre{{background:var(--bg);padding:12px;border-radius:6px;font-size:0.85em;line-height:1.6}}
.flag-item{{padding:6px 0;font-size:0.9em;border-bottom:1px solid var(--border)}}
.flag-item.critical span{{color:var(--danger);font-weight:bold}}
.flag-item.warning span{{color:var(--warn);font-weight:bold}}
.flag-item.clear span{{color:var(--accent)}}
footer{{text-align:center;color:var(--muted);font-size:0.8em;margin-top:24px;padding:12px;border-top:1px solid var(--border)}}
@media(max-width:768px){{.stats,.risk-layout{{flex-direction:column}}.token-grid{{grid-template-columns:1fr}}.risk-flags,.risk-breakdown{{flex:1}}}}
</style></head><body>
<h1>&#128270; Wallet Forensics Report</h1>
{''.join(sections)}
<footer>Generated by Zara Kim &bull; {now}</footer>
</body></html>"""


def main():
    parser = argparse.ArgumentParser(
        description="Generate HTML forensic report from wallet analysis JSON."
    )
    parser.add_argument("input", help="Path to analysis JSON from analyze step")
    parser.add_argument("--output", default="output/", help="Output directory")
    args = parser.parse_args()

    data = load_analysis(args.input)
    address = data.get("address", "unknown")
    addr_short = address[:8] if len(address) >= 8 else address

    html = build_html(data)

    os.makedirs(args.output, exist_ok=True)
    output_path = os.path.join(args.output, f"wallet_{addr_short}_report.html")
    with open(output_path, "w") as f:
        f.write(html)

    print(f"Report generated: {output_path}")
    print(f"  Address: {address}")
    print(f"  Risk: {safe(data, 'risk_score', 'score', default='?')}/100 — {safe(data, 'risk_score', 'tier', default='?')}")


if __name__ == "__main__":
    main()
