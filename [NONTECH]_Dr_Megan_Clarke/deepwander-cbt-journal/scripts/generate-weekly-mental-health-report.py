#!/usr/bin/env python3
"""Generate a weekly mental health report from recent journal sessions."""

import argparse
import json
import sys
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path


def get_default_state_dir():
    """Resolve default state dir relative to this script's location."""
    return Path(__file__).resolve().parent.parent / "state"


def load_profile(state_dir: Path) -> dict:
    """Load user-profile.json. Returns empty dict on missing/corrupt."""
    profile_path = state_dir / "user-profile.json"
    if not profile_path.exists():
        return {}
    try:
        with open(profile_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return {}


def filter_sessions_by_days(sessions: list, days: int) -> list:
    """Return sessions within the last N days."""
    cutoff = date.today() - timedelta(days=days)
    filtered = []
    for s in sessions:
        try:
            session_date = datetime.strptime(s.get("date", ""), "%Y-%m-%d").date()
            if session_date >= cutoff:
                filtered.append(s)
        except (ValueError, TypeError):
            continue
    return filtered


def compute_mood_trend(sessions: list) -> dict:
    """Compute mood statistics across sessions."""
    mood_rows = []
    total_before = 0
    total_after = 0

    for s in sessions:
        before = s.get("mood_before", 0)
        after = s.get("mood_after", 0)
        delta = after - before
        mood_rows.append({
            "date": s.get("date", ""),
            "before": before,
            "after": after,
            "delta": delta,
        })
        total_before += before
        total_after += after

    count = len(sessions)
    avg_before = round(total_before / count, 1) if count else 0
    avg_after = round(total_after / count, 1) if count else 0
    avg_delta = round(avg_after - avg_before, 1)

    if avg_delta > 1:
        trend_emoji = "↑"
    elif avg_delta < -1:
        trend_emoji = "↓"
    else:
        trend_emoji = "→"

    return {
        "rows": mood_rows,
        "avg_before": avg_before,
        "avg_after": avg_after,
        "avg_delta": avg_delta,
        "trend_emoji": trend_emoji,
    }


def compute_top_items(sessions: list, field: str, top_n: int = 3) -> list:
    """Count frequency of items in a list field across sessions."""
    counter = Counter()
    for s in sessions:
        for item in s.get(field, []):
            counter[item] += 1
    return counter.most_common(top_n)


def compute_homework_stats(sessions: list) -> dict:
    """Count homework completion across sessions."""
    total_with_hw = 0
    completed = 0
    for s in sessions:
        hw = s.get("homework", "")
        if hw:
            total_with_hw += 1
            if s.get("homework_completed") is True:
                completed += 1
    return {"completed": completed, "total": total_with_hw}


def build_mood_table(mood_data: dict) -> str:
    """Build markdown table for mood trend."""
    lines = ["| Date | Before | After | Delta |", "|------|--------|-------|-------|"]
    for row in mood_data["rows"]:
        delta_str = f"{row['delta']:+d}"
        lines.append(f"| {row['date']} | {row['before']} | {row['after']} | {delta_str} |")
    return "\n".join(lines)


def build_report_markdown(sessions: list, days: int, profile: dict) -> str:
    """Build the full weekly report as markdown."""
    today = date.today()
    start_date = today - timedelta(days=days)
    count = len(sessions)

    mood = compute_mood_trend(sessions)
    top_themes = compute_top_items(sessions, "triggers", 3)
    top_distortions = compute_top_items(sessions, "distortions_detected", 3)
    key_insights = [s.get("key_insight", "") for s in sessions if s.get("key_insight")]
    hw_stats = compute_homework_stats(sessions)
    current_hw = profile.get("current_homework", "")

    # Build markdown sections
    parts = []
    parts.append(f"## Your Weekly Mental Health Summary")
    parts.append(f"**Week:** {start_date.isoformat()} — {today.isoformat()} | **Sessions:** {count}")
    parts.append("")

    # Mood Trend
    parts.append("### Mood Trend")
    parts.append(build_mood_table(mood))
    parts.append(f"**Weekly average:** {mood['avg_before']} → {mood['avg_after']} ({mood['trend_emoji']} {mood['avg_delta']:+.1f})")
    parts.append("")

    # Top Themes
    parts.append("### What Came Up Most")
    if top_themes:
        for theme, freq in top_themes:
            parts.append(f"- **{theme}** ({freq}x)")
    else:
        parts.append("- No recurring themes identified this week")
    parts.append("")

    # Distortions / Patterns
    parts.append("### Patterns Noticed")
    if top_distortions:
        for dist, freq in top_distortions:
            parts.append(f"- **{dist}** — {freq} times")
    else:
        parts.append("No strong cognitive patterns flagged this week.")
    parts.append("")

    # Insights
    parts.append("### Insights This Week")
    if key_insights:
        for insight in key_insights:
            parts.append(f"- \"{insight}\"")
    else:
        parts.append("No insights logged this week.")
    parts.append("")

    # Homework
    parts.append("### Homework")
    if hw_stats["total"] > 0:
        parts.append(f"Completed: {hw_stats['completed']}/{hw_stats['total']} ✓")
    else:
        parts.append("*(No between-session practice assigned this week.)*")
    if current_hw:
        parts.append(f"Current: {current_hw}")
    parts.append("")

    # Pattern alert
    pattern_alerts = [(d, f) for d, f in (compute_top_items(sessions, "distortions_detected", 10)) if f >= 4]
    if pattern_alerts:
        parts.append("### ⚠️ Pattern Alert")
        for dist, freq in pattern_alerts:
            parts.append(f"> **{dist}** has appeared {freq} times across your sessions. This is worth examining — it may be a habitual lens your mind defaults to under stress.")
        parts.append("")

    # Looking Forward
    parts.append("### Looking Forward")
    if top_distortions:
        top_dist_name = top_distortions[0][0]
        parts.append(f"This week, pay attention to when **{top_dist_name}** shows up. When you notice it, pause and ask: \"Is this thought based on evidence, or is it a pattern I'm falling into?\"")
    elif top_themes:
        top_theme_name = top_themes[0][0]
        parts.append(f"The theme of **{top_theme_name}** came up frequently. Consider what small step you could take this week to address it directly.")
    else:
        parts.append("Keep journaling — patterns become clearer over time.")
    parts.append("")

    parts.append(f"*This summary reflects {count} sessions from {start_date.isoformat()} to {today.isoformat()}. Keep going — patterns become clearer over time.*")

    return "\n".join(parts)


def main():
    parser = argparse.ArgumentParser(description="Generate weekly mental health report")
    parser.add_argument("--state-dir", type=str, default=None, help="Path to state directory")
    parser.add_argument("--days", type=int, default=7, help="Number of days to include (default: 7)")
    args = parser.parse_args()

    state_dir = Path(args.state_dir) if args.state_dir else get_default_state_dir()
    profile = load_profile(state_dir)

    if not profile:
        print(json.dumps({"status": "error", "message": "No profile found. Complete some sessions first."}))
        sys.exit(0)

    all_sessions = profile.get("sessions", [])
    filtered = filter_sessions_by_days(all_sessions, args.days)

    if len(filtered) < 3:
        print(json.dumps({
            "status": "insufficient_data",
            "sessions_found": len(filtered),
            "message": f"Need at least 3 sessions for a meaningful report. You've had {len(filtered)} {'session' if len(filtered) == 1 else 'sessions'} this week.",
        }))
        sys.exit(0)

    report_md = build_report_markdown(filtered, args.days, profile)
    print(json.dumps({
        "status": "success",
        "sessions_count": len(filtered),
        "days": args.days,
        "report_markdown": report_md,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
