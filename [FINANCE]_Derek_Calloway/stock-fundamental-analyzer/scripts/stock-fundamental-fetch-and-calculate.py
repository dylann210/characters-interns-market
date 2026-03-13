#!/usr/bin/env python3
"""
Fetch stock fundamentals from Yahoo Finance and calculate key metrics.
Outputs JSON to scripts/output/stock_fundamental_{TICKER}.json

Usage:
    python3 stock-fundamental-fetch-and-calculate.py AAPL [--no-peers]
"""

import argparse
import json
import logging
import os
import sys
import time
from datetime import datetime
from pathlib import Path

# Suppress yfinance HTTP error noise (BUG-3 fix)
logging.getLogger("yfinance").setLevel(logging.CRITICAL)

try:
    import yfinance as yf
    import pandas as pd
except ImportError:
    print("Error: Missing dependencies. Run: pip install yfinance pandas")
    sys.exit(1)


# --- Sector peer mapping ---
SECTOR_PEERS = {
    "Technology": ["AAPL", "MSFT", "GOOGL", "NVDA", "META", "AVGO"],
    "Financial Services": ["JPM", "BAC", "GS", "V", "MA", "BRK-B"],
    "Healthcare": ["JNJ", "UNH", "PFE", "ABBV", "LLY", "MRK"],
    "Energy": ["XOM", "CVX", "COP", "SLB", "EOG", "MPC"],
    "Consumer Cyclical": ["AMZN", "TSLA", "HD", "NKE", "MCD", "SBUX"],
    "Consumer Defensive": ["PG", "KO", "PEP", "COST", "WMT", "PM"],
    "Communication Services": ["GOOGL", "META", "DIS", "NFLX", "T", "CMCSA"],
    "Industrials": ["CAT", "HON", "UPS", "BA", "GE", "RTX"],
    "Basic Materials": ["LIN", "APD", "FCX", "NEM", "DOW"],
    "Utilities": ["NEE", "DUK", "SO", "AEP", "D"],
}


def get_sector(info: dict) -> str | None:
    """Extract sector with fallback chain."""
    for field in ["sector", "sectorName", "gicsSector", "industry_sector"]:
        val = info.get(field)
        if val:
            return val
    return None


def safe_float(value) -> float | None:
    """Convert value to float, return None if not possible."""
    if value is None:
        return None
    try:
        result = float(value)
        if pd.isna(result):
            return None
        return result
    except (ValueError, TypeError):
        return None


def safe_pct(value) -> float | None:
    """Convert decimal ratio to percentage."""
    val = safe_float(value)
    return round(val * 100, 2) if val is not None else None


def fetch_ticker_with_retry(symbol: str, max_retries: int = 2) -> yf.Ticker:
    """Fetch ticker with retry on failure."""
    for attempt in range(max_retries):
        try:
            ticker = yf.Ticker(symbol)
            # Access info to validate ticker exists
            info = ticker.info
            if not info or info.get("regularMarketPrice") is None:
                if attempt < max_retries - 1:
                    time.sleep(2)
                    continue
                print(f"Error: Ticker '{symbol}' not found on Yahoo Finance")
                sys.exit(1)
            return ticker
        except Exception as e:
            if attempt < max_retries - 1:
                time.sleep(2)
                continue
            print(f"Error: Failed to fetch '{symbol}': {e}")
            sys.exit(1)


def calculate_metrics(info: dict, financials: pd.DataFrame) -> dict:
    """Calculate 9 key fundamental metrics."""
    # Valuation
    pe_ratio = safe_float(info.get("trailingPE"))
    pb_ratio = safe_float(info.get("priceToBook"))
    ev_ebitda = safe_float(info.get("enterpriseToEbitda"))

    # Profitability
    roe_pct = safe_pct(info.get("returnOnEquity"))
    # BUG-2 fix: grossMargins=0.0 with no grossProfit means N/A (banks)
    raw_gm = info.get("grossMargins")
    gross_margin_pct = None
    if raw_gm is not None and raw_gm != 0:
        gross_margin_pct = safe_pct(raw_gm)
    elif raw_gm == 0 and info.get("grossProfit") not in (None, 0):
        gross_margin_pct = safe_pct(raw_gm)
    net_margin_pct = safe_pct(info.get("profitMargins"))

    # Health
    debt_equity_raw = safe_float(info.get("debtToEquity"))
    # yfinance returns debtToEquity already as percentage (e.g. 152 = 1.52x)
    debt_equity = round(debt_equity_raw / 100, 2) if debt_equity_raw is not None else None
    current_ratio = safe_float(info.get("currentRatio"))

    # Growth — YoY revenue
    revenue_growth_yoy_pct = None
    try:
        if financials is not None and "Total Revenue" in financials.index and len(financials.columns) >= 2:
            rev_current = safe_float(financials.loc["Total Revenue"].iloc[0])
            rev_prev = safe_float(financials.loc["Total Revenue"].iloc[1])
            if rev_current is not None and rev_prev is not None and rev_prev != 0:
                revenue_growth_yoy_pct = round((rev_current - rev_prev) / abs(rev_prev) * 100, 2)
    except Exception:
        pass

    return {
        "pe_ratio": round(pe_ratio, 2) if pe_ratio is not None else None,
        "pb_ratio": round(pb_ratio, 2) if pb_ratio is not None else None,
        "ev_ebitda": round(ev_ebitda, 2) if ev_ebitda is not None else None,
        "roe_pct": roe_pct,
        "gross_margin_pct": gross_margin_pct,
        "net_margin_pct": net_margin_pct,
        "debt_equity": debt_equity,
        "current_ratio": round(current_ratio, 2) if current_ratio is not None else None,
        "revenue_growth_yoy_pct": revenue_growth_yoy_pct,
    }


def get_financials_summary(info: dict) -> dict:
    """Extract key financial summary from info dict."""
    return {
        "revenue_ttm": safe_float(info.get("totalRevenue")),
        "net_income_ttm": safe_float(info.get("netIncomeToCommon")),
        "total_debt": safe_float(info.get("totalDebt")),
        "total_cash": safe_float(info.get("totalCash")),
    }


def get_earnings_history(ticker: yf.Ticker) -> list | None:
    """Extract last 4 quarters earnings surprises."""
    try:
        hist = ticker.earnings_history
        if hist is None or (isinstance(hist, pd.DataFrame) and hist.empty):
            return None

        records = []
        df = hist.head(4) if isinstance(hist, pd.DataFrame) else hist[:4]

        if isinstance(df, pd.DataFrame):
            for idx, row in df.iterrows():
                estimate = safe_float(row.get("epsEstimate"))
                actual = safe_float(row.get("epsActual"))
                surprise = safe_float(row.get("surprisePercent"))

                # Format quarter from index date (BUG-1 fix)
                quarter = ""
                try:
                    if hasattr(idx, "quarter") and hasattr(idx, "year"):
                        quarter = f"Q{idx.quarter} {idx.year}"
                    elif hasattr(idx, "strftime"):
                        quarter = idx.strftime("%b %Y")
                    else:
                        quarter = str(idx) if idx else ""
                except Exception:
                    quarter = str(row.get("quarter", ""))

                if actual is not None:
                    # surprisePercent from yfinance is decimal (0.02 = 2%)
                    surprise_pct = round(surprise * 100, 2) if surprise is not None else None
                    records.append({
                        "quarter": quarter,
                        "estimate": estimate,
                        "actual": actual,
                        "surprise_pct": surprise_pct,
                    })
        return records if records else None
    except Exception:
        return None


def fetch_peer_metrics(peers: list[str], target_ticker: str) -> dict:
    """Fetch metrics for peer tickers and compute sector median."""
    comparison = {}
    all_metrics = {key: [] for key in [
        "pe_ratio", "pb_ratio", "ev_ebitda", "roe_pct",
        "gross_margin_pct", "net_margin_pct", "debt_equity",
        "current_ratio", "revenue_growth_yoy_pct",
    ]}

    for symbol in peers:
        if symbol.upper() == target_ticker.upper():
            continue
        try:
            peer = yf.Ticker(symbol)
            peer_info = peer.info
            if not peer_info or peer_info.get("regularMarketPrice") is None:
                continue

            peer_financials = None
            try:
                peer_financials = peer.financials
            except Exception:
                pass

            metrics = calculate_metrics(peer_info, peer_financials)
            comparison[symbol] = metrics

            # Collect for median calculation
            for key, val in metrics.items():
                if val is not None:
                    all_metrics[key].append(val)
        except Exception:
            continue

    if not comparison:
        return None

    # Calculate sector median
    import statistics
    sector_median = {}
    for key, values in all_metrics.items():
        if values:
            sector_median[key] = round(statistics.median(values), 2)
        else:
            sector_median[key] = None

    return {
        "tickers": list(comparison.keys()),
        "comparison": comparison,
        "sector_median": sector_median,
    }


def main():
    parser = argparse.ArgumentParser(description="Fetch stock fundamentals and calculate key metrics")
    parser.add_argument("ticker", type=str, help="Stock ticker symbol (e.g. AAPL)")
    parser.add_argument("--no-peers", action="store_true", help="Skip peer comparison")
    args = parser.parse_args()

    ticker_symbol = args.ticker.upper()
    print(f"Fetching fundamentals for {ticker_symbol}...")

    # Fetch main ticker
    ticker = fetch_ticker_with_retry(ticker_symbol)
    info = ticker.info

    # Fetch financials
    financials = None
    try:
        financials = ticker.financials
    except Exception:
        print("Warning: Could not fetch annual financials")

    # Calculate metrics
    metrics = calculate_metrics(info, financials)
    financials_summary = get_financials_summary(info)
    earnings = get_earnings_history(ticker)

    # Peer comparison
    peers_data = None
    sector = get_sector(info)
    if not args.no_peers and sector and sector in SECTOR_PEERS:
        print(f"Fetching peer comparison for sector: {sector}...")
        peer_list = [p for p in SECTOR_PEERS[sector] if p != ticker_symbol][:4]
        peers_data = fetch_peer_metrics(peer_list, ticker_symbol)

    # Build output
    result = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "ticker": ticker_symbol,
        "company_name": info.get("longName") or info.get("shortName") or ticker_symbol,
        "sector": sector,
        "industry": info.get("industry"),
        "market_cap": safe_float(info.get("marketCap")),
        "price": safe_float(info.get("regularMarketPrice") or info.get("currentPrice")),
        "metrics": metrics,
        "financials_summary": financials_summary,
        "earnings_history": earnings,
        "peers": peers_data,
    }

    # Write output
    output_dir = Path(__file__).parent / "output"
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / f"stock_fundamental_{ticker_symbol}.json"

    with open(output_path, "w") as f:
        json.dump(result, f, indent=2, default=str)

    print(f"Output saved to {output_path}")
    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
