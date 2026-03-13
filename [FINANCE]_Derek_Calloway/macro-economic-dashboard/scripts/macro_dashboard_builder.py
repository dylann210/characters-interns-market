#!/usr/bin/env python3
"""Macro Economic Dashboard — build Plotly HTML grid + JSON summary from FRED data.

Usage: python3 macro_dashboard_builder.py [--months N] [--output-dir DIR]
"""

import argparse
import json
import os
import sys

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Import from sibling module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fred_data_fetcher import (
    SERIES_CONFIG, fetch_all_series, compute_derived_metrics, build_summary_json,
)


def _compute_yoy_series(df):
    """Convert index series to YoY % change series for plotting."""
    df = df.copy().sort_values("date").reset_index(drop=True)
    df["date"] = pd.to_datetime(df["date"])
    result_dates, result_values = [], []
    for i, row in df.iterrows():
        target = row["date"] - pd.DateOffset(months=12)
        past = df[df["date"] <= target]
        if past.empty or past["value"].iloc[-1] == 0:
            continue
        yoy = (row["value"] - past["value"].iloc[-1]) / past["value"].iloc[-1] * 100
        result_dates.append(row["date"])
        result_values.append(round(yoy, 2))
    return pd.DataFrame({"date": result_dates, "value": result_values})


def build_dashboard(data, metrics, output_dir="output"):
    """Build 2x2 Plotly grid dashboard and save as HTML."""
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("Interest Rates", "Inflation", "Growth & Labor", "USD & Yield Curve"),
        vertical_spacing=0.12, horizontal_spacing=0.08,
    )

    # Panel 1: Interest Rates (top-left)
    for sid, color in [("FEDFUNDS", "#FF6B6B"), ("DGS10", "#4ECDC4"), ("DGS2", "#45B7D1")]:
        if sid in data:
            fig.add_trace(go.Scatter(
                x=data[sid]["date"], y=data[sid]["value"],
                name=SERIES_CONFIG[sid]["name"], line=dict(color=color, width=2),
            ), row=1, col=1)
    fig.update_yaxes(title_text="%", row=1, col=1)

    # Panel 2: Inflation YoY% (top-right)
    for sid, color, label in [("CPIAUCSL", "#FFEAA7", "CPI YoY%"), ("CPILFESL", "#DDA0DD", "Core CPI YoY%")]:
        if sid in data:
            yoy_df = _compute_yoy_series(data[sid])
            if not yoy_df.empty:
                fig.add_trace(go.Scatter(
                    x=yoy_df["date"], y=yoy_df["value"],
                    name=label, line=dict(color=color, width=2),
                ), row=1, col=2)
    fig.update_yaxes(title_text="%", row=1, col=2)

    # Panel 3: Growth & Labor (bottom-left)
    if "GDP" in data:
        fig.add_trace(go.Bar(
            x=data["GDP"]["date"], y=data["GDP"]["value"],
            name="GDP (bil $)", marker_color="#52BE80", opacity=0.7,
        ), row=2, col=1)
    if "UNRATE" in data:
        fig.add_trace(go.Scatter(
            x=data["UNRATE"]["date"], y=data["UNRATE"]["value"],
            name="Unemployment %", line=dict(color="#E74C3C", width=2), yaxis="y",
        ), row=2, col=1)

    # Panel 4: USD & Yield Curve (bottom-right)
    if "DTWEXBGS" in data:
        fig.add_trace(go.Scatter(
            x=data["DTWEXBGS"]["date"], y=data["DTWEXBGS"]["value"],
            name="USD Index", line=dict(color="#3498DB", width=2),
        ), row=2, col=2)
    if "DGS10" in data and "DGS2" in data:
        merged = pd.merge(data["DGS10"], data["DGS2"], on="date", suffixes=("_10y", "_2y"))
        merged["spread"] = merged["value_10y"] - merged["value_2y"]
        fig.add_trace(go.Scatter(
            x=merged["date"], y=merged["spread"],
            name="Yield Spread", fill="tozeroy",
            line=dict(color="#F39C12", width=1), fillcolor="rgba(243,156,18,0.3)",
        ), row=2, col=2)

    # Date range for title
    all_dates = []
    for df in data.values():
        all_dates.extend(df["date"].tolist())
    if all_dates:
        date_range = f"{min(all_dates).strftime('%b %Y')} — {max(all_dates).strftime('%b %Y')}"
    else:
        date_range = "N/A"

    fig.update_layout(
        title=f"Macro Economic Dashboard — {date_range}",
        template="plotly_dark",
        height=800,
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.15, xanchor="center", x=0.5),
        font=dict(family="Inter, Arial, sans-serif", size=12),
    )

    os.makedirs(output_dir, exist_ok=True)
    html_path = os.path.join(output_dir, "macro_dashboard.html")
    fig.write_html(html_path, include_plotlyjs=True)
    return html_path


def _fmt(val, suffix="", decimals=2):
    """Format a value for terminal display."""
    if val is None:
        return "N/A"
    return f"{val:.{decimals}f}{suffix}"


def _fmt_change(val, suffix=""):
    """Format change with arrow."""
    if val is None:
        return ""
    arrow = "↑" if val > 0 else "↓" if val < 0 else "→"
    return f"({arrow} {abs(val):.2f}{suffix})"


def print_terminal_summary(summary):
    """Print concise terminal summary."""
    ind = summary["indicators"]
    sig = summary["signals"]
    date_str = summary["generated_at"][:10]

    print(f"\n═══ Macro Summary ({date_str}) ═══")
    print(f"  Fed Rate:      {_fmt(ind['fed_funds_rate']['current'], '%')} {_fmt_change(ind['fed_funds_rate']['change'], '%')}")
    print(f"  CPI YoY:       {_fmt(ind['cpi_yoy']['current'], '%')} ")
    print(f"  Core CPI YoY:  {_fmt(ind['core_cpi_yoy']['current'], '%')}")
    print(f"  GDP:           {_fmt(ind['gdp']['current'], ' bil $', 1)}")
    print(f"  Unemployment:  {_fmt(ind['unemployment']['current'], '%')} {_fmt_change(ind['unemployment']['change'], '%')}")
    print(f"  Yield Curve:   {_fmt(ind['yield_curve_spread']['current'], '%')} ({ind['yield_curve_spread']['status']})")
    print(f"  USD Index:     {_fmt(ind['usd_index']['current'])} {_fmt_change(ind['usd_index']['change'])}")
    print(f"\n  Signals: fed={sig['fed_stance']} | inflation={sig['inflation_trend']} "
          f"| growth={sig['growth_outlook']} | recession={sig['recession_risk']}")
    print(f"\n  Dashboard: {summary['dashboard_path']}")
    json_path = summary["dashboard_path"].replace("macro_dashboard.html", "macro_summary.json")
    print(f"  Data: {json_path}\n")


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    default_output = os.path.join(script_dir, "output")

    parser = argparse.ArgumentParser(description="Macro Economic Dashboard — FRED Data")
    parser.add_argument("--months", type=int, default=24, help="Data range in months (default: 24)")
    parser.add_argument("--output-dir", type=str, default=default_output, help="Output directory")
    args = parser.parse_args()

    if args.months < 1:
        sys.exit("ERROR: --months must be >= 1")

    print("Fetching FRED data...")
    data = fetch_all_series(months=args.months)
    if not data:
        sys.exit("ERROR: No data fetched. Check API key and network.")

    print(f"Fetched {len(data)}/{len(SERIES_CONFIG)} series. Computing metrics...")
    metrics = compute_derived_metrics(data)

    dashboard_path = os.path.join(args.output_dir, "macro_dashboard.html")
    summary = build_summary_json(data, metrics, months=args.months, dashboard_path=dashboard_path)

    html_path = build_dashboard(data, metrics, output_dir=args.output_dir)

    json_path = os.path.join(args.output_dir, "macro_summary.json")
    with open(json_path, "w") as f:
        json.dump(summary, f, indent=2, default=str)

    print_terminal_summary(summary)


if __name__ == "__main__":
    main()
