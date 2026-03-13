#!/usr/bin/env python3
"""Generate habit progress report with metrics and failure analysis.

Outputs JSON with calculated metrics and a report_markdown field
following the format in weekly-progress-report-format-and-metrics-schema.md.
"""

import argparse
import json
import os
import sys
from collections import Counter
from datetime import datetime, timedelta


def load_state(state_dir):
    path = os.path.join(state_dir, "habit-data.json")
    if not os.path.exists(path):
        return None
    with open(path, "r") as f:
        return json.load(f)


def get_day_of_week(date_str):
    return datetime.strptime(date_str, "%Y-%m-%d").strftime("%A")


def calc_streak(sorted_checkins, done_value=True):
    """Consecutive streak from most recent backwards."""
    streak = 0
    for c in sorted_checkins:
        if c["done"] == done_value:
            streak += 1
        else:
            break
    return streak


def calc_best_streak(checkins):
    """Max consecutive done=true in entire history."""
    sorted_by_date = sorted(checkins, key=lambda c: c["date"])
    best = 0
    current = 0
    for c in sorted_by_date:
        if c["done"]:
            current += 1
            best = max(best, current)
        else:
            current = 0
    return best


def calc_friction_trend(checkins):
    """Compare avg friction of last 7 vs previous 7 done-checkins."""
    done_checkins = sorted(
        [c for c in checkins if c["done"] and c.get("friction") is not None],
        key=lambda c: c["date"], reverse=True
    )
    if len(done_checkins) < 4:
        return None, None, None

    last_7 = done_checkins[:7]
    prev_7 = done_checkins[7:14]

    avg_last = round(sum(c["friction"] for c in last_7) / len(last_7), 1)

    if not prev_7:
        return avg_last, None, None

    avg_prev = round(sum(c["friction"] for c in prev_7) / len(prev_7), 1)

    if avg_last < avg_prev:
        direction = "decreasing"
        arrow = "\u2193"
    elif avg_last > avg_prev:
        direction = "increasing"
        arrow = "\u2191"
    else:
        direction = "flat"
        arrow = "\u2192"

    return avg_last, avg_prev, arrow


def detect_failure_pattern(misses):
    """Find day-of-week with highest miss rate."""
    if not misses:
        return "no misses recorded"

    day_counts = Counter(get_day_of_week(c["date"]) for c in misses)
    if not day_counts:
        return "no clear pattern"

    top_day, top_count = day_counts.most_common(1)[0]
    if top_count >= 3:
        return f"Misses cluster on {top_day} ({top_count} times)"
    return "no clear day pattern"


def detect_top_miss_reason(misses):
    """Most common reason from miss notes."""
    notes = [c.get("note", "").strip() for c in misses if c.get("note", "").strip()]
    if not notes:
        return "Not recorded \u2014 add notes during check-ins for better analysis"
    reason_counts = Counter(notes)
    top_reason, _ = reason_counts.most_common(1)[0]
    return top_reason


def build_assessment(success_rate, avg_friction_last, arrow, consecutive_misses, current_streak, redesign_alert=False):
    """Data-driven assessment, no motivational language."""
    parts = []

    if redesign_alert and avg_friction_last and avg_friction_last > 6:
        parts.append(f"Friction averaging {avg_friction_last}/10 — above threshold. Protocol likely needs environmental adjustment or simplification.")
    elif success_rate >= 80 and arrow == "\u2193":
        parts.append("Habit is stabilizing \u2014 friction declining and streak holding.")
    elif success_rate < 60:
        parts.append("Success rate below 60% \u2014 protocol may need simplification.")
    elif avg_friction_last and avg_friction_last > 6:
        parts.append("Strong compliance but friction not decreasing \u2014 habit may need environmental adjustment.")
    elif consecutive_misses >= 3:
        parts.append(f"{consecutive_misses} consecutive misses \u2014 consider redesigning the protocol.")
    elif current_streak >= 7:
        parts.append(f"Streak at {current_streak} days with consistent execution.")
    else:
        if success_rate >= 60:
            parts.append("Moderate compliance \u2014 habit is forming but not yet automatic.")
        if arrow == "\u2191":
            parts.append("Friction trending up \u2014 monitor for need to simplify.")

    if not parts:
        parts.append("Insufficient pattern to assess \u2014 continue tracking.")

    return " ".join(parts)


def generate_report_markdown(habit, metrics):
    """Generate markdown report following reference schema format."""
    m = metrics
    checkins = m["filtered_checkins"]

    first_date = checkins[-1]["date"] if checkins else "N/A"
    last_date = checkins[0]["date"] if checkins else "N/A"

    # Friction trend display
    if m["friction_trend_arrow"]:
        friction_line = (f"Avg friction: {m['avg_friction_last_7']}/10 "
                         f"({m['friction_trend_arrow']} from {m['avg_friction_prev_7']} "
                         f"\u2014 {m['friction_trend_direction']})")
    elif m["avg_friction_last_7"] is not None:
        friction_line = f"Avg friction: {m['avg_friction_last_7']}/10 (not enough history for trend)"
    else:
        friction_line = "Avg friction: N/A (no friction data recorded)"

    # Redesign alert
    redesign_line = ""
    if m["redesign_alert"]:
        redesign_line = "\n\u26a0\ufe0f Friction trending high. Consider running a redesign."

    report = f"""## Habit Progress Report
**Habit:** {habit.get('micro_habit', 'Unknown')}
**Period:** {first_date} \u2014 {last_date} | **Active days:** {m['total_checkins']}

### Performance
Success rate: {m['success_rate']}% ({m['done_count']}/{m['total_checkins']} checkins)
Current streak: {m['current_streak']} days
Best streak: {m['best_streak']} days
{friction_line}

### Failure Analysis
Missed {m['miss_count']} times. Pattern: {m['failure_pattern']}
Most common reason: {m['top_miss_reason']}

### Protocol Version
Current: v{habit.get('protocol_version', 1)} \u2014 last redesigned {habit.get('last_redesign_date') or 'never redesigned'}{redesign_line}

### Assessment
{m['assessment']}"""

    return report


def main():
    parser = argparse.ArgumentParser(description="Generate habit progress report")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.dirname(script_dir)
    parser.add_argument("--state-dir", default=os.path.join(base_dir, "state"),
                        help="Path to state directory")
    parser.add_argument("--days", type=int, default=30,
                        help="Number of days to include in report (default: 30)")
    args = parser.parse_args()

    try:
        state = load_state(args.state_dir)
    except (json.JSONDecodeError, IOError) as e:
        print(json.dumps({"status": "error", "message": f"Failed to load state: {e}"}))
        sys.exit(1)

    if state is None:
        print(json.dumps({"status": "error", "message": "No habit data found"}))
        sys.exit(1)

    # Find active habit
    active_id = state.get("active_habit_id")
    active_habit = None
    for h in state.get("habits", []):
        if h["id"] == active_id:
            active_habit = h
            break

    if not active_habit:
        for h in state.get("habits", []):
            if h.get("status") == "active":
                active_habit = h
                break

    if not active_habit:
        print(json.dumps({"status": "error", "message": "No active habit found"}))
        sys.exit(1)

    # Filter checkins by date range
    cutoff = (datetime.now() - timedelta(days=args.days)).strftime("%Y-%m-%d")
    all_checkins = active_habit.get("checkins", [])
    filtered = sorted(
        [c for c in all_checkins if c["date"] >= cutoff],
        key=lambda c: c["date"], reverse=True
    )

    if len(filtered) < 5:
        print(json.dumps({
            "status": "insufficient_data",
            "checkins_found": len(filtered),
            "message": f"Not enough data yet \u2014 need at least 5 check-ins. You have {len(filtered)} so far."
        }, indent=2))
        return

    # Calculate metrics
    done_count = sum(1 for c in filtered if c["done"])
    miss_count = len(filtered) - done_count
    misses = [c for c in filtered if not c["done"]]

    success_rate = round(done_count / len(filtered) * 100, 1)
    current_streak = calc_streak(filtered, done_value=True)
    consecutive_misses = calc_streak(filtered, done_value=False)
    best_streak = calc_best_streak(all_checkins)

    avg_friction_last, avg_friction_prev, arrow = calc_friction_trend(filtered)

    # Determine friction trend direction word
    direction_map = {"\u2193": "decreasing", "\u2191": "increasing", "\u2192": "flat"}
    friction_direction = direction_map.get(arrow)

    # Redesign alert: avg friction last 7 > 6
    redesign_alert = avg_friction_last is not None and avg_friction_last > 6

    failure_pattern = detect_failure_pattern(misses)
    top_miss_reason = detect_top_miss_reason(misses)

    assessment = build_assessment(success_rate, avg_friction_last, arrow, consecutive_misses, current_streak, redesign_alert)

    metrics = {
        "success_rate": success_rate,
        "done_count": done_count,
        "miss_count": miss_count,
        "total_checkins": len(filtered),
        "current_streak": current_streak,
        "consecutive_misses": consecutive_misses,
        "best_streak": best_streak,
        "avg_friction_last_7": avg_friction_last,
        "avg_friction_prev_7": avg_friction_prev,
        "friction_trend_arrow": arrow,
        "friction_trend_direction": friction_direction,
        "redesign_alert": redesign_alert,
        "failure_pattern": failure_pattern,
        "top_miss_reason": top_miss_reason,
        "assessment": assessment,
        "filtered_checkins": filtered
    }

    report_md = generate_report_markdown(active_habit, metrics)

    # Output without filtered_checkins in final JSON (too verbose)
    output_metrics = {k: v for k, v in metrics.items() if k != "filtered_checkins"}

    output = {
        "status": "report_generated",
        "habit_id": active_habit["id"],
        "period_days": args.days,
        "metrics": output_metrics,
        "report_markdown": report_md
    }

    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
