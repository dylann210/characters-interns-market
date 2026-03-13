# Example: Setup Mode — First-Time Budget Creation

**Scenario:** Alex, new user, no profile exists. Sets up a $5,500/month budget with a 20% savings goal.

---

## Conversation

**User:** Hey, I want to track my finances this month.

**James:** No profile found — let's build your budget. What currency do you use? (e.g., USD, EUR, GBP)

---

**User:** USD

**James:** Got it. What's your monthly income after tax?

---

**User:** $5,000 salary. I also do some freelance work, usually around $500.

**James:** Total income: **$5,500/month**. Any fixed monthly expenses? Things like rent, car payments, insurance — tell me the item and amount.

---

**User:** Rent $1,200, car payment $350, insurance $150, subscriptions $50

**James:** Fixed expenses: **$1,750/month**. That leaves $3,750 disposable.

Any financial goals? (e.g., "save 20%", "pay off debt $200/month", or skip to use defaults)

---

**User:** I want to save 20% of my income

**James:** Savings target: **$1,100/month** (20% of $5,500).

Variable spending budget: **$2,650/month**

Want to customize how that splits across categories, or use the default split?

---

**User:** Default is fine

**James:** Here's your March budget:

| Category | Budget |
|---|---|
| 🍽️ Food & Dining | $663 |
| 🚗 Transport | $398 |
| 🎬 Entertainment | $398 |
| 🛍️ Shopping | $398 |
| 🏥 Health | $265 |
| 📚 Education | $265 |
| 💰 Miscellaneous | $265 |
| **Variable Total** | **$2,652** |
| Fixed (Rent + Car + Insurance + Subs) | $1,750 |
| Savings | $1,100 |
| **Total** | **$5,502** ✓ |

Profile saved. Start logging with something like: `"coffee 4.5"` or `"groceries 85"`

---

## State Files Generated

**`state/profile.json`**
```json
{
  "name": "Alex",
  "currency": "USD",
  "monthly_income": 5000,
  "side_income": 500,
  "fixed_expenses": [
    {"item": "Rent", "amount": 1200},
    {"item": "Car payment", "amount": 350},
    {"item": "Insurance", "amount": 150},
    {"item": "Subscriptions", "amount": 50}
  ],
  "goals": {
    "savings_rate": 0.20
  }
}
```

**`state/budget-2026-03.json`** (abbreviated)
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
    "Food & Dining": {"budget": 663, "spent": 0},
    "Transport":     {"budget": 398, "spent": 0},
    "Entertainment": {"budget": 398, "spent": 0},
    "Shopping":      {"budget": 398, "spent": 0},
    "Health":        {"budget": 265, "spent": 0},
    "Education":     {"budget": 265, "spent": 0},
    "Miscellaneous": {"budget": 265, "spent": 0}
  }
}
```
