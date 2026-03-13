#!/usr/bin/env python3
"""Fetch 4 DeFi Llama endpoints for a target chain and save raw JSON to output/."""

import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

BASE_URL = "https://api.llama.fi"
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "output")

# Common chain aliases → canonical DeFi Llama names
CHAIN_ALIASES = {
    "eth": "Ethereum",
    "arb": "Arbitrum",
    "op": "Optimism",
    "matic": "Polygon",
    "poly": "Polygon",
    "bnb": "BSC",
    "bsc": "BSC",
    "avax": "Avalanche",
    "sol": "Solana",
    "base": "Base",
    "ftm": "Fantom",
    "cro": "Cronos",
    "one": "Harmony",
}


def fetch_json(url, timeout=30):
    """Fetch JSON from URL using stdlib urllib. Returns parsed dict/list."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "defi-ecosystem-reporter/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 400:
            return None  # chain not tracked for this endpoint
        raise RuntimeError(f"HTTP {e.code}: {url}") from e
    except urllib.error.URLError as e:
        raise RuntimeError(f"Network error fetching {url}: {e.reason}") from e


def _edit_distance(a, b):
    """Simple Levenshtein distance using stdlib only."""
    if len(a) < len(b):
        return _edit_distance(b, a)
    if not b:
        return len(a)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a):
        curr = [i + 1]
        for j, cb in enumerate(b):
            curr.append(min(prev[j + 1] + 1, curr[j] + 1, prev[j] + (0 if ca == cb else 1)))
        prev = curr
    return prev[-1]


def resolve_chain_name(user_input, all_chains):
    """Fuzzy match user input against canonical chain names. Returns (canonical, suggestions)."""
    normalized = user_input.strip()

    # 1. Check alias map
    alias_match = CHAIN_ALIASES.get(normalized.lower())
    if alias_match:
        normalized = alias_match

    # 2. Exact match (case-insensitive)
    chain_names = [c["name"] for c in all_chains]
    for name in chain_names:
        if name.lower() == normalized.lower():
            return name, []

    # 3. Substring match
    matches = [n for n in chain_names if normalized.lower() in n.lower()]
    if len(matches) == 1:
        return matches[0], []
    if matches:
        return None, matches[:5]

    # 4. Reverse substring (input contains chain name)
    matches = [n for n in chain_names if n.lower() in normalized.lower()]
    if matches:
        return None, matches[:5]

    # 5. Edit distance — catch typos like "Arbitrm" → "Arbitrum"
    scored = [(n, _edit_distance(normalized.lower(), n.lower())) for n in chain_names]
    close = sorted([(n, d) for n, d in scored if d <= 2], key=lambda x: x[1])
    if close:
        if len(close) == 1 or (close[0][1] < close[1][1] if len(close) > 1 else True):
            return close[0][0], []  # single clear match
        return None, [n for n, _ in close[:5]]

    return None, []


def save_json(data, filename):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"  Saved: {path}")
    return path


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("--help", "-h"):
        print("Usage: python fetch-defi-ecosystem-data.py <chain_name>")
        print("Examples: python fetch-defi-ecosystem-data.py Arbitrum")
        print("          python fetch-defi-ecosystem-data.py arb")
        print("\nFetch 4 DeFi Llama endpoints for a target chain and save raw JSON to output/.")
        print("Aliases: eth, arb, op, base, bnb, sol, avax, matic, ftm, cro, one")
        sys.exit(0 if "--help" in sys.argv or "-h" in sys.argv else 1)

    user_chain = sys.argv[1]
    print(f"\nFetching DeFi ecosystem data for: {user_chain}")
    print("=" * 50)

    # Step 1: Fetch all chains + validate target chain
    print("[1/4] Fetching all chains from DeFi Llama...")
    try:
        all_chains = fetch_json(f"{BASE_URL}/v2/chains")
    except RuntimeError as e:
        print(f"ERROR: {e}")
        print("DeFi Llama API may be temporarily unavailable. Try again later.")
        sys.exit(1)

    chain_name, suggestions = resolve_chain_name(user_chain, all_chains)
    if not chain_name:
        if suggestions:
            print(f"ERROR: Chain '{user_chain}' not found. Did you mean:")
            for s in suggestions:
                print(f"  - {s}")
        else:
            print(f"ERROR: Chain '{user_chain}' not found in DeFi Llama.")
            print("Run without args to see examples of valid chain names.")
        sys.exit(1)

    print(f"  Resolved chain: {chain_name}")

    # Step 2: Fetch protocols
    print("[2/4] Fetching all protocols...")
    try:
        protocols = fetch_json(f"{BASE_URL}/protocols")
    except RuntimeError as e:
        print(f"ERROR: {e}")
        sys.exit(1)

    # Step 3: Fetch historical TVL for target chain
    print(f"[3/4] Fetching historical TVL for {chain_name}...")
    try:
        tvl_history = fetch_json(f"{BASE_URL}/v2/historicalChainTvl/{chain_name}")
    except RuntimeError as e:
        print(f"WARNING: Could not fetch TVL history: {e}")
        tvl_history = {"tvl": []}

    # Step 4: Fetch DEX overview for target chain
    print(f"[4/4] Fetching DEX volume for {chain_name}...")
    try:
        dex_url = (
            f"{BASE_URL}/overview/dexs/{chain_name}"
            "?excludeTotalDataChartBreakdown=true&excludeTotalDataChart=true"
        )
        dex_data = fetch_json(dex_url)
        if dex_data is None:
            print(f"  Note: No DEX data tracked for {chain_name}")
            dex_data = {"protocols": [], "total24h": 0, "total7d": 0}
    except RuntimeError as e:
        print(f"  WARNING: DEX data unavailable: {e}")
        dex_data = {"protocols": [], "total24h": 0, "total7d": 0}

    # Bundle and save
    raw = {
        "chain": chain_name,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "all_chains": all_chains,
        "protocols": protocols,
        "tvl_history": tvl_history,
        "dex_data": dex_data,
    }
    print("\nSaving raw data...")
    save_json(raw, f"raw-{chain_name.lower()}.json")
    print(f"\nDone. Raw data saved for chain: {chain_name}")
    print(f"Next: python analyze-ecosystem-metrics.py {chain_name}")


if __name__ == "__main__":
    main()
