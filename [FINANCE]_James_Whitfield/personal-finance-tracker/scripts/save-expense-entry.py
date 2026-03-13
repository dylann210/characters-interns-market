#!/usr/bin/env python3
"""Save expense entries to monthly JSON state files with atomic write and validation."""

import json
import os
import sys
import tempfile
from datetime import datetime

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
STATE_DIR = os.path.join(SCRIPT_DIR, "..", "state")


def validate_entry(entry, index):
    """Validate a single expense entry. Returns (cleaned_entry, error_msg)."""
    errors = []

    # Validate date
    date_str = entry.get("date", "")
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except (ValueError, TypeError):
        errors.append(f"entry[{index}]: invalid date '{date_str}'")

    # Validate amount
    amount = entry.get("amount")
    try:
        amount = float(amount)
        if amount <= 0:
            errors.append(f"entry[{index}]: amount must be > 0, got {amount}")
    except (TypeError, ValueError):
        errors.append(f"entry[{index}]: invalid amount '{amount}'")

    # Validate category
    category = entry.get("category", "")
    if not isinstance(category, str) or not category.strip():
        errors.append(f"entry[{index}]: category must be non-empty string")

    # Validate description
    description = entry.get("description", "")
    if not isinstance(description, str):
        description = str(description)

    if errors:
        return None, errors

    return {
        "date": date_str,
        "description": description.strip(),
        "amount": round(float(amount), 2),
        "category": category.strip(),
    }, []


def atomic_write(filepath, data):
    """Write JSON data atomically via temp file + rename."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(
        dir=os.path.dirname(filepath), suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        os.replace(tmp_path, filepath)
    except Exception:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise


def main():
    # Read stdin
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw)
    except json.JSONDecodeError as e:
        print(json.dumps({"error": f"Invalid JSON input: {e}"}))
        sys.exit(1)

    entries = payload.get("entries", [])
    if not entries:
        print(json.dumps({"error": "No entries provided"}))
        sys.exit(1)

    # Validate all entries
    valid_entries = []
    all_errors = []
    for i, entry in enumerate(entries):
        cleaned, errs = validate_entry(entry, i)
        if cleaned:
            valid_entries.append(cleaned)
        all_errors.extend(errs)

    if not valid_entries:
        print(json.dumps({"error": "No valid entries", "details": all_errors}))
        sys.exit(1)

    # Determine target month from first valid entry
    month_str = valid_entries[0]["date"][:7]  # YYYY-MM
    target_file = os.path.join(STATE_DIR, f"expenses-{month_str}.json")

    # Load existing or create new
    if os.path.exists(target_file):
        with open(target_file, "r") as f:
            data = json.load(f)
    else:
        data = {"month": month_str, "entries": []}

    # Append valid entries
    data["entries"].extend(valid_entries)

    # Atomic write
    atomic_write(target_file, data)

    # Summary
    result = {
        "saved": len(valid_entries),
        "month": month_str,
        "total_entries": len(data["entries"]),
    }
    if all_errors:
        result["skipped_errors"] = all_errors

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
