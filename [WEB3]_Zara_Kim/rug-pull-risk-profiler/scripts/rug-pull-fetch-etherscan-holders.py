#!/usr/bin/env python3
"""Fetch token holder distribution from Etherscan API."""

import argparse
import json
import os
import re
import sys
import time
import urllib.request
import urllib.error

API_BASE = "https://api.etherscan.io/api"
TIMEOUT = 15


def validate_address(addr):
    """Validate EVM contract address format."""
    if not re.match(r"^0x[0-9a-fA-F]{40}$", addr):
        print(f"[ERROR] Invalid contract address: {addr}")
        sys.exit(1)
    return addr.lower()


def get_api_key():
    """Get Etherscan API key from environment."""
    key = os.environ.get("ETHERSCAN_API_KEY", "").strip()
    if not key:
        print("[ERROR] ETHERSCAN_API_KEY not set.")
        print("  Get free key: https://etherscan.io/myapikey")
        print("  Then: export ETHERSCAN_API_KEY=your_key")
        sys.exit(1)
    return key


def etherscan_get(params, api_key):
    """Make Etherscan API request."""
    params["apikey"] = api_key
    query = "&".join(f"{k}={v}" for k, v in params.items())
    url = f"{API_BASE}?{query}"

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "rug-pull-risk-profiler/1.0"})
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            data = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        print(f"[ERROR] HTTP {e.code}: {e.reason}")
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"[ERROR] Network error: {e.reason}")
        sys.exit(1)

    if data.get("status") != "1":
        msg = data.get("result", data.get("message", "unknown error"))
        print(f"[ERROR] Etherscan: {msg}")
        sys.exit(1)
    return data


def fetch_holders(address, api_key):
    """Fetch top 20 token holders."""
    data = etherscan_get({
        "module": "token", "action": "tokenholderlist",
        "contractaddress": address, "page": "1", "offset": "20",
    }, api_key)
    return data.get("result", [])


def fetch_total_supply(address, api_key):
    """Fetch token total supply."""
    data = etherscan_get({
        "module": "stats", "action": "tokensupply",
        "contractaddress": address,
    }, api_key)
    return data.get("result", "0")


def compute_concentration(holders, total_supply):
    """Compute holder concentration metrics."""
    if not holders or total_supply <= 0:
        return {"top1_pct": 0, "top5_pct": 0, "top10_pct": 0}

    balances = sorted([int(h.get("TokenHolderQuantity", 0)) for h in holders], reverse=True)
    top1 = sum(balances[:1]) / total_supply * 100
    top5 = sum(balances[:5]) / total_supply * 100
    top10 = sum(balances[:10]) / total_supply * 100
    return {
        "top1_pct": round(top1, 2),
        "top5_pct": round(top5, 2),
        "top10_pct": round(top10, 2),
    }


def main():
    parser = argparse.ArgumentParser(description="Fetch Etherscan holder data")
    parser.add_argument("contract_address", help="EVM contract address (0x...)")
    parser.add_argument("--output", default=".", help="Output directory")
    args = parser.parse_args()

    address = validate_address(args.contract_address)
    api_key = get_api_key()
    os.makedirs(args.output, exist_ok=True)

    print(f"[INFO] Fetching holders for {address}...")
    holders_raw = fetch_holders(address, api_key)

    print("[INFO] Fetching total supply...")
    total_supply_str = fetch_total_supply(address, api_key)
    total_supply = int(total_supply_str) if total_supply_str.isdigit() else 0

    # Build holder list with percentages
    holder_list = []
    for h in holders_raw:
        qty = int(h.get("TokenHolderQuantity", 0))
        pct = round(qty / total_supply * 100, 4) if total_supply > 0 else 0
        holder_list.append({
            "address": h.get("TokenHolderAddress", ""),
            "quantity": str(qty),
            "percentage": pct,
        })

    concentration = compute_concentration(holders_raw, total_supply)

    result = {
        "address": address,
        "total_supply": total_supply_str,
        "holder_count": len(holder_list),
        "holders": holder_list,
        "concentration": concentration,
        "_meta": {
            "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "source": "etherscan",
        },
    }

    out_file = os.path.join(args.output, f"etherscan-holders-{address}.json")
    with open(out_file, "w") as f:
        json.dump(result, f, indent=2)

    print(f"[OK] Top {len(holder_list)} holders fetched")
    print(f"[OK] Concentration: Top1={concentration['top1_pct']}% "
          f"Top5={concentration['top5_pct']}% Top10={concentration['top10_pct']}%")
    print(f"[OK] Saved: {out_file}")


if __name__ == "__main__":
    main()
