"""Generate text insights for the finance dashboard."""

from datetime import datetime

from finance_dashboard_config import FONT_FAMILY, get_currency_symbol


def generate_insights(expenses_summary, budget_data, profile, prev_month, month_str):
    """Generate text insights as HTML list. Returns empty string if no insights."""
    insights = []
    by_cat = expenses_summary.get("by_category", {})
    total_spent = expenses_summary.get("total_spent", 0)
    currency = get_currency_symbol(profile.get("currency", "USD"))
    income = profile.get("monthly_income", 0)

    # Biggest category
    if by_cat and total_spent > 0:
        top_cat = max(by_cat, key=by_cat.get)
        pct = round(by_cat[top_cat] / total_spent * 100)
        insights.append(
            f"{top_cat} is your biggest spend at {pct}% of total spending"
        )

    # Over-budget categories
    if budget_data and "categories" in budget_data:
        for cat, cat_data in budget_data["categories"].items():
            budget_amt = cat_data.get("budget", 0)
            spent = by_cat.get(cat, 0)
            if budget_amt > 0 and spent > budget_amt:
                over_pct = round((spent - budget_amt) / budget_amt * 100)
                insights.append(
                    f"{cat} is {over_pct}% over budget — consider reducing"
                )

    # Savings rate
    if income > 0:
        saved = income - total_spent
        savings_pct = round(saved / income * 100)
        insights.append(
            f"On track for {savings_pct}% savings rate this month"
        )

    # Previous month comparison
    if prev_month and prev_month.get("summary"):
        prev_total = prev_month["summary"].get("total_spent", 0)
        if prev_total > 0 and total_spent > 0:
            change_pct = round((total_spent - prev_total) / prev_total * 100)
            direction = "up" if change_pct > 0 else "down"
            insights.append(
                f"Total spending is {direction} {abs(change_pct)}% vs last month"
            )

    # Days remaining in current month
    try:
        year, mon = int(month_str[:4]), int(month_str[5:7])
        if mon == 12:
            days_in_month = (datetime(year + 1, 1, 1) - datetime(year, mon, 1)).days
        else:
            days_in_month = (datetime(year, mon + 1, 1) - datetime(year, mon, 1)).days
        today = datetime.now()
        if today.year == year and today.month == mon:
            days_left = days_in_month - today.day
            if budget_data:
                total_budget = sum(
                    c.get("budget", 0)
                    for c in budget_data.get("categories", {}).values()
                )
                remaining = round(total_budget - total_spent, 2)
                insights.append(
                    f"{days_left} days left in month, {currency}{remaining:,.2f} remaining in budget"
                )
    except (ValueError, TypeError):
        pass

    if not insights:
        return ""

    items = "\n".join(f"<li>{i}</li>" for i in insights[:5])
    return f"""
    <div style="background:#f0f4f8;border-radius:8px;padding:16px 24px;margin:20px 0;
                font-family:{FONT_FAMILY}">
      <h3 style="margin:0 0 10px 0;color:#2C3E50">Insights</h3>
      <ul style="margin:0;padding-left:20px;line-height:1.8">{items}</ul>
    </div>
    """
