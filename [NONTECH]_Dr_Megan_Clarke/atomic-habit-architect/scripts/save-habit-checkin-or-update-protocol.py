#!/usr/bin/env python3
"""Save habit checkin, create new habit, or redesign existing protocol.

Handles persistent state management for habit-data.json.
"""

import argparse
import json
import os
import sys
from datetime import datetime


DEFAULT_STATE = {
    "habits": [],
    "active_habit_id": None,
    "total_habits_attempted": 0,
    "created_date": datetime.now().strftime("%Y-%m-%d"),
    "last_checkin_date": None
}

REQUIRED_HABIT_FIELDS = ["id", "goal", "identity_statement", "micro_habit", "anchor",
                          "two_minute_start", "location", "friction_estimate", "obstacles",
                          "success_metric"]

REQUIRED_CHECKIN_FIELDS = ["habit_id", "done"]

REQUIRED_REDESIGN_FIELDS = ["habit_id", "updates"]


def get_state_path(state_dir):
    return os.path.join(state_dir, "habit-data.json")


def load_or_create_state(state_dir):
    os.makedirs(state_dir, exist_ok=True)
    path = get_state_path(state_dir)
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return dict(DEFAULT_STATE)


def save_state(state_dir, state):
    path = get_state_path(state_dir)
    with open(path, "w") as f:
        json.dump(state, f, indent=2)


def find_habit(state, habit_id):
    for h in state.get("habits", []):
        if h["id"] == habit_id:
            return h
    return None


def validate_fields(data, required, action_name):
    missing = [f for f in required if f not in data]
    if missing:
        return {"status": "error", "message": f"{action_name} missing fields: {', '.join(missing)}"}
    return None


def handle_checkin(state, data):
    err = validate_fields(data, REQUIRED_CHECKIN_FIELDS, "checkin")
    if err:
        return err

    habit = find_habit(state, data["habit_id"])
    if not habit:
        return {"status": "error", "message": f"Habit '{data['habit_id']}' not found"}

    today = datetime.now().strftime("%Y-%m-%d")
    checkins = habit.get("checkins", [])

    # Prevent duplicate checkin for same day
    for c in checkins:
        if c["date"] == today:
            return {"status": "error", "message": f"Already checked in today ({today}). One checkin per day."}

    checkin_entry = {
        "date": today,
        "done": data["done"],
        "friction": data.get("friction") if data["done"] else None,
        "note": data.get("note", "")
    }
    checkins.append(checkin_entry)
    habit["checkins"] = checkins
    state["last_checkin_date"] = today

    return {"status": "saved", "action": "checkin", "habit_id": data["habit_id"]}


def handle_new_habit(state, data):
    err = validate_fields(data, REQUIRED_HABIT_FIELDS, "new_habit")
    if err:
        return err

    # Check for duplicate ID
    if find_habit(state, data["id"]):
        return {"status": "error", "message": f"Habit '{data['id']}' already exists"}

    today = datetime.now().strftime("%Y-%m-%d")
    habit = dict(data)
    habit.setdefault("protocol_version", 1)
    habit.setdefault("created_date", today)
    habit.setdefault("last_redesign_date", None)
    habit.setdefault("status", "active")
    habit.setdefault("checkins", [])

    # Deactivate other habits
    for h in state.get("habits", []):
        h["status"] = "paused"

    state["habits"].append(habit)
    state["active_habit_id"] = habit["id"]
    state["total_habits_attempted"] = state.get("total_habits_attempted", 0) + 1

    return {"status": "saved", "action": "new_habit", "habit_id": habit["id"]}


def handle_redesign(state, data):
    err = validate_fields(data, REQUIRED_REDESIGN_FIELDS, "redesign")
    if err:
        return err

    habit = find_habit(state, data["habit_id"])
    if not habit:
        return {"status": "error", "message": f"Habit '{data['habit_id']}' not found"}

    updates = data["updates"]
    allowed_fields = ["micro_habit", "two_minute_start", "anchor", "location",
                      "friction_estimate", "obstacles", "success_metric",
                      "protocol_version", "last_redesign_date"]

    for key, value in updates.items():
        if key in allowed_fields:
            habit[key] = value

    # Auto-set redesign metadata if not provided
    today = datetime.now().strftime("%Y-%m-%d")
    if "last_redesign_date" not in updates:
        habit["last_redesign_date"] = today
    if "protocol_version" not in updates:
        habit["protocol_version"] = habit.get("protocol_version", 1) + 1

    return {"status": "saved", "action": "redesign", "habit_id": data["habit_id"]}


def main():
    parser = argparse.ArgumentParser(description="Save habit checkin or update protocol")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.dirname(script_dir)
    parser.add_argument("--state-dir", default=os.path.join(base_dir, "state"),
                        help="Path to state directory")
    parser.add_argument("--action", required=True, choices=["checkin", "new_habit", "redesign"],
                        help="Action to perform")
    parser.add_argument("--data", required=True, help="JSON string with action data")
    args = parser.parse_args()

    try:
        data = json.loads(args.data)
    except json.JSONDecodeError as e:
        print(json.dumps({"status": "error", "message": f"Invalid JSON: {e}"}))
        sys.exit(1)

    state = load_or_create_state(args.state_dir)

    handlers = {
        "checkin": handle_checkin,
        "new_habit": handle_new_habit,
        "redesign": handle_redesign
    }

    result = handlers[args.action](state, data)

    if result["status"] == "saved":
        save_state(args.state_dir, state)

    print(json.dumps(result, indent=2))

    if result["status"] == "error":
        sys.exit(1)


if __name__ == "__main__":
    main()
