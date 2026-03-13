---
title: Real Test Report — Personal Finance Tracker
date: 2026-03-11
tester: claude-sonnet-4-6
status: PASSED
---

# Real Test Report: All Modes Verified

**Date:** 2026-03-11 | **Environment:** Python 3.14.3, plotly 6.6.0 | **Branch:** tiger

---

## Test 1: Setup Mode — Profile & Budget Schema

**State checked:** `state/profile.json`, `state/budget-2026-03.json`

| Check | Result |
|---|---|
| profile.json created with correct schema | PASS |
| Budget math: income - fixed = disposable | PASS (5500 - 1800 = 3700 ✓) |
| Savings allocated (20% of disposable) | PASS (3700 × 0.2 = 740 ✓) |
| Variable budget = disposable - savings | PASS (3700 - 740 = 2960 ✓) |
| Category budgets sum == variable_budget | PASS (sum = 2960 ✓) |

**Profile schema:**
```json
{"currency": "USD", "monthly_income": 5500, "name": "Test User"}
```

---

## Test 2: Log Mode — save-expense-entry.py

### Test 2a: Single expense
```bash
echo '{"entries":[{"date":"2026-03-11","description":"Coffee","amount":4.50,"category":"Food & Dining"}]}' \
  | python3 scripts/save-expense-entry.py
# → {"saved": 1, "month": "2026-03", "total_entries": 12}
```
**PASS** — entry appended, total_entries incremented correctly.

### Test 2b: Batch log (3 items)
```bash
# Lunch 12, Parking 5, Groceries 60 — all in one call
# → {"saved": 3, "month": "2026-03", "total_entries": 15}
```
**PASS** — all 3 entries saved in single script call.

### Test 2c: 80% budget warning triggered (Food & Dining)
- Budget: $740 | Added $350 dinner → total Food = $640.50 = **87% used**
- `load-financial-profile-and-history.py` reports `pct_used: 87` → agent can detect and warn.

**PASS** — 80% threshold crossed, data reflects correctly.

### Test 2d: Over-budget alert triggered (Shopping)
- Budget: $444 | Added $200 shoes → total Shopping = $499.99 = **113% used**
- `pct_used: 113` returned by loader → over-budget state confirmed.

**PASS** — over-budget detected via pct_used > 100.

### Test 2e: Large batch (20 items)
```bash
# 20 Miscellaneous items, amounts $5.00–$14.50
# → {"saved": 20, "month": "2026-03", "total_entries": 37}
```
**PASS** — script handles 20-item batch without crash.

---

## Test 3: Report Mode — Dashboard Generation

### Test 3a: load-financial-profile-and-history.py
```bash
python3 scripts/load-financial-profile-and-history.py --month 2026-03
```
**Output verified:** JSON with `profile`, `budget`, `expenses_summary`, `budget_status`, `previous_month`.

| Check | Result |
|---|---|
| Profile loaded correctly | PASS |
| budget_status per-category correct | PASS |
| total_spent calculated from entries | PASS ($700.97 from 11 original entries) |
| previous_month: null (no Feb data) | PASS |

### Test 3b: generate-monthly-finance-dashboard.py
```bash
python3 scripts/generate-monthly-finance-dashboard.py --month 2026-03
# → {"output": ".../output/finance-dashboard-2026-03.html"}
```
**File created:** `output/finance-dashboard-2026-03.html` (27KB)

### Test 3c: HTML Content Verification
| Check | Result |
|---|---|
| Plotly library loaded | PASS |
| Pie/donut chart present (`"type": "pie"`) | PASS |
| Bar chart present | PASS |
| Line/scatter chart present | PASS |
| Category data (Food & Dining) present | PASS |
| Shopping over-budget ($499.99) in HTML | PASS |
| Red/color coding for over-budget | PASS |
| Summary scorecard with income/spend data | PASS |
| File path: `output/finance-dashboard-{YYYY-MM}.html` | PASS |

**Dashboard opened in browser** — all chart types rendered correctly.

---

## Test 4: Edge Cases

### Edge 4a: No data for month
```bash
python3 scripts/load-financial-profile-and-history.py --month 2020-01
# → budget: null, expenses_summary: {total_spent: 0, by_category: {}, entry_count: 0}
```
**PASS** — graceful null handling, no crash.

### Edge 4b: Report with no expenses
```bash
python3 scripts/generate-monthly-finance-dashboard.py --month 2020-01
# → HTML file created (empty charts, no crash)
```
**PASS** — dashboard generates even with no data.

### Edge 4c: Invalid amount input
```bash
echo '{"entries":[{"date":"2026-03-11","description":"coffee","amount":"abc","category":"Food & Dining"}]}' \
  | python3 scripts/save-expense-entry.py
# → exit 1: {"error": "No valid entries", "details": ["entry[0]: invalid amount 'abc'"]}
```
**PASS** — validation catches bad input, returns structured error, exits with code 1.

### Edge 4d: Large batch (20+ items)
Already tested in Test 2e — **PASS**.

---

## Cleanup

- Restored `state/expenses-2026-03.json` to original 11 entries (test entries removed)
- Removed temporary `output/finance-dashboard-2020-01.html`
- Final clean dashboard regenerated at `output/finance-dashboard-2026-03.html`

---

## Summary

| Test Group | Status |
|---|---|
| Test 1: Setup Mode | ✅ PASS |
| Test 2: Log Mode (single, batch, 80% warn, over-budget, large batch) | ✅ PASS |
| Test 3: Report Mode (loader, dashboard, HTML content) | ✅ PASS |
| Test 4: Edge Cases (no data, no expenses, invalid input, large batch) | ✅ PASS |

**All scripts produce real output. No mock data. No crashes. Pipeline fully verified.**

---

## Unresolved Questions

- None. All tests passed cleanly.
