#!/usr/bin/env python3
"""Fetch market data from CoinGecko API for a given coin."""
import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone

import requests

COINGECKO_BASE = "https://api.coingecko.com/api/v3"
TIMEOUT = 10


def resolve_coin_id(query):
    """Resolve coin ID from symbol/name via search endpoint."""
    resp = requests.get(
        f"{COINGECKO_BASE}/search",
        params={"query": query},
        timeout=TIMEOUT,
    )
    resp.raise_for_status()
    coins = resp.json().get("coins", [])
    if not coins:
        return None
    # Exact match on id or symbol first
    for coin in coins:
        if coin["id"] == query.lower() or coin["symbol"] == query.lower():
            return coin["id"]
    return coins[0]["id"]


def fetch_market_data(coin_id):
    """Fetch core market data for a coin."""
    resp = requests.get(
        f"{COINGECKO_BASE}/coins/{coin_id}",
        params={
            "localization": "false",
            "tickers": "false",
            "market_data": "true",
            "community_data": "false",
        },
        timeout=TIMEOUT,
    )
    resp.raise_for_status()
    raw = resp.json()
    md = raw.get("market_data", {})

    return {
        "coin_id": raw.get("id"),
        "name": raw.get("name"),
        "symbol": raw.get("symbol", "").upper(),
        "market_cap_rank": raw.get("market_cap_rank"),
        "current_price_usd": md.get("current_price", {}).get("usd"),
        "market_cap_usd": md.get("market_cap", {}).get("usd"),
        "total_volume_usd": md.get("total_volume", {}).get("usd"),
        "ath_usd": md.get("ath", {}).get("usd"),
        "atl_usd": md.get("atl", {}).get("usd"),
        "price_change_24h_pct": md.get("price_change_percentage_24h"),
        "price_change_7d_pct": md.get("price_change_percentage_7d"),
        "price_change_30d_pct": md.get("price_change_percentage_30d"),
    }


def fetch_tickers(coin_id):
    """Fetch exchange tickers for a coin."""
    resp = requests.get(
        f"{COINGECKO_BASE}/coins/{coin_id}/tickers",
        timeout=TIMEOUT,
    )
    resp.raise_for_status()
    tickers = resp.json().get("tickers", [])

    exchanges = {}
    for t in tickers:
        name = t.get("market", {}).get("name", "Unknown")
        vol = t.get("volume", 0) or 0
        if name in exchanges:
            exchanges[name] += vol
        else:
            exchanges[name] = vol

    sorted_ex = sorted(exchanges.items(), key=lambda x: x[1], reverse=True)
    return {
        "exchange_count": len(exchanges),
        "top_exchanges": [
            {"name": name, "volume": vol} for name, vol in sorted_ex[:10]
        ],
    }


def main():
    parser = argparse.ArgumentParser(
        description="Fetch market data from CoinGecko for a cryptocurrency."
    )
    parser.add_argument(
        "coin", help="Coin ID or symbol (e.g., bitcoin, aave, ETH)"
    )
    parser.add_argument(
        "--output", default="output/", help="Output directory (default: output/)"
    )
    args = parser.parse_args()

    try:
        # Resolve coin ID
        coin_id = resolve_coin_id(args.coin)
        if not coin_id:
            print(f"Error: Could not find coin '{args.coin}'", file=sys.stderr)
            sys.exit(1)
        print(f"Resolved coin ID: {coin_id}")

        # Fetch market data
        market = fetch_market_data(coin_id)
        time.sleep(2)  # Rate limit: sleep 2s between calls

        # Fetch tickers
        tickers = fetch_tickers(coin_id)

        # Combine results
        data = {
            **market,
            **tickers,
            "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "source": "coingecko",
        }

        # Save output
        os.makedirs(args.output, exist_ok=True)
        output_path = os.path.join(args.output, f"coingecko_{coin_id}.json")
        with open(output_path, "w") as f:
            json.dump(data, f, indent=2)
        print(f"Saved: {output_path}")

    except requests.exceptions.Timeout:
        print("Error: CoinGecko API request timed out", file=sys.stderr)
        sys.exit(1)
    except requests.exceptions.HTTPError as e:
        print(f"Error: CoinGecko API returned {e.response.status_code}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
