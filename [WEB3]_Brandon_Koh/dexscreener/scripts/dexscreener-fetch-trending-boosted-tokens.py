#!/usr/bin/env python3
"""
Fetch trending/boosted tokens from DexScreener API.

DexScreener API is free and requires no API keys.
Base URL: https://api.dexscreener.com

Endpoints used:
  - /token-boosts/top/v1        → top_boosted_tokens
  - /token-boosts/latest/v1     → latest_boosted_tokens
  - /token-profiles/latest/v1   → latest_token_profiles
"""

import argparse
import json
import sys
import urllib.error
import urllib.request

BASE_URL = "https://api.dexscreener.com"
TIMEOUT_S = 15


def fetch_json(path: str) -> object:
    url = BASE_URL + path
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


def cmd_top_boosted(limit: int) -> object:
    data = fetch_json("/token-boosts/top/v1")
    return data[:limit] if isinstance(data, list) else data


def cmd_latest_boosted(limit: int) -> object:
    data = fetch_json("/token-boosts/latest/v1")
    return data[:limit] if isinstance(data, list) else data


def cmd_latest_profiles(limit: int) -> object:
    data = fetch_json("/token-profiles/latest/v1")
    return data[:limit] if isinstance(data, list) else data


COMMANDS = {
    "top_boosted": cmd_top_boosted,
    "latest_boosted": cmd_latest_boosted,
    "latest_profiles": cmd_latest_profiles,
}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Fetch trending/boosted tokens from DexScreener (no API key required).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="\n".join([
            "Commands:",
            "  top_boosted      Tokens with the highest total boost amount",
            "  latest_boosted   Most recently boosted tokens",
            "  latest_profiles  Most recently created token profiles",
        ]),
    )
    p.add_argument(
        "command",
        choices=list(COMMANDS),
        help="Which trending feed to fetch",
    )
    p.add_argument(
        "--limit",
        type=int,
        default=20,
        metavar="N",
        help="Max results to return (default: 20, max: 200)",
    )
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    limit = min(max(1, args.limit), 200)
    fn = COMMANDS[args.command]

    try:
        result = fn(limit)
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
