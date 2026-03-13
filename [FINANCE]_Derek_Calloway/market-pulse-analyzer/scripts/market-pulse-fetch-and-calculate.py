#!/usr/bin/env python3
"""
Market Pulse Analyzer — Fetch & Calculate
Fetches market data via yfinance, calculates technical indicators,
and outputs a structured JSON snapshot.

Usage:
    python3 market-pulse-fetch-and-calculate.py [--add AAPL NVDA] [--period 6mo]
"""

import argparse
import json
import os
import sys
import time
import traceback
from datetime import datetime

import pandas as pd
import yfinance as yf


# ── Default Watchlist ────────────────────────────────────────────────
DEFAULT_WATCHLIST = {
    "indices": {"^GSPC": "S&P 500", "^IXIC": "Nasdaq", "^DJI": "Dow Jones"},
    "commodities": {"GC=F": "Gold", "SI=F": "Silver", "CL=F": "Crude Oil"},
    "forex": {"EURUSD=X": "EUR/USD", "GBPUSD=X": "GBP/USD", "USDJPY=X": "USD/JPY"},
}

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "market_pulse_data.json")


# ── Argument Parsing ─────────────────────────────────────────────────
def parse_args():
    parser = argparse.ArgumentParser(description="Market Pulse — fetch & calculate")
    parser.add_argument("--add", nargs="+", default=[], help="Extra tickers to include")
    parser.add_argument("--period", default="6mo", help="yfinance period (default: 6mo)")
    return parser.parse_args()


# ── Build Ticker Map ─────────────────────────────────────────────────
def build_ticker_map(extra_tickers):
    """Return {ticker: (name, group)} merging defaults + extras."""
    ticker_map = {}
    for group, tickers in DEFAULT_WATCHLIST.items():
        for sym, name in tickers.items():
            ticker_map[sym] = (name, group)
    for sym in extra_tickers:
        sym = sym.upper()
        if sym not in ticker_map:
            ticker_map[sym] = (sym, "custom")
    return ticker_map


# ── Fetch Data ───────────────────────────────────────────────────────
def fetch_data(tickers, period, max_retries=2):
    """Batch-download OHLCV via yfinance. Returns raw DataFrame."""
    for attempt in range(max_retries):
        try:
            # Suppress noisy yfinance stderr (e.g. 404s for invalid tickers)
            old_stderr = sys.stderr
            sys.stderr = open(os.devnull, "w")
            try:
                data = yf.download(
                    tickers=list(tickers),
                    period=period,
                    group_by="ticker",
                    progress=False,
                    threads=True,
                )
            finally:
                sys.stderr.close()
                sys.stderr = old_stderr
            if data.empty:
                raise ValueError("yfinance returned empty DataFrame")
            return data
        except Exception as e:
            print(f"[WARN] Fetch attempt {attempt + 1} failed: {e}")
            if attempt < max_retries - 1:
                time.sleep(2)
    return None


# ── RSI (Wilder's Smoothing) ─────────────────────────────────────────
def _calc_rsi(close, length=14):
    """Calculate RSI using Wilder's exponential moving average."""
    if len(close) < length + 1:
        return None
    delta = close.diff()
    gain = delta.clip(lower=0)
    loss = (-delta.clip(upper=0))
    avg_gain = gain.ewm(alpha=1 / length, min_periods=length, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1 / length, min_periods=length, adjust=False).mean()
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    last = rsi.iloc[-1]
    return round(float(last), 1) if pd.notna(last) else None


# ── Calculate Indicators for One Ticker ──────────────────────────────
def calc_indicators(close_series, volume_series):
    """Return dict of indicators or None if insufficient data."""
    if close_series.dropna().shape[0] < 20:
        return None

    close = close_series.dropna()
    price = float(close.iloc[-1])

    # Daily change
    daily_change = 0.0
    if len(close) >= 2:
        prev = float(close.iloc[-2])
        daily_change = (price - prev) / prev * 100 if prev != 0 else 0.0

    # Weekly change (5 trading days)
    weekly_change = 0.0
    if len(close) >= 6:
        ref = float(close.iloc[-6])
        weekly_change = (price - ref) / ref * 100 if ref != 0 else 0.0

    # Moving averages
    ma_20 = float(close.rolling(20).mean().iloc[-1])
    ma_50 = float(close.rolling(50).mean().iloc[-1]) if len(close) >= 50 else None

    # RSI 14 (Wilder's smoothing — manual implementation)
    rsi_14 = _calc_rsi(close, length=14)

    # Volume
    vol = volume_series.dropna()
    volume = int(vol.iloc[-1]) if not vol.empty else 0

    # Signal
    if ma_50 is not None:
        signal = "bullish (MA20 > MA50)" if ma_20 > ma_50 else "bearish (MA20 < MA50)"
    else:
        signal = "neutral (insufficient data for MA50)"

    return {
        "price": round(price, 2),
        "daily_change_pct": round(daily_change, 2),
        "weekly_change_pct": round(weekly_change, 2),
        "ma_20": round(ma_20, 2),
        "ma_50": round(ma_50, 2) if ma_50 is not None else None,
        "rsi_14": round(rsi_14, 1) if rsi_14 is not None else None,
        "volume": volume,
        "signal": signal,
    }


# ── Extract Ticker Series ───────────────────────────────────────────
def extract_series(data, ticker, column):
    """Safely extract a column for a ticker from multi-level or single-level DF."""
    try:
        if isinstance(data.columns, pd.MultiIndex):
            return data[(ticker, column)]
        else:
            # Single ticker fallback
            return data[column]
    except KeyError:
        return pd.Series(dtype=float)


# ── Build Summary ────────────────────────────────────────────────────
def build_summary(assets, ticker_map):
    """Compute risk_sentiment, strongest, weakest."""
    if not assets:
        return {"risk_sentiment": "unknown", "strongest": None, "weakest": None}

    # Find strongest / weakest by daily change
    sorted_assets = sorted(assets.items(), key=lambda x: x[1]["daily_change_pct"])
    weakest_ticker = sorted_assets[0][0]
    strongest_ticker = sorted_assets[-1][0]

    strongest = {
        "ticker": strongest_ticker,
        "name": assets[strongest_ticker]["name"],
        "change": assets[strongest_ticker]["daily_change_pct"],
    }
    weakest = {
        "ticker": weakest_ticker,
        "name": assets[weakest_ticker]["name"],
        "change": assets[weakest_ticker]["daily_change_pct"],
    }

    # Risk sentiment: simple heuristic
    indices_avg = _group_avg(assets, "indices")
    gold_change = assets.get("GC=F", {}).get("daily_change_pct", 0)

    if indices_avg > 0 and gold_change < 0:
        sentiment = "risk-on"
    elif indices_avg < 0 and gold_change > 0:
        sentiment = "risk-off"
    else:
        sentiment = "mixed"

    return {
        "risk_sentiment": sentiment,
        "strongest": strongest,
        "weakest": weakest,
    }


def _group_avg(assets, group):
    vals = [a["daily_change_pct"] for a in assets.values() if a["group"] == group]
    return sum(vals) / len(vals) if vals else 0


# ── Main ─────────────────────────────────────────────────────────────
def main():
    try:
        args = parse_args()
        ticker_map = build_ticker_map(args.add)
        all_tickers = list(ticker_map.keys())

        print(f"[INFO] Fetching {len(all_tickers)} tickers, period={args.period}")
        data = fetch_data(all_tickers, args.period)

        if data is None:
            print("[ERROR] All fetch attempts failed. Exiting.")
            sys.exit(1)

        assets = {}
        for ticker, (name, group) in ticker_map.items():
            close = extract_series(data, ticker, "Close")
            volume = extract_series(data, ticker, "Volume")

            if close.dropna().empty:
                print(f"[WARN] Ticker {ticker} not found, skipping")
                continue

            indicators = calc_indicators(close, volume)
            if indicators is None:
                print(f"[WARN] Ticker {ticker} has insufficient data, skipping")
                continue

            assets[ticker] = {"name": name, "group": group, **indicators}

        if not assets:
            print("[ERROR] No valid data for any ticker. Exiting.")
            sys.exit(1)

        result = {
            "generated_at": datetime.now().isoformat(timespec="seconds"),
            "period": args.period,
            "assets": assets,
            "summary": build_summary(assets, ticker_map),
        }

        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(OUTPUT_FILE, "w") as f:
            json.dump(result, f, indent=2)

        print(f"[OK] Output → {OUTPUT_FILE}")
        print(f"[OK] {len(assets)} assets | Sentiment: {result['summary']['risk_sentiment']}")

    except Exception as e:
        traceback.print_exc()
        print(f"[ERROR] Unexpected: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
