# Dashboard Chart Specs & Plotly Configuration

## Dashboard Layout (Single HTML File)

```
┌─────────────────────────────────────────────────────────┐
│  📊 Monthly Finance Dashboard — {Month} {Year}          │
│  Income: {currency}{income} | Spent: {currency}{spent}  │
│  Saved: {currency}{saved} ({pct}% savings rate)         │
├──────────────────────────┬──────────────────────────────┤
│   DONUT CHART            │   GROUPED BAR CHART          │
│   Spending by Category   │   Budget vs Actual           │
│   (plotly pie, hole=0.4) │   per Category               │
│                          │   (blue=budget, color=actual)│
├──────────────────────────┴──────────────────────────────┤
│   LINE CHART                                            │
│   Weekly spending trend (current month)                 │
│   OR monthly totals trend (if 2+ months of history)    │
├─────────────────────────────────────────────────────────┤
│   TOP 5 EXPENSES TABLE                                  │
│   Date | Description | Category | Amount                │
├─────────────────────────────────────────────────────────┤
│   INSIGHTS (AI-generated text block)                    │
│   • "Entertainment up 35% vs last month"               │
│   • "On track for 24% savings rate (target: 20%)"      │
│   • "Food & Dining: 3 days left, {currency}45 budget"  │
└─────────────────────────────────────────────────────────┘
```

## Plotly Global Config

```python
PLOTLY_CONFIG = {
    "template": "plotly_white",
    "font_family": "Inter, Arial, sans-serif",
    "font_size": 13,
    "include_plotlyjs": True,   # standalone HTML, no CDN dependency
    "full_html": True,
}

# Category color map — consistent across all charts
CATEGORY_COLORS = {
    "Food & Dining":  "#FF6B6B",
    "Transport":      "#4ECDC4",
    "Rent/Housing":   "#45B7D1",
    "Utilities":      "#96CEB4",
    "Entertainment":  "#FFEAA7",
    "Health":         "#DDA0DD",
    "Shopping":       "#98D8C8",
    "Subscriptions":  "#F7DC6F",
    "Education":      "#BB8FCE",
    "Savings":        "#52BE80",
    "Miscellaneous":  "#AEB6BF",
}
```

## Chart 1: Spending by Category (Donut)

```python
fig = px.pie(
    values=amounts,
    names=categories,
    hole=0.4,
    color=categories,
    color_discrete_map=CATEGORY_COLORS,
    title="Spending by Category",
)
fig.update_traces(
    textposition="inside",
    textinfo="percent+label",
    hovertemplate="%{label}: %{value} (%{percent})<extra></extra>",
)
```

**When to show:** Always (requires at least 1 logged expense).
**Fallback:** "No expenses logged yet this month."

## Chart 2: Budget vs Actual (Grouped Bar)

```python
fig = go.Figure()
fig.add_trace(go.Bar(name="Budget", x=categories, y=budgets, marker_color="#5B9BD5"))
fig.add_trace(go.Bar(
    name="Actual",
    x=categories,
    y=actuals,
    marker_color=[
        "#E74C3C" if actual > budget else "#27AE60"
        for actual, budget in zip(actuals, budgets)
    ],
))
fig.update_layout(barmode="group", title="Budget vs Actual by Category")
```

**Color logic:** Green bar = under budget, Red bar = over budget.

## Chart 3: Spending Trend (Line)

```python
# Single month: weekly aggregation (Mon–Sun buckets)
# Multi-month (2+ months history): monthly totals

fig = px.line(
    df,
    x="period",      # "Week 1", "Week 2" OR "Jan", "Feb", "Mar"
    y="amount",
    markers=True,
    title="Spending Trend",
    color_discrete_sequence=["#5B9BD5"],
)
fig.update_traces(
    hovertemplate="%{x}: %{y}<extra></extra>",
    line=dict(width=2.5),
    marker=dict(size=8),
)
```

## Chart 4: Top 5 Expenses Table

Rendered as styled HTML `<table>` (not Plotly table — lighter weight):

```html
<table class="expenses-table">
  <thead><tr><th>Date</th><th>Description</th><th>Category</th><th>Amount</th></tr></thead>
  <tbody><!-- top 5 rows by amount descending --></tbody>
</table>
```

**CSS:** zebra striping, `font-family: monospace` for amounts, right-align amount column.

## Insights Block

AI-generated text rendered as styled `<ul>` below charts. Max 5 bullets.

**Insight templates:**
```
• "{Category} is your biggest spend at {pct}% of variable budget"
• "{Category} is {pct}% over budget — consider reducing"
• "You're on track for {pct}% savings rate (target: {goal_pct}%)"
• "{Category} up {pct}% compared to last month"
• "{N} days left in month, {currency}{remaining} remaining overall"
```

**Generation logic:** Compare actuals vs budget vs prior month (if available). Surface top 3–5 most actionable findings.

## Output File

```
output/finance-dashboard-{YYYY-MM}.html
```

- Standalone HTML (plotly.js bundled inline — ~3MB, opens offline)
- Responsive via `fig.update_layout(autosize=True)` + CSS `max-width: 100%`
- Overwrite if regenerated for same month
