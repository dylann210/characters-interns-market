# Budget Allocation Methodology & Category Definitions

## Default Spending Categories (10)

| Icon | Category | Keywords for Auto-Detection |
|------|----------|-----------------------------|
| 🍽️ | Food & Dining | meal, coffee, grocery, groceries, restaurant, delivery, lunch, dinner, breakfast, cafe, food |
| 🚗 | Transport | uber, grab, taxi, fuel, gas, parking, toll, bus, train, metro, rideshare, transit |
| 🏠 | Rent/Housing | rent, mortgage, property tax, maintenance, landlord, housing |
| 💡 | Utilities | electricity, water, internet, phone, bill, utility, broadband, mobile plan |
| 🎬 | Entertainment | movie, game, cinema, hobby, netflix, spotify, concert, bar, party, streaming |
| 🏥 | Health | gym, medical, doctor, pharmacy, insurance, dental, clinic, hospital, medicine |
| 🛍️ | Shopping | clothing, clothes, electronics, household, personal care, amazon, shopee |
| 📱 | Subscriptions | software, app, membership, saas, magazine, annual fee, subscription |
| 📚 | Education | course, book, training, certification, udemy, coursera, tuition, workshop |
| 💰 | Savings | savings, investment, fund, etf, stock, retirement, deposit |

**Note:** Categories are currency-agnostic and region-neutral by design.

## Auto-Categorization Rules

Priority order (first match wins):

```
1. Exact keyword match (case-insensitive)
   "uber" → Transport, "netflix" → Subscriptions

2. Partial keyword match in description
   "dinner with team" → Food & Dining
   "amazon purchase" → Shopping

3. Amount heuristics (flag for confirmation, not block)
   Single item > 1000 units → flag: "Is this a large purchase? Which category?"

4. Learned corrections (remembered per session/profile)
   User corrects "gym membership" from Subscriptions → Health
   Next time "gym" → Health automatically

5. Unknown → default to "Shopping" + notify:
   "Logged as Shopping — type 'correct [category]' to reclassify"
```

## Budget Allocation Formula

```
Total Income = monthly_income + side_income

Fixed Deductions = sum(fixed_expenses[].amount)

Disposable Income = Total Income - Fixed Deductions

Savings Allocation = Disposable Income × savings_rate_target (from goals)

Variable Budget = Disposable Income - Savings Allocation
```

### Variable Budget Split

**User-defined (preferred):** User specifies percentage per category during setup.

**Default split (when user skips customization):**
```
Food & Dining:   25%
Transport:       15%
Entertainment:   15%
Shopping:        15%
Health:          10%
Education:        10%
Miscellaneous:    10%
```

Subscriptions and Utilities are typically covered in fixed_expenses — if not, fold into Miscellaneous.

### Goal Priority Logic

```
Goals applied in order:
  1. Mandatory savings (e.g., "save 20% of income") → deducted first
  2. Debt payoff target → deducted second
  3. Specific fund contribution (e.g., "emergency fund +$200/month") → third
  4. Remaining → variable budget for daily spending
```

If goals consume more than 60% of disposable income, warn user:
`"Your goals leave only {currency}{amount}/month for variable spending. Adjust?"`

## Budget State File Schema

Saved as `state/budget-{YYYY-MM}.json`:

```json
{
  "period": "2026-03",
  "currency": "USD",
  "total_income": 5500,
  "fixed_expenses_total": 1800,
  "disposable_income": 3700,
  "savings_allocated": 740,
  "variable_budget": 2960,
  "categories": {
    "Food & Dining":   {"budget": 740, "spent": 0},
    "Transport":       {"budget": 444, "spent": 0},
    "Entertainment":   {"budget": 444, "spent": 0},
    "Shopping":        {"budget": 444, "spent": 0},
    "Health":          {"budget": 296, "spent": 0},
    "Education":       {"budget": 296, "spent": 0},
    "Miscellaneous":   {"budget": 296, "spent": 0}
  },
  "generated_at": "2026-03-01T00:00:00"
}
```

## Monthly Reset Behavior

- At start of new month: carry forward profile.json, generate new budget-{YYYY-MM}.json
- Expenses log stored separately in `state/expenses-{YYYY-MM}.json` (JSON with entries array)
- Prior months kept for trend analysis in REPORT mode
- No automatic deletion of historical data
