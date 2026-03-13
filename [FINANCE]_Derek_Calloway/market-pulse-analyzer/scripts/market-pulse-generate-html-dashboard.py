#!/usr/bin/env python3
"""
Market Pulse Analyzer — Generate HTML Dashboard
Reads JSON data from fetch script, re-fetches historical prices for charting,
and produces a self-contained Plotly dark-themed HTML dashboard.

Usage:
    python3 market-pulse-generate-html-dashboard.py scripts/output/market_pulse_data.json [--output scripts/output/]
"""

import argparse
import json
import os
import sys
import traceback

import pandas as pd
import yfinance as yf
import plotly.graph_objects as go
from plotly.subplots import make_subplots


# ── Argument Parsing ─────────────────────────────────────────────────
def parse_args():
    parser = argparse.ArgumentParser(description="Market Pulse — HTML dashboard generator")
    parser.add_argument("json_file", help="Path to market_pulse_data.json")
    parser.add_argument("--output", default=None, help="Output directory (default: same as JSON)")
    return parser.parse_args()


# ── Load JSON ────────────────────────────────────────────────────────
def load_json(path):
    if not os.path.exists(path):
        print(f"[ERROR] JSON file not found: {path}")
        sys.exit(1)
    try:
        with open(path) as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"[ERROR] Malformed JSON: {e}")
        sys.exit(1)

    if not data.get("assets"):
        print("[ERROR] No data to visualize")
        sys.exit(1)
    return data


# ── Re-fetch Historical Data for Charts ──────────────────────────────
def fetch_historical(tickers, period):
    """Batch-download historical close prices for charting."""
    try:
        hist = yf.download(
            tickers=tickers,
            period=period,
            group_by="ticker",
            progress=False,
            threads=True,
        )
        return hist
    except Exception as e:
        print(f"[WARN] Historical fetch failed: {e}")
        return None


def extract_close(hist, ticker):
    """Safely extract Close series for a ticker."""
    try:
        if isinstance(hist.columns, pd.MultiIndex):
            return hist[(ticker, "Close")].dropna()
        else:
            return hist["Close"].dropna()
    except KeyError:
        return pd.Series(dtype=float)


# ── Color Helpers ────────────────────────────────────────────────────
def change_color(val):
    """Green for positive, red for negative."""
    return "#00e676" if val >= 0 else "#ff5252"


def rsi_color(val):
    """Green < 30 (oversold), red > 70 (overbought), grey neutral."""
    if val is None:
        return "#888888"
    if val < 30:
        return "#00e676"
    if val > 70:
        return "#ff5252"
    return "#888888"


# ── Chart Colors per Group ───────────────────────────────────────────
GROUP_COLORS = {
    "indices": ["#42a5f5", "#66bb6a", "#ffa726"],
    "commodities": ["#ffee58", "#bdbdbd", "#8d6e63"],
    "forex": ["#ce93d8", "#4dd0e1", "#ef5350"],
    "custom": ["#ff7043", "#26c6da", "#d4e157", "#ab47bc", "#78909c"],
}


def get_group_color(group, idx):
    colors = GROUP_COLORS.get(group, GROUP_COLORS["custom"])
    return colors[idx % len(colors)]


# ── Build Dashboard ──────────────────────────────────────────────────
def build_dashboard(data, hist):
    """Create Plotly figure with line charts + summary table."""
    generated = data.get("generated_at", "")[:10]
    assets = data["assets"]
    summary = data.get("summary", {})

    # Group assets
    groups = {}
    for ticker, info in assets.items():
        g = info["group"]
        groups.setdefault(g, []).append((ticker, info))

    # Chart layout: row 1 = line charts (up to 3 groups), row 2 = table
    chart_groups = ["indices", "commodities", "forex"]
    # Add any extra groups
    for g in groups:
        if g not in chart_groups:
            chart_groups.append(g)
    num_chart_cols = min(len(chart_groups), 3)

    fig = make_subplots(
        rows=2,
        cols=max(num_chart_cols, 1),
        row_heights=[0.6, 0.4],
        subplot_titles=[g.upper() for g in chart_groups[:num_chart_cols]] + [""],
        specs=[
            [{"type": "xy"}] * max(num_chart_cols, 1),
            [{"type": "table", "colspan": max(num_chart_cols, 1)}]
            + [None] * (max(num_chart_cols, 1) - 1),
        ],
        vertical_spacing=0.12,
        horizontal_spacing=0.06,
    )

    # Row 1: Line charts per group
    for col_idx, group in enumerate(chart_groups[:num_chart_cols]):
        tickers_in_group = groups.get(group, [])
        for t_idx, (ticker, info) in enumerate(tickers_in_group):
            close = extract_close(hist, ticker) if hist is not None else pd.Series(dtype=float)
            color = get_group_color(group, t_idx)

            if not close.empty:
                # Price line
                fig.add_trace(
                    go.Scatter(
                        x=close.index,
                        y=close.values,
                        name=info["name"],
                        line=dict(color=color, width=2),
                        legendgroup=group,
                        showlegend=True,
                    ),
                    row=1,
                    col=col_idx + 1,
                )
                # MA20 dashed
                ma20 = close.rolling(20).mean()
                fig.add_trace(
                    go.Scatter(
                        x=ma20.index,
                        y=ma20.values,
                        name=f"{info['name']} MA20",
                        line=dict(color=color, width=1, dash="dash"),
                        legendgroup=group,
                        showlegend=False,
                    ),
                    row=1,
                    col=col_idx + 1,
                )
                # MA50 dotted
                if len(close) >= 50:
                    ma50 = close.rolling(50).mean()
                    fig.add_trace(
                        go.Scatter(
                            x=ma50.index,
                            y=ma50.values,
                            name=f"{info['name']} MA50",
                            line=dict(color=color, width=1, dash="dot"),
                            legendgroup=group,
                            showlegend=False,
                        ),
                        row=1,
                        col=col_idx + 1,
                    )

    # Row 2: Summary table
    tickers_list = list(assets.keys())
    names = [assets[t]["name"] for t in tickers_list]
    prices = [f"${assets[t]['price']:,.2f}" for t in tickers_list]
    daily = [assets[t]["daily_change_pct"] for t in tickers_list]
    weekly = [assets[t]["weekly_change_pct"] for t in tickers_list]
    rsi_vals = [assets[t].get("rsi_14") for t in tickers_list]
    signals = [assets[t]["signal"] for t in tickers_list]

    daily_colors = [change_color(v) for v in daily]
    weekly_colors = [change_color(v) for v in weekly]
    rsi_colors_list = [rsi_color(v) for v in rsi_vals]

    daily_fmt = [f"{v:+.2f}%" for v in daily]
    weekly_fmt = [f"{v:+.2f}%" for v in weekly]
    rsi_fmt = [f"{v:.1f}" if v is not None else "N/A" for v in rsi_vals]

    fig.add_trace(
        go.Table(
            header=dict(
                values=["Ticker", "Name", "Price", "Δ Day%", "Δ Week%", "RSI", "Signal"],
                fill_color="#1e1e2f",
                font=dict(color="white", size=13),
                align="center",
            ),
            cells=dict(
                values=[tickers_list, names, prices, daily_fmt, weekly_fmt, rsi_fmt, signals],
                fill_color="#2d2d44",
                font=dict(
                    color=[
                        ["white"] * len(tickers_list),
                        ["white"] * len(tickers_list),
                        ["white"] * len(tickers_list),
                        daily_colors,
                        weekly_colors,
                        rsi_colors_list,
                        ["white"] * len(tickers_list),
                    ],
                    size=12,
                ),
                align="center",
                height=28,
            ),
        ),
        row=2,
        col=1,
    )

    # Sentiment banner
    sentiment = summary.get("risk_sentiment", "unknown")
    strongest = summary.get("strongest", {})
    weakest = summary.get("weakest", {})
    subtitle_parts = [f"Sentiment: {sentiment.upper()}"]
    if strongest:
        subtitle_parts.append(f"Strongest: {strongest['name']} ({strongest['change']:+.2f}%)")
    if weakest:
        subtitle_parts.append(f"Weakest: {weakest['name']} ({weakest['change']:+.2f}%)")

    fig.update_layout(
        template="plotly_dark",
        title=dict(
            text=f"MARKET PULSE — {generated}<br><sub>{' | '.join(subtitle_parts)}</sub>",
            x=0.5,
            font=dict(size=22),
        ),
        height=900,
        margin=dict(t=100, b=40, l=50, r=50),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
        paper_bgcolor="#0d1117",
        plot_bgcolor="#161b22",
    )

    return fig


# ── Main ─────────────────────────────────────────────────────────────
def main():
    try:
        args = parse_args()
        data = load_json(args.json_file)

        tickers = list(data["assets"].keys())
        period = data.get("period", "6mo")

        print(f"[INFO] Re-fetching historical data for {len(tickers)} tickers...")
        hist = fetch_historical(tickers, period)

        print("[INFO] Building dashboard...")
        fig = build_dashboard(data, hist)

        # Determine output path
        if args.output:
            out_dir = args.output
        else:
            out_dir = os.path.dirname(os.path.abspath(args.json_file))
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "market_pulse_dashboard.html")

        fig.write_html(out_path, include_plotlyjs=True, full_html=True)

        # Inject <title> tag (plotly omits it by default)
        with open(out_path, "r") as f:
            html = f.read()
        html = html.replace(
            '<head><meta charset="utf-8" /></head>',
            '<head><meta charset="utf-8" /><title>Market Pulse Dashboard</title></head>',
        )
        with open(out_path, "w") as f:
            f.write(html)

        print(f"[OK] Dashboard → {out_path}")

    except SystemExit:
        raise
    except Exception as e:
        traceback.print_exc()
        print(f"[ERROR] Unexpected: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
