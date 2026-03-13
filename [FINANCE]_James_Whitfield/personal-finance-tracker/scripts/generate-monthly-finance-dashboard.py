#!/usr/bin/env python3
"""Generate standalone HTML dashboard with Plotly charts for monthly finances."""

import argparse
import json
import os
import sys
from datetime import datetime

try:
    import plotly.graph_objects as go
    import plotly.io as pio
except ImportError:
    print(json.dumps({"error": "plotly not installed. Run: pip install plotly"}))
    sys.exit(1)

# Add scripts dir to path for sibling imports
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

from finance_dashboard_config import FONT_FAMILY, get_currency_symbol
from finance_dashboard_charts import (
    build_donut_chart, build_budget_vs_actual, build_weekly_trend, build_top5_table,
)
from finance_dashboard_insights import generate_insights

BASE_DIR = os.path.join(SCRIPT_DIR, "..")
STATE_DIR = os.path.join(BASE_DIR, "state")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")


def load_json_safe(filepath):
    """Load JSON file, return None if missing/invalid."""
    if not os.path.exists(filepath):
        return None
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return None


def calc_expenses(entries):
    """Calculate spending totals from expense entries."""
    by_cat = {}
    total = 0
    for e in entries:
        amt = e.get("amount", 0)
        cat = e.get("category", "Miscellaneous")
        total += amt
        by_cat[cat] = round(by_cat.get(cat, 0) + amt, 2)
    return round(total, 2), by_cat


def load_prev_month(month):
    """Load previous month expenses for comparison."""
    year, mon = int(month[:4]), int(month[5:7])
    prev_str = f"{year - 1}-12" if mon == 1 else f"{year}-{mon - 1:02d}"
    prev_data = load_json_safe(os.path.join(STATE_DIR, f"expenses-{prev_str}.json"))
    if not prev_data or not prev_data.get("entries"):
        return None
    prev_total, prev_by_cat = calc_expenses(prev_data["entries"])
    return {
        "month": prev_str,
        "summary": {"total_spent": prev_total, "by_category": prev_by_cat},
    }


def build_html(month_display, currency, income, total_spent, saved, savings_pct,
               plotly_js, charts_combined, top5_html, insights_html):
    """Assemble the full dashboard HTML page."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Finance Dashboard — {month_display}</title>
{plotly_js}
<style>
  body {{ font-family: {FONT_FAMILY}; max-width: 1000px; margin: 0 auto;
         padding: 20px; background: #fafbfc; color: #2C3E50; }}
  .scorecard {{ display: flex; gap: 20px; flex-wrap: wrap; margin: 20px 0; }}
  .score-item {{ flex: 1; min-width: 180px; background: white; border-radius: 8px;
                 padding: 16px 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); text-align: center; }}
  .score-item .label {{ font-size: 13px; color: #7f8c8d; margin-bottom: 4px; }}
  .score-item .value {{ font-size: 24px; font-weight: 700; }}
  h1 {{ color: #2C3E50; border-bottom: 2px solid #5B9BD5; padding-bottom: 10px; }}
  h2 {{ color: #34495E; margin-top: 30px; }}
</style>
</head>
<body>
<h1>Monthly Finance Dashboard — {month_display}</h1>
<div class="scorecard">
  <div class="score-item"><div class="label">Income</div>
    <div class="value">{currency}{income:,.2f}</div></div>
  <div class="score-item"><div class="label">Spent</div>
    <div class="value" style="color:#E74C3C">{currency}{total_spent:,.2f}</div></div>
  <div class="score-item"><div class="label">Saved</div>
    <div class="value" style="color:#27AE60">{currency}{saved:,.2f}</div></div>
  <div class="score-item"><div class="label">Savings Rate</div>
    <div class="value">{savings_pct}%</div></div>
</div>
{charts_combined}
<h2>Top 5 Expenses</h2>
{top5_html}
{insights_html}
<footer style="text-align:center;color:#95a5a6;margin-top:40px;font-size:12px">
  Generated on {datetime.now().strftime("%Y-%m-%d %H:%M")} | Personal Finance Tracker
</footer>
</body>
</html>"""


def main():
    parser = argparse.ArgumentParser(description="Generate monthly finance dashboard")
    parser.add_argument("--month", default=datetime.now().strftime("%Y-%m"),
                        help="Target month (YYYY-MM)")
    month = parser.parse_args().month

    # Load data
    profile = load_json_safe(os.path.join(STATE_DIR, "profile.json"))
    if not profile:
        profile = {"currency": "USD", "monthly_income": 0}
    budget = load_json_safe(os.path.join(STATE_DIR, f"budget-{month}.json"))
    expenses = load_json_safe(os.path.join(STATE_DIR, f"expenses-{month}.json"))
    entries = expenses.get("entries", []) if expenses else []
    currency = get_currency_symbol(profile.get("currency", "USD"))

    # Calculate summaries
    total_spent, by_cat = calc_expenses(entries)
    expenses_summary = {"total_spent": total_spent, "by_category": by_cat,
                        "entry_count": len(entries)}
    prev_month = load_prev_month(month)

    # Build chart HTML fragments
    chart_divs = []
    if by_cat:
        chart_divs.append(pio.to_html(build_donut_chart(by_cat),
                                      full_html=False, include_plotlyjs=False))
    fig_bar = build_budget_vs_actual(budget, by_cat)
    if fig_bar:
        chart_divs.append(pio.to_html(fig_bar, full_html=False, include_plotlyjs=False))
    fig_line = build_weekly_trend(entries, month)
    if fig_line:
        chart_divs.append(pio.to_html(fig_line, full_html=False, include_plotlyjs=False))

    charts_combined = "\n".join(f'<div style="margin-bottom:30px">{c}</div>'
                                for c in chart_divs)

    # Scorecard values
    income = profile.get("monthly_income", 0)
    saved = round(income - total_spent, 2) if income > 0 else 0
    savings_pct = round(saved / income * 100) if income > 0 else 0

    # Get plotly.js for standalone HTML
    plotly_js = pio.to_html(go.Figure(), full_html=False,
                            include_plotlyjs=True).split("</script>")[0] + "</script>"

    # Format month display
    try:
        month_display = datetime.strptime(month + "-01", "%Y-%m-%d").strftime("%B %Y")
    except ValueError:
        month_display = month

    # Assemble HTML
    html = build_html(
        month_display, currency, income, total_spent, saved, savings_pct,
        plotly_js, charts_combined,
        build_top5_table(entries, currency),
        generate_insights(expenses_summary, budget, profile, prev_month, month),
    )

    # Write output
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, f"finance-dashboard-{month}.html")
    with open(output_path, "w") as f:
        f.write(html)

    print(json.dumps({"output": output_path}))


if __name__ == "__main__":
    main()
