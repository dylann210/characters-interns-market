# Personal Finance Tracker

> Log expenses, plan monthly budgets, and generate interactive spending dashboards. No API keys. Fully local.

## Features

- **MODE 1 — Setup:** Enter income, fixed costs, and goals once → skill auto-allocates a monthly budget by category
- **MODE 2 — Log:** Paste expenses in any format → skill categorizes and tracks remaining budget per category
- **MODE 3 — Report:** Request a summary → skill generates an interactive HTML dashboard with spending charts

---

## Quick Start

First time? Just say anything finance-related. The skill detects no profile and starts setup:

```
You: I want to track my expenses

Skill: Let's set up your budget. What currency do you use?
You: USD

Skill: What's your monthly income (after tax)?
You: 4500

Skill: Any fixed monthly expenses? (rent, utilities, subscriptions)
You: Rent 1200, Internet 50, Netflix 15

Skill: Any savings goals?
You: Save 20% each month

→ Profile saved. Budget allocated:
   Housing       $1,200  (27%)
   Food          $600    (13%)
   Transport     $300    (7%)
   Entertainment $150    (3%)
   Savings       $900    (20%)
   Misc          $350    (8%)
   Remaining     $1,000  (22%)
```

---

## Usage Examples

### Log a Single Expense

```
Coffee 5.50
```
```
Logged Food & Dining $5.50. Remaining: $524.50/$600 (87%)
```

### Batch Log

```
Lunch 12, uber 8, groceries 45
```
```
Logged 3 expenses — $65.00 total.
  Food & Dining   $57.00  |  Budget remaining: 79%
  Transport        $8.00  |  Budget remaining: 91%
```

### CSV Import (Bank Export)

```
Date,Description,Amount
2026-03-01,Supermarket,67.30
2026-03-02,Netflix,15.00
2026-03-03,Gas station,48.00
```
```
Imported 3 transactions — $130.30 total across 3 categories.
```

### Request a Report

```
Show my monthly report
```
```
Generating dashboard for March 2026...

Key insights:
- Spent $1,240 of $2,600 budget (48%) — on track
- Top category: Food & Dining ($320, 53% of allocation)
- Savings rate: 18% vs 20% target — slightly behind
- Transport: 84% used with 12 days left — watch this

Dashboard saved: output/finance-dashboard-2026-03.html
Open in any browser to explore charts.
```

---

## Dashboard Preview

The HTML dashboard includes:

- **Donut chart** — spending by category vs budget allocation
- **Bar chart** — daily spending timeline for the month
- **Budget gauge** — per-category progress bars (green/yellow/red)
- **Savings tracker** — actual vs target savings rate

All charts are interactive (hover for values, click to filter). File is self-contained — no internet required to open.

---

## Requirements

```bash
pip install plotly pandas
```

- Python 3.8+
- No API keys, no accounts, no cloud sync

---

## Limitations

- **No bank API integration** — expenses must be entered manually or pasted as CSV
- **No real-time sync** — all data stays local in `state/`; no mobile app or cloud backup
- **Exchange rates are approximate** — the LLM estimates currency conversions; do not use for accounting records
- **Dashboard is a static snapshot** — the HTML file captures data at generation time; it does not update automatically

---

## File Structure

```
personal-finance-tracker/
├── SKILL.md                          # Agent instructions (do not edit)
├── README.md                         # This file
├── scripts/
│   ├── save-expense-entry.py
│   ├── load-financial-profile-and-history.py
│   └── generate-monthly-finance-dashboard.py
├── state/                            # User data (auto-created)
│   ├── profile.json
│   ├── budget-YYYY-MM.json
│   └── expenses-YYYY-MM.json
├── output/                           # Generated dashboards
│   └── finance-dashboard-YYYY-MM.html
└── references/                       # Detailed specs for agent
```
