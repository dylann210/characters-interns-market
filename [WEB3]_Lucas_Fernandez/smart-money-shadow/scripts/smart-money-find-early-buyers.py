#!/usr/bin/env python3
"""Find earliest buyers of a Solana token using DexScreener + Solscan APIs."""
import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone

import requests

DEXSCREENER_BASE = "https://api.dexscreener.com/latest/dex"
SOLSCAN_BASE = "https://public-api.solscan.io/v2"
TIMEOUT = 15
SOLSCAN_DELAY = 6.5  # ~9 req/min, under 10 req/min limit


def fetch_json(url, retry_on_429=True):
    """GET JSON with optional 429 retry (wait 60s, retry once)."""
    try:
        resp = requests.get(url, timeout=TIMEOUT)
        if resp.status_code == 429 and retry_on_429:
            print("  Rate limited (429), waiting 60s...", file=sys.stderr)
            time.sleep(60)
            resp = requests.get(url, timeout=TIMEOUT)
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.HTTPError as e:
        print(f"  HTTP {e.response.status_code}: {url}", file=sys.stderr)
        return None
    except requests.exceptions.RequestException as e:
        print(f"  Request error: {e}", file=sys.stderr)
        return None


def fetch_token_info(token_mint):
    """Fetch token info from DexScreener. Returns (symbol, pairs) or None."""
    data = fetch_json(f"{DEXSCREENER_BASE}/tokens/{token_mint}")
    if not data or not data.get("pairs"):
        return None
    pair = data["pairs"][0]
    symbol = pair.get("baseToken", {}).get("symbol", "UNKNOWN")
    return {"symbol": symbol, "pairs": data["pairs"]}


def fetch_top_holders(token_mint, limit=50):
    """Fetch top holders from Solscan."""
    url = f"{SOLSCAN_BASE}/token/holders?tokenAddress={token_mint}&limit={limit}&offset=0"
    data = fetch_json(url)
    if not data or not isinstance(data, dict):
        return []
    return data.get("data", data.get("result", []))


def fetch_first_buy_timestamp(wallet, token_mint):
    """Fetch SPL transfers for wallet, find earliest transfer of target token."""
    time.sleep(SOLSCAN_DELAY)
    url = f"{SOLSCAN_BASE}/account/splTransfers?address={wallet}&limit=50"
    data = fetch_json(url)
    if not data:
        return None

    transfers = data.get("data", data.get("result", []))
    if not isinstance(transfers, list):
        return None

    # Find earliest incoming transfer of target token
    earliest = None
    for tx in transfers:
        mint = tx.get("tokenAddress", "")
        change = tx.get("changeType", "")
        block_time = tx.get("blockTime", 0)
        if mint == token_mint and change == "inc" and block_time > 0:
            if earliest is None or block_time < earliest:
                earliest = block_time
    return earliest


def is_likely_contract(holder):
    """Heuristic: skip if holder looks like a program/contract."""
    owner = holder.get("owner", "")
    # Known Solana program prefixes
    program_markers = ["11111111", "Token", "Sysvar", "Config"]
    return any(marker in owner for marker in program_markers)


def main():
    parser = argparse.ArgumentParser(
        description="Find earliest buyers of a Solana token."
    )
    parser.add_argument("token_mint", help="Solana token mint address")
    parser.add_argument(
        "--top", type=int, default=20, help="Number of early buyers to return (default: 20)"
    )
    parser.add_argument(
        "--output", default="output/", help="Output directory (default: output/)"
    )
    args = parser.parse_args()

    # Step 1: Verify token exists on DexScreener
    print(f"Fetching token info for {args.token_mint[:8]}...")
    token_info = fetch_token_info(args.token_mint)
    if not token_info:
        print("Error: Token mint not found on DexScreener", file=sys.stderr)
        sys.exit(1)

    symbol = token_info["symbol"]
    current_price = float(token_info["pairs"][0].get("priceUsd", 0) or 0)
    print(f"  Token: {symbol} | Price: ${current_price:.6f}")

    # Step 2: Fetch top holders from Solscan
    print("Fetching top holders from Solscan...")
    time.sleep(SOLSCAN_DELAY)
    holders = fetch_top_holders(args.token_mint)
    if not holders:
        print(f"Warning: No holder data available for {symbol}")
        result = {
            "token_mint": args.token_mint,
            "token_symbol": symbol,
            "total_holders_scanned": 0,
            "early_buyers": [],
            "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        os.makedirs(args.output, exist_ok=True)
        out_path = os.path.join(args.output, f"early-buyers-{symbol.lower()}.json")
        with open(out_path, "w") as f:
            json.dump(result, f, indent=2)
        print(f"Saved (empty): {out_path}")
        sys.exit(0)

    # Step 3: For each holder, find first buy timestamp
    print(f"Scanning {len(holders)} holders for earliest buys...")
    print(f"  (Rate limited: ~{SOLSCAN_DELAY}s per holder, est. {len(holders) * SOLSCAN_DELAY / 60:.1f} min)")

    buyers = []
    for i, holder in enumerate(holders):
        wallet = holder.get("address", holder.get("owner", ""))
        if not wallet:
            continue
        if is_likely_contract(holder):
            continue

        amount = float(holder.get("amount", 0) or 0)
        decimals = int(holder.get("decimals", 0) or 0)
        ui_amount = amount / (10 ** decimals) if decimals > 0 else amount
        holding_usd = ui_amount * current_price

        print(f"  [{i+1}/{len(holders)}] {wallet[:8]}...", end="", flush=True)
        first_buy = fetch_first_buy_timestamp(wallet, args.token_mint)

        if first_buy:
            buyers.append({
                "wallet": wallet,
                "first_buy_timestamp": first_buy,
                "first_buy_date": datetime.fromtimestamp(first_buy, tz=timezone.utc).strftime("%Y-%m-%d %H:%M"),
                "current_holding_usd": round(holding_usd, 2),
            })
            print(f" found buy at {buyers[-1]['first_buy_date']}")
        else:
            print(" no buy record found")

    # Step 4: Sort by earliest buy, take top N
    buyers.sort(key=lambda b: b["first_buy_timestamp"])
    early_buyers = buyers[:args.top]

    # Estimate ROI (rough: current holding vs hypothetical early entry)
    for buyer in early_buyers:
        buyer["rank"] = early_buyers.index(buyer) + 1

    result = {
        "token_mint": args.token_mint,
        "token_symbol": symbol,
        "current_price_usd": current_price,
        "total_holders_scanned": len(holders),
        "early_buyers": early_buyers,
        "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "dexscreener+solscan",
    }

    os.makedirs(args.output, exist_ok=True)
    out_path = os.path.join(args.output, f"early-buyers-{symbol.lower()}.json")
    with open(out_path, "w") as f:
        json.dump(result, f, indent=2)
    print(f"\nSaved: {out_path}")
    print(f"Found {len(early_buyers)} early buyers out of {len(holders)} holders scanned.")


if __name__ == "__main__":
    main()
