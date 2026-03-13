#!/usr/bin/env python3
"""
Generate interactive HTML report from stock fundamental JSON data.
Uses Plotly for charts with dark theme.

Usage:
    python3 stock-fundamental-generate-html-report.py scripts/output/stock_fundamental_AAPL.json [--output scripts/output/]
"""

import argparse
import json
import sys
from pathlib import Path

try:
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots
    import yfinance as yf
    import pandas as pd
except ImportError:
    print("Error: Missing dependencies. Run: pip install yfinance pandas plotly")
    sys.exit(1)


# --- Color constants ---
COLOR_GREEN = "#00d4aa"
COLOR_RED = "#ff6b6b"
COLOR_BLUE = "#4ecdc4"
COLOR_ORANGE = "#ffa726"
COLOR_PURPLE = "#ab47bc"
COLOR_GREY = "#888888"
COLORS_PEERS = ["#4ecdc4", "#ffa726", "#ab47bc", "#ff7043", "#66bb6a"]


def load_json(path: str) -> dict:
    """Load and validate JSON input file."""
    filepath = Path(path)
    if not filepath.exists():
        print(f"Error: File not found: {path}")
        sys.exit(1)
    try:
        with open(filepath) as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON: {e}")
        sys.exit(1)


def fetch_annual_financials(ticker_symbol: str) -> pd.DataFrame | None:
    """Re-fetch annual financials for chart data."""
    try:
        ticker = yf.Ticker(ticker_symbol)
        return ticker.financials
    except Exception:
        return None


def safe_val(value) -> float | None:
    """Safely convert to float."""
    if value is None:
        return None
    try:
        result = float(value)
        return result if not pd.isna(result) else None
    except (ValueError, TypeError):
        return None


def format_large_number(val: float | None) -> str:
    """Format large numbers with B/M/K suffix."""
    if val is None:
        return "N/A"
    abs_val = abs(val)
    if abs_val >= 1e12:
        return f"${val / 1e12:.2f}T"
    if abs_val >= 1e9:
        return f"${val / 1e9:.2f}B"
    if abs_val >= 1e6:
        return f"${val / 1e6:.1f}M"
    return f"${val:,.0f}"


def build_revenue_income_chart(financials: pd.DataFrame) -> go.Figure | None:
    """Bar chart: Revenue + Net Income over available years."""
    if financials is None:
        return None

    try:
        years = [col.strftime("%Y") for col in financials.columns]
        revenue = []
        net_income = []

        for col in financials.columns:
            rev = safe_val(financials.loc["Total Revenue", col]) if "Total Revenue" in financials.index else None
            ni = safe_val(financials.loc["Net Income", col]) if "Net Income" in financials.index else None
            revenue.append(rev)
            net_income.append(ni)

        # Reverse to chronological order
        years = years[::-1]
        revenue = revenue[::-1]
        net_income = net_income[::-1]

        fig = go.Figure()
        fig.add_trace(go.Bar(
            name="Revenue", x=years, y=revenue,
            marker_color=COLOR_BLUE, text=[format_large_number(v) for v in revenue],
            textposition="outside",
        ))
        fig.add_trace(go.Bar(
            name="Net Income", x=years, y=net_income,
            marker_color=COLOR_GREEN, text=[format_large_number(v) for v in net_income],
            textposition="outside",
        ))
        fig.update_layout(
            title="Revenue & Net Income (Annual)",
            barmode="group", template="plotly_dark",
            yaxis_title="USD", legend=dict(orientation="h", y=-0.15),
            height=400,
        )
        return fig
    except Exception:
        return None


def build_margin_trend_chart(financials: pd.DataFrame) -> go.Figure | None:
    """Line chart: Gross and Net margin trend over years."""
    if financials is None:
        return None

    try:
        years = [col.strftime("%Y") for col in financials.columns]
        gross_margins = []
        net_margins = []

        for col in financials.columns:
            rev = safe_val(financials.loc["Total Revenue", col]) if "Total Revenue" in financials.index else None
            gp = safe_val(financials.loc["Gross Profit", col]) if "Gross Profit" in financials.index else None
            ni = safe_val(financials.loc["Net Income", col]) if "Net Income" in financials.index else None

            gm = round(gp / rev * 100, 2) if gp is not None and rev and rev != 0 else None
            nm = round(ni / rev * 100, 2) if ni is not None and rev and rev != 0 else None
            gross_margins.append(gm)
            net_margins.append(nm)

        years = years[::-1]
        gross_margins = gross_margins[::-1]
        net_margins = net_margins[::-1]

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            name="Gross Margin %", x=years, y=gross_margins,
            mode="lines+markers", line=dict(color=COLOR_BLUE, width=3),
            marker=dict(size=8),
        ))
        fig.add_trace(go.Scatter(
            name="Net Margin %", x=years, y=net_margins,
            mode="lines+markers", line=dict(color=COLOR_GREEN, width=3),
            marker=dict(size=8),
        ))
        fig.update_layout(
            title="Margin Trends (Annual)",
            template="plotly_dark", yaxis_title="%",
            legend=dict(orientation="h", y=-0.15), height=400,
        )
        return fig
    except Exception:
        return None


def build_peer_comparison_chart(data: dict) -> go.Figure | None:
    """Grouped bar chart comparing metrics across peers."""
    peers = data.get("peers")
    if not peers or not peers.get("comparison"):
        return None

    try:
        metrics_display = {
            "pe_ratio": "P/E", "pb_ratio": "P/B", "ev_ebitda": "EV/EBITDA",
            "roe_pct": "ROE %", "gross_margin_pct": "Gross Margin %",
            "net_margin_pct": "Net Margin %", "debt_equity": "D/E",
            "current_ratio": "Current Ratio", "revenue_growth_yoy_pct": "Rev Growth %",
        }

        # Build data: target company + peers
        ticker = data["ticker"]
        company_metrics = data["metrics"]
        all_tickers = [ticker] + peers["tickers"]
        all_data = {ticker: company_metrics}
        all_data.update(peers["comparison"])

        fig = go.Figure()
        colors = [COLOR_GREEN] + COLORS_PEERS[:len(peers["tickers"])]

        for i, t in enumerate(all_tickers):
            m = all_data.get(t, {})
            values = [safe_val(m.get(k)) for k in metrics_display]
            fig.add_trace(go.Bar(
                name=t, x=list(metrics_display.values()), y=values,
                marker_color=colors[i % len(colors)],
            ))

        fig.update_layout(
            title="Peer Comparison",
            barmode="group", template="plotly_dark",
            legend=dict(orientation="h", y=-0.2), height=450,
        )
        return fig
    except Exception:
        return None


def build_metrics_table_html(data: dict) -> str:
    """Build HTML table for metrics summary."""
    metrics = data.get("metrics", {})
    peers = data.get("peers")
    sector_median = peers.get("sector_median", {}) if peers else {}

    rows_config = [
        ("P/E Ratio", "pe_ratio", "x", "lower"),
        ("P/B Ratio", "pb_ratio", "x", "lower"),
        ("EV/EBITDA", "ev_ebitda", "x", "lower"),
        ("ROE", "roe_pct", "%", "higher"),
        ("Gross Margin", "gross_margin_pct", "%", "higher"),
        ("Net Margin", "net_margin_pct", "%", "higher"),
        ("Debt/Equity", "debt_equity", "x", "lower"),
        ("Current Ratio", "current_ratio", "x", "higher"),
        ("Revenue Growth YoY", "revenue_growth_yoy_pct", "%", "higher"),
    ]

    rows_html = ""
    for label, key, suffix, prefer in rows_config:
        val = metrics.get(key)
        med = sector_median.get(key)
        val_str = f"{val}{suffix}" if val is not None else "N/A"
        med_str = f"{med}{suffix}" if med is not None else "N/A"

        # Color coding: green if better than median, red if worse
        vs_str = "—"
        color = COLOR_GREY
        if val is not None and med is not None and med != 0:
            diff_pct = round((val - med) / abs(med) * 100, 1)
            if prefer == "higher":
                color = COLOR_GREEN if val >= med else COLOR_RED
                vs_str = f"{'+' if diff_pct >= 0 else ''}{diff_pct}%"
            else:
                color = COLOR_GREEN if val <= med else COLOR_RED
                vs_str = f"{'+' if diff_pct >= 0 else ''}{diff_pct}%"

        rows_html += f"""
        <tr>
            <td>{label}</td>
            <td style="font-weight:bold">{val_str}</td>
            <td>{med_str}</td>
            <td style="color:{color};font-weight:bold">{vs_str}</td>
        </tr>"""

    return f"""
    <table style="width:100%;border-collapse:collapse;margin:20px 0;color:#e0e0e0">
        <thead>
            <tr style="border-bottom:2px solid #444">
                <th style="text-align:left;padding:10px">Metric</th>
                <th style="text-align:left;padding:10px">Value</th>
                <th style="text-align:left;padding:10px">Sector Median</th>
                <th style="text-align:left;padding:10px">vs Peers</th>
            </tr>
        </thead>
        <tbody>{rows_html}
        </tbody>
    </table>"""


def build_header_html(data: dict) -> str:
    """Build report header with company info."""
    name = data.get("company_name", data["ticker"])
    ticker = data["ticker"]
    sector = data.get("sector") or "N/A"
    industry = data.get("industry") or "N/A"
    price = data.get("price")
    mcap = data.get("market_cap")
    summary = data.get("financials_summary", {})

    price_str = f"${price:,.2f}" if price else "N/A"
    mcap_str = format_large_number(mcap)
    rev_str = format_large_number(summary.get("revenue_ttm"))
    ni_str = format_large_number(summary.get("net_income_ttm"))
    debt_str = format_large_number(summary.get("total_debt"))
    cash_str = format_large_number(summary.get("total_cash"))

    return f"""
    <div style="border-bottom:2px solid {COLOR_GREEN};padding-bottom:20px;margin-bottom:20px">
        <h1 style="color:{COLOR_GREEN};margin:0">EQUITY RESEARCH — {name} ({ticker})</h1>
        <p style="color:#aaa;margin:5px 0">
            {sector} · {industry} · Generated {data.get('generated_at', 'N/A')}
        </p>
        <div style="display:flex;gap:30px;margin-top:15px;flex-wrap:wrap">
            <div><span style="color:#aaa">Price</span><br><b style="font-size:1.3em">{price_str}</b></div>
            <div><span style="color:#aaa">Market Cap</span><br><b>{mcap_str}</b></div>
            <div><span style="color:#aaa">Revenue TTM</span><br><b>{rev_str}</b></div>
            <div><span style="color:#aaa">Net Income TTM</span><br><b>{ni_str}</b></div>
            <div><span style="color:#aaa">Total Debt</span><br><b>{debt_str}</b></div>
            <div><span style="color:#aaa">Total Cash</span><br><b>{cash_str}</b></div>
        </div>
    </div>"""


def build_earnings_html(data: dict) -> str:
    """Build earnings history table if available."""
    earnings = data.get("earnings_history")
    if not earnings:
        return ""

    rows = ""
    for e in earnings:
        est = f"${e['estimate']:.2f}" if e.get("estimate") is not None else "N/A"
        act = f"${e['actual']:.2f}" if e.get("actual") is not None else "N/A"
        surp = e.get("surprise_pct")
        surp_str = f"{surp:+.2f}%" if surp is not None else "N/A"
        surp_color = COLOR_GREEN if surp and surp >= 0 else COLOR_RED
        rows += f"""
        <tr>
            <td>{e.get('quarter', 'N/A')}</td>
            <td>{est}</td>
            <td>{act}</td>
            <td style="color:{surp_color};font-weight:bold">{surp_str}</td>
        </tr>"""

    return f"""
    <h2 style="color:{COLOR_BLUE}">Earnings History</h2>
    <table style="width:100%;border-collapse:collapse;margin:10px 0;color:#e0e0e0">
        <thead>
            <tr style="border-bottom:2px solid #444">
                <th style="text-align:left;padding:8px">Quarter</th>
                <th style="text-align:left;padding:8px">Estimate</th>
                <th style="text-align:left;padding:8px">Actual</th>
                <th style="text-align:left;padding:8px">Surprise</th>
            </tr>
        </thead>
        <tbody>{rows}</tbody>
    </table>"""


def generate_report(data: dict, output_dir: str):
    """Generate full HTML report."""
    ticker = data["ticker"]

    # Re-fetch annual financials for charts
    print(f"Re-fetching annual financials for {ticker}...")
    financials = fetch_annual_financials(ticker)

    # Build charts — first chart embeds plotly.js inline (BUG-4 fix: self-contained)
    charts_html = ""
    plotly_embedded = False

    rev_fig = build_revenue_income_chart(financials)
    if rev_fig:
        include_js = True if not plotly_embedded else False
        charts_html += f'<div>{rev_fig.to_html(full_html=False, include_plotlyjs=include_js)}</div>'
        plotly_embedded = True

    margin_fig = build_margin_trend_chart(financials)
    if margin_fig:
        include_js = True if not plotly_embedded else False
        charts_html += f'<div>{margin_fig.to_html(full_html=False, include_plotlyjs=include_js)}</div>'
        plotly_embedded = True

    peer_fig = build_peer_comparison_chart(data)
    if peer_fig:
        include_js = True if not plotly_embedded else False
        charts_html += f'<div>{peer_fig.to_html(full_html=False, include_plotlyjs=include_js)}</div>'
        plotly_embedded = True

    # Build full HTML
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Equity Research — {data.get('company_name', ticker)} ({ticker})</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: #1a1a2e; color: #e0e0e0;
            max-width: 1200px; margin: 0 auto; padding: 30px;
        }}
        h2 {{ margin: 25px 0 10px; }}
        table td, table th {{ padding: 8px 10px; border-bottom: 1px solid #333; }}
        table tr:hover {{ background: rgba(255,255,255,0.03); }}
    </style>
</head>
<body>
    {build_header_html(data)}
    <h2 style="color:{COLOR_BLUE}">Key Metrics</h2>
    {build_metrics_table_html(data)}
    {build_earnings_html(data)}
    <h2 style="color:{COLOR_BLUE}">Financial Charts</h2>
    {charts_html}
    <footer style="margin-top:40px;padding-top:15px;border-top:1px solid #333;color:#666;font-size:0.85em">
        Data source: Yahoo Finance · Generated by Stock Fundamental Analyzer · {data.get('generated_at', '')}
    </footer>
</body>
</html>"""

    # Write output
    out_path = Path(output_dir) / f"stock_report_{ticker}.html"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w") as f:
        f.write(html)

    print(f"Report saved to {out_path}")


def main():
    parser = argparse.ArgumentParser(description="Generate HTML report from stock fundamental JSON")
    parser.add_argument("json_file", type=str, help="Path to stock_fundamental_*.json")
    parser.add_argument("--output", type=str, default=None, help="Output directory (default: same as JSON)")
    args = parser.parse_args()

    data = load_json(args.json_file)
    output_dir = args.output or str(Path(args.json_file).parent)
    generate_report(data, output_dir)


if __name__ == "__main__":
    main()
