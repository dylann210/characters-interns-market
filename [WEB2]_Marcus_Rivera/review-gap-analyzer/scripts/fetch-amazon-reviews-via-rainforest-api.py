#!/usr/bin/env python3
"""Fetch Amazon reviews via Rainforest API."""

import argparse
import json
import os
import re
import sys
import urllib.request
import urllib.error

SETUP_GUIDE = """[Review Gap Analyzer] Amazon analysis requires Rainforest API.

Cost: ~$0.001 per request (~$0.20 for 200 reviews)
Free tier: 100 requests/month at rainforestapi.com

Setup:
  1. Sign up at: https://rainforestapi.com
  2. Copy API key from dashboard
  3. Run: export RAINFOREST_API_KEY=your_key
     (add to ~/.zshrc to persist)

Then re-run your request."""


def extract_asin(value):
    """Extract ASIN from argument (could be plain ASIN or Amazon URL)."""
    # Direct ASIN: 10-char alphanumeric starting with B
    if re.match(r'^[A-Z0-9]{10}$', value):
        return value
    # URL patterns: /dp/ASIN or /product/ASIN or /gp/product/ASIN
    match = re.search(r'(?:/dp/|/product/|/gp/product/)([A-Z0-9]{10})', value)
    return match.group(1) if match else None


def fetch_reviews_page(api_key, asin, page=1, filter_star="critical"):
    """Fetch a single page of reviews from Rainforest API."""
    params = (
        f"api_key={api_key}&type=product_reviews"
        f"&asin={asin}&filter_by_star={filter_star}&page={page}"
    )
    url = f"https://api.rainforestapi.com/request?{params}"
    req = urllib.request.Request(url, headers={
        "User-Agent": "ReviewGapAnalyzer/1.0"
    })
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode() if e.fp else ""
        if e.code == 401 or "invalid" in body.lower():
            return {"error": "Rainforest API: Invalid API key"}
        if e.code == 429 or "quota" in body.lower():
            return {"error": "Rainforest API quota exceeded. Check dashboard."}
        return {"error": f"Rainforest API returned {e.code}"}
    except urllib.error.URLError as e:
        return {"error": f"Network error: {e.reason}"}


def parse_reviews(data):
    """Parse reviews from Rainforest API response."""
    reviews = []
    for r in data.get("reviews", []):
        reviews.append({
            "rating": r.get("rating", 0),
            "title": r.get("title", ""),
            "text": r.get("body", ""),
            "date": r.get("date", {}).get("raw", "") if isinstance(r.get("date"), dict) else str(r.get("date", "")),
        })
    return reviews


def main():
    parser = argparse.ArgumentParser(description="Fetch Amazon reviews via Rainforest API")
    parser.add_argument("--asin", required=True, help="ASIN or Amazon product URL")
    parser.add_argument("--limit", type=int, default=200, help="Max reviews to fetch")
    parser.add_argument("--stars", default="critical", help="Star filter (default: critical = 1-2 stars)")
    args = parser.parse_args()

    # Check API key
    api_key = os.environ.get("RAINFOREST_API_KEY")
    if not api_key:
        print(SETUP_GUIDE)
        sys.exit(1)

    asin = extract_asin(args.asin)
    if not asin:
        print(json.dumps({"error": f"Cannot extract ASIN from: {args.asin}"}, indent=2))
        sys.exit(1)

    all_reviews = []
    page = 1
    # Rainforest returns ~10 reviews per page
    max_pages = (args.limit // 10) + 1

    while len(all_reviews) < args.limit and page <= max_pages:
        data = fetch_reviews_page(api_key, asin, page, args.stars)
        if "error" in data:
            if all_reviews:
                break
            print(json.dumps(data, indent=2))
            sys.exit(1)

        reviews = parse_reviews(data)
        if not reviews:
            if not all_reviews and page == 1:
                print(json.dumps({"error": f"Product not found for ASIN: {asin}"}, indent=2))
                sys.exit(1)
            break

        all_reviews.extend(reviews)
        page += 1

    all_reviews = all_reviews[:args.limit]

    result = {
        "source": "amazon",
        "asin": asin,
        "review_count": len(all_reviews),
        "reviews": all_reviews,
    }
    if not all_reviews:
        result["note"] = "No critical reviews found"

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
