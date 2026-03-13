#!/usr/bin/env python3
"""Parse raw DeFi Llama JSON → compute TVL rank, growth %, protocol composition, DEX metrics."""

import json
import os
import sys
from datetime import datetime, timezone

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "output")

CATEGORY_MAP = {
    "Dexes": "DEX", "DEX": "DEX",
    "Lending": "Lending", "CDP": "Lending",
    "Bridge": "Bridge", "Cross Chain": "Bridge",
    "Yield": "Yield", "Yield Aggregator": "Yield",
    "Liquid Staking": "Staking", "Restaking": "Staking",
    "Derivatives": "Derivatives", "Options": "Derivatives", "Perpetuals": "Derivatives",
}

# Categories to exclude from DeFi rankings (not DeFi protocols)
EXCLUDED_CATEGORIES = {"CEX", "Bridge", "Cross Chain"}


def format_tvl(value):
    if value is None:
        return "N/A"
    if value >= 1e9:
        return f"${value/1e9:.2f}B"
    if value >= 1e6:
        return f"${value/1e6:.2f}M"
    if value >= 1e3:
        return f"${value/1e3:.2f}K"
    return f"${value:.2f}"


def calc_change_pct(history, days):
    """% change over last N days. history = list of {date, tvl} sorted ascending."""
    if not history:
        return None
    now_tvl = history[-1]["tvl"]
    cutoff = history[-1]["date"] - (days * 86400)
    past = next((h for h in reversed(history) if h["date"] <= cutoff), None)
    if not past or past["tvl"] == 0:
        return None
    return round(((now_tvl - past["tvl"]) / past["tvl"]) * 100, 2)


def tvl_trend_signal(change_7d):
    if change_7d is None:
        return "Unknown"
    if change_7d > 10:
        return "Strong growth"
    if change_7d > 2:
        return "Moderate growth"
    if change_7d >= -2:
        return "Stable"
    if change_7d >= -10:
        return "Moderate decline"
    return "Significant decline — flag for investigation"


def concentration_signal(dominance_pct):
    if dominance_pct > 50:
        return "HIGH concentration risk — single protocol dominates"
    if dominance_pct >= 30:
        return "Moderate concentration — monitor for protocol risk"
    return "Distributed — healthy diversification"


def activity_signal(ratio):
    if ratio is None:
        return "No DEX data"
    if ratio > 0.15:
        return "High trading activity — deep liquidity utilization"
    if ratio >= 0.05:
        return "Normal trading activity"
    if ratio >= 0.01:
        return "Low trading activity"
    return "Very low DEX activity — possible low user engagement"


def diversification_signal(category_count):
    if category_count >= 5:
        return "Mature ecosystem — full DeFi stack present"
    if category_count >= 3:
        return "Developing ecosystem"
    return "Early stage or specialized chain"


def analyze_tvl(raw):
    chain = raw["chain"]
    all_chains = raw["all_chains"]
    sorted_chains = sorted(all_chains, key=lambda c: c.get("tvl") or 0, reverse=True)
    chain_entry = next((c for c in sorted_chains if c["name"] == chain), None)
    current_tvl = chain_entry["tvl"] if chain_entry else 0
    rank = next((i + 1 for i, c in enumerate(sorted_chains) if c["name"] == chain), None)

    tvl_raw = raw.get("tvl_history", [])
    # API returns list directly OR {"tvl": [...]} depending on version
    history = tvl_raw if isinstance(tvl_raw, list) else tvl_raw.get("tvl", [])
    # Last 30 points for chart
    chart_points = history[-30:] if len(history) >= 30 else history

    change_7d = calc_change_pct(history, 7)
    change_30d = calc_change_pct(history, 30)

    return {
        "current_usd": current_tvl,
        "current_formatted": format_tvl(current_tvl),
        "global_rank": rank,
        "change_7d_pct": change_7d,
        "change_30d_pct": change_30d,
        "trend_signal": tvl_trend_signal(change_7d),
        "chart_points": chart_points,
    }


def analyze_protocols(raw, chain_tvl):
    chain = raw["chain"]
    protocols = raw.get("protocols", [])

    # Filter to DeFi protocols on this chain (exclude CEX, Bridge — not DeFi)
    chain_protocols = [
        p for p in protocols
        if chain in (p.get("chainTvls") or {})
        and p.get("category", "") not in EXCLUDED_CATEGORIES
    ]
    chain_protocols.sort(
        key=lambda p: (p.get("chainTvls") or {}).get(chain, 0), reverse=True
    )

    top_10 = []
    for p in chain_protocols[:10]:
        p_tvl = (p.get("chainTvls") or {}).get(chain, 0)
        dominance = round((p_tvl / chain_tvl * 100), 1) if chain_tvl else 0
        category = CATEGORY_MAP.get(p.get("category", ""), "Other")
        top_10.append({
            "name": p.get("name", "Unknown"),
            "tvl_usd": p_tvl,
            "tvl_formatted": format_tvl(p_tvl),
            "dominance_pct": dominance,
            "category": category,
        })

    # Category distribution
    cat_dist = {}
    for p in chain_protocols:
        cat = CATEGORY_MAP.get(p.get("category", ""), "Other")
        cat_dist[cat] = cat_dist.get(cat, 0) + 1

    top_dominance = top_10[0]["dominance_pct"] if top_10 else 0
    unique_core_cats = len([c for c in cat_dist if c in {"DEX", "Lending", "Bridge", "Yield", "Staking"}])

    return {
        "total_count": len(chain_protocols),
        "top_10": top_10,
        "top_protocol_dominance_pct": top_dominance,
        "concentration_signal": concentration_signal(top_dominance),
        "category_distribution": cat_dist,
        "diversification_signal": diversification_signal(unique_core_cats),
    }


def analyze_dex(raw, chain_tvl):
    dex = raw.get("dex_data") or {}
    vol_24h = dex.get("total24h") or 0
    vol_7d = dex.get("total7d") or 0
    dex_protocols = dex.get("protocols") or []
    # DeFi Llama uses "total24h" field for per-protocol daily volume (not volumeStats)
    active = [p for p in dex_protocols if (p.get("total24h") or 0) > 0]

    top_dex = None
    top_dominance = 0
    if active:
        active.sort(key=lambda p: p.get("total24h", 0), reverse=True)
        top_dex = active[0].get("name")
        top_dominance = round(active[0].get("dominance") or 0, 1)

    ratio = (vol_24h / chain_tvl) if chain_tvl and vol_24h else None

    return {
        "volume_24h_usd": vol_24h,
        "volume_24h_formatted": format_tvl(vol_24h),
        "volume_7d_usd": vol_7d,
        "volume_7d_formatted": format_tvl(vol_7d),
        "volume_tvl_ratio": round(ratio, 4) if ratio else None,
        "activity_signal": activity_signal(ratio),
        "top_dex": top_dex,
        "top_dex_dominance_pct": top_dominance,
        "active_dex_count": len(active),
        "top_5_dexes": [
            {
                "name": p.get("name"),
                "volume_24h": p.get("total24h", 0),
                "volume_24h_formatted": format_tvl(p.get("total24h", 0)),
                "dominance_pct": round(p.get("dominance") or 0, 1),
            }
            for p in active[:5]
        ],
    }


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("--help", "-h"):
        print("Usage: python analyze-defi-ecosystem-metrics-from-raw-json.py <chain_name>")
        print("\nParse raw DeFi Llama JSON and compute TVL rank, growth %, protocol composition, DEX metrics.")
        print("Reads: output/raw-{chain}.json → Writes: output/analyzed-{chain}.json")
        sys.exit(0 if "--help" in sys.argv or "-h" in sys.argv else 1)

    chain = sys.argv[1]
    raw_path = os.path.join(OUTPUT_DIR, f"raw-{chain.lower()}.json")
    if not os.path.exists(raw_path):
        print(f"ERROR: Raw data not found at {raw_path}")
        print(f"Run fetch-defi-ecosystem-data.py {chain} first.")
        sys.exit(1)

    print(f"\nAnalyzing ecosystem metrics for: {chain}")
    print("=" * 50)

    with open(raw_path) as f:
        raw = json.load(f)

    chain = raw["chain"]  # use canonical name from raw

    print("[1/3] Analyzing TVL metrics...")
    tvl = analyze_tvl(raw)

    print("[2/3] Analyzing protocol composition...")
    protocols = analyze_protocols(raw, tvl["current_usd"])

    print("[3/3] Analyzing DEX activity...")
    dex = analyze_dex(raw, tvl["current_usd"])

    health_signals = list(dict.fromkeys(filter(None, [
        tvl["trend_signal"],
        protocols["concentration_signal"],
        dex["activity_signal"],
        protocols["diversification_signal"],
    ])))

    analyzed = {
        "chain": chain,
        "generated_at": raw.get("fetched_at", datetime.now(timezone.utc).isoformat()),
        "tvl": tvl,
        "protocols": protocols,
        "dex": dex,
        "health_signals": health_signals,
    }

    out_path = os.path.join(OUTPUT_DIR, f"analyzed-{chain.lower()}.json")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(out_path, "w") as f:
        json.dump(analyzed, f, indent=2)

    print(f"\nSaved: {out_path}")
    print(f"\nKey metrics:")
    print(f"  TVL: {tvl['current_formatted']} (Rank #{tvl['global_rank']})")
    print(f"  7d change: {tvl['change_7d_pct']}% | 30d: {tvl['change_30d_pct']}%")
    print(f"  Protocols: {protocols['total_count']} | Top: {protocols['top_10'][0]['name'] if protocols['top_10'] else 'N/A'}")
    print(f"  DEX 24h vol: {dex['volume_24h_formatted']}")
    print(f"\nNext: python generate-defi-ecosystem-html-report.py {chain}")


if __name__ == "__main__":
    main()
