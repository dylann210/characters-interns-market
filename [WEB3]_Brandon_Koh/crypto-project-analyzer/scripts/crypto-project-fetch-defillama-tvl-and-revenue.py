#!/usr/bin/env python3
"""Fetch TVL and revenue data from DeFi Llama API for a protocol."""
import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone

import requests

DEFILLAMA_BASE = "https://api.llama.fi"
TIMEOUT = 10


def fetch_protocol_tvl(slug):
    """Fetch protocol TVL and metadata."""
    resp = requests.get(f"{DEFILLAMA_BASE}/protocol/{slug}", timeout=TIMEOUT)
    resp.raise_for_status()
    raw = resp.json()

    # tvl field is a historical time-series array; extract latest value
    tvl_raw = raw.get("tvl")
    if isinstance(tvl_raw, list) and tvl_raw:
        current_tvl = tvl_raw[-1].get("totalLiquidityUSD", 0)
    elif isinstance(tvl_raw, (int, float)):
        current_tvl = tvl_raw
    else:
        current_tvl = 0

    return {
        "slug": slug,
        "name": raw.get("name"),
        "category": raw.get("category"),
        "chains": raw.get("chains", []),
        "tvl": current_tvl,
        "tvl_prev_day": raw.get("tvlPrevDay"),
        "change_1d": raw.get("change_1d"),
        "change_7d": raw.get("change_7d"),
        "change_30d": raw.get("change_30d"),
    }


def fetch_protocol_fees(slug):
    """Fetch protocol fees and revenue."""
    try:
        resp = requests.get(
            f"{DEFILLAMA_BASE}/summary/fees/{slug}", timeout=TIMEOUT
        )
        resp.raise_for_status()
        raw = resp.json()
        return {
            "fees_24h": raw.get("total24h"),
            "fees_7d": raw.get("total7d"),
            "fees_30d": raw.get("total30d"),
            "revenue_24h": raw.get("revenue24h"),
            "revenue_7d": raw.get("revenue7d"),
        }
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            print(f"Warning: No fee data for '{slug}', skipping", file=sys.stderr)
            return {
                "fees_24h": None,
                "fees_7d": None,
                "fees_30d": None,
                "revenue_24h": None,
                "revenue_7d": None,
            }
        raise


def main():
    parser = argparse.ArgumentParser(
        description="Fetch TVL and revenue data from DeFi Llama for a protocol."
    )
    parser.add_argument(
        "slug", help="Protocol slug (e.g., aave, uniswap, lido)"
    )
    parser.add_argument(
        "--output", default="output/", help="Output directory (default: output/)"
    )
    args = parser.parse_args()

    try:
        # Fetch TVL data
        tvl_data = fetch_protocol_tvl(args.slug)
        time.sleep(1)  # Be respectful of rate limits

        # Fetch fee/revenue data
        fee_data = fetch_protocol_fees(args.slug)

        # Combine results
        data = {
            **tvl_data,
            **fee_data,
            "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "source": "defillama",
        }

        # Save output
        os.makedirs(args.output, exist_ok=True)
        output_path = os.path.join(args.output, f"defillama_{args.slug}.json")
        with open(output_path, "w") as f:
            json.dump(data, f, indent=2)
        print(f"Saved: {output_path}")

    except requests.exceptions.Timeout:
        print("Error: DeFi Llama API request timed out", file=sys.stderr)
        sys.exit(1)
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            print(f"Error: Protocol '{args.slug}' not found on DeFi Llama", file=sys.stderr)
        else:
            print(f"Error: DeFi Llama API returned {e.response.status_code}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
