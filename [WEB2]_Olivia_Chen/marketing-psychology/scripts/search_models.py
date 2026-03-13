#!/usr/bin/env python3
"""Search engine for the marketing-psychology mental models database.

Zero external dependencies — stdlib only (json, argparse, re, os).

Usage:
    python scripts/search_models.py --query "pricing high tier anchor"
    python scripts/search_models.py --query "churn retention" --top 5
    python scripts/search_models.py --query "conversion" --category buyer
    python scripts/search_models.py --list-categories
"""

import argparse
import json
import os
import re


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(SCRIPT_DIR, "..", "data",
    "marketing-psychology-mental-models-all-categories-with-tags.json")


def load_models(path):
    """Load mental models from JSON file."""
    resolved = os.path.realpath(path)
    if not os.path.isfile(resolved):
        raise FileNotFoundError(f"Data file not found: {resolved}")
    with open(resolved, "r", encoding="utf-8") as f:
        return json.load(f)


def tokenize(text):
    """Split text into lowercase tokens (underscores kept, min length 3 to skip stop words)."""
    tokens = re.findall(r"[a-z0-9_]+", text.lower())
    return [t for t in tokens if len(t) >= 3]


def score_model(model, keywords):
    """Score a model by counting keyword matches across searchable fields."""
    searchable = " ".join([
        model.get("name", ""),
        model.get("description", ""),
        model.get("application", ""),
        " ".join(model.get("tags", [])),
        " ".join(model.get("challenge_keywords", [])),
    ]).lower()

    score = 0
    for kw in keywords:
        # Count occurrences of each keyword in the combined text
        score += len(re.findall(re.escape(kw), searchable))
    return score


def search(models, query, top=3, category=None):
    """Search models by query, optionally filtered by category."""
    if category:
        models = [m for m in models if m.get("category", "").lower() == category.lower()]

    keywords = tokenize(query)
    if not keywords:
        return []

    scored = []
    for model in models:
        s = score_model(model, keywords)
        if s > 0:
            scored.append((s, model))

    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:top]


def format_results(results, query, total_models):
    """Format search results for stdout."""
    lines = [f'=== Mental Models for: "{query}" ===', ""]

    if not results:
        lines.append("No models found matching your query.")
        lines.append("Try broader keywords or check available categories with --list-categories.")
        return "\n".join(lines)

    for i, (score, model) in enumerate(results, 1):
        lines.append(f"[{i}] {model['name']} (category: {model.get('category', 'unknown')})")
        lines.append(f"Psychology: {model.get('description', 'N/A')}")
        lines.append(f"Marketing Application: {model.get('application', 'N/A')}")
        tags = ", ".join(model.get("tags", []))
        lines.append(f"Tags: {tags}")
        lines.append("---")
        lines.append("")

    lines.append(f"Found {len(results)} of {total_models} models.")
    return "\n".join(lines)


def list_categories(models):
    """List all unique categories with counts."""
    cats = {}
    for m in models:
        c = m.get("category", "unknown")
        cats[c] = cats.get(c, 0) + 1

    lines = ["=== Categories ===", ""]
    for cat in sorted(cats):
        lines.append(f"  {cat} ({cats[cat]} models)")
    lines.append("")
    lines.append(f"Total: {len(models)} models across {len(cats)} categories.")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Search marketing-psychology mental models database.")
    parser.add_argument("--query", "-q", type=str,
        help="Keyword search string")
    parser.add_argument("--top", "-n", type=int, default=3,
        help="Number of top results to return (default: 3)")
    parser.add_argument("--category", "-c", type=str, default=None,
        help="Filter results by category")
    parser.add_argument("--list-categories", action="store_true",
        help="List all available categories")
    parser.add_argument("--data", type=str, default=DATA_FILE,
        help="Path to mental models JSON file")

    args = parser.parse_args()
    models = load_models(args.data)

    if args.list_categories:
        print(list_categories(models))
        return

    if not args.query:
        parser.error("--query is required (or use --list-categories)")

    results = search(models, args.query, top=args.top, category=args.category)
    print(format_results(results, args.query, len(models)))


if __name__ == "__main__":
    main()
