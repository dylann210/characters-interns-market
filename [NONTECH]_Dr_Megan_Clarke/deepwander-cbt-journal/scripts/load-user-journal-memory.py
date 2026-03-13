#!/usr/bin/env python3
"""Load user journal memory from state/user-profile.json for LLM context."""

import argparse
import json
import os
import sys
from pathlib import Path


def get_default_state_dir():
    """Resolve default state dir relative to this script's location."""
    return Path(__file__).resolve().parent.parent / "state"


def load_profile(state_dir: Path):
    """Load and parse user-profile.json. Returns None if not found, raises on corruption."""
    profile_path = state_dir / "user-profile.json"
    if not profile_path.exists():
        return None
    try:
        with open(profile_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, UnicodeDecodeError):
        raise ValueError("Memory file corrupted")


def summarize_session(session: dict) -> dict:
    """Extract key fields from a session for context summary."""
    return {
        "date": session.get("date", ""),
        "session_number": session.get("session_number", 0),
        "primary_emotion": session.get("primary_emotion", ""),
        "mood_before": session.get("mood_before", 0),
        "mood_after": session.get("mood_after", 0),
        "key_insight": session.get("key_insight", ""),
        "homework": session.get("homework", ""),
        "homework_completed": session.get("homework_completed"),
        "summary": session.get("summary", ""),
    }


def build_context(profile: dict) -> dict:
    """Build LLM-friendly context from full profile, limiting token usage."""
    sessions = profile.get("sessions", [])
    last_5 = sessions[-5:] if len(sessions) > 5 else sessions
    breakthroughs = profile.get("breakthroughs", [])
    last_3_breakthroughs = breakthroughs[-3:] if len(breakthroughs) > 3 else breakthroughs

    return {
        "status": "returning_user",
        "user_profile": profile.get("user_profile", {}),
        "patterns": profile.get("patterns", {}),
        "recent_sessions": [summarize_session(s) for s in last_5],
        "total_sessions": profile.get("total_sessions", len(sessions)),
        "current_homework": profile.get("current_homework", ""),
        "last_session_date": profile.get("last_session_date", ""),
        "recent_breakthroughs": last_3_breakthroughs,
    }


def main():
    parser = argparse.ArgumentParser(description="Load user journal memory for LLM context")
    parser.add_argument("--state-dir", type=str, default=None, help="Path to state directory")
    args = parser.parse_args()

    state_dir = Path(args.state_dir) if args.state_dir else get_default_state_dir()

    try:
        profile = load_profile(state_dir)
    except ValueError:
        print(json.dumps({"status": "error", "message": "Memory file corrupted. Starting fresh."}))
        sys.exit(0)

    if profile is None:
        print(json.dumps({"status": "new_user", "message": "No memory found. Start with intake session."}))
        sys.exit(0)

    context = build_context(profile)
    print(json.dumps(context, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
