#!/usr/bin/env python3
"""Load gap analysis history by product category from state file."""

import argparse
import json
import os
import re
import sys
from datetime import datetime


def slugify(text):
    """Convert text to kebab-case slug."""
    text = text.lower().strip()
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'[\s_]+', '-', text)
    text = re.sub(r'-+', '-', text)
    return text.strip('-')


def load_state(state_path):
    """Load state file or return empty state."""
    if os.path.exists(state_path):
        try:
            with open(state_path, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            print(json.dumps({
                "warning": "State file corrupted, treating as empty.",
                "path": state_path,
            }), file=sys.stderr)
        except IOError as e:
            print(json.dumps({
                "warning": f"Cannot read state file: {e}",
                "path": state_path,
            }), file=sys.stderr)
    return {"categories": {}}


def calculate_delta_days(baseline, current):
    """Calculate days between two analysis dates."""
    try:
        d1 = datetime.strptime(baseline.get("date", ""), "%Y-%m-%d")
        d2 = datetime.strptime(current.get("date", ""), "%Y-%m-%d")
        return abs((d2 - d1).days)
    except (ValueError, TypeError):
        return None


def main():
    parser = argparse.ArgumentParser(description="Load gap analysis history")
    parser.add_argument("--state-dir", required=True, help="Path to state directory")
    parser.add_argument("--category", default=None, help="Product category name")
    parser.add_argument("--mode", default=None, choices=["latest", "compare", "list"],
                        help="Output mode: list, latest, or compare")
    args = parser.parse_args()

    state_path = os.path.join(args.state_dir, "gap-analyses.json")
    state = load_state(state_path)

    available = list(state.get("categories", {}).keys())

    # Default mode: list if no category, latest if category given
    mode = args.mode or ("list" if not args.category else "latest")

    # LIST mode — show all categories
    if mode == "list":
        categories_info = {}
        for cat, data in state.get("categories", {}).items():
            categories_info[cat] = len(data.get("analyses", []))
        print(json.dumps({
            "mode": "list",
            "categories": categories_info,
            "total_categories": len(categories_info),
        }, indent=2))
        return

    # Category required for latest/compare
    if not args.category:
        print(json.dumps({"error": "Category required for mode: " + mode}, indent=2))
        sys.exit(1)

    slug = slugify(args.category)
    cat_data = state.get("categories", {}).get(slug)

    if not cat_data or not cat_data.get("analyses"):
        print(json.dumps({
            "status": "not_found",
            "available": available,
        }, indent=2))
        sys.exit(1)

    analyses = cat_data["analyses"]

    # LATEST mode
    if mode == "latest":
        print(json.dumps({
            "mode": "latest",
            "category": slug,
            "analysis": analyses[-1],
        }, indent=2))
        return

    # COMPARE mode — need at least 2 analyses
    if len(analyses) < 2:
        print(json.dumps({
            "mode": "compare",
            "category": slug,
            "error": "Need at least 2 analyses to compare. Only 1 found.",
            "analysis": analyses[-1],
        }, indent=2))
        sys.exit(1)

    baseline = analyses[0]
    current = analyses[-1]
    delta_days = calculate_delta_days(baseline, current)

    result = {
        "mode": "compare",
        "category": slug,
        "baseline": baseline,
        "current": current,
    }
    if delta_days is not None:
        result["delta_days"] = delta_days

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
