# Example: Full Dashboard — Q4 Quarterly Review (200+ Trades)

**Mode:** Full Dashboard | **Exchange:** OKX | **Period:** Oct–Dec 2024 | **Pairs:** BTC/USDT, ETH/USDT, SOL/USDT, BNB/USDT

---

## User Prompt

> "Full dashboard for Q4 review" + attaches `okx-q4-2024.csv` (213 rows)

---

## Agent Actions

**Step 1 — Parse CSV**
```bash
python3 scripts/portfolio-parse-trade-history-csv.py okx-q4-2024.csv
```
```
Detected exchange: okx
Total rows: 213
Parsed 213 trades (0 errors)
Output: output/trades_normalized.json
```

**Step 2 — Calculate Metrics**
```bash
python3 scripts/portfolio-calculate-performance-metrics.py
```
```
Loaded 213 trades from output/trades_normalized.json
Closed trades (FIFO matched): 187

========================================
Total PnL:      +$8,340.00
ROI:            +11.20%
Win Rate:       58.3%
Profit Factor:  1.62
Sharpe Ratio:   0.94
Max Drawdown:   -18.50%
Avg Hold Time:  2.1h
========================================
Output: output/metrics_summary.json
```

**Step 3 — Generate HTML Dashboard**
```bash
python3 scripts/portfolio-generate-html-dashboard.py
```
```
Generated dashboard: output/dashboard_20241231.html
Sections: KPI cards, equity curve (87 days), monthly heatmap (3 months), top/bottom trades
```

---

## Dashboard Output

**Section 1 — KPI Cards**
| Metric | Value | Status |
|--------|-------|--------|
| Total PnL | +$8,340 | ✅ |
| ROI | +11.20% | ✅ |
| Win Rate | 58.3% | ✅ |
| Profit Factor | 1.62 | ✅ |
| Sharpe Ratio | 0.94 | ⚠️ below 1.0 |
| Max Drawdown | -18.5% | ⚠️ near threshold |

**Section 2 — Equity Curve**
Steady climb Oct–Nov, sharp dip mid-Nov (-$3,200 over 4 days), recovery by Dec 1.

**Section 3 — Monthly PnL Heatmap**
| Month | PnL | |
|-------|-----|--|
| Oct 2024 | +$5,980 | 🟢 |
| Nov 2024 | +$420 | 🟡 |
| Dec 2024 | +$1,940 | 🟢 |

**Section 4 — Top / Bottom Trades**

Top 3 winners:
- BTC/USDT +$2,100 (+6.8%) held 18h — Oct 15
- ETH/USDT +$1,640 (+9.2%) held 11h — Oct 28
- SOL/USDT +$280 (+4.1%) held 3.2h — Dec 09

Worst 3 losers:
- BTC/USDT -$1,450 (-4.3%) held 0.8h — Nov 12
- ETH/USDT -$620 (-3.1%) held 2.1h — Nov 14
- BNB/USDT -$340 (-5.7%) held 4.5h — Nov 19

---

## Zara's Verdict

> Profitable quarter. But 72% of total gains came from 3 trades out of 187.
> That's concentration risk, not skill — one bad streak wipes the quarter.
> Sharpe 0.94 below 1.0: return per unit of risk is subpar. High trade count (187 closed) with avg hold 2.1h = overtrading.
> Nov drawdown -18.5% near the 20% warning threshold. Reduce position size or tighten stops.
> Recommendation: cut trade frequency by 50%, focus on high-conviction setups only.
