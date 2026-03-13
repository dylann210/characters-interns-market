#!/usr/bin/env python3
"""Fetch App Store reviews via iTunes RSS unofficial API."""

import argparse
import json
import re
import sys
import urllib.request
import urllib.error


def extract_app_info(url):
    """Extract app_id and country from App Store URL."""
    # Pattern: apps.apple.com/{country}/app/{name}/id{app_id}
    match = re.search(r'apps\.apple\.com/(\w+)/app/.+/id(\d+)', url)
    if match:
        return match.group(2), match.group(1)
    # Fallback: just extract id
    match = re.search(r'id(\d+)', url)
    if match:
        return match.group(1), None
    return None, None


def fetch_page(app_id, country, page=1):
    """Fetch a single page of reviews from iTunes RSS."""
    url = (
        f"https://itunes.apple.com/{country}/rss/customerreviews"
        f"/page={page}/id={app_id}/json"
    )
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        return {"error": f"iTunes API returned {e.code}"}
    except urllib.error.URLError as e:
        return {"error": f"Network error: {e.reason}"}


def parse_reviews(data):
    """Parse reviews from iTunes RSS JSON response."""
    reviews = []
    feed = data.get("feed", {})
    entries = feed.get("entry", [])
    if not isinstance(entries, list):
        entries = [entries]

    for entry in entries:
        # Skip app metadata entry (no rating)
        rating_obj = entry.get("im:rating")
        if not rating_obj:
            continue
        reviews.append({
            "rating": int(rating_obj.get("label", "0")),
            "title": entry.get("title", {}).get("label", ""),
            "text": entry.get("content", {}).get("label", ""),
            "date": entry.get("updated", {}).get("label", ""),
        })
    return reviews


def main():
    parser = argparse.ArgumentParser(description="Fetch App Store reviews")
    parser.add_argument("--url", required=True, help="App Store URL")
    parser.add_argument("--country", default=None, help="Country code (default: from URL or us)")
    parser.add_argument("--limit", type=int, default=200, help="Max reviews to fetch")
    parser.add_argument("--stars", default=None, help="Filter by star ratings (e.g. 1,2)")
    args = parser.parse_args()

    app_id, url_country = extract_app_info(args.url)
    if not app_id:
        print(json.dumps({"error": "Cannot extract app_id from URL"}, indent=2))
        sys.exit(1)

    country = args.country or url_country or "us"
    star_filter = set(int(s) for s in args.stars.split(",")) if args.stars else None

    all_reviews = []
    # iTunes RSS supports pages 1-10 (10 reviews per page = max ~100)
    for page in range(1, 11):
        if len(all_reviews) >= args.limit:
            break
        data = fetch_page(app_id, country, page)
        if "error" in data:
            if all_reviews:
                break  # Return what we have
            print(json.dumps(data, indent=2))
            sys.exit(1)
        reviews = parse_reviews(data)
        if not reviews:
            break
        all_reviews.extend(reviews)

    # Apply star filter
    if star_filter:
        all_reviews = [r for r in all_reviews if r["rating"] in star_filter]

    # Trim to limit
    all_reviews = all_reviews[:args.limit]

    result = {
        "source": "app_store",
        "app_id": app_id,
        "review_count": len(all_reviews),
        "reviews": all_reviews,
    }
    if not all_reviews:
        result["note"] = "No critical reviews found"

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
