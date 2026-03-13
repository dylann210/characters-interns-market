#!/usr/bin/env python3
"""Save a journal session to state/user-profile.json. Creates profile if needed."""

import argparse
import json
import sys
from datetime import date
from pathlib import Path


def get_default_state_dir():
    """Resolve default state dir relative to this script's location."""
    return Path(__file__).resolve().parent.parent / "state"


def create_default_profile() -> dict:
    """Create a new empty profile with default schema."""
    return {
        "user_profile": {
            "preferred_name": "",
            "known_since": date.today().isoformat(),
            "communication_style": "mixed",
            "depth_comfort": "medium",
            "language_preference": "en",
        },
        "patterns": {
            "recurring_themes": [],
            "distortion_frequency": {},
            "coping_tendencies": "mixed",
            "emotional_vocabulary": "moderate",
        },
        "sessions": [],
        "breakthroughs": [],
        "current_homework": "",
        "last_session_date": "",
        "total_sessions": 0,
    }


def load_profile(state_dir: Path) -> dict:
    """Load existing profile or create new one."""
    profile_path = state_dir / "user-profile.json"
    if profile_path.exists():
        try:
            with open(profile_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, UnicodeDecodeError):
            # Corrupted file — start fresh
            return create_default_profile()
    return create_default_profile()


def save_profile(state_dir: Path, profile: dict):
    """Write profile to disk, creating state dir if needed."""
    state_dir.mkdir(parents=True, exist_ok=True)
    profile_path = state_dir / "user-profile.json"
    with open(profile_path, "w", encoding="utf-8") as f:
        json.dump(profile, f, ensure_ascii=False, indent=2)


def update_patterns(profile: dict, session_data: dict):
    """Update recurring_themes and distortion_frequency from new session."""
    patterns = profile["patterns"]

    # Merge unique triggers into recurring_themes
    existing_themes = set(patterns.get("recurring_themes", []))
    new_triggers = session_data.get("triggers", [])
    existing_themes.update(new_triggers)
    patterns["recurring_themes"] = sorted(existing_themes)

    # Increment distortion counts
    freq = patterns.get("distortion_frequency", {})
    for distortion in session_data.get("distortions_detected", []):
        freq[distortion] = freq.get(distortion, 0) + 1
    patterns["distortion_frequency"] = freq


def append_session(profile: dict, session_data: dict) -> int:
    """Append session to profile and update stats. Returns new session number."""
    total = profile.get("total_sessions", len(profile.get("sessions", [])))
    new_number = total + 1
    today = date.today().isoformat()

    session_entry = {
        "date": today,
        "session_number": new_number,
        "primary_emotion": session_data.get("primary_emotion", ""),
        "triggers": session_data.get("triggers", []),
        "distortions_detected": session_data.get("distortions_detected", []),
        "mood_before": session_data.get("mood_before", 0),
        "mood_after": session_data.get("mood_after", 0),
        "key_insight": session_data.get("key_insight", ""),
        "homework": session_data.get("homework", ""),
        "homework_completed": None,
        "summary": session_data.get("summary", ""),
    }

    profile["sessions"].append(session_entry)
    profile["total_sessions"] = new_number
    profile["last_session_date"] = today
    profile["current_homework"] = session_data.get("homework", "")

    update_patterns(profile, session_data)
    return new_number


def parse_session_json(raw: str) -> dict:
    """Parse session JSON string. Raises ValueError on invalid input."""
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid session JSON: {e}")
    if not isinstance(data, dict):
        raise ValueError("Session data must be a JSON object")
    return data


def main():
    parser = argparse.ArgumentParser(description="Save a journal session to user profile")
    parser.add_argument("--state-dir", type=str, default=None, help="Path to state directory")
    parser.add_argument("--session-json", type=str, default=None, help="Session data as JSON string")
    args = parser.parse_args()

    state_dir = Path(args.state_dir) if args.state_dir else get_default_state_dir()

    # Read session data from --session-json or stdin
    raw_json = args.session_json
    if not raw_json:
        if sys.stdin.isatty():
            print(json.dumps({"status": "error", "message": "No session data provided. Use --session-json or pipe via stdin."}))
            sys.exit(1)
        raw_json = sys.stdin.read().strip()

    if not raw_json:
        print(json.dumps({"status": "error", "message": "Empty session data."}))
        sys.exit(1)

    try:
        session_data = parse_session_json(raw_json)
    except ValueError as e:
        print(json.dumps({"status": "error", "message": str(e)}))
        sys.exit(1)

    profile = load_profile(state_dir)
    new_number = append_session(profile, session_data)
    save_profile(state_dir, profile)

    print(json.dumps({
        "status": "saved",
        "session_number": new_number,
        "total_sessions": profile["total_sessions"],
    }))


if __name__ == "__main__":
    main()
