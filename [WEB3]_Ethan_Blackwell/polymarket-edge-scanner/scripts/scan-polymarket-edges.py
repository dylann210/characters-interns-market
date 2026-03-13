#!/usr/bin/env python3
"""
Polymarket Edge Scanner
Scans active markets for mispricing signals using 5 edge detection filters.
Outputs HTML Edge Report ranked by conviction score.

Usage:
  python3 scan-polymarket-edges.py --category crypto
  python3 scan-polymarket-edges.py --category politics --limit 30
  python3 scan-polymarket-edges.py --mode hot --limit 20
  python3 scan-polymarket-edges.py --mode expiring
"""

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

SCRIPT_DIR = Path(__file__).parent
OUTPUT_DIR = SCRIPT_DIR / "output"
API_BASE = "https://gamma-api.polymarket.com"
USER_AGENT = "PolymarketEdgeScanner/1.0"

VALID_CATEGORIES = [
    "crypto", "politics", "sports", "business", "science", "pop-culture"
]

# --- API Layer ---


def fetch_api(endpoint, retry=True):
    """Fetch JSON from Gamma API with optional single retry."""
    url = f"{API_BASE}{endpoint}"
    for attempt in range(2 if retry else 1):
        try:
            req = Request(url, headers={"User-Agent": USER_AGENT})
            with urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode())
        except (URLError, json.JSONDecodeError, TimeoutError) as e:
            if attempt == 0 and retry:
                print(f"Retry after error: {e}", file=sys.stderr)
                time.sleep(2)
                continue
            print(f"API error: {url} — {e}", file=sys.stderr)
            return None
    return None


def fetch_markets(limit):
    """Fetch active markets with pagination up to limit."""
    markets = []
    offset = 0
    page_size = min(limit, 100)

    while len(markets) < limit:
        data = fetch_api(
            f"/markets?active=true&closed=false"
            f"&limit={page_size}&offset={offset}"
        )
        if not data or not isinstance(data, list) or len(data) == 0:
            break
        markets.extend(data)
        offset += len(data)
        if len(data) < page_size:
            break
        # Rate limit: ~100 req/min → 0.7s between pages
        time.sleep(0.7)

    return markets[:limit]


# --- Parsing Helpers ---


def parse_prices(market):
    """Extract YES/NO prices from market data."""
    prices = market.get("outcomePrices", [])
    if isinstance(prices, str):
        try:
            prices = json.loads(prices)
        except json.JSONDecodeError:
            prices = []
    yes_price = float(prices[0]) if len(prices) > 0 else 0.0
    no_price = float(prices[1]) if len(prices) > 1 else 0.0
    return yes_price, no_price


def parse_iso_date(date_str):
    """Parse ISO date string to datetime (UTC). Returns None on failure."""
    if not date_str:
        return None
    try:
        # Handle various ISO formats
        cleaned = date_str.replace("Z", "+00:00")
        return datetime.fromisoformat(cleaned)
    except (ValueError, TypeError):
        return None


def get_market_tags(market):
    """Extract tag labels from market, lowercase."""
    tags = market.get("tags") or []
    if isinstance(tags, list):
        return [
            t.get("label", "").lower() if isinstance(t, dict)
            else str(t).lower()
            for t in tags
        ]
    return []


# --- Filtering ---


CATEGORY_KEYWORDS = {
    "crypto": ["crypto", "bitcoin", "btc", "ethereum", "eth", "solana",
               "sol", "defi", "blockchain", "token", "coin", "nft", "web3"],
    "politics": ["politic", "election", "president", "congress", "senate",
                 "democrat", "republican", "vote", "governor", "trump",
                 "biden", "legislation", "government"],
    "sports": ["sport", "nba", "nfl", "mlb", "soccer", "football",
               "basketball", "baseball", "tennis", "ufc", "fight",
               "match", "championship", "world cup", "super bowl"],
    "business": ["business", "stock", "market", "economy", "gdp",
                 "fed", "interest rate", "recession", "ipo", "earnings",
                 "company", "revenue", "trade", "tariff"],
    "science": ["science", "climate", "space", "nasa", "spacex", "ai",
                "artificial intelligence", "technology", "research",
                "discovery", "medical", "health", "fda"],
    "pop-culture": ["culture", "oscar", "grammy", "movie", "film",
                    "celebrity", "music", "entertainment", "tv", "show",
                    "award", "streaming", "tiktok", "viral"],
}


def matches_category(market, category):
    """Check if market matches category via tags or question keywords."""
    tags = get_market_tags(market)
    keywords = CATEGORY_KEYWORDS.get(category, [])

    # Check tags first
    for tag in tags:
        if category in tag or any(kw in tag for kw in keywords):
            return True

    # Fallback: keyword match in question
    question = market.get("question", "").lower()
    return any(kw in question for kw in keywords)


def filter_by_category(markets, category):
    """Filter markets matching a category."""
    return [m for m in markets if matches_category(m, category)]


def filter_hot(markets, limit):
    """Sort by volume descending — top volume markets."""
    return sorted(
        markets,
        key=lambda m: float(m.get("volume", 0) or 0),
        reverse=True
    )[:limit]


def filter_expiring(markets):
    """Markets resolving within 48 hours."""
    now = datetime.now(timezone.utc)
    expiring = []
    for m in markets:
        end = parse_iso_date(m.get("endDate"))
        if end:
            hours_left = (end - now).total_seconds() / 3600
            if 0 < hours_left <= 48:
                expiring.append(m)
    return expiring


# --- Edge Detection ---


def detect_edges(market, now):
    """Apply 5 edge filters. Returns list of signal dicts."""
    signals = []
    yes_price, no_price = parse_prices(market)
    pair_cost = yes_price + no_price
    volume = float(market.get("volume", 0) or 0)
    end_date = parse_iso_date(market.get("endDate"))
    created_at = parse_iso_date(market.get("createdAt"))

    # Filter 1: Pair Cost Arbitrage
    if pair_cost > 0 and pair_cost < 0.97:
        profit_pct = (1 - pair_cost) * 100
        signals.append({
            "name": "PAIR_COST_ARB",
            "detail": f"Sum ${pair_cost:.3f} → {profit_pct:.1f}% gap",
        })

    # Filter 2: Momentum Divergence (simplified — no price history API)
    # Use volume as proxy: moderate volume + mid-range price = potential noise
    if volume < 50000 and 0.20 <= yes_price <= 0.80:
        signals.append({
            "name": "MOMENTUM_DIV",
            "detail": f"Price {yes_price:.0%} on thin volume (${volume:,.0f})",
        })

    # Filter 3: Resolution Edge
    if end_date:
        hours_left = (end_date - now).total_seconds() / 3600
        if 0 < hours_left <= 72 and 0.15 <= yes_price <= 0.85:
            signals.append({
                "name": "RESOLUTION_EDGE",
                "detail": f"Resolves in {hours_left:.0f}h, price at {yes_price:.0%}",
            })

    # Filter 4: First-Mover
    if created_at:
        days_old = (now - created_at).total_seconds() / 86400
        if days_old <= 7 and volume < 10000:
            signals.append({
                "name": "FIRST_MOVER",
                "detail": f"{days_old:.1f}d old, ${volume:,.0f} volume",
            })

    # Filter 5: Contention
    if 0.40 <= yes_price <= 0.60 and volume > 50000:
        signals.append({
            "name": "CONTENTION",
            "detail": f"Price {yes_price:.0%} with ${volume:,.0f} volume",
        })

    return signals


def score_market(signals, pair_cost):
    """Calculate edge score from signals. Pair cost bonus if < $0.95."""
    score = len(signals)
    if pair_cost < 0.95:
        score += 2
    return score


# --- HTML Report Generation ---


def conviction_label(score):
    """Return conviction level and color indicator."""
    if score >= 3:
        return "HIGH", "#e74c3c", "🔴"
    elif score == 2:
        return "MEDIUM", "#f39c12", "🟡"
    else:
        return "LOW", "#95a5a6", "⚪"


def generate_html_report(ranked_markets, title, scan_meta):
    """Generate HTML edge report string."""
    date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")

    # Build table rows
    rows_html = ""
    for i, item in enumerate(ranked_markets, 1):
        m = item["market"]
        signals = item["signals"]
        score = item["score"]
        yes_price, no_price = parse_prices(m)
        pair_cost = yes_price + no_price
        level, color, icon = conviction_label(score)
        slug = m.get("slug", "")
        link = f"https://polymarket.com/event/{slug}" if slug else "#"
        question = escape(m.get("question", "Unknown"))

        signal_tags = " ".join(
            f'<span class="signal">{escape(s["name"])}</span>'
            for s in signals
        )
        signal_details = "<br>".join(
            escape(s["detail"]) for s in signals
        )

        rows_html += f"""
        <tr>
          <td>{i}</td>
          <td><a href="{escape(link)}" target="_blank">{question}</a></td>
          <td>YES {yes_price:.0%}<br>NO {no_price:.0%}</td>
          <td>${pair_cost:.3f}</td>
          <td>{signal_tags}<br><small>{signal_details}</small></td>
          <td style="color:{color};font-weight:bold">{icon} {score} ({level})</td>
        </tr>"""

    # No results message
    if not ranked_markets:
        rows_html = """
        <tr>
          <td colspan="6" style="text-align:center;padding:2em;color:#888">
            No edge opportunities found for this scan.
          </td>
        </tr>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escape(title)}</title>
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
         background:#0a0a0a; color:#e0e0e0; padding:1.5em; }}
  h1 {{ color:#FF4D00; margin-bottom:0.3em; font-size:1.6em; }}
  .subtitle {{ color:#888; margin-bottom:1.5em; }}
  table {{ width:100%; border-collapse:collapse; margin-bottom:2em; }}
  th {{ background:#1a1a1a; color:#FF4D00; padding:0.7em; text-align:left;
       border-bottom:2px solid #333; font-size:0.85em; }}
  td {{ padding:0.6em; border-bottom:1px solid #222; vertical-align:top;
       font-size:0.85em; }}
  tr:hover {{ background:#111; }}
  a {{ color:#5dade2; text-decoration:none; }}
  a:hover {{ text-decoration:underline; }}
  .signal {{ display:inline-block; background:#1a1a2e; color:#FF4D00;
             padding:2px 6px; border-radius:3px; font-size:0.75em;
             margin:1px; font-weight:600; }}
  small {{ color:#777; }}
  .footer {{ color:#555; font-size:0.8em; border-top:1px solid #222;
             padding-top:1em; margin-top:1em; }}
  .footer span {{ margin-right:1.5em; }}
</style>
</head>
<body>
  <h1>{escape(title)}</h1>
  <p class="subtitle">Generated {date_str} UTC</p>
  <table>
    <thead>
      <tr>
        <th>#</th>
        <th>Market</th>
        <th>Price</th>
        <th>Pair Cost</th>
        <th>Edge Signals</th>
        <th>Score</th>
      </tr>
    </thead>
    <tbody>
      {rows_html}
    </tbody>
  </table>
  <div class="footer">
    <span>Markets scanned: {scan_meta['total_scanned']}</span>
    <span>Filtered: {scan_meta['filtered_count']}</span>
    <span>Edge found: {scan_meta['edge_count']}</span>
    <span>Filters: Pair Cost Arb, Momentum Div, Resolution Edge, First-Mover, Contention</span>
    <span>Scan time: {scan_meta['scan_time']:.1f}s</span>
  </div>
</body>
</html>"""


# --- Main ---


def main():
    parser = argparse.ArgumentParser(
        description="Scan Polymarket for edge opportunities"
    )
    parser.add_argument(
        "--category", type=str, default=None,
        help=f"Filter by category: {', '.join(VALID_CATEGORIES)}"
    )
    parser.add_argument(
        "--mode", type=str, default=None, choices=["hot", "expiring"],
        help="Shortcut mode: hot (top volume), expiring (resolve in 48h)"
    )
    parser.add_argument(
        "--limit", type=int, default=50,
        help="Max markets to fetch (default: 50)"
    )
    parser.add_argument(
        "--output", type=str, default=None,
        help="Output filename (default: auto-generated)"
    )
    args = parser.parse_args()

    # Validate: need either --category or --mode
    if not args.category and not args.mode:
        print("Error: specify --category or --mode", file=sys.stderr)
        print(f"Categories: {', '.join(VALID_CATEGORIES)}")
        print("Modes: hot, expiring")
        sys.exit(2)

    if args.category and args.category not in VALID_CATEGORIES:
        print(
            f"Error: invalid category '{args.category}'",
            file=sys.stderr
        )
        print(f"Available: {', '.join(VALID_CATEGORIES)}")
        sys.exit(2)

    start_time = time.time()
    scope_label = args.category or args.mode

    # Step 1: Fetch markets — hot/expiring need larger pool for accuracy
    if args.mode == "hot":
        fetch_count = max(args.limit * 3, 100)
    elif args.mode == "expiring":
        fetch_count = max(args.limit, 200)
    else:
        fetch_count = args.limit
    print(f"Fetching up to {fetch_count} active markets...")
    all_markets = fetch_markets(fetch_count)
    if all_markets is None or len(all_markets) == 0:
        print("Error: failed to fetch markets from Gamma API",
              file=sys.stderr)
        sys.exit(1)
    print(f"  Fetched {len(all_markets)} markets")

    # Step 2: Apply scope filter
    if args.mode == "hot":
        filtered = filter_hot(all_markets, args.limit)
        title = f"Edge Report: Hot Markets — {datetime.now():%Y-%m-%d}"
    elif args.mode == "expiring":
        filtered = filter_expiring(all_markets)
        title = f"Edge Report: Expiring (48h) — {datetime.now():%Y-%m-%d}"
    else:
        filtered = filter_by_category(all_markets, args.category)
        title = (
            f"Edge Report: {args.category.title()} — "
            f"{datetime.now():%Y-%m-%d}"
        )

    print(f"  {len(filtered)} markets after {scope_label} filter")

    if len(filtered) == 0:
        print(
            f"Warning: 0 markets matched '{scope_label}' filter "
            f"from {len(all_markets)} scanned. "
            f"Try a different category/mode or increase --limit.",
            file=sys.stderr,
        )

    # Step 3: Run edge detection on each market
    now = datetime.now(timezone.utc)
    scored = []
    for m in filtered:
        signals = detect_edges(m, now)
        if not signals:
            continue
        yes_price, no_price = parse_prices(m)
        pair_cost = yes_price + no_price
        score = score_market(signals, pair_cost)
        scored.append({
            "market": m,
            "signals": signals,
            "score": score,
        })

    # Step 4: Rank by score descending, take top 10
    scored.sort(key=lambda x: x["score"], reverse=True)
    top_10 = scored[:10]

    scan_time = time.time() - start_time
    scan_meta = {
        "total_scanned": len(all_markets),
        "filtered_count": len(filtered),
        "edge_count": len(scored),
        "scan_time": scan_time,
    }

    print(f"  {len(scored)} markets with edge signals, "
          f"showing top {len(top_10)}")

    # Step 5: Generate HTML report
    html = generate_html_report(top_10, title, scan_meta)

    # Determine output path
    if args.output:
        out_name = args.output
    else:
        date_slug = datetime.now().strftime("%Y%m%d")
        out_name = f"edge-report-{scope_label}-{date_slug}.html"

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUTPUT_DIR / out_name
    out_path.write_text(html, encoding="utf-8")
    print(f"\nReport saved: {out_path}")


if __name__ == "__main__":
    main()
