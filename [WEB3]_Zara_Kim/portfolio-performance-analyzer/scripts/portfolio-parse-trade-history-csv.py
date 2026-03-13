#!/usr/bin/env python3
"""Parse trade history CSV from Binance/OKX/Bybit → unified JSON schema."""

import argparse
import csv
import json
import os
import sys
from datetime import datetime


QUOTE_CURRENCIES = ["USDT", "USDC", "BTC", "ETH", "BNB", "BUSD"]


def split_pair(symbol):
    """Split 'BTCUSDT' → ('BTC', 'USDT'). OKX uses dash: 'BTC-USDT'."""
    if "-" in symbol:
        parts = symbol.split("-")
        return parts[0], parts[1]
    for quote in QUOTE_CURRENCIES:
        if symbol.endswith(quote):
            return symbol[: -len(quote)], quote
    return symbol, "UNKNOWN"


def detect_exchange(headers):
    """Auto-detect exchange from CSV header row keywords."""
    header_str = " ".join(headers).lower()
    if "date(utc)" in header_str and "executed" in header_str:
        return "binance"
    if "avg fill price" in header_str or "instrument" in header_str:
        return "okx"
    if "exec value" in header_str or "qty" in header_str:
        return "bybit"
    raise ValueError(
        f"Cannot auto-detect exchange from headers: {headers}. "
        "Use --exchange flag to specify manually."
    )


def parse_binance_row(row):
    """Normalize a Binance trade row to unified schema."""
    base, quote = split_pair(row["Pair"])
    # Executed column includes unit, e.g. "0.05 BTC"
    executed_parts = row["Executed"].split()
    quantity = float(executed_parts[0])
    # Fee column includes currency, e.g. "2.125 USDT"
    fee_parts = row["Fee"].split()
    fee = float(fee_parts[0])
    fee_currency = fee_parts[1] if len(fee_parts) > 1 else quote
    # Parse date: "2024-01-15 10:23:45"
    dt = datetime.strptime(row["Date(UTC)"], "%Y-%m-%d %H:%M:%S")
    return {
        "timestamp": dt.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "pair": f"{base}/{quote}",
        "side": row["Side"].lower(),
        "price": float(row["Price"]),
        "quantity": quantity,
        "fee": fee,
        "fee_currency": fee_currency,
    }


def parse_okx_row(row):
    """Normalize an OKX trade row to unified schema."""
    instrument = row.get("Instrument", row.get("Instrument ID", ""))
    base, quote = split_pair(instrument)
    # OKX time is ISO 8601, strip milliseconds
    time_str = row["Time"]
    if "." in time_str:
        time_str = time_str.split(".")[0] + "Z"
    elif not time_str.endswith("Z"):
        time_str += "Z"
    # Fee is negative on OKX
    fee = abs(float(row["Fee"]))
    fee_currency = row.get("Fee Currency", quote)
    return {
        "timestamp": time_str,
        "pair": f"{base}/{quote}",
        "side": row["Side"].lower(),
        "price": float(row["Avg Fill Price"]),
        "quantity": float(row["Filled"]),
        "fee": fee,
        "fee_currency": fee_currency,
    }


def parse_bybit_row(row):
    """Normalize a Bybit trade row to unified schema."""
    base, quote = split_pair(row["Symbol"])
    # Bybit time: "01/15/2024 10:23:45"
    dt = datetime.strptime(row["Time"], "%m/%d/%Y %H:%M:%S")
    return {
        "timestamp": dt.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "pair": f"{base}/{quote}",
        "side": row["Side"].lower(),
        "price": float(row["Price"]),
        "quantity": float(row["Qty"]),
        "fee": float(row["Fee"]),
        "fee_currency": quote,
    }


PARSERS = {
    "binance": parse_binance_row,
    "okx": parse_okx_row,
    "bybit": parse_bybit_row,
}


def read_csv_rows(csv_file):
    """Read CSV file, handle UTF-8 BOM encoding."""
    encodings = ["utf-8-sig", "utf-8", "latin-1"]
    for enc in encodings:
        try:
            with open(csv_file, "r", encoding=enc) as f:
                reader = csv.DictReader(f)
                headers = reader.fieldnames
                if not headers:
                    raise ValueError("CSV file has no header row")
                rows = list(reader)
                return headers, rows
        except UnicodeDecodeError:
            continue
    raise ValueError(f"Cannot decode CSV file with encodings: {encodings}")


def main():
    parser = argparse.ArgumentParser(
        description="Parse exchange trade history CSV → unified JSON"
    )
    parser.add_argument("csv_file", help="Path to trade history CSV")
    parser.add_argument(
        "--exchange",
        default="auto",
        choices=["auto", "binance", "okx", "bybit"],
        help="Exchange format (default: auto-detect)",
    )
    parser.add_argument(
        "--output", default="output/", help="Output directory"
    )
    args = parser.parse_args()

    # Validate input file
    if not os.path.isfile(args.csv_file):
        print(f"Error: File not found: {args.csv_file}", file=sys.stderr)
        sys.exit(1)

    # Read CSV
    try:
        headers, rows = read_csv_rows(args.csv_file)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if not rows:
        print("Error: CSV file is empty (no data rows)", file=sys.stderr)
        sys.exit(1)

    # Detect exchange
    exchange = args.exchange
    if exchange == "auto":
        try:
            exchange = detect_exchange(headers)
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)

    print(f"Detected exchange: {exchange}")
    print(f"Total rows: {len(rows)}")

    # Parse rows
    parse_fn = PARSERS[exchange]
    trades = []
    errors = 0
    for i, row in enumerate(rows, start=2):
        try:
            trade = parse_fn(row)
            trades.append(trade)
        except (KeyError, ValueError) as e:
            errors += 1
            print(f"Warning: Row {i} skipped — {e}", file=sys.stderr)

    if not trades:
        print("Error: No valid trades parsed", file=sys.stderr)
        sys.exit(1)

    # Sort by timestamp
    trades.sort(key=lambda t: t["timestamp"])

    # Write output
    os.makedirs(args.output, exist_ok=True)
    out_path = os.path.join(args.output, "trades_normalized.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "exchange": exchange,
                "total_trades": len(trades),
                "parse_errors": errors,
                "trades": trades,
            },
            f,
            indent=2,
        )

    print(f"Parsed {len(trades)} trades ({errors} errors)")
    print(f"Output: {out_path}")


if __name__ == "__main__":
    main()
