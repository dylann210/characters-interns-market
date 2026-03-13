#!/usr/bin/env python3
"""Fetch token security data from GoPlusLabs API (free, no key needed)."""

import argparse
import json
import os
import re

import sys
import time
import urllib.request
import urllib.error

CHAIN_MAP = {"eth": "1", "bsc": "56", "arb": "42161", "polygon": "137"}
API_BASE = "https://api.gopluslabs.io/api/v1/token_security"
TIMEOUT = 15
MAX_RETRIES = 1
RETRY_DELAY = 2


def validate_address(addr):
    """Validate EVM contract address format."""
    if not re.match(r"^0x[0-9a-fA-F]{40}$", addr):
        print(f"[ERROR] Invalid contract address: {addr}")
        sys.exit(1)
    return addr.lower()


def fetch_goplus(address, chain):
    """Fetch security data from GoPlusLabs API with retry."""
    chain_id = CHAIN_MAP.get(chain)
    if not chain_id:
        print(f"[ERROR] Unsupported chain: {chain}. Use: {', '.join(CHAIN_MAP)}")
        sys.exit(1)

    url = f"{API_BASE}/{chain_id}?contract_addresses={address}"
    headers = {"User-Agent": "rug-pull-risk-profiler/1.0"}

    for attempt in range(MAX_RETRIES + 1):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                data = json.loads(resp.read().decode())
                break
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < MAX_RETRIES:
                print(f"[WARN] Rate limited. Retrying in {RETRY_DELAY}s...")
                time.sleep(RETRY_DELAY)
                continue
            print(f"[ERROR] HTTP {e.code}: {e.reason}")
            sys.exit(1)
        except urllib.error.URLError as e:
            print(f"[ERROR] Network error: {e.reason}")
            sys.exit(1)
        except Exception as e:
            print(f"[ERROR] Unexpected: {e}")
            sys.exit(1)

    if data.get("code") != 1:
        print(f"[ERROR] API returned error: {data.get('message', 'unknown')}")
        sys.exit(1)

    result = data.get("result", {})
    token_data = result.get(address)
    if not token_data:
        print(f"[ERROR] No data returned for {address} on {chain}")
        sys.exit(1)

    # Add metadata
    token_data["_meta"] = {
        "address": address,
        "chain": chain,
        "chain_id": chain_id,
        "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    return token_data


def main():
    parser = argparse.ArgumentParser(description="Fetch GoPlusLabs security data")
    parser.add_argument("contract_address", help="EVM contract address (0x...)")
    parser.add_argument("--chain", default="eth", choices=CHAIN_MAP.keys(),
                        help="Blockchain (default: eth)")
    parser.add_argument("--output", default=".", help="Output directory")
    args = parser.parse_args()

    address = validate_address(args.contract_address)
    os.makedirs(args.output, exist_ok=True)

    print(f"[INFO] Fetching GoPlusLabs data for {address} on {args.chain}...")
    data = fetch_goplus(address, args.chain)

    out_file = os.path.join(args.output, f"goplus-security-{address}.json")
    with open(out_file, "w") as f:
        json.dump(data, f, indent=2)

    token_name = data.get("token_name", "Unknown")
    print(f"[OK] Token: {token_name}")
    print(f"[OK] Saved: {out_file}")


if __name__ == "__main__":
    main()
