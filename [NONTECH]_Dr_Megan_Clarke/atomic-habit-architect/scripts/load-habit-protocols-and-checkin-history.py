#!/usr/bin/env python3
"""Load habit protocols and checkin history from persistent state.

Outputs JSON with active habit protocol, recent checkins, and summary stats.
Designed for LLM consumption — limits output to avoid token bloat.
"""

import argparse
import json
import os
import sys
from datetime import datetime, timedelta


def get_state_path(state_dir):
    return os.path.join(state_dir, "habit-data.json")


def load_state(state_dir):
    path = get_state_path(state_dir)
    if not os.path.exists(path):
        return None
    with open(path, "r") as f:
        return json.load(f)


def calc_streak(checkins, done_value=True):
    """Calculate consecutive streak from most recent checkin backwards."""
    if not checkins:
        return 0
    sorted_checkins = sorted(checkins, key=lambda c: c["date"], reverse=True)
    streak = 0
    for c in sorted_checkins:
        if c["done"] == done_value:
            streak += 1
        else:
            break
    return streak


def calc_success_rate(checkins, days=14):
    """Success rate over last N days of checkins."""
    if not checkins:
        return 0.0
    cutoff = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
    recent = [c for c in checkins if c["date"] >= cutoff]
    if not recent:
        return 0.0
    done_count = sum(1 for c in recent if c["done"])
    return round(done_count / len(recent) * 100, 1)


def calc_avg_friction(checkins, days=7):
    """Average friction over last N days (done checkins only)."""
    if not checkins:
        return None
    cutoff = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
    recent = [c for c in checkins if c["date"] >= cutoff and c["done"] and c.get("friction") is not None]
    if not recent:
        return None
    return round(sum(c["friction"] for c in recent) / len(recent), 1)


def main():
    parser = argparse.ArgumentParser(description="Load habit protocols and checkin history")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.dirname(script_dir)
    parser.add_argument("--state-dir", default=os.path.join(base_dir, "state"),
                        help="Path to state directory")
    args = parser.parse_args()

    try:
        state = load_state(args.state_dir)
    except (json.JSONDecodeError, IOError) as e:
        print(json.dumps({"status": "error", "message": f"Failed to load state: {e}"}))
        sys.exit(1)

    if state is None:
        print(json.dumps({"status": "new_user"}, indent=2))
        return

    habits = state.get("habits", [])
    if not habits:
        print(json.dumps({"status": "no_active_habit"}, indent=2))
        return

    active_id = state.get("active_habit_id")
    active_habit = None
    for h in habits:
        if h["id"] == active_id:
            active_habit = h
            break

    if active_habit is None:
        # Fallback: use first active-status habit
        for h in habits:
            if h.get("status") == "active":
                active_habit = h
                break

    if active_habit is None:
        print(json.dumps({"status": "no_active_habit"}, indent=2))
        return

    checkins = active_habit.get("checkins", [])
    sorted_checkins = sorted(checkins, key=lambda c: c["date"], reverse=True)
    last_7_checkins = sorted_checkins[:7]

    # Build protocol (habit info without checkins)
    protocol = {k: v for k, v in active_habit.items() if k != "checkins"}

    # Summary stats
    current_streak = calc_streak(checkins, done_value=True)
    consecutive_misses = calc_streak(checkins, done_value=False)
    success_rate_14d = calc_success_rate(checkins, days=14)
    avg_friction_7d = calc_avg_friction(checkins, days=7)

    output = {
        "status": "loaded",
        "active_habit_protocol": protocol,
        "last_7_checkins": last_7_checkins,
        "summary": {
            "current_streak": current_streak,
            "consecutive_misses": consecutive_misses,
            "success_rate_last_14_days": success_rate_14d,
            "avg_friction_last_7": avg_friction_7d,
            "total_checkins": len(checkins)
        },
        "last_checkin_date": state.get("last_checkin_date"),
        "total_habits_attempted": state.get("total_habits_attempted", 1)
    }

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
