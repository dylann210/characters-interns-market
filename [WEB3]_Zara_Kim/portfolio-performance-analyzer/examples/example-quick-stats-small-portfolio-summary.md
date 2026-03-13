# Example: Quick Stats — Small Portfolio (20 Trades)

**Mode:** Quick Stats | **Exchange:** Binance | **Pairs:** BTC/USDT, ETH/USDT, SOL/USDT

---

## User Prompt

> "Analyze my trades" + attaches `binance-spot-jan2024.csv` (20 rows)

---

## Agent Actions

**Step 1 — Parse CSV**
```bash
python3 scripts/portfolio-parse-trade-history-csv.py binance-spot-jan2024.csv
```
```
Detected exchange: binance
Total rows: 20
Parsed 20 trades (0 errors)
Output: output/trades_normalized.json
```

**Step 2 — Calculate Metrics**
```bash
python3 scripts/portfolio-calculate-performance-metrics.py
```
```
Loaded 20 trades from output/trades_normalized.json
Closed trades (FIFO matched): 13
```

---

## Output — Text Summary

```
========================================
Total PnL:      +$1,250.00
ROI:            +8.30%
Win Rate:       65.0%
Profit Factor:  1.87
Sharpe Ratio:   1.20
Max Drawdown:   -12.00%
Avg Hold Time:  4.2h
========================================
Closed trades: 13  |  Open positions: 7
Gross profit:  $2,340.00
Gross loss:    $1,090.00

Best trade:   BTC/USDT  +$430.00 (+5.1%)  held 6.5h  [2024-01-18]
Worst trade:  SOL/USDT  -$180.00 (-3.2%)  held 1.2h  [2024-01-22]
========================================
```

---

## Zara's Read

> Win rate acceptable at 65%. Profit factor 1.87 — earning $1.87 for every $1 lost, sustainable but not exceptional.
> Sharpe 1.20 = decent risk-adjusted return for short-hold spot trading.
> Max drawdown -12% within normal range. 7 open positions not counted — close them before claiming full ROI.
