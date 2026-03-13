#!/usr/bin/env python3
"""Calculate performance metrics from normalized trade JSON using FIFO pairing."""

import argparse
import json
import math
import os
import sys
from collections import deque
from datetime import datetime


def fifo_pair_trades(trades):
    """Match buys to sells per pair in chronological order (FIFO).

    Returns list of closed trade dicts with pnl, hold_hours, etc.
    """
    buy_queues = {}  # pair -> deque of trade dicts
    closed = []

    for t in sorted(trades, key=lambda x: x["timestamp"]):
        pair = t["pair"]
        if t["side"] == "buy":
            buy_queues.setdefault(pair, deque()).append({
                "price": t["price"],
                "quantity": t["quantity"],
                "fee": t["fee"],
                "timestamp": t["timestamp"],
            })
        elif t["side"] == "sell" and pair in buy_queues and buy_queues[pair]:
            sell_qty_remaining = t["quantity"]
            sell_price = t["price"]
            sell_fee = t["fee"]
            sell_ts = datetime.strptime(t["timestamp"], "%Y-%m-%dT%H:%M:%SZ")

            # Match against buy queue, handling partial fills
            while sell_qty_remaining > 1e-10 and buy_queues.get(pair):
                buy = buy_queues[pair][0]
                buy_ts = datetime.strptime(
                    buy["timestamp"], "%Y-%m-%dT%H:%M:%SZ"
                )
                match_qty = min(sell_qty_remaining, buy["quantity"])

                # Proportional fees
                buy_fee_share = (
                    buy["fee"] * (match_qty / buy["quantity"])
                    if buy["quantity"] > 0
                    else 0
                )
                sell_fee_share = (
                    sell_fee * (match_qty / t["quantity"])
                    if t["quantity"] > 0
                    else 0
                )

                pnl = (
                    (sell_price - buy["price"]) * match_qty
                    - buy_fee_share
                    - sell_fee_share
                )
                hold_hours = (sell_ts - buy_ts).total_seconds() / 3600
                invested = buy["price"] * match_qty

                closed.append({
                    "pair": pair,
                    "buy_time": buy["timestamp"],
                    "sell_time": t["timestamp"],
                    "buy_price": buy["price"],
                    "sell_price": sell_price,
                    "quantity": match_qty,
                    "pnl": pnl,
                    "roi_pct": (pnl / invested * 100) if invested > 0 else 0,
                    "hold_hours": hold_hours,
                })

                sell_qty_remaining -= match_qty
                buy["quantity"] -= match_qty
                if buy["quantity"] < 1e-10:
                    buy_queues[pair].popleft()

    return closed


def calc_daily_equity(closed_trades):
    """Build daily equity curve from closed trades (by sell date)."""
    daily_pnl = {}
    for t in closed_trades:
        day = t["sell_time"][:10]  # YYYY-MM-DD
        daily_pnl[day] = daily_pnl.get(day, 0) + t["pnl"]

    if not daily_pnl:
        return [], []

    sorted_days = sorted(daily_pnl.keys())
    cumulative = 0
    dates = []
    values = []
    for day in sorted_days:
        cumulative += daily_pnl[day]
        dates.append(day)
        values.append(cumulative)
    return dates, values


def calc_max_drawdown(equity_values, total_invested):
    """Max drawdown % from portfolio value curve. Returns positive number.

    Offsets cumulative PnL by total_invested to get actual portfolio value,
    preventing >100% drawdown from negative PnL curves.
    """
    if not equity_values or total_invested <= 0:
        return 0.0
    # Convert cumulative PnL to portfolio value
    portfolio = [total_invested + v for v in equity_values]
    peak = portfolio[0]
    max_dd = 0.0
    for value in portfolio:
        if value > peak:
            peak = value
        if peak > 0:
            dd = (peak - value) / peak * 100
            if dd > max_dd:
                max_dd = dd
    return max_dd


def calc_sharpe(equity_dates, equity_values, total_invested):
    """Annualized Sharpe ratio (risk-free = 0) from equity curve.

    Uses portfolio value (total_invested + cumulative_pnl) for returns,
    not raw cumulative PnL, to avoid inflated ratios from small bases.
    """
    if len(equity_values) < 2 or total_invested <= 0:
        return 0.0

    # Convert cumulative PnL to portfolio value, then compute daily returns
    portfolio = [total_invested + v for v in equity_values]
    daily_returns = []
    for i in range(1, len(portfolio)):
        prev = portfolio[i - 1]
        if prev > 1e-10:
            daily_returns.append((portfolio[i] - prev) / prev)

    if not daily_returns:
        return 0.0

    mean_r = sum(daily_returns) / len(daily_returns)
    if len(daily_returns) < 2:
        return 0.0

    variance = sum((r - mean_r) ** 2 for r in daily_returns) / (
        len(daily_returns) - 1
    )
    std_r = math.sqrt(variance)
    if std_r < 1e-10:
        return 0.0

    return (mean_r / std_r) * math.sqrt(365)


def calc_monthly_pnl(closed_trades):
    """Group PnL by YYYY-MM."""
    monthly = {}
    for t in closed_trades:
        month_key = t["sell_time"][:7]  # YYYY-MM
        monthly[month_key] = monthly.get(month_key, 0) + t["pnl"]
    return monthly


def format_hold_time(hours):
    """Format hours → human readable string."""
    if hours < 1:
        return f"{int(hours * 60)}m"
    if hours < 24:
        return f"{hours:.1f}h"
    days = hours / 24
    return f"{days:.1f}d"


def compute_metrics(closed_trades):
    """Compute all performance metrics from closed trades."""
    if not closed_trades:
        return {
            "total_pnl": 0,
            "roi_pct": 0,
            "win_rate_pct": 0,
            "profit_factor": 0,
            "sharpe_ratio": 0,
            "max_drawdown_pct": 0,
            "avg_hold_time": "0h",
            "total_closed_trades": 0,
            "winning_trades": 0,
            "losing_trades": 0,
            "gross_profit": 0,
            "gross_loss": 0,
        }

    total_pnl = sum(t["pnl"] for t in closed_trades)
    total_invested = sum(
        t["buy_price"] * t["quantity"] for t in closed_trades
    )
    roi_pct = (total_pnl / total_invested * 100) if total_invested > 0 else 0

    winners = [t for t in closed_trades if t["pnl"] > 0]
    losers = [t for t in closed_trades if t["pnl"] < 0]
    win_rate = len(winners) / len(closed_trades) * 100

    gross_profit = sum(t["pnl"] for t in winners)
    gross_loss = abs(sum(t["pnl"] for t in losers))
    profit_factor = (
        gross_profit / gross_loss if gross_loss > 0 else float("inf")
    )

    avg_hold = sum(t["hold_hours"] for t in closed_trades) / len(
        closed_trades
    )

    eq_dates, eq_values = calc_daily_equity(closed_trades)
    max_dd = calc_max_drawdown(eq_values, total_invested)
    sharpe = calc_sharpe(eq_dates, eq_values, total_invested)

    monthly = calc_monthly_pnl(closed_trades)

    # Top/bottom trades
    sorted_by_pnl = sorted(closed_trades, key=lambda t: t["pnl"], reverse=True)
    best_5 = sorted_by_pnl[:5]
    worst_5 = sorted_by_pnl[-5:][::-1]  # worst first

    return {
        "total_pnl": round(total_pnl, 2),
        "roi_pct": round(roi_pct, 2),
        "win_rate_pct": round(win_rate, 1),
        "profit_factor": (
            round(profit_factor, 2)
            if profit_factor != float("inf")
            else "Infinity"
        ),
        "sharpe_ratio": round(sharpe, 2),
        "max_drawdown_pct": round(max_dd, 2),
        "avg_hold_time": format_hold_time(avg_hold),
        "total_closed_trades": len(closed_trades),
        "winning_trades": len(winners),
        "losing_trades": len(losers),
        "gross_profit": round(gross_profit, 2),
        "gross_loss": round(gross_loss, 2),
        "equity_curve": {
            "dates": eq_dates,
            "values": [round(v, 2) for v in eq_values],
        },
        "monthly_pnl": {k: round(v, 2) for k, v in sorted(monthly.items())},
        "best_trades": [
            {
                "pair": t["pair"],
                "entry": t["buy_time"][:10],
                "exit": t["sell_time"][:10],
                "pnl": round(t["pnl"], 2),
                "roi_pct": round(t["roi_pct"], 2),
                "hold": format_hold_time(t["hold_hours"]),
            }
            for t in best_5
        ],
        "worst_trades": [
            {
                "pair": t["pair"],
                "entry": t["buy_time"][:10],
                "exit": t["sell_time"][:10],
                "pnl": round(t["pnl"], 2),
                "roi_pct": round(t["roi_pct"], 2),
                "hold": format_hold_time(t["hold_hours"]),
            }
            for t in worst_5
        ],
    }


def main():
    parser = argparse.ArgumentParser(
        description="Calculate performance metrics from normalized trade JSON"
    )
    parser.add_argument(
        "json_file",
        nargs="?",
        default="output/trades_normalized.json",
        help="Path to normalized trades JSON (default: output/trades_normalized.json)",
    )
    parser.add_argument(
        "--output", default="output/", help="Output directory"
    )
    args = parser.parse_args()

    # Load normalized trades
    if not os.path.isfile(args.json_file):
        print(f"Error: File not found: {args.json_file}", file=sys.stderr)
        sys.exit(1)

    try:
        with open(args.json_file, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON — {e}", file=sys.stderr)
        sys.exit(1)

    trades = data.get("trades", [])
    if not trades:
        print("Warning: No trades found in input", file=sys.stderr)

    print(f"Loaded {len(trades)} trades from {args.json_file}")

    # FIFO pair trades
    closed = fifo_pair_trades(trades)
    print(f"Closed trades (FIFO matched): {len(closed)}")

    if not closed:
        print("Warning: No closed trades — only buys or no matching sells")

    # Compute metrics
    metrics = compute_metrics(closed)

    # Write output
    os.makedirs(args.output, exist_ok=True)
    out_path = os.path.join(args.output, "metrics_summary.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)

    # Print summary
    print(f"\n{'='*40}")
    print(f"Total PnL:      ${metrics['total_pnl']:+,.2f}")
    print(f"ROI:            {metrics['roi_pct']:+.2f}%")
    print(f"Win Rate:       {metrics['win_rate_pct']:.1f}%")
    print(f"Profit Factor:  {metrics['profit_factor']}")
    print(f"Sharpe Ratio:   {metrics['sharpe_ratio']}")
    print(f"Max Drawdown:   -{metrics['max_drawdown_pct']:.2f}%")
    print(f"Avg Hold Time:  {metrics['avg_hold_time']}")
    print(f"{'='*40}")
    print(f"Output: {out_path}")


if __name__ == "__main__":
    main()
