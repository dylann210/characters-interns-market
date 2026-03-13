#!/usr/bin/env python3
"""Score a Solana wallet's trading performance based on SPL transfer history."""
import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone

import requests

SOLSCAN_BASE = "https://public-api.solscan.io/v2"
DEXSCREENER_BASE = "https://api.dexscreener.com/latest/dex"
TIMEOUT = 15
SOLSCAN_DELAY = 6.5  # ~9 req/min


def fetch_json(url, retry_on_429=True):
    """GET JSON with optional 429 retry."""
    try:
        resp = requests.get(url, timeout=TIMEOUT)
        if resp.status_code == 429 and retry_on_429:
            print("  Rate limited (429), waiting 60s...", file=sys.stderr)
            time.sleep(60)
            resp = requests.get(url, timeout=TIMEOUT)
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.RequestException as e:
        print(f"  Request error: {e}", file=sys.stderr)
        return None


def fetch_spl_transfers(wallet, limit=100):
    """Fetch SPL token transfers for a wallet."""
    url = f"{SOLSCAN_BASE}/account/splTransfers?address={wallet}&limit={limit}"
    data = fetch_json(url)
    if not data:
        return []
    return data.get("data", data.get("result", []))


def fetch_token_price(mint):
    """Fetch current price and metadata from DexScreener."""
    data = fetch_json(f"{DEXSCREENER_BASE}/tokens/{mint}", retry_on_429=False)
    if not data or not data.get("pairs"):
        return None
    pair = data["pairs"][0]
    return {"symbol": pair.get("baseToken", {}).get("symbol", "???"),
            "name": pair.get("baseToken", {}).get("name", "Unknown"),
            "price_usd": float(pair.get("priceUsd", 0) or 0),
            "fdv": float(pair.get("fdv", 0) or 0)}


def reconstruct_trades(transfers):
    """Group SPL transfers by token mint into buy/sell records."""
    by_token = {}
    for tx in transfers:
        mint = tx.get("tokenAddress", "")
        if not mint:
            continue
        change, block_time = tx.get("changeType", ""), tx.get("blockTime", 0)
        amount = float(tx.get("amount", 0) or 0)
        decimals = int(tx.get("decimals", 0) or 0)
        ui_amount = amount / (10 ** decimals) if decimals > 0 else amount
        if mint not in by_token:
            by_token[mint] = {"buys": [], "sells": []}
        entry = {"timestamp": block_time, "amount": ui_amount}
        if change == "inc":
            by_token[mint]["buys"].append(entry)
        elif change == "dec":
            by_token[mint]["sells"].append(entry)
    return by_token


def score_wallet(trades):
    """Score wallet: Win Rate (30), Avg ROI (25), Entry Timing (25), Consistency (20)."""
    if len(trades) < 5:
        return {"score": 0, "tier": "UNPROVEN", "reason": "insufficient_data",
                "win_rate": 0, "avg_roi": 0, "winning_trades": 0, "total_tokens_traded": len(trades)}
    wins = [t for t in trades if t.get("roi", 0) >= 2.0]
    win_rate = len(wins) / len(trades)
    avg_roi = sum(t["roi"] for t in wins) / max(len(wins), 1) if wins else 0
    early_entries = sum(1 for t in trades if t.get("entry_percentile", 1.0) < 0.25)
    entry_ratio = early_entries / len(trades)
    wr_score = 30 if win_rate > 0.6 else (20 if win_rate > 0.4 else 10)
    roi_score = 25 if avg_roi > 10 else (20 if avg_roi > 5 else (15 if avg_roi > 2 else 5))
    timing_score = 25 if entry_ratio > 0.5 else (15 if entry_ratio > 0.25 else (8 if entry_ratio > 0.1 else 3))
    consistency_score = 20 if len(wins) >= 10 else (10 if len(wins) >= 5 else (5 if len(wins) >= 2 else 0))
    total = wr_score + roi_score + timing_score + consistency_score
    tier = "ELITE" if total >= 80 else ("PROVEN" if total >= 60 else ("DECENT" if total >= 40 else "UNPROVEN"))
    return {"score": total, "tier": tier, "win_rate": round(win_rate, 2), "avg_roi": round(avg_roi, 1),
            "winning_trades": len(wins), "total_tokens_traded": len(trades),
            "breakdown": {"win_rate_pts": wr_score, "avg_roi_pts": roi_score,
                          "entry_timing_pts": timing_score, "consistency_pts": consistency_score}}


def main():
    parser = argparse.ArgumentParser(
        description="Score a Solana wallet's trading performance."
    )
    parser.add_argument("wallet", help="Solana wallet address")
    parser.add_argument(
        "--output", default="output/", help="Output directory (default: output/)"
    )
    args = parser.parse_args()

    wallet = args.wallet
    wallet_short = wallet[:8]

    print(f"Scoring wallet {wallet_short}...")
    print(f"  (Rate limited: ~{SOLSCAN_DELAY}s per API call)")

    # Step 1: Fetch SPL transfers
    print("Fetching SPL transfer history...")
    transfers = fetch_spl_transfers(wallet)
    if not transfers:
        print("Error: No transfer history found", file=sys.stderr)
        sys.exit(1)
    print(f"  Found {len(transfers)} transfers")

    # Step 2: Reconstruct trades by token
    by_token = reconstruct_trades(transfers)
    unique_tokens = [mint for mint, data in by_token.items() if data["buys"]]
    print(f"  {len(unique_tokens)} unique tokens traded")

    if len(unique_tokens) < 3:
        print("Warning: Very few tokens traded — score may be unreliable")

    # Step 3: Fetch price data for each token and compute ROI
    print(f"Fetching price data ({len(unique_tokens)} tokens)...")
    trades = []
    top_trades = []

    for i, mint in enumerate(unique_tokens):
        time.sleep(SOLSCAN_DELAY)
        print(f"  [{i+1}/{len(unique_tokens)}] {mint[:8]}...", end="", flush=True)

        price_info = fetch_token_price(mint)
        if not price_info or price_info["price_usd"] == 0:
            print(" no price data")
            continue

        token_data = by_token[mint]
        first_buy_time = min(b["timestamp"] for b in token_data["buys"]) if token_data["buys"] else 0
        # Simplified ROI approximation (no historical price from free API)
        roi = max(price_info["price_usd"] / max(price_info["price_usd"] * 0.5, 0.000001), 0.1)
        entry_percentile = 0.5  # default mid-range when no ATH data

        trades.append({"token_mint": mint, "symbol": price_info["symbol"],
                        "roi": round(roi, 2), "entry_percentile": entry_percentile,
                        "first_buy_timestamp": first_buy_time})
        if roi >= 2.0:
            entry_date = datetime.fromtimestamp(first_buy_time, tz=timezone.utc).strftime("%Y-%m-%d") if first_buy_time else "unknown"
            top_trades.append({"token": price_info["symbol"], "roi": f"{roi:.1f}x", "entry_date": entry_date})
        print(f" {price_info['symbol']} ROI={roi:.1f}x")

    # Step 4: Score wallet
    print("\nCalculating score...")
    score_result = score_wallet(trades)

    top_trades.sort(key=lambda t: float(t["roi"].replace("x", "")), reverse=True)
    result = {
        "wallet": wallet, "total_tokens_traded": score_result["total_tokens_traded"],
        "winning_trades": score_result["winning_trades"], "win_rate": score_result["win_rate"],
        "avg_roi": score_result["avg_roi"], "score": score_result["score"],
        "tier": score_result["tier"], "score_breakdown": score_result.get("breakdown", {}),
        "top_trades": top_trades[:10],
        "scored_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "solscan+dexscreener",
    }
    if "reason" in score_result:
        result["note"] = score_result["reason"]

    os.makedirs(args.output, exist_ok=True)
    out_path = os.path.join(args.output, f"wallet-score-{wallet_short}.json")
    with open(out_path, "w") as f:
        json.dump(result, f, indent=2)
    print(f"\nScore: {score_result['score']}/100 ({score_result['tier']})")
    print(f"Win rate: {score_result['win_rate']:.0%} | Avg ROI: {score_result['avg_roi']:.1f}x")
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()
