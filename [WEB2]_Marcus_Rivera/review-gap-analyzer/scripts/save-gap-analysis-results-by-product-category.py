#!/usr/bin/env python3
"""Save gap analysis results by product category to state file."""

import argparse
import json
import os
import re
import sys


def slugify(text):
    """Convert text to kebab-case slug."""
    text = text.lower().strip()
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'[\s_]+', '-', text)
    text = re.sub(r'-+', '-', text)
    return text.strip('-')


def load_state(state_path):
    """Load existing state file or return empty state."""
    if os.path.exists(state_path):
        try:
            with open(state_path, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            pass
    return {"categories": {}}


def save_state(state_path, state):
    """Write state to file, creating directories as needed."""
    os.makedirs(os.path.dirname(state_path), exist_ok=True)
    with open(state_path, 'w') as f:
        json.dump(state, f, indent=2)


def main():
    parser = argparse.ArgumentParser(description="Save gap analysis results")
    parser.add_argument("--state-dir", required=True, help="Path to state directory")
    parser.add_argument("--category", required=True, help="Product category name")
    parser.add_argument("--data", required=True, help="JSON string of analysis result")
    args = parser.parse_args()

    # Parse analysis data
    try:
        analysis = json.loads(args.data)
    except json.JSONDecodeError as e:
        print(json.dumps({"error": f"Invalid JSON in --data: {e}"}, indent=2))
        sys.exit(1)

    slug = slugify(args.category)
    state_path = os.path.join(args.state_dir, "gap-analyses.json")

    state = load_state(state_path)

    # Initialize category if needed
    if slug not in state["categories"]:
        state["categories"][slug] = {"analyses": []}

    # Append new analysis
    state["categories"][slug]["analyses"].append(analysis)

    # Cap at 10 analyses per category (drop oldest)
    analyses = state["categories"][slug]["analyses"]
    if len(analyses) > 10:
        state["categories"][slug]["analyses"] = analyses[-10:]

    save_state(state_path, state)

    total = len(state["categories"][slug]["analyses"])
    print(json.dumps({
        "status": "saved",
        "category": slug,
        "total_analyses": total,
    }, indent=2))


if __name__ == "__main__":
    main()
