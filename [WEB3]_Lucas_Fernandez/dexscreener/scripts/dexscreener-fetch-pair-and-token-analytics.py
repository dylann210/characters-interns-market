#!/usr/bin/env python3
"""
Fetch specific pair/token analytics from DexScreener API.

DexScreener API is free and requires no API keys.
Base URL: https://api.dexscreener.com

Endpoints used:
  - /latest/dex/search?q=<query>              → search_pairs
  - /latest/dex/pairs/<chain>/<pairAddress>   → get_pair
  - /latest/dex/tokens/<tokenAddresses>       → pairs_by_tokens

Returns detailed metrics: liquidity, fdv, volume, price, txns, etc.
"""

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE_URL = "https://api.dexscreener.com"
TIMEOUT_S = 15


def fetch_json(path: str, query: dict | None = None) -> object:
    url = BASE_URL + path
    if query:
        params = {k: str(v) for k, v in query.items() if v is not None and v != ""}
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    })
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        raise RuntimeError(f"DexScreener HTTP {e.code}: {body or e.reason}") from e
    except urllib.error.URLError as e:
        raise RuntimeError(f"Network error: {e.reason}") from e


def maybe_slice(data: object, limit: int) -> object:
    if isinstance(data, list):
        return data[:limit]
    if isinstance(data, dict) and isinstance(data.get("pairs"), list):
        return {**data, "pairs": data["pairs"][:limit]}
    return data


def cmd_search_pairs(query: str, limit: int) -> object:
    data = fetch_json("/latest/dex/search", {"q": query})
    return maybe_slice(data, limit)


def cmd_get_pair(chain: str, pair_address: str) -> object:
    path = f"/latest/dex/pairs/{urllib.parse.quote(chain, safe='')}/{urllib.parse.quote(pair_address, safe='')}"
    return fetch_json(path)


def cmd_pairs_by_tokens(token_addresses: str, limit: int) -> object:
    path = f"/latest/dex/tokens/{urllib.parse.quote(token_addresses, safe='')}"
    data = fetch_json(path)
    return maybe_slice(data, limit)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Fetch pair/token analytics from DexScreener (no API key required).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="\n".join([
            "Commands:",
            "  search_pairs       Search pairs by token name, symbol, or address",
            "  get_pair           Get a specific pair by chain + pair address",
            "  pairs_by_tokens    Get all pairs for one or more token addresses",
            "",
            "Examples:",
            "  %(prog)s search_pairs --query BONK --limit 5",
            "  %(prog)s get_pair --chain solana --pair <pairAddress>",
            "  %(prog)s pairs_by_tokens --token-addresses <addr1>,<addr2>",
        ]),
    )
    sub = p.add_subparsers(dest="command", required=True)

    sp = sub.add_parser("search_pairs", help="Search pairs by query text")
    sp.add_argument("--query", required=True, help="Token name, symbol, or address")
    sp.add_argument("--limit", type=int, default=20, metavar="N", help="Max results (default: 20)")

    gp = sub.add_parser("get_pair", help="Get a specific trading pair")
    gp.add_argument("--chain", required=True, help="Chain ID (e.g. solana, ethereum, bsc)")
    gp.add_argument("--pair", required=True, help="Pair contract address")

    tp = sub.add_parser("pairs_by_tokens", help="Get pairs for given token addresses")
    tp.add_argument(
        "--token-addresses",
        required=True,
        help="Comma-separated token addresses (max 30)",
    )
    tp.add_argument("--limit", type=int, default=20, metavar="N", help="Max results (default: 20)")

    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command == "search_pairs":
            limit = min(max(1, args.limit), 200)
            result = cmd_search_pairs(args.query, limit)
        elif args.command == "get_pair":
            result = cmd_get_pair(args.chain, args.pair)
        elif args.command == "pairs_by_tokens":
            limit = min(max(1, args.limit), 200)
            result = cmd_pairs_by_tokens(args.token_addresses, limit)
        else:
            parser.error(f"Unknown command: {args.command}")
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
