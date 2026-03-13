#!/usr/bin/env python3
"""
Check position health for a Solana token. Fetches on-chain data,
calculates Health Score (0-100), generates exit signals and TP/SL levels.

Usage:
  python3 exit-check-position-health.py "TOKEN_MINT"
  python3 exit-check-position-health.py "TOKEN_MINT" --entry-price 0.001
"""
import argparse, json, sys, time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

SCRIPT_DIR = Path(__file__).parent
TIMEOUT = 15


def fetch_json(url, retry_on_429=True):
    """Fetch JSON with optional 429 retry (wait 60s)."""
    for attempt in range(2):
        try:
            req = Request(url, headers={"User-Agent": "ExitStrategyAI/1.0"})
            with urlopen(req, timeout=TIMEOUT) as resp:
                return json.loads(resp.read().decode())
        except HTTPError as e:
            if e.code == 429 and attempt == 0 and retry_on_429:
                print("Rate limited, waiting 60s...", file=sys.stderr)
                time.sleep(60)
                continue
            raise
        except (URLError, TimeoutError) as e:
            if attempt == 0:
                time.sleep(3)
                continue
            raise
    return None


def threshold_score(val, thresholds):
    """Score value against descending thresholds: [(threshold, points), ...]."""
    for thresh, pts in thresholds:
        if val > thresh:
            return pts
    return 0


def calc_scores(txns_buys, txns_sells, holders, total_supply, liq_usd, vol_h1, vol_h24):
    """Calculate all 4 health dimensions. Returns (scores_dict, top10_pct)."""
    # Holder Trend (25pts) — buy/sell ratio
    ratio = txns_buys / max(txns_sells, 1)
    ht = threshold_score(ratio, [(1.5, 25), (1.0, 15), (0.7, 8)])

    # Whale Behavior (25pts) — top 10 concentration (inverted: lower = better)
    top10_pct = 0.0
    if holders and total_supply > 0:
        top10_pct = sum(float(h.get("amount", 0)) for h in holders[:10]) / total_supply * 100
    wh_thresholds = [(0, 25), (30, 25), (50, 15), (70, 5)]  # special: lower is better
    wh = 25 if top10_pct < 30 else 15 if top10_pct < 50 else 5 if top10_pct < 70 else 0
    if not holders or total_supply <= 0:
        wh, top10_pct = 10, 0.0  # default mid-score

    # Liquidity Depth (25pts)
    lq = threshold_score(liq_usd, [(100_000, 25), (50_000, 20), (10_000, 10), (1_000, 5)])

    # Volume Momentum (25pts) — h1 vs h24 hourly average
    avg_h = vol_h24 / 24 if vol_h24 > 0 else 0
    vm = 0
    if avg_h > 0:
        vm = threshold_score(vol_h1 / avg_h, [(1.5, 25), (0.8, 15), (0.3, 5)])

    dims = {
        "holder_trend": {"score": ht, "detail": f"buy/sell ratio {ratio:.2f}"},
        "whale_behavior": {"score": wh, "detail": f"top10 hold {top10_pct:.1f}%" if holders else "no data"},
        "liquidity_depth": {"score": lq, "detail": f"${liq_usd:,.0f} liquidity"},
        "volume_momentum": {"score": vm, "detail": f"h1=${vol_h1:,.0f} vs avg=${avg_h:,.0f}/h"},
    }
    return dims, top10_pct


def detect_red_flags(liq_usd, top10_pct, txns_buys, txns_sells, price_h1):
    """Detect critical red flags."""
    flags = []
    if liq_usd < 1000: flags.append("LIQUIDITY_RUG_RISK")
    if top10_pct > 80: flags.append("WHALE_TRAP")
    if txns_sells > txns_buys * 3: flags.append("SELL_PRESSURE")
    if price_h1 is not None and price_h1 < -30: flags.append("SHARP_DROP")
    return flags


def get_signal(score):
    """Map health score to signal label."""
    for thresh, label in [(80, "HEALTHY"), (60, "CAUTION"), (40, "WARNING"), (20, "DANGER")]:
        if score >= thresh:
            return label
    return "DUMP"


def safe_float(d, *keys, default=0):
    """Safely extract nested float from dict."""
    for k in keys:
        d = d.get(k, {}) if isinstance(d, dict) else {}
    return float(d) if d else default


def main():
    parser = argparse.ArgumentParser(description="Check Solana token position health.")
    parser.add_argument("token_mint", help="Solana token mint address")
    parser.add_argument("--entry-price", type=float, default=None, help="Entry price USD")
    parser.add_argument("--output", default=str(SCRIPT_DIR / "output"), help="Output dir")
    args = parser.parse_args()

    try:
        # 1. DexScreener
        print(f"Fetching DexScreener for {args.token_mint[:8]}...")
        data = fetch_json(f"https://api.dexscreener.com/latest/dex/tokens/{args.token_mint}", retry_on_429=False)
        if not data or not data.get("pairs"):
            print("Error: No trading pairs found on DexScreener", file=sys.stderr)
            sys.exit(1)
        pair = sorted(data["pairs"], key=lambda p: float(p.get("liquidity", {}).get("usd", 0) or 0), reverse=True)[0]

        price_usd = float(pair.get("priceUsd", 0) or 0)
        pc = pair.get("priceChange", {})
        vol = pair.get("volume", {})
        txn = pair.get("txns", {}).get("h24", {})
        liq_usd = float(pair.get("liquidity", {}).get("usd", 0) or 0)
        txns_buys, txns_sells = int(txn.get("buys", 0) or 0), int(txn.get("sells", 0) or 0)
        vol_h24, vol_h1 = float(vol.get("h24", 0) or 0), float(vol.get("h1", 0) or 0)
        symbol = pair.get("baseToken", {}).get("symbol", "UNKNOWN")

        # 2. Solscan holders + meta
        print("Fetching Solscan holder data...")
        time.sleep(1)
        try:
            h_data = fetch_json(f"https://public-api.solscan.io/v2/token/holders?tokenAddress={args.token_mint}&limit=20")
            holders = h_data.get("data", []) if h_data else []
        except Exception:
            holders = []
        time.sleep(1)
        try:
            m_data = fetch_json(f"https://public-api.solscan.io/v2/token/meta?tokenAddress={args.token_mint}")
            total_supply = float((m_data or {}).get("data", {}).get("supply", 0) or 0)
        except Exception:
            total_supply = 0

        # 3. Score + flags
        dims, top10_pct = calc_scores(txns_buys, txns_sells, holders, total_supply, liq_usd, vol_h1, vol_h24)
        health_score = sum(d["score"] for d in dims.values())
        signal = get_signal(health_score)
        red_flags = detect_red_flags(liq_usd, top10_pct, txns_buys, txns_sells, pc.get("h1"))

        # 4. Exit levels
        exit_levels = None
        if args.entry_price and args.entry_price > 0 and price_usd > 0:
            ep = args.entry_price
            exit_levels = {
                "entry_price": ep, "current_roi_pct": round((price_usd / ep - 1) * 100, 2),
                "tp1": round(ep * 2, 8), "tp2": round(ep * 5, 8),
                "tp3": round(ep * 10, 8), "sl": round(ep * 0.5, 8),
            }

        # 5. Save JSON
        result = {
            "token_mint": args.token_mint, "token_symbol": symbol,
            "checked_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "current_price_usd": price_usd, "health_score": health_score, "signal": signal,
            "dimensions": dims, "red_flags": red_flags, "exit_levels": exit_levels,
            "raw_data": {
                "liquidity_usd": liq_usd, "volume_24h": vol_h24, "volume_1h": vol_h1,
                "holders_top10_pct": round(top10_pct, 2),
                "txns_buys_24h": txns_buys, "txns_sells_24h": txns_sells,
                "price_change_h24": pc.get("h24", 0), "price_change_h1": pc.get("h1", 0),
            },
        }
        out_dir = Path(args.output)
        out_dir.mkdir(parents=True, exist_ok=True)
        ts = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M")
        out_path = out_dir / f"position-health-{args.token_mint[:8]}-{ts}.json"
        with open(out_path, "w") as f:
            json.dump(result, f, indent=2)

        print(f"\n{'='*50}")
        print(f"Token: {symbol} | Price: ${price_usd} | Health: {health_score}/100 | Signal: {signal}")
        if red_flags: print(f"Red Flags: {', '.join(red_flags)}")
        if exit_levels: print(f"ROI: {exit_levels['current_roi_pct']}%")
        print(f"Saved: {out_path}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
