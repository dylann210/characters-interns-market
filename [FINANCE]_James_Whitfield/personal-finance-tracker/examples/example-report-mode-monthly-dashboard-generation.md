# Example: Report Mode — Monthly Dashboard Generation

**Scenario:** End of March. Alex requests a full report. Previous month (February) data exists for trend comparison.

---

## Conversation

**User:** Show me my March report

**James:** Generating your March dashboard...

```bash
python scripts/load-financial-profile-and-history.py --month 2026-03
python scripts/generate-monthly-finance-dashboard.py --month 2026-03
```

Dashboard saved: `output/finance-dashboard-2026-03.html`

---

**Here's your March summary:**

**Overall**
- Spent **$2,847** of $2,650 variable budget — **7% over** ($197)
- Savings: **$905** (16.5% of income vs 20% target — short by $195)

**By Category**

| Category | Budget | Spent | Status |
|---|---|---|---|
| 🍽️ Food & Dining | $663 | $612 | ✅ 92% |
| 🚗 Transport | $398 | $187 | ✅ 47% |
| 🎬 Entertainment | $398 | $403 | 🚨 +$5 over |
| 🛍️ Shopping | $398 | $462 | 🚨 +$64 over |
| 🏥 Health | $265 | $90 | ✅ 34% |
| 📚 Education | $265 | $69 | ✅ 26% |
| 💰 Miscellaneous | $265 | $210 | ✅ 79% |

**Top insights:**
- Shopping and Entertainment both ran over — together $69 excess
- Transport came in well under budget ($211 saved vs allocation)
- Health spending low — either a healthy month or deferred checkups

**vs February:**
- Food & Dining: ↓ $48 (improved)
- Shopping: ↑ $134 (headphones + clothing spike)
- Transport: ↓ $95 (fewer rides)
- Overall: ↑ $203 more spent than February

Open `output/finance-dashboard-2026-03.html` in any browser for the full interactive view.

---

## Dashboard Contents (HTML Output)

The generated `finance-dashboard-2026-03.html` includes:

**Charts (Plotly, interactive)**
- Donut chart — spending by category vs budget
- Bar chart — budget vs actual per category (highlights over-budget in red)
- Line chart — daily cumulative spend across the month
- Month-over-month comparison bars (Feb vs Mar) for each category

**Summary Table**
- Each category: budgeted, spent, remaining, % used
- Color-coded rows: green (< 80%), amber (80–99%), red (over budget)

**Key Metrics Panel**
- Total income / total spent / net saved
- Savings rate: actual vs target
- Biggest expense day (March 9 — $385)
- Most over-budget category: Shopping (+$64)

---

## State at Report Time

**`state/expenses-2026-03.json`** (sample)
```json
{
  "month": "2026-03",
  "entries": [
    {"date": "2026-03-03", "description": "Coffee", "amount": 4.50, "category": "Food & Dining"},
    {"date": "2026-03-03", "description": "Lunch", "amount": 15.00, "category": "Food & Dining"},
    {"date": "2026-03-03", "description": "Uber", "amount": 12.00, "category": "Transport"},
    {"date": "2026-03-05", "description": "Groceries", "amount": 85.50, "category": "Food & Dining"},
    {"date": "2026-03-07", "description": "Dinner out", "amount": 65.00, "category": "Food & Dining"},
    {"date": "2026-03-07", "description": "Movie tickets", "amount": 30.00, "category": "Entertainment"},
    {"date": "2026-03-09", "description": "Headphones", "amount": 120.00, "category": "Shopping"},
    {"date": "2026-03-09", "description": "Jacket", "amount": 55.00, "category": "Shopping"}
  ]
}
```

**`state/budget-2026-03.json`** (final state)
```json
{
  "period": "2026-03",
  "currency": "USD",
  "total_income": 5500,
  "fixed_expenses_total": 1750,
  "disposable_income": 3750,
  "savings_allocated": 1100,
  "variable_budget": 2650,
  "categories": {
    "Food & Dining": {"budget": 663, "spent": 612},
    "Transport":     {"budget": 398, "spent": 187},
    "Entertainment": {"budget": 398, "spent": 403},
    "Shopping":      {"budget": 398, "spent": 462},
    "Health":        {"budget": 265, "spent": 90},
    "Education":     {"budget": 265, "spent": 69},
    "Miscellaneous": {"budget": 265, "spent": 210}
  }
}
```
