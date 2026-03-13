#!/usr/bin/env python3
"""Generate self-contained HTML dashboard from metrics JSON."""

import argparse
import json
import os
import sys
from datetime import datetime


def equity_to_svg_points(values, width=800, height=180, padding=10):
    """Convert equity curve values to SVG polyline points string."""
    if not values:
        return ""
    if len(values) == 1:
        x = width / 2
        y = height / 2
        return f"{x:.1f},{y:.1f}"

    min_v = min(values)
    max_v = max(values)
    v_range = max_v - min_v or 1

    points = []
    for i, v in enumerate(values):
        x = padding + (i / (len(values) - 1)) * (width - 2 * padding)
        y = padding + (1 - (v - min_v) / v_range) * (height - 2 * padding)
        points.append(f"{x:.1f},{y:.1f}")
    return " ".join(points)


def fmt_pnl(value):
    """Format PnL with sign and dollar: +$1,234.56"""
    if value >= 0:
        return f"+${value:,.2f}"
    return f"-${abs(value):,.2f}"


def fmt_pct(value):
    """Format percentage with sign: +12.34%"""
    if value >= 0:
        return f"+{value:.2f}%"
    return f"{value:.2f}%"


def css_class(value, threshold=0):
    """Return 'positive' or 'negative' CSS class based on threshold."""
    return "positive" if value > threshold else "negative" if value < threshold else ""


def build_summary_cards(m):
    """Generate HTML for 5 summary metric cards."""
    cards = [
        ("Total PnL", fmt_pnl(m["total_pnl"]), css_class(m["total_pnl"])),
        ("ROI", fmt_pct(m["roi_pct"]), css_class(m["roi_pct"])),
        ("Win Rate", f"{m['win_rate_pct']:.1f}%", css_class(m["win_rate_pct"], 50)),
        ("Sharpe Ratio", f"{m['sharpe_ratio']}", css_class(m["sharpe_ratio"], 1)),
        ("Max Drawdown", f"-{m['max_drawdown_pct']:.2f}%" if m["max_drawdown_pct"] > 0 else "0.00%", "negative" if m["max_drawdown_pct"] > 20 else "positive"),
    ]
    html = '<div class="cards-grid">\n'
    for label, value, cls in cards:
        html += f'  <div class="card">\n'
        html += f'    <span class="card-label">{label}</span>\n'
        html += f'    <span class="card-value {cls}">{value}</span>\n'
        html += f'  </div>\n'
    html += '</div>'
    return html


def build_equity_svg(m):
    """Generate SVG equity curve chart."""
    eq = m.get("equity_curve", {})
    dates = eq.get("dates", [])
    values = eq.get("values", [])

    if not values:
        return '<p style="color:var(--text-muted)">No equity data available</p>'

    points = equity_to_svg_points(values)
    date_start = dates[0] if dates else ""
    date_end = dates[-1] if dates else ""

    # Zero line position
    min_v = min(values)
    max_v = max(values)
    v_range = max_v - min_v or 1
    zero_y = 10 + (1 - (0 - min_v) / v_range) * 160
    zero_y = max(10, min(170, zero_y))

    return f'''<svg viewBox="0 0 800 200" preserveAspectRatio="xMidYMid meet"
     style="width:100%;background:var(--bg-secondary);border-radius:8px">
  <line x1="0" y1="{zero_y:.0f}" x2="800" y2="{zero_y:.0f}" stroke="#333" stroke-dasharray="4"/>
  <polyline points="{points}" fill="none" stroke="var(--accent)" stroke-width="2"/>
  <text x="10" y="195" fill="var(--text-muted)" font-size="10">{date_start}</text>
  <text x="720" y="195" fill="var(--text-muted)" font-size="10">{date_end}</text>
</svg>'''


def build_monthly_heatmap(m):
    """Generate monthly PnL heatmap table."""
    monthly = m.get("monthly_pnl", {})
    if not monthly:
        return '<p style="color:var(--text-muted)">No monthly data available</p>'

    # Group by year
    years = {}
    for key, val in monthly.items():
        year = key[:4]
        month = int(key[5:7])
        years.setdefault(year, {})[month] = val

    months_header = "".join(
        f"<th>{m}</th>"
        for m in ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                   "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    )

    rows = ""
    for year in sorted(years.keys()):
        cells = ""
        for mo in range(1, 13):
            if mo in years[year]:
                val = years[year][mo]
                cls = "positive" if val > 0 else "negative" if val < 0 else "empty"
                display = f"{val:+,.0f}"
                cells += f'<td class="cell {cls}" title="{fmt_pnl(val)}">{display}</td>'
            else:
                cells += '<td class="cell empty">&mdash;</td>'
        rows += f'<tr><td class="year-label">{year}</td>{cells}</tr>\n'

    return f'''<table class="heatmap">
  <thead><tr><th></th>{months_header}</tr></thead>
  <tbody>{rows}</tbody>
</table>'''


def build_trades_table(trades, title):
    """Generate HTML table for best/worst trades."""
    if not trades:
        return f'<p style="color:var(--text-muted)">No {title.lower()} available</p>'

    rows = ""
    for t in trades:
        pnl_cls = "positive" if t["pnl"] > 0 else "negative"
        roi_cls = "positive" if t["roi_pct"] > 0 else "negative"
        rows += f'''<tr>
  <td>{t["pair"]}</td><td>{t["entry"]}</td><td>{t["exit"]}</td>
  <td class="{pnl_cls}">{fmt_pnl(t["pnl"])}</td>
  <td class="{roi_cls}">{fmt_pct(t["roi_pct"])}</td>
  <td>{t["hold"]}</td>
</tr>\n'''

    return f'''<table class="trades-table">
  <thead><tr>
    <th>Pair</th><th>Entry</th><th>Exit</th>
    <th>PnL</th><th>ROI%</th><th>Hold</th>
  </tr></thead>
  <tbody>{rows}</tbody>
</table>'''


def build_html(metrics):
    """Assemble full HTML dashboard page."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    eq = metrics.get("equity_curve", {})
    dates = eq.get("dates", [])
    period = "N/A"
    if dates:
        start = datetime.strptime(dates[0], "%Y-%m-%d")
        end = datetime.strptime(dates[-1], "%Y-%m-%d")
        period = f"{start.strftime('%b %Y')} – {end.strftime('%b %Y')}"

    cards_html = build_summary_cards(metrics)
    equity_html = build_equity_svg(metrics)
    heatmap_html = build_monthly_heatmap(metrics)
    best_html = build_trades_table(metrics.get("best_trades", []), "Best Trades")
    worst_html = build_trades_table(metrics.get("worst_trades", []), "Worst Trades")

    # Extra stats row
    pf = metrics.get("profit_factor", 0)
    pf_display = "∞" if pf == "Infinity" else f"{pf}"

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Portfolio Report — {now}</title>
<style>
:root {{
  --bg-primary:   #1a1a2e;
  --bg-secondary: #16213e;
  --bg-card:      #0f3460;
  --accent:       #4ecdc4;
  --text-primary: #e0e0e0;
  --text-muted:   #888;
  --green:        #4caf50;
  --red:          #ef5350;
  --font:         'Courier New', monospace;
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ background: var(--bg-primary); color: var(--text-primary);
       font-family: var(--font); padding: 24px; max-width: 1200px; margin: 0 auto; }}
header {{ margin-bottom: 32px; }}
h1 {{ color: var(--accent); font-size: 28px; margin-bottom: 8px; }}
h2 {{ color: var(--text-primary); font-size: 16px; margin-bottom: 16px; }}
.subtitle {{ color: var(--text-muted); font-size: 13px; }}
.section {{ background: var(--bg-secondary); padding: 24px;
           border-radius: 10px; margin-bottom: 24px; }}
.cards-grid {{ display: flex; flex-wrap: wrap; gap: 16px; margin-bottom: 32px; }}
.card {{ background: var(--bg-card); padding: 20px 24px; border-radius: 8px;
        min-width: 160px; flex: 1; }}
.card-label {{ display: block; font-size: 12px; color: var(--text-muted); margin-bottom: 8px; }}
.card-value {{ font-size: 24px; font-weight: bold; }}
.positive {{ color: var(--green); }}
.negative {{ color: var(--red); }}
.stats-row {{ display: flex; flex-wrap: wrap; gap: 24px; margin-bottom: 24px;
             color: var(--text-muted); font-size: 13px; }}
.stats-row span {{ color: var(--text-primary); }}
.heatmap {{ border-collapse: collapse; width: 100%; }}
.heatmap th, .heatmap td {{ padding: 8px 10px; text-align: center;
                            font-size: 12px; border: 1px solid #333; }}
.cell.positive {{ background: rgba(76,175,80,0.25); color: var(--green); }}
.cell.negative {{ background: rgba(239,83,80,0.25); color: var(--red); }}
.cell.empty    {{ color: var(--text-muted); }}
.year-label    {{ color: var(--accent); font-weight: bold; }}
.trades-grid {{ display: flex; gap: 24px; flex-wrap: wrap; }}
.half {{ flex: 1; min-width: 300px; }}
.trades-table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
.trades-table th {{ color: var(--text-muted); font-weight: normal;
                   padding: 6px 8px; border-bottom: 1px solid #333; }}
.trades-table td {{ padding: 8px; border-bottom: 1px solid #1a1a2e; }}
@media (max-width: 600px) {{
  .cards-grid {{ flex-direction: column; }}
  .trades-grid {{ flex-direction: column; }}
}}
</style>
</head>
<body>
<header>
  <h1>Portfolio Performance Report</h1>
  <p class="subtitle">Generated: {now} | Trades: {metrics["total_closed_trades"]} closed | Period: {period}</p>
</header>
<main>
  {cards_html}

  <div class="stats-row">
    <div>Profit Factor: <span>{pf_display}</span></div>
    <div>Avg Hold: <span>{metrics["avg_hold_time"]}</span></div>
    <div>Winners: <span>{metrics["winning_trades"]}</span></div>
    <div>Losers: <span>{metrics["losing_trades"]}</span></div>
    <div>Gross Profit: <span class="positive">{fmt_pnl(metrics["gross_profit"])}</span></div>
    <div>Gross Loss: <span class="negative">{fmt_pnl(-metrics["gross_loss"])}</span></div>
  </div>

  <div class="section">
    <h2>Equity Curve</h2>
    {equity_html}
  </div>

  <div class="section">
    <h2>Monthly PnL</h2>
    {heatmap_html}
  </div>

  <div class="trades-grid">
    <div class="section half">
      <h2>Best Trades</h2>
      {best_html}
    </div>
    <div class="section half">
      <h2>Worst Trades</h2>
      {worst_html}
    </div>
  </div>
</main>
</body>
</html>'''


def main():
    parser = argparse.ArgumentParser(
        description="Generate HTML dashboard from metrics JSON"
    )
    parser.add_argument(
        "json_file",
        nargs="?",
        default="output/metrics_summary.json",
        help="Path to metrics JSON (default: output/metrics_summary.json)",
    )
    parser.add_argument(
        "--output", default="output/", help="Output directory"
    )
    args = parser.parse_args()

    if not os.path.isfile(args.json_file):
        print(f"Error: File not found: {args.json_file}", file=sys.stderr)
        sys.exit(1)

    try:
        with open(args.json_file, "r", encoding="utf-8") as f:
            metrics = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON — {e}", file=sys.stderr)
        sys.exit(1)

    html = build_html(metrics)

    os.makedirs(args.output, exist_ok=True)
    date_str = datetime.now().strftime("%Y%m%d")
    out_path = os.path.join(args.output, f"dashboard_{date_str}.html")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Dashboard generated: {out_path}")
    print(f"Trades: {metrics.get('total_closed_trades', 0)} closed")
    print(f"Open in browser to view.")


if __name__ == "__main__":
    main()
