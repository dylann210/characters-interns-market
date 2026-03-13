"""Plotly chart builders and HTML table for finance dashboard."""

from datetime import datetime

import plotly.graph_objects as go

from finance_dashboard_config import (
    CATEGORY_COLORS, FONT_FAMILY, PLOTLY_TEMPLATE, get_color,
)


def build_donut_chart(by_category):
    """Spending by category donut pie chart."""
    cats = list(by_category.keys())
    amounts = list(by_category.values())
    colors = [get_color(c) for c in cats]

    fig = go.Figure(data=[go.Pie(
        labels=cats,
        values=amounts,
        hole=0.4,
        marker=dict(colors=colors),
        textposition="inside",
        textinfo="percent+label",
        hovertemplate="%{label}: %{value:.2f} (%{percent})<extra></extra>",
    )])
    fig.update_layout(
        title="Spending by Category",
        template=PLOTLY_TEMPLATE,
        font=dict(family=FONT_FAMILY, size=13),
        showlegend=True,
        height=400,
    )
    return fig


def build_budget_vs_actual(budget_data, by_category):
    """Grouped bar chart: budget vs actual per category."""
    if not budget_data or "categories" not in budget_data:
        return None

    cats = list(budget_data["categories"].keys())
    budgets = [budget_data["categories"][c].get("budget", 0) for c in cats]
    actuals = [by_category.get(c, 0) for c in cats]

    actual_colors = [
        "#E74C3C" if a > b else "#27AE60"
        for a, b in zip(actuals, budgets)
    ]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        name="Budget", x=cats, y=budgets, marker_color="#5B9BD5"
    ))
    fig.add_trace(go.Bar(
        name="Actual", x=cats, y=actuals, marker_color=actual_colors
    ))
    fig.update_layout(
        barmode="group",
        title="Budget vs Actual by Category",
        template=PLOTLY_TEMPLATE,
        font=dict(family=FONT_FAMILY, size=13),
        height=400,
    )
    return fig


def build_weekly_trend(entries, month_str):
    """Line chart: weekly spending trend for the month."""
    if not entries:
        return None

    year, mon = int(month_str[:4]), int(month_str[5:7])
    month_start = datetime(year, mon, 1)
    if mon == 12:
        month_end = datetime(year + 1, 1, 1)
    else:
        month_end = datetime(year, mon + 1, 1)

    weekly = {}
    for entry in entries:
        try:
            dt = datetime.strptime(entry["date"], "%Y-%m-%d")
        except (ValueError, KeyError):
            continue
        if dt < month_start or dt >= month_end:
            continue
        week_num = min((dt.day - 1) // 7 + 1, 5)
        label = f"Week {week_num}"
        weekly[label] = round(weekly.get(label, 0) + entry.get("amount", 0), 2)

    if not weekly:
        return None

    sorted_weeks = sorted(weekly.items(), key=lambda x: int(x[0].split()[1]))
    periods = [w[0] for w in sorted_weeks]
    amounts = [w[1] for w in sorted_weeks]

    fig = go.Figure(data=[go.Scatter(
        x=periods,
        y=amounts,
        mode="lines+markers",
        line=dict(width=2.5, color="#5B9BD5"),
        marker=dict(size=8),
        hovertemplate="%{x}: %{y:.2f}<extra></extra>",
    )])
    fig.update_layout(
        title="Weekly Spending Trend",
        template=PLOTLY_TEMPLATE,
        font=dict(family=FONT_FAMILY, size=13),
        height=350,
        xaxis_title="",
        yaxis_title="Amount",
    )
    return fig


def build_top5_table(entries, currency):
    """HTML table of top 5 expenses by amount."""
    if not entries:
        return "<p>No expenses recorded.</p>"

    sorted_entries = sorted(entries, key=lambda e: e.get("amount", 0), reverse=True)
    top5 = sorted_entries[:5]

    rows = ""
    for i, e in enumerate(top5):
        bg = "#f8f9fa" if i % 2 == 0 else "#ffffff"
        rows += (
            f'<tr style="background:{bg}">'
            f'<td>{e.get("date", "")}</td>'
            f'<td>{e.get("description", "")}</td>'
            f'<td>{e.get("category", "")}</td>'
            f'<td style="text-align:right;font-family:monospace">'
            f'{currency}{e.get("amount", 0):,.2f}</td>'
            f"</tr>\n"
        )

    return f"""
    <table class="expenses-table" style="width:100%;border-collapse:collapse;margin:20px 0;font-family:{FONT_FAMILY}">
      <thead>
        <tr style="background:#2C3E50;color:white">
          <th style="padding:10px;text-align:left">Date</th>
          <th style="padding:10px;text-align:left">Description</th>
          <th style="padding:10px;text-align:left">Category</th>
          <th style="padding:10px;text-align:right">Amount</th>
        </tr>
      </thead>
      <tbody>{rows}</tbody>
    </table>
    """
