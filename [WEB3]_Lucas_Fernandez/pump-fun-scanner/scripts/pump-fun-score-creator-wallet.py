#!/usr/bin/env python3
"""Score a pump.fun creator wallet's reputation using Helius DAS API."""
import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone

import requests

HELIUS_BASE = "https://mainnet.helius-rpc.com"
TIMEOUT = 15
MAX_SCORE = 25


def get_api_key():
    """Get Helius API key from env."""
    key = os.environ.get("HELIUS_API_KEY", "")
    if not key:
        print("Error: HELIUS_API_KEY env var not set", file=sys.stderr)
        print("Get free key at https://dev.helius.xyz", file=sys.stderr)
        sys.exit(1)
    return key


def helius_rpc(api_key, method, params, retries=2):
    """Make Helius JSON-RPC call with retry on 429."""
    url = f"{HELIUS_BASE}/?api-key={api_key}"
    payload = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}

    for attempt in range(retries):
        try:
            r = requests.post(url, json=payload, timeout=TIMEOUT)
            if r.status_code == 429:
                wait = 2 ** (attempt + 1)
                print(f"Rate limited. Waiting {wait}s...", file=sys.stderr)
                time.sleep(wait)
                continue
            r.raise_for_status()
            result = r.json()
            if "error" in result:
                print(f"RPC error: {result['error']}", file=sys.stderr)
                return None
            return result.get("result")
        except requests.Timeout:
            if attempt < retries - 1:
                time.sleep(2)
                continue
            raise
    return None


def get_creator_tokens(api_key, wallet):
    """Find fungible tokens created by this wallet via searchAssets."""
    return helius_rpc(api_key, "searchAssets", {
        "creatorAddress": wallet,
        "tokenType": "fungible",
        "page": 1,
        "limit": 100,
    })


def get_recent_transactions(api_key, wallet, limit=50):
    """Get recent transaction signatures for a wallet."""
    return helius_rpc(api_key, "getSignaturesForAddress", [
        wallet, {"limit": limit, "commitment": "confirmed"}
    ])


def estimate_wallet_age_days(transactions):
    """Estimate wallet age from oldest transaction blockTime."""
    if not transactions:
        return 0
    times = [tx.get("blockTime") for tx in transactions if tx.get("blockTime")]
    if not times:
        return 0
    return max(int((time.time() - min(times)) / 86400), 0)


def detect_rug_pattern(transactions):
    """Heuristic: high error rate in txns suggests suspicious activity."""
    if not transactions or len(transactions) < 2:
        return False
    error_count = sum(1 for tx in transactions if tx.get("err") is not None)
    return error_count > len(transactions) * 0.5


def score_creator(prior_tokens, has_rug, wallet_age_days):
    """Score creator reputation (0-25). From scoring reference."""
    if has_rug:
        return 0
    if prior_tokens == 0:
        base = 15
    elif prior_tokens <= 3:
        base = 25
    elif prior_tokens <= 10:
        base = 20
    else:
        base = 10  # Serial deployer
    # Age adjustments
    if wallet_age_days < 7:
        base = min(base, 8)
    elif wallet_age_days > 90:
        base = min(base + 5, MAX_SCORE)
    return base


def main():
    parser = argparse.ArgumentParser(
        description="Score a pump.fun creator wallet's reputation"
    )
    parser.add_argument(
        "wallet", help="Solana wallet address of the token creator"
    )
    parser.add_argument(
        "--output", default="output/",
        help="Output directory (default: output/)"
    )
    args = parser.parse_args()

    api_key = get_api_key()
    wallet = args.wallet
    wallet_short = wallet[:8]
    print(f"Scoring creator wallet: {wallet_short}...")

    try:
        # Fetch creator's token history
        print("  Fetching token deploy history...")
        assets_result = get_creator_tokens(api_key, wallet)
        items = []
        if assets_result and isinstance(assets_result, dict):
            items = assets_result.get("items", [])
        prior_tokens = len(items)
        print(f"  Found {prior_tokens} prior token deploys")
        time.sleep(1)

        # Fetch recent transactions
        print("  Fetching recent transactions...")
        txns = get_recent_transactions(api_key, wallet) or []
        wallet_age_days = estimate_wallet_age_days(txns)
        print(f"  Wallet age estimate: {wallet_age_days} days")
        time.sleep(1)

        # Detect rug patterns
        has_rug = detect_rug_pattern(txns)
        if has_rug:
            print("  WARNING: Potential rug pattern detected")

        # Calculate score
        score = score_creator(prior_tokens, has_rug, wallet_age_days)

        # Determine risk flags
        flags = {
            "serial_deployer": prior_tokens > 10,
            "fresh_wallet": wallet_age_days < 7,
            "rug_pattern_detected": has_rug,
        }

        token_history = [
            {"id": it.get("id", ""),
             "name": it.get("content", {}).get("metadata", {}).get("name", ""),
             "symbol": it.get("content", {}).get("metadata", {}).get("symbol", "")}
            for it in items[:20]
        ]
        result = {
            "scored_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "wallet": wallet, "score": score, "max_score": MAX_SCORE,
            "breakdown": {"prior_tokens_deployed": prior_tokens,
                          "wallet_age_days": wallet_age_days, "has_rug_pattern": has_rug},
            "flags": flags, "token_history": token_history,
        }

        os.makedirs(args.output, exist_ok=True)
        out_path = os.path.join(args.output, f"creator-score-{wallet_short}.json")
        with open(out_path, "w") as f:
            json.dump(result, f, indent=2)

        print(f"  Score: {score}/{MAX_SCORE}")
        print(f"Saved: {out_path}")

    except requests.exceptions.Timeout:
        print("Error: Helius API request timed out", file=sys.stderr)
        sys.exit(1)
    except requests.exceptions.HTTPError as e:
        print(f"Error: Helius API returned {e.response.status_code}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
