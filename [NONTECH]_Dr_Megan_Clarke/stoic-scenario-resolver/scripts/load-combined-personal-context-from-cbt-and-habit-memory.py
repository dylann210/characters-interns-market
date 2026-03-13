#!/usr/bin/env python3
"""
Load combined personal context from CBT journal and Habit Architect state files.
Read-only — outputs JSON to stdout for Stoic Scenario Resolver personalization.
"""

import argparse
import json
import sys
from pathlib import Path


def load_json_file(filepath):
    """Load and parse a JSON file. Returns None on any error."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None
    except json.JSONDecodeError:
        print(f"Warning: {filepath} is invalid JSON — skipping", file=sys.stderr)
        return None
    except OSError as e:
        print(f"Warning: Could not read {filepath} — {e}", file=sys.stderr)
        return None


def extract_cbt_context(data):
    """Extract distortions, themes, and emotional patterns from CBT user-profile."""
    if not data or not isinstance(data, dict):
        return {"has_data": False, "top_distortions": [], "recent_themes": [], "emotional_patterns": []}

    # --- top_distortions ---
    top_distortions = data.get("top_distortions") or data.get("distortions") or []

    # If not pre-computed, tally from session history
    if not top_distortions:
        sessions = data.get("sessions", [])
        tally = {}
        for s in sessions:
            for d in s.get("distortions_detected", []):
                tally[d] = tally.get(d, 0) + 1
        if tally:
            top_distortions = [k for k, _ in sorted(tally.items(), key=lambda x: x[1], reverse=True)][:3]

    # --- recent_themes ---
    recent_themes = data.get("recent_themes") or data.get("themes") or []
    if not recent_themes:
        sessions = data.get("sessions", [])
        for s in reversed(sessions[-3:] if len(sessions) >= 3 else sessions):
            theme = s.get("theme") or s.get("topic")
            if theme and theme not in recent_themes:
                recent_themes.append(theme)

    # --- emotional_patterns ---
    emotional_patterns = data.get("emotional_patterns") or data.get("patterns") or []
    if not emotional_patterns:
        sessions = data.get("sessions", [])
        for s in reversed(sessions[-3:] if len(sessions) >= 3 else sessions):
            emotions = s.get("emotional_state") or s.get("state") or s.get("primary_emotions")
            if isinstance(emotions, list):
                for e in emotions:
                    if e not in emotional_patterns:
                        emotional_patterns.append(e)
            elif isinstance(emotions, str) and emotions not in emotional_patterns:
                emotional_patterns.append(emotions)

    has_data = bool(top_distortions or recent_themes or emotional_patterns)
    return {
        "has_data": has_data,
        "top_distortions": top_distortions[:3],
        "recent_themes": recent_themes[:3],
        "emotional_patterns": emotional_patterns[:5],
    }


def compute_friction_trend(checkins):
    """Compare avg friction of last 7 checkins vs previous 7. Returns trend string."""
    if len(checkins) < 2:
        return None

    recent = checkins[-7:]
    previous = checkins[-14:-7] if len(checkins) > 7 else []

    recent_frictions = [c.get("friction") for c in recent if c.get("friction") is not None]
    prev_frictions = [c.get("friction") for c in previous if c.get("friction") is not None]

    if not recent_frictions:
        return None
    if not prev_frictions:
        return "stable"

    avg_recent = sum(recent_frictions) / len(recent_frictions)
    avg_prev = sum(prev_frictions) / len(prev_frictions)
    diff = avg_recent - avg_prev

    if diff > 0.5:
        return "increasing"
    elif diff < -0.5:
        return "decreasing"
    return "stable"


def extract_habit_context(data):
    """Extract active habit info from habit-data.json."""
    empty = {
        "has_data": False,
        "active_habit": None,
        "anchor": None,
        "current_streak": 0,
        "consecutive_misses": 0,
        "top_obstacles": [],
        "friction_trend": None,
    }

    if not data or not isinstance(data, dict):
        return empty

    habits = data.get("habits", [])
    if not habits:
        return empty

    # Use last habit as active
    habit = habits[-1]
    micro_habit = habit.get("micro_habit", "")
    anchor = habit.get("anchor", "")
    active_habit = f"{micro_habit} {anchor}".strip() if micro_habit else (
        data.get("active_habit") or habit.get("name") or None
    )

    # Streak from nested or flat structure
    streak_obj = habit.get("streak", {})
    if isinstance(streak_obj, dict):
        current_streak = streak_obj.get("current", habit.get("current_streak", 0))
        consecutive_misses = streak_obj.get("consecutive_misses", habit.get("consecutive_misses", 0))
    else:
        current_streak = habit.get("current_streak", 0)
        consecutive_misses = habit.get("consecutive_misses", 0)

    # Compute streak from checkins if not stored
    checkins = habit.get("checkins", [])
    if current_streak == 0 and checkins:
        streak = 0
        for c in reversed(checkins):
            if c.get("done"):
                streak += 1
            else:
                break
        current_streak = streak

    if consecutive_misses == 0 and checkins:
        misses = 0
        for c in reversed(checkins):
            if not c.get("done"):
                misses += 1
            else:
                break
        consecutive_misses = misses

    # Obstacles — extract trigger/description fields
    obstacles_raw = habit.get("obstacles") or data.get("top_obstacles") or []
    top_obstacles = []
    for obs in obstacles_raw[:2]:
        if isinstance(obs, dict):
            top_obstacles.append(obs.get("description") or obs.get("trigger") or str(obs))
        elif isinstance(obs, str):
            top_obstacles.append(obs)

    friction_trend = compute_friction_trend(checkins)
    if friction_trend is None:
        friction_trend = data.get("avg_friction_trend") or habit.get("friction", {}).get("trend")

    has_data = bool(active_habit or checkins)
    return {
        "has_data": has_data,
        "active_habit": active_habit,
        "anchor": anchor or None,
        "current_streak": current_streak,
        "consecutive_misses": consecutive_misses,
        "top_obstacles": top_obstacles,
        "friction_trend": friction_trend,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Load combined personal context from CBT and Habit memory files."
    )
    script_dir = Path(__file__).resolve().parent
    default_base = script_dir.parent.parent  # stoic-scenario-resolver/../ = skill_new/
    parser.add_argument("--base-dir", type=str, default=str(default_base),
                        help="Parent directory containing both sibling skill directories")
    args = parser.parse_args()

    base = Path(args.base_dir)
    cbt_path = base / "deepwander-cbt-journal" / "state" / "user-profile.json"
    habit_path = base / "atomic-habit-architect" / "state" / "habit-data.json"

    cbt_data = load_json_file(cbt_path)
    habit_data = load_json_file(habit_path)

    cbt_context = extract_cbt_context(cbt_data)
    habit_context = extract_habit_context(habit_data)

    cbt_has = cbt_context["has_data"]
    habit_has = habit_context["has_data"]

    if cbt_has and habit_has:
        level = "full"
    elif cbt_has or habit_has:
        level = "partial"
    else:
        level = "none"

    output = {
        "memory_available": cbt_has or habit_has,
        "personalization_level": level,
        "cbt_context": cbt_context,
        "habit_context": habit_context,
    }

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
