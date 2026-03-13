#!/usr/bin/env python3
"""Load financial profile, budget, and expenses for a given month. Output combined JSON."""

import argparse
import json
import os
import sys
from datetime import datetime

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
STATE_DIR = os.path.join(SCRIPT_DIR, "..", "state")


def load_json_safe(filepath):
    """Load JSON file, return None if not found or invalid."""
    if not os.path.exists(filepath):
        return None
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return None


def get_previous_month(month_str):
    """Given 'YYYY-MM', return previous month string."""
    dt = datetime.strptime(month_str + "-01", "%Y-%m-%d")
    if dt.month == 1:
        prev = dt.replace(year=dt.year - 1, month=12)
    else:
        prev = dt.replace(month=dt.month - 1)
    return prev.strftime("%Y-%m")


def calc_expenses_summary(expenses_data):
    """Calculate totals from expenses entries."""
    if not expenses_data or not expenses_data.get("entries"):
        return {"total_spent": 0, "by_category": {}, "entry_count": 0}

    by_cat = {}
    total = 0
    for entry in expenses_data["entries"]:
        amount = entry.get("amount", 0)
        cat = entry.get("category", "Miscellaneous")
        total += amount
        by_cat[cat] = round(by_cat.get(cat, 0) + amount, 2)

    return {
        "total_spent": round(total, 2),
        "by_category": by_cat,
        "entry_count": len(expenses_data["entries"]),
    }


def calc_budget_status(budget_data, expenses_summary):
    """Calculate per-category budget status."""
    if not budget_data or "categories" not in budget_data:
        return {}

    status = {}
    for cat, cat_data in budget_data["categories"].items():
        budget_amt = cat_data.get("budget", 0)
        spent = expenses_summary["by_category"].get(cat, 0)
        remaining = round(budget_amt - spent, 2)
        pct_used = round((spent / budget_amt) * 100) if budget_amt > 0 else 0
        status[cat] = {
            "budget": budget_amt,
            "spent": spent,
            "remaining": remaining,
            "pct_used": pct_used,
        }

    # Include categories with spending but no budget
    for cat, spent in expenses_summary["by_category"].items():
        if cat not in status:
            status[cat] = {
                "budget": 0,
                "spent": spent,
                "remaining": -spent,
                "pct_used": 100,
            }

    return status


def main():
    parser = argparse.ArgumentParser(description="Load financial profile and history")
    parser.add_argument(
        "--month",
        default=datetime.now().strftime("%Y-%m"),
        help="Target month (YYYY-MM), default: current month",
    )
    args = parser.parse_args()
    month = args.month

    # Load files
    profile = load_json_safe(os.path.join(STATE_DIR, "profile.json"))
    budget = load_json_safe(os.path.join(STATE_DIR, f"budget-{month}.json"))
    expenses = load_json_safe(os.path.join(STATE_DIR, f"expenses-{month}.json"))

    # Current month summary
    expenses_summary = calc_expenses_summary(expenses)
    budget_status = calc_budget_status(budget, expenses_summary)

    # Previous month comparison
    prev_month = get_previous_month(month)
    prev_expenses = load_json_safe(
        os.path.join(STATE_DIR, f"expenses-{prev_month}.json")
    )
    previous_month = None
    if prev_expenses:
        previous_month = {
            "month": prev_month,
            "summary": calc_expenses_summary(prev_expenses),
        }

    # Build output
    output = {
        "month": month,
        "profile": profile or {"currency": "USD", "monthly_income": 0},
        "budget": budget,
        "expenses_summary": expenses_summary,
        "budget_status": budget_status,
        "previous_month": previous_month,
    }

    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
