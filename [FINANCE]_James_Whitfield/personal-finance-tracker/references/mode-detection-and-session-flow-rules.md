# Mode Detection & Session Flow Rules

## Mode Detection Logic

```
User message arrives
  ↓
Profile exists? NO → Mode: SETUP (first-run)
  ↓ YES
Detect intent:
  - "new month", "update budget", "setup", "change income"
    → Mode: SETUP (monthly reset)
  - Amount/expense keywords: "coffee 5", "spent 200", "groceries 85", CSV data
    → Mode: LOG
  - "report", "dashboard", "summary", "how am I doing", "show spending"
    → Mode: REPORT
  - Ambiguous → ask: "Want to log an expense or see your report?"
```

## Mode: SETUP (First-run & Monthly Reset)

**Trigger:** No profile found OR user requests reconfiguration.

**Step-by-step questions:**
```
1. "What currency do you use?" → currency (USD, EUR, GBP, VND, etc.)
2. "What's your monthly income (after tax)?" → monthly_income
3. "Any additional income sources?" → side_income (optional, default 0)
4. "List your fixed monthly expenses (rent, utilities, subscriptions...)"
   → fixed_expenses[] with name, amount, category
5. "What are your financial goals?"
   → goals[] (savings_rate target, debt_payoff amount, specific fund)
6. "Any custom spending categories beyond the defaults?"
   → custom_categories[] (optional)
```

**On completion:**
- Generate budget allocation plan (see budget-allocation-methodology reference)
- Save `state/profile.json` (persistent, updated only on reconfigure)
- Save `state/budget-{YYYY-MM}.json` (monthly, regenerated each period)
- Display budget summary table to user

**Profile JSON schema:**
```json
{
  "currency": "USD",
  "monthly_income": 5500,
  "side_income": 0,
  "fixed_expenses": [
    {"name": "Rent", "amount": 1500, "category": "Rent/Housing"},
    {"name": "Internet", "amount": 50, "category": "Utilities"}
  ],
  "goals": [
    {"type": "savings_rate", "target_pct": 20},
    {"type": "specific_fund", "name": "Emergency Fund", "target": 10000}
  ],
  "custom_categories": [],
  "created_at": "2026-03-01",
  "updated_at": "2026-03-01"
}
```

## Mode: LOG (Expense Entry)

**Trigger:** Message contains amount, expense description, or CSV data.

**Supported input formats:**
- Free text: `"coffee 4.5"`, `"spent 200 on groceries"`, `"dinner with client 85"`
- Structured: `"2026-03-10, uber, 12.50, transport"`
- CSV block: multi-line with header row

**Processing steps:**
```
1. Parse input → extract: date (default today), description, amount, category
2. Auto-categorize by keyword matching (see budget-allocation reference)
3. Run save-expense-entry.py
4. Respond with quick summary:
   "Logged {category} {currency}{amount}. Budget remaining: {currency}{remaining}/{budget} ({pct}%)"
```

**Alert thresholds:**
- Remaining < 20% of category budget → yellow warning
- Remaining < 0 (over budget) → red alert with suggestion to review

**Log entry JSON schema:**
```json
{
  "id": "uuid",
  "date": "2026-03-10",
  "description": "Coffee at Starbucks",
  "amount": 4.5,
  "category": "Food & Dining",
  "auto_categorized": true,
  "created_at": "2026-03-10T08:30:00"
}
```

## Mode: REPORT (Dashboard Generation)

**Trigger:** User asks for summary, dashboard, or spending analysis.

**Processing steps:**
```
1. Run load-financial-profile-and-history.py → loads profile + current month logs
2. Run generate-monthly-finance-dashboard.py → creates HTML dashboard
3. Output file path: output/finance-dashboard-{YYYY-MM}.html
4. Display key findings summary in chat (3-5 bullet insights)
```

**Summary insights format:**
```
📊 March 2026 Summary:
• Spent {currency}{total} of {currency}{budget} ({pct}% of budget)
• Top category: {category} at {currency}{amount}
• Savings rate: {pct}% (target: {goal_pct}%)
• [Any category over 80% of budget] ← warning
• Dashboard saved: output/finance-dashboard-2026-03.html
```

## Ambiguity Resolution

When intent is unclear, ask a single clarifying question — never ask multiple at once.

**Examples:**
- "150" → "Is that an expense? What was it for?"
- "food" → "How much did you spend on food?"
- (empty message) → "Would you like to log an expense, see your monthly report, or update your budget?"
