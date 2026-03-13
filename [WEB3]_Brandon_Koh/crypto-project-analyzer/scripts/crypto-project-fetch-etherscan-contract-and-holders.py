#!/usr/bin/env python3
"""Fetch contract verification and holder data from Etherscan API."""
import argparse
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone

import requests

ETHERSCAN_BASE = "https://api.etherscan.io/api"
TIMEOUT = 10


def get_api_key():
    """Get Etherscan API key from env var. No interactive fallback."""
    api_key = os.getenv("ETHERSCAN_API_KEY")
    if not api_key:
        print("Error: ETHERSCAN_API_KEY env var is required. Get a free key at etherscan.io/apis", file=sys.stderr)
        sys.exit(1)
    return api_key


def check_contract_verified(address, api_key):
    """Check if contract is verified by fetching ABI."""
    resp = requests.get(
        ETHERSCAN_BASE,
        params={
            "module": "contract",
            "action": "getabi",
            "address": address,
            "apikey": api_key,
        },
        timeout=TIMEOUT,
    )
    resp.raise_for_status()
    data = resp.json()
    return data.get("status") == "1"


def fetch_top_holders(address, api_key):
    """Fetch top token holders."""
    resp = requests.get(
        ETHERSCAN_BASE,
        params={
            "module": "token",
            "action": "tokenholderlist",
            "contractaddress": address,
            "page": "1",
            "offset": "20",
            "apikey": api_key,
        },
        timeout=TIMEOUT,
    )
    resp.raise_for_status()
    data = resp.json()
    holders = data.get("result", [])

    if not isinstance(holders, list):
        return {"top_holders": [], "top10_total_tokens": 0}

    top10 = holders[:10]
    holder_list = []
    total_tokens = 0
    for h in top10:
        try:
            val = int(h.get("TokenHolderQuantity", 0))
        except (ValueError, TypeError):
            val = 0
        holder_list.append({
            "address": h.get("TokenHolderAddress", ""),
            "quantity": val,
        })
        total_tokens += val

    return {
        "top_holders": holder_list,
        "top10_total_tokens": total_tokens,
    }


def fetch_recent_token_txs(address, api_key):
    """Fetch token transfer count in last 30 days."""
    resp = requests.get(
        ETHERSCAN_BASE,
        params={
            "module": "account",
            "action": "tokentx",
            "contractaddress": address,
            "startblock": "0",
            "endblock": "99999999",
            "page": "1",
            "offset": "10000",
            "sort": "desc",
            "apikey": api_key,
        },
        timeout=TIMEOUT,
    )
    resp.raise_for_status()
    data = resp.json()
    txs = data.get("result", [])

    if not isinstance(txs, list):
        return 0

    cutoff = int((datetime.now(timezone.utc) - timedelta(days=30)).timestamp())
    count = 0
    for tx in txs:
        try:
            ts = int(tx.get("timeStamp", 0))
        except (ValueError, TypeError):
            continue
        if ts >= cutoff:
            count += 1
        else:
            break  # sorted desc, so no more recent txs
    return count


def main():
    parser = argparse.ArgumentParser(
        description="Fetch contract and holder data from Etherscan."
    )
    parser.add_argument(
        "address", help="Contract address (0x...)"
    )
    parser.add_argument(
        "--output", default="output/", help="Output directory (default: output/)"
    )
    args = parser.parse_args()

    # Validate address format
    if not args.address.startswith("0x") or len(args.address) != 42:
        print("Error: Invalid contract address format (expected 0x + 40 hex chars)", file=sys.stderr)
        sys.exit(1)

    try:
        api_key = get_api_key()

        # Check contract verification
        verified = check_contract_verified(args.address, api_key)
        print(f"Contract verified: {verified}")
        time.sleep(0.3)  # Rate limit: 5 calls/sec

        # Fetch holders
        holders = fetch_top_holders(args.address, api_key)
        print(f"Top holders fetched: {len(holders['top_holders'])}")
        time.sleep(0.3)

        # Fetch recent txs
        tx_count_30d = fetch_recent_token_txs(args.address, api_key)
        print(f"Token transfers (30d): {tx_count_30d}")

        # Combine results
        addr_short = args.address[:8].lower()
        data = {
            "contract_address": args.address,
            "contract_verified": verified,
            **holders,
            "tx_count_30d": tx_count_30d,
            "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "source": "etherscan",
        }

        # Save output
        os.makedirs(args.output, exist_ok=True)
        output_path = os.path.join(args.output, f"etherscan_{addr_short}.json")
        with open(output_path, "w") as f:
            json.dump(data, f, indent=2)
        print(f"Saved: {output_path}")

    except requests.exceptions.Timeout:
        print("Error: Etherscan API request timed out", file=sys.stderr)
        sys.exit(1)
    except requests.exceptions.HTTPError as e:
        print(f"Error: Etherscan API returned {e.response.status_code}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
