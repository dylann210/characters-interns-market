#!/usr/bin/env python3
"""Fetch recently launched tokens from pump.fun frontend API."""
import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

PUMPFUN_API = "https://frontend-api.pump.fun"
USER_AGENT = "PumpFunScanner/1.0"
TIMEOUT = 15


def fetch_coins(limit, offset=0):
    """Fetch coins list from pump.fun API. Returns list or None on failure."""
    url = (
        f"{PUMPFUN_API}/coins?offset={offset}&limit={limit}"
        f"&sort=created_timestamp&order=DESC&includeNsfw=false"
    )
    req = Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urlopen(req, timeout=TIMEOUT) as resp:
            return json.loads(resp.read().decode())
    except HTTPError as e:
        if e.code == 429:
            return "rate_limited"
        print(f"HTTP error {e.code}: {e.reason}", file=sys.stderr)
        return None
    except (URLError, TimeoutError) as e:
        print(f"Connection error: {e}", file=sys.stderr)
        return None


def calc_bonding_curve_pct(coin):
    """Estimate bonding curve progress from virtual SOL reserves."""
    try:
        sol_reserves = float(coin.get("virtual_sol_reserves", 0)) / 1e9
        # pump.fun graduation threshold ~85 SOL
        return min(round((sol_reserves / 85.0) * 100, 1), 100.0)
    except (ValueError, TypeError):
        return 0.0


def fetch_recent_launches(hours, limit):
    """Fetch tokens launched within the last N hours, up to limit."""
    cutoff = time.time() - (hours * 3600)
    tokens = []
    offset = 0
    page_size = min(limit, 50)

    while len(tokens) < limit:
        data = fetch_coins(page_size, offset)

        # Handle rate limit — wait 30s, retry once
        if data == "rate_limited":
            print("Rate limited (429). Waiting 30s...", file=sys.stderr)
            time.sleep(30)
            data = fetch_coins(page_size, offset)
            if data == "rate_limited" or data is None:
                print("Still rate limited after retry. Stopping.", file=sys.stderr)
                break

        if not data or not isinstance(data, list):
            break

        for coin in data:
            ts = coin.get("created_timestamp", 0)
            # pump.fun returns Unix ms
            created_ts = ts / 1000 if ts > 1e12 else ts
            if created_ts < cutoff:
                # Older than window — stop pagination
                return tokens[:limit]

            tokens.append({
                "mint": coin.get("mint", ""),
                "name": coin.get("name", ""),
                "symbol": coin.get("symbol", ""),
                "creator": coin.get("creator", ""),
                "market_cap": coin.get("usd_market_cap", 0),
                "market_cap_sol": coin.get("market_cap", 0),
                "bonding_curve_progress": calc_bonding_curve_pct(coin),
                "complete": coin.get("complete", False),
                "created_timestamp": int(created_ts),
                "image_uri": coin.get("image_uri", ""),
                "raydium_pool": coin.get("raydium_pool"),
            })

        offset += len(data)
        if len(data) < page_size:
            break
        time.sleep(1)  # Respect rate limits (~60 req/min)

    return tokens[:limit]


def main():
    parser = argparse.ArgumentParser(
        description="Fetch new token launches from pump.fun"
    )
    parser.add_argument(
        "--hours", type=int, default=6,
        help="Fetch tokens launched within last N hours (default: 6)"
    )
    parser.add_argument(
        "--limit", type=int, default=30,
        help="Max tokens to return (default: 30)"
    )
    parser.add_argument(
        "--output", default="output/",
        help="Output directory (default: output/)"
    )
    args = parser.parse_args()

    print(f"Fetching tokens launched in last {args.hours}h (limit: {args.limit})...")

    try:
        tokens = fetch_recent_launches(args.hours, args.limit)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    result = {
        "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "pump.fun",
        "hours_window": args.hours,
        "total_found": len(tokens),
        "tokens": tokens,
    }

    os.makedirs(args.output, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    out_path = os.path.join(args.output, f"pump-fun-launches-{ts}.json")

    with open(out_path, "w") as f:
        json.dump(result, f, indent=2)

    print(f"Found {len(tokens)} tokens. Saved: {out_path}")


if __name__ == "__main__":
    main()
