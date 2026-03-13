#!/usr/bin/env python3
"""Fetch Shopee product reviews via public API."""

import argparse
import json
import re
import sys
import time
import urllib.request
import urllib.error


def extract_shopee_ids(url):
    """Extract shopid and itemid from Shopee URL pattern i.{shopid}.{itemid}."""
    match = re.search(r'i\.(\d+)\.(\d+)', url)
    if match:
        return match.group(1), match.group(2)
    return None, None


def extract_tld(url):
    """Extract TLD from Shopee URL (e.g. vn, sg, ph)."""
    match = re.search(r'shopee\.(\w+)', url)
    return match.group(1) if match else "vn"


def fetch_ratings_page(tld, shopid, itemid, offset=0, limit=50, filter_val=0):
    """Fetch a single page of ratings from Shopee API."""
    api_url = (
        f"https://shopee.{tld}/api/v2/item/get_ratings?"
        f"itemid={itemid}&shopid={shopid}"
        f"&filter={filter_val}&limit={limit}&offset={offset}"
    )
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                       "AppleWebKit/537.36 (KHTML, like Gecko) "
                       "Chrome/120.0.0.0 Safari/537.36",
        "Referer": f"https://shopee.{tld}/",
        "Accept": "application/json",
    }
    req = urllib.request.Request(api_url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        if e.code == 429:
            return {"error": "Rate limited by Shopee. Wait 60s and retry."}
        if e.code == 403:
            return {"error": "Shopee denied access (403). Product may not exist, or Shopee is blocking this request. Try a valid Shopee URL."}
        return {"error": f"Shopee API returned {e.code}"}
    except urllib.error.URLError as e:
        return {"error": f"Network error: {e.reason}"}


def parse_ratings(data):
    """Parse reviews from Shopee ratings response."""
    reviews = []
    ratings = data.get("data", {}).get("ratings", [])
    if not ratings:
        return reviews

    for r in ratings:
        reviews.append({
            "rating": r.get("rating_star", 0),
            "title": "",
            "text": r.get("comment", ""),
            "date": time.strftime("%Y-%m-%d", time.localtime(r.get("ctime", 0))) if r.get("ctime") else "",
        })
    return reviews


def main():
    parser = argparse.ArgumentParser(description="Fetch Shopee product reviews")
    parser.add_argument("--url", required=True, help="Shopee product URL")
    parser.add_argument("--limit", type=int, default=200, help="Max reviews to fetch")
    parser.add_argument("--stars", default=None, help="Filter by star ratings (e.g. 1,2)")
    args = parser.parse_args()

    shopid, itemid = extract_shopee_ids(args.url)
    if not shopid or not itemid:
        print(json.dumps({"error": "Cannot parse shopid/itemid from URL"}, indent=2))
        sys.exit(1)

    tld = extract_tld(args.url)
    star_filter = set(int(s) for s in args.stars.split(",")) if args.stars else None

    # Use filter=1 for critical reviews (1-star) by default
    filter_val = 1 if not star_filter else 0

    all_reviews = []
    offset = 0
    page_size = 50

    while len(all_reviews) < args.limit:
        data = fetch_ratings_page(tld, shopid, itemid, offset, page_size, filter_val)
        if "error" in data:
            if all_reviews:
                break
            print(json.dumps(data, indent=2))
            sys.exit(1)

        reviews = parse_ratings(data)
        if not reviews:
            if not all_reviews:
                print(json.dumps({"error": "Product not found or no reviews available"}, indent=2))
                sys.exit(1)
            break

        all_reviews.extend(reviews)
        offset += page_size
        time.sleep(0.5)  # Polite delay between requests

    # Apply star filter
    if star_filter:
        all_reviews = [r for r in all_reviews if r["rating"] in star_filter]

    all_reviews = all_reviews[:args.limit]

    result = {
        "source": "shopee",
        "shopid": shopid,
        "itemid": itemid,
        "review_count": len(all_reviews),
        "reviews": all_reviews,
    }
    if not all_reviews:
        result["note"] = "No critical reviews found"

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
