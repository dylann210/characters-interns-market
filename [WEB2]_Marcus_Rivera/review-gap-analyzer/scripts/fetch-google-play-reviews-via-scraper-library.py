#!/usr/bin/env python3
"""Fetch Google Play reviews via google-play-scraper library."""

import argparse
import json
import sys
import re
from urllib.parse import urlparse, parse_qs


def extract_app_id(url):
    """Extract app_id from Google Play URL."""
    parsed = urlparse(url)
    params = parse_qs(parsed.query)
    app_id = params.get("id", [None])[0]
    if app_id:
        return app_id
    # Fallback: regex
    match = re.search(r'id=([a-zA-Z0-9_.]+)', url)
    return match.group(1) if match else None


def fetch_reviews_for_score(app_id, score, lang, country, limit):
    """Fetch reviews filtered by a specific star score."""
    from google_play_scraper import reviews, Sort

    result_reviews, _ = reviews(
        app_id,
        lang=lang,
        country=country,
        sort=Sort.NEWEST,
        filter_score_with=score,
        count=limit,
    )
    return result_reviews


def format_review(r):
    """Convert scraper review object to standard format."""
    return {
        "rating": r.get("score", 0),
        "title": "",  # Google Play reviews don't have titles
        "text": r.get("content", ""),
        "date": r.get("at", "").isoformat() if hasattr(r.get("at", ""), "isoformat") else str(r.get("at", "")),
    }


def main():
    parser = argparse.ArgumentParser(description="Fetch Google Play reviews")
    parser.add_argument("--url", required=True, help="Google Play Store URL")
    parser.add_argument("--lang", default="en", help="Language code")
    parser.add_argument("--country", default="us", help="Country code")
    parser.add_argument("--limit", type=int, default=200, help="Max reviews to fetch")
    parser.add_argument("--stars", default=None, help="Filter by star ratings (e.g. 1,2)")
    args = parser.parse_args()

    app_id = extract_app_id(args.url)
    if not app_id:
        print(json.dumps({"error": "Cannot extract app_id from URL"}, indent=2))
        sys.exit(1)

    try:
        from google_play_scraper import reviews, Sort  # noqa: F401
    except ModuleNotFoundError:
        print(json.dumps({"error": "Run: pip install google-play-scraper"}, indent=2))
        sys.exit(1)

    star_scores = [int(s) for s in args.stars.split(",")] if args.stars else [1]

    all_reviews = []
    try:
        for score in star_scores:
            per_score_limit = args.limit // len(star_scores)
            result = fetch_reviews_for_score(app_id, score, args.lang, args.country, per_score_limit)
            all_reviews.extend(format_review(r) for r in result)
    except Exception as e:
        err_msg = str(e)
        if "not found" in err_msg.lower() or "404" in err_msg:
            print(json.dumps({"error": "App not found on Google Play"}, indent=2))
        else:
            print(json.dumps({"error": f"Google Play scraper error: {err_msg}"}, indent=2))
        sys.exit(1)

    # Sort by date descending, trim to limit
    all_reviews.sort(key=lambda r: r["date"], reverse=True)
    all_reviews = all_reviews[:args.limit]

    result = {
        "source": "google_play",
        "app_id": app_id,
        "review_count": len(all_reviews),
        "reviews": all_reviews,
    }
    if not all_reviews:
        result["note"] = "No critical reviews found"

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
