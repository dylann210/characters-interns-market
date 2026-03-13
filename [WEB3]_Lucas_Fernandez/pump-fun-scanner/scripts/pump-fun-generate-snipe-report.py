#!/usr/bin/env python3
"""Generate HTML snipe potential report from pump-fun launch + creator score data."""
import argparse
import glob
import json
import os
import sys
from datetime import datetime

# Import HTML template from sibling module
sys.path.insert(0, os.path.dirname(__file__))
from importlib import import_module
html_tpl = import_module("pump-fun-snipe-report-html-template")


def load_launches(input_dir):
    """Load the most recent launches JSON from input dir."""
    files = sorted(glob.glob(os.path.join(input_dir, "pump-fun-launches-*.json")), reverse=True)
    if not files:
        return None
    with open(files[0]) as f:
        return json.load(f)


def load_creator_scores(input_dir):
    """Load all creator score JSONs keyed by wallet address."""
    scores = {}
    for path in glob.glob(os.path.join(input_dir, "creator-score-*.json")):
        with open(path) as f:
            data = json.load(f)
        scores[data.get("wallet", "")] = data
    return scores


# --- Scoring (from references/snipe-potential-scoring-criteria) ---

def score_bonding_curve(pct):
    if 50 <= pct <= 80: return 25
    if 30 <= pct < 50: return 18
    if 80 < pct <= 90: return 12
    if 20 <= pct < 30: return 10
    if pct > 90: return 5
    return 3

def score_holder_distribution(mcap, bp):
    """Estimate from market cap vs bonding curve (0-25)."""
    if mcap <= 0: return 10
    if bp > 80 and mcap < 10000: return 8
    if bp < 50 and mcap > 20000: return 20
    if 50 <= bp <= 80: return 18
    return 12

def score_momentum(mcap, bp, complete):
    """Estimate from mcap relative to curve position (0-25)."""
    if complete: return 5
    if mcap <= 0: return 5
    if mcap > 50000 and bp < 80: return 25
    if mcap > 20000 and bp < 70: return 20
    if mcap > 5000: return 15
    if mcap > 1000: return 10
    return 5

def get_rating(score):
    if score >= 75: return "HIGH", "#e74c3c"
    if score >= 50: return "MEDIUM", "#f39c12"
    if score >= 25: return "LOW", "#95a5a6"
    return "AVOID", "#555"


def calculate_snipe_score(token, creator_scores):
    """Calculate composite snipe score (0-100) for a token."""
    bp = token.get("bonding_curve_progress", 0)
    mcap = token.get("market_cap", 0) or 0
    creator = token.get("creator", "")

    dim1 = score_bonding_curve(bp)
    creator_data = creator_scores.get(creator)
    dim2 = creator_data["score"] if creator_data else 12
    dim3 = score_holder_distribution(mcap, bp)
    dim4 = score_momentum(mcap, bp, token.get("complete", False))

    raw = dim1 + dim2 + dim3 + dim4
    if creator_data:
        flags = creator_data.get("flags", {})
        if flags.get("rug_pattern_detected"): raw -= 25
        if flags.get("serial_deployer"): raw -= 10

    final = max(raw, 0)
    rating, color = get_rating(final)
    return {
        "score": final, "rating": rating, "color": color,
        "breakdown": {"bonding_curve": dim1, "creator": dim2,
                      "holders": dim3, "momentum": dim4},
    }


def main():
    parser = argparse.ArgumentParser(
        description="Generate snipe potential HTML report from pump-fun data"
    )
    parser.add_argument("input_dir", help="Dir with JSON from fetch + score scripts")
    parser.add_argument("--output", default="output/", help="Output dir (default: output/)")
    args = parser.parse_args()

    if not os.path.isdir(args.input_dir):
        print(f"Error: {args.input_dir} is not a directory", file=sys.stderr)
        sys.exit(1)

    launches = load_launches(args.input_dir)
    if not launches:
        print("Error: No pump-fun-launches-*.json found", file=sys.stderr)
        sys.exit(1)

    creator_scores = load_creator_scores(args.input_dir)
    print(f"Loaded {launches['total_found']} tokens, {len(creator_scores)} creator scores")

    scored = []
    for token in launches.get("tokens", []):
        scoring = calculate_snipe_score(token, creator_scores)
        scored.append({"token": token, "scoring": scoring})
    scored.sort(key=lambda x: x["scoring"]["score"], reverse=True)

    meta = {"total": len(scored), "hours": launches.get("hours_window", "?")}
    html = html_tpl.generate_html(scored, meta)

    os.makedirs(args.output, exist_ok=True)
    out_path = os.path.join(args.output, f"snipe-report-{datetime.now():%Y%m%d}.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Report saved: {out_path}")
    for item in scored[:3]:
        t, s = item["token"], item["scoring"]
        print(f"  {t.get('symbol','?'):8s} Score:{s['score']:3d} ({s['rating']}) "
              f"BC:{t.get('bonding_curve_progress',0):.0f}%")


if __name__ == "__main__":
    main()
