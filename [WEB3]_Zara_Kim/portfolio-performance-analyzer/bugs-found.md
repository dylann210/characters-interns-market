# Portfolio Performance Analyzer — Bug Report

**Date:** 2026-03-12
**Test input:** 6-trade Binance CSV (3 BUY/SELL pairs: BTC, ETH, SOL)

---

## Test Results Summary

| # | Test | Result |
|---|------|--------|
| 1 | Parse CSV — Binance happy path | ✅ PASS |
| 2 | Parse CSV — nonexistent file | ✅ PASS |
| 3 | Calculate metrics — PnL/ROI/Win Rate logic | ✅ PASS (with bug, see BUG-1) |
| 4 | Full pipeline — HTML dashboard | ✅ PASS |
| 5 | Edge case — only buys (no sells) | ✅ PASS (with bugs, see BUG-2, BUG-3) |

All 5 test cases ran without crashes. 3 bugs found.

---

## Bugs Found

### BUG-1: Sharpe Ratio inflated — wrong return base in `calc_sharpe()`

**File:** `portfolio-calculate-performance-metrics.py:127–155`
**Severity:** Medium
**Symptom:** Sharpe Ratio = 10.01 for a simple 3-trade portfolio spanning 26 days.

**Root cause:**
`calc_sharpe()` computes "daily returns" as relative changes in **cumulative PnL** values:
```python
daily_returns.append((equity_values[i] - prev) / abs(prev))
```
With equity curve `[191.4, 782.0, 422.85]`, the first "return" is `(782.0 - 191.4) / 191.4 = +308%`. Using cumulative PnL as the denominator instead of portfolio value (initial_capital + cumulative_pnl) makes large early gains create an extreme return, inflating Sharpe wildly.

**Observed:** Sharpe = 10.01 (industry-standard "exceptional" is anything above 3)
**Expected:** Sharpe should be based on portfolio-value returns, requiring an initial capital baseline.

---

### BUG-2: "Period:" renders empty in HTML when no closed trades

**File:** `portfolio-generate-html-dashboard.py:165–171`
**Severity:** Low
**Symptom:** Subtitle shows `"Trades: 0 closed | Period:"` with nothing after the colon.

**Root cause:**
`period` is built from `equity_curve.dates`. When no trades are closed, `dates = []` → `period = ""`. No fallback is applied.

```python
period = ""
if dates:
    ...  # only set if dates exist
```

**Observed:** `Generated: 2026-03-12 15:08 | Trades: 0 closed | Period:`
**Expected:** `Period: N/A` or hide the Period field entirely.

---

### BUG-3: Max Drawdown card displays `-0.00%` for zero drawdown

**File:** `portfolio-generate-html-dashboard.py:58`
**Severity:** Low
**Symptom:** Max Drawdown card shows `-0.00%` when drawdown is 0 (only-buys case).

**Root cause:**
The card value hardcodes a `-` prefix before the formatted number:
```python
("Max Drawdown", f"-{m['max_drawdown_pct']:.2f}%", ...)
```
When `max_drawdown_pct = 0`, this renders as `-0.00%`. Negative sign before zero is misleading.

**Observed:** Card displays `-0.00%`
**Expected:** `0.00%` or `-` / `N/A` when no closed trades.

---

## Verified Correct Behavior

- Auto-detect exchange = `binance` ✅
- 6 trades normalized with correct fields ✅
- PnL: BTC +$191.40, ETH +$590.60, SOL -$359.15, Total +$422.85 ✅
- ROI 3.17%, Win Rate 66.7%, Profit Factor 2.18 ✅
- Equity curve: 3 data points ✅
- HTML: all 4 sections (Equity Curve, Monthly PnL, Best Trades, Worst Trades) present ✅
- Graceful error on missing file, exit code 1 ✅
- Only-buys: no crash, warning printed, 0 closed trades reported ✅
- Best/Worst Trades tables: fallback message rendered for 0-trade case ✅
