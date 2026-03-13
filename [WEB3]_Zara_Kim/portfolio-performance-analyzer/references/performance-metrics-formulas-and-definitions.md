# Performance Metrics: Formulas and Definitions

All metrics operate on **closed trades** (matched buy-sell pairs via FIFO).

---

## Trade Pairing — FIFO Logic

Match buys to sells per pair in chronological order.

```
trade_pair = {
  pair, buy_time, sell_time,
  buy_price, sell_price, quantity,
  pnl, hold_time_hours
}
```

```python
from collections import deque

def fifo_pair_trades(trades: list[dict]) -> list[dict]:
    buy_queues = {}  # pair -> deque of (price, qty, timestamp)
    closed = []
    for t in sorted(trades, key=lambda x: x["timestamp"]):
        p = t["pair"]
        if t["side"] == "buy":
            buy_queues.setdefault(p, deque()).append(t)
        elif t["side"] == "sell" and p in buy_queues and buy_queues[p]:
            buy = buy_queues[p].popleft()
            pnl = (t["price"] - buy["price"]) * t["quantity"] - t["fee"] - buy["fee"]
            hold_h = (t["timestamp"] - buy["timestamp"]).total_seconds() / 3600
            closed.append({**t, "buy_price": buy["price"], "pnl": pnl, "hold_hours": hold_h})
    return closed
```

---

## Core Metrics

### Realized PnL
```
pnl_per_trade = (sell_price - buy_price) × quantity - buy_fee - sell_fee
total_pnl     = sum(pnl_per_trade for all closed trades)
```

### ROI %
```
total_invested = sum(buy_price × quantity for all closed trades)
roi_pct = (total_pnl / total_invested) × 100
```

### Win Rate %
```
winning_trades = count(trades where pnl > 0)
win_rate_pct   = (winning_trades / total_closed_trades) × 100
```

### Profit Factor
```
gross_profit = sum(pnl for trades where pnl > 0)
gross_loss   = abs(sum(pnl for trades where pnl < 0))
profit_factor = gross_profit / gross_loss
# > 1.0 = profitable overall; > 2.0 = strong
```

### Average Hold Time
```
avg_hold_hours = mean(hold_hours for all closed trades)
# Display as: Xh Ym or X days
```

---

## Risk-Adjusted Metrics

### Daily Returns Series
```python
# Build daily equity curve first
daily_pnl = group closed trades by date → sum pnl per day
equity_curve = cumulative_sum(daily_pnl)
daily_returns = equity_curve.pct_change().dropna()
```

### Sharpe Ratio (annualized, risk-free = 0)
```
sharpe = mean(daily_returns) / std(daily_returns) × sqrt(365)
# Interpretation: > 1 = good, > 2 = excellent
```

### Max Drawdown %
```python
def max_drawdown(equity_curve: list[float]) -> float:
    peak = equity_curve[0]
    max_dd = 0.0
    for value in equity_curve:
        if value > peak:
            peak = value
        dd = (peak - value) / peak * 100
        if dd > max_dd:
            max_dd = dd
    return max_dd  # positive number, e.g. 23.5 means -23.5%
```

---

## Ranking Metrics

### Best / Worst Trades (Top 5 each)
```
sorted by pnl DESC → top 5 = best trades
sorted by pnl ASC  → top 5 = worst trades
Fields: pair, entry_date, exit_date, pnl, roi_pct, hold_hours
```

### Monthly PnL
```python
monthly_pnl = {}
for trade in closed_trades:
    month_key = trade["sell_time"].strftime("%Y-%m")
    monthly_pnl[month_key] = monthly_pnl.get(month_key, 0) + trade["pnl"]
```

---

## Metric Display Reference

| Metric | Format | Good Threshold |
|--------|--------|----------------|
| Total PnL | +$1,234.56 | > 0 |
| ROI % | +12.34% | > 0 |
| Win Rate | 65.4% | > 50% |
| Sharpe Ratio | 1.85 | > 1.0 |
| Max Drawdown | -23.5% | < 20% |
| Profit Factor | 2.14 | > 1.5 |
| Avg Hold Time | 4h 32m | — |

Color rule: green if above good threshold, red if below. Gray if neutral/N/A.

---

## Notes

- **Fees** included in PnL by default (realistic net performance)
- **Partial fills** treated as separate trades before FIFO pairing
- **Unrealized positions** (open buys without matching sell) are excluded from all metrics
- **Minimum data requirement**: at least 1 closed trade pair to compute any metric
