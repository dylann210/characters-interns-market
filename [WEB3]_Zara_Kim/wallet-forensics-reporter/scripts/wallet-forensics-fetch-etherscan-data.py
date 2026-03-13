#!/usr/bin/env python3
"""Fetch wallet transaction data from Etherscan API for forensic analysis."""
import argparse
import json
import os
import re
import sys
import time
from datetime import datetime, timezone

import requests

ETHERSCAN_BASE = "https://api.etherscan.io/api"
TIMEOUT = 10
RATE_DELAY = 0.25  # 5 calls/sec free tier


def get_api_key():
    """Get Etherscan API key from ETHERSCAN_API_KEY env var."""
    api_key = os.getenv("ETHERSCAN_API_KEY")
    if not api_key:
        print("Error: ETHERSCAN_API_KEY env var is required.", file=sys.stderr)
        print("Get a free key at https://etherscan.io/apis", file=sys.stderr)
        sys.exit(1)
    return api_key


def validate_address(address):
    """Validate Ethereum address format: 0x + 40 hex chars."""
    if not re.match(r"^0x[0-9a-fA-F]{40}$", address):
        print(f"Error: Invalid address format: {address}", file=sys.stderr)
        print("Expected: 0x followed by 40 hex characters", file=sys.stderr)
        sys.exit(1)


def etherscan_get(params, api_key):
    """Make a GET request to Etherscan API with retry on timeout."""
    params["apikey"] = api_key
    for attempt in range(2):
        try:
            resp = requests.get(ETHERSCAN_BASE, params=params, timeout=TIMEOUT)
            resp.raise_for_status()
            return resp.json()
        except requests.exceptions.Timeout:
            if attempt == 0:
                print("  Timeout, retrying...", file=sys.stderr)
                time.sleep(1)
                continue
            raise
    return None


def fetch_balance(address, api_key):
    """Fetch ETH balance in wei. Exits on API error."""
    data = etherscan_get({
        "module": "account", "action": "balance",
        "address": address, "tag": "latest",
    }, api_key)
    if data.get("status") == "1":
        return data["result"]
    msg = data.get("message", "") + " " + str(data.get("result", ""))
    print(f"Error: Etherscan balance API failed: {msg.strip()}", file=sys.stderr)
    sys.exit(1)


def fetch_paginated(params, api_key, label):
    """Fetch paginated results from Etherscan (max 5 pages)."""
    all_results = []
    for page in range(1, 6):
        params["page"] = str(page)
        params["offset"] = "10000"
        data = etherscan_get(params, api_key)

        # Check for API error (NOTOK = deprecated endpoint, invalid key, etc.)
        if data.get("status") == "0" and data.get("message") == "NOTOK":
            err = data.get("result", "Unknown error")
            print(f"  {label}: API error — {err}", file=sys.stderr)
            sys.exit(1)

        results = data.get("result", [])
        if not isinstance(results, list):
            if page == 1:
                print(f"  {label}: no data found (empty wallet)")
            break

        all_results.extend(results)
        print(f"  {label}: page {page} → {len(results)} records")

        if len(results) < 10000:
            break
        time.sleep(RATE_DELAY)

    return all_results


def main():
    parser = argparse.ArgumentParser(
        description="Fetch wallet data from Etherscan for forensic analysis."
    )
    parser.add_argument("address", help="EVM wallet address (0x...)")
    parser.add_argument("--output", default="output/", help="Output directory")
    args = parser.parse_args()

    validate_address(args.address)
    api_key = get_api_key()
    address = args.address.lower()
    addr_short = address[:8]

    print(f"Fetching data for {address}...")

    try:
        # 1. ETH Balance
        balance_wei = fetch_balance(address, api_key)
        balance_eth = int(balance_wei) / 1e18
        print(f"  Balance: {balance_eth:.4f} ETH")
        time.sleep(RATE_DELAY)

        # 2. Normal transactions
        txlist = fetch_paginated({
            "module": "account", "action": "txlist",
            "address": address, "startblock": "0",
            "endblock": "99999999", "sort": "asc",
        }, api_key, "Normal txs")
        time.sleep(RATE_DELAY)

        # 3. ERC-20 token transfers
        tokentx = fetch_paginated({
            "module": "account", "action": "tokentx",
            "address": address, "sort": "asc",
        }, api_key, "Token txs")
        time.sleep(RATE_DELAY)

        # 4. Internal transactions
        internaltx = fetch_paginated({
            "module": "account", "action": "txlistinternal",
            "address": address, "startblock": "0",
            "endblock": "99999999", "sort": "asc",
        }, api_key, "Internal txs")

        # Warn if all data is empty (possible API issue)
        if balance_eth == 0 and not txlist and not tokentx and not internaltx:
            print("Warning: All data empty — wallet may be unused or API may have failed.", file=sys.stderr)

        # Combine all data
        raw_data = {
            "address": address,
            "balance_wei": balance_wei,
            "balance_eth": balance_eth,
            "normal_transactions": txlist,
            "token_transfers": tokentx,
            "internal_transactions": internaltx,
            "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "source": "etherscan",
        }

        # Save output
        os.makedirs(args.output, exist_ok=True)
        output_path = os.path.join(args.output, f"wallet_{addr_short}_raw.json")
        with open(output_path, "w") as f:
            json.dump(raw_data, f, indent=2)

        print(f"\nSummary:")
        print(f"  Balance: {balance_eth:.4f} ETH")
        print(f"  Normal txs: {len(txlist)}")
        print(f"  Token transfers: {len(tokentx)}")
        print(f"  Internal txs: {len(internaltx)}")
        print(f"  Saved: {output_path}")

    except requests.exceptions.Timeout:
        print("Error: Etherscan API timed out after retry", file=sys.stderr)
        sys.exit(1)
    except requests.exceptions.HTTPError as e:
        print(f"Error: Etherscan API returned {e.response.status_code}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
