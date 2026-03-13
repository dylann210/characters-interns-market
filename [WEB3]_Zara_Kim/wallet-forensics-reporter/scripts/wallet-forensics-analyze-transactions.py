#!/usr/bin/env python3
"""Analyze raw wallet data for forensic insights: fund flow, counterparties, red flags."""
import argparse
import json
import math
import os
import sys
from datetime import datetime, timezone

# Known protocol addresses for labeling
KNOWN_ADDRESSES = {
    "0x7a250d5630b4cf539739df2c5dacb4c659f2488d": "Uniswap V2 Router",
    "0xe592427a0aece92de3edee1f18e0157c05861564": "Uniswap V3 Router",
    "0x7d2768de32b0b80b7a3454c06bdac94a69ddc7a9": "Aave V2",
    "0x3d9819210a31b4961b30ef54be2aed79b9c9cd3b": "Compound",
    "0x1111111254fb6c44bac0bed2854e76f90643097d": "1inch Router",
}

# Tornado Cash contracts for mixer detection
TORNADO_CASH_ADDRS = {
    "0x910cbd523d972eb0a6f4cae4618ad62622b39dbf",
    "0x47ce0c6ed5b0ce3d3a51fdb1c52dc66a7c3c2936",
}


def load_raw_data(filepath):
    """Load raw JSON data from fetch step."""
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: File not found: {filepath}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in {filepath}", file=sys.stderr)
        sys.exit(1)


def compute_wallet_age(txlist):
    """Compute wallet age from first transaction to now."""
    if not txlist:
        return {"days": 0, "first_tx_date": None, "months": 0}

    try:
        first_ts = int(txlist[0].get("timeStamp", 0))
    except (ValueError, TypeError):
        return {"days": 0, "first_tx_date": None, "months": 0}

    first_dt = datetime.fromtimestamp(first_ts, tz=timezone.utc)
    now = datetime.now(timezone.utc)
    age_days = (now - first_dt).days

    return {
        "days": age_days,
        "first_tx_date": first_dt.strftime("%Y-%m-%d"),
        "months": max(1, round(age_days / 30)) if age_days >= 15 else 1,
    }


def compute_fund_flow(txlist, internal_txs, address):
    """Compute total ETH in/out and counterparty volumes."""
    eth_in = 0
    eth_out = 0
    counterparties = {}

    for tx in txlist + internal_txs:
        try:
            value_wei = int(tx.get("value", 0))
        except (ValueError, TypeError):
            continue
        value_eth = value_wei / 1e18
        if value_eth == 0:
            continue

        tx_from = tx.get("from", "").lower()
        tx_to = tx.get("to", "").lower()

        if tx_to == address:
            eth_in += value_eth
            peer = tx_from
        elif tx_from == address:
            eth_out += value_eth
            peer = tx_to
        else:
            continue

        if peer not in counterparties:
            counterparties[peer] = {"eth_in": 0, "eth_out": 0, "tx_count": 0}
        if tx_to == address:
            counterparties[peer]["eth_in"] += value_eth
        else:
            counterparties[peer]["eth_out"] += value_eth
        counterparties[peer]["tx_count"] += 1

    # Top 10 by total volume
    sorted_peers = sorted(
        counterparties.items(),
        key=lambda x: x[1]["eth_in"] + x[1]["eth_out"],
        reverse=True,
    )[:10]

    top_counterparties = []
    for addr, stats in sorted_peers:
        label = KNOWN_ADDRESSES.get(addr, "Unknown")
        if addr in TORNADO_CASH_ADDRS:
            label = "Tornado Cash"
        top_counterparties.append({
            "address": addr,
            "label": label,
            "eth_in": round(stats["eth_in"], 6),
            "eth_out": round(stats["eth_out"], 6),
            "total_volume": round(stats["eth_in"] + stats["eth_out"], 6),
            "tx_count": stats["tx_count"],
        })

    return {
        "total_eth_in": round(eth_in, 6),
        "total_eth_out": round(eth_out, 6),
        "net_position": round(eth_in - eth_out, 6),
        "top_counterparties": top_counterparties,
    }


def compute_token_profile(token_txs, address):
    """Compute token holdings and diversity score."""
    token_balances = {}

    for tx in token_txs:
        contract = tx.get("contractAddress", "").lower()
        name = tx.get("tokenName", "Unknown")
        symbol = tx.get("tokenSymbol", "???")
        try:
            decimals = int(tx.get("tokenDecimal", 18))
            raw_value = int(tx.get("value", 0))
        except (ValueError, TypeError):
            continue
        value = raw_value / (10 ** decimals) if decimals > 0 else raw_value

        if contract not in token_balances:
            token_balances[contract] = {
                "name": name, "symbol": symbol,
                "contract": contract, "balance": 0,
            }

        tx_to = tx.get("to", "").lower()
        if tx_to == address:
            token_balances[contract]["balance"] += value
        else:
            token_balances[contract]["balance"] -= value

    # Filter tokens with positive balance
    held = [t for t in token_balances.values() if t["balance"] > 0]
    for t in held:
        t["balance"] = round(t["balance"], 6)

    unique_count = len(held)
    diversity_score = min(unique_count / 20, 1.0) * 100

    return {
        "unique_tokens": unique_count,
        "diversity_score": round(diversity_score, 1),
        "holdings": sorted(held, key=lambda x: x["balance"], reverse=True),
    }


def compute_monthly_activity(txlist):
    """Group transactions by month for timeline chart."""
    months = {}
    for tx in txlist:
        try:
            ts = int(tx.get("timeStamp", 0))
        except (ValueError, TypeError):
            continue
        dt = datetime.fromtimestamp(ts, tz=timezone.utc)
        key = dt.strftime("%Y-%m")
        months[key] = months.get(key, 0) + 1

    return [{"month": k, "tx_count": v} for k, v in sorted(months.items())]


def scan_red_flags(txlist, token_txs, address, wallet_age, balance_eth, fund_flow):
    """Scan for critical and warning red flags."""
    flags = []

    # --- CRITICAL FLAGS (-25 each) ---

    # Tornado Cash usage
    all_txs = txlist + token_txs
    tc_count = 0
    for tx in all_txs:
        tx_from = tx.get("from", "").lower()
        tx_to = tx.get("to", "").lower()
        if tx_from in TORNADO_CASH_ADDRS or tx_to in TORNADO_CASH_ADDRS:
            tc_count += 1
    if tc_count > 0:
        flags.append({
            "severity": "critical", "penalty": 25,
            "flag": f"Tornado Cash interaction detected ({tc_count} txs)",
        })

    # Wash trading: A→B→A within 24h with similar value
    wash_count = 0
    for i, tx1 in enumerate(txlist):
        if tx1.get("from", "").lower() != address:
            continue
        try:
            ts1 = int(tx1.get("timeStamp", 0))
            val1 = int(tx1.get("value", 0))
        except (ValueError, TypeError):
            continue
        if val1 == 0:
            continue
        target = tx1.get("to", "").lower()
        for tx2 in txlist[i + 1:]:
            try:
                ts2 = int(tx2.get("timeStamp", 0))
                val2 = int(tx2.get("value", 0))
            except (ValueError, TypeError):
                continue
            if ts2 - ts1 > 86400:
                break
            if (tx2.get("from", "").lower() == target
                    and tx2.get("to", "").lower() == address
                    and val2 > 0
                    and abs(val1 - val2) / max(val1, 1) < 0.1):
                wash_count += 1
                break
    if wash_count > 0:
        flags.append({
            "severity": "critical", "penalty": 25,
            "flag": f"Wash trading pattern detected ({wash_count} loops)",
        })

    # --- WARNING FLAGS (-10 each) ---

    # Fresh wallet + large funds
    if wallet_age["days"] < 7 and balance_eth > 10:
        flags.append({
            "severity": "warning", "penalty": 10,
            "flag": f"Fresh wallet with large balance ({wallet_age['days']} days, {balance_eth:.1f} ETH)",
        })

    # High outflow ratio
    if fund_flow["total_eth_in"] > 0:
        outflow_ratio = fund_flow["total_eth_out"] / fund_flow["total_eth_in"]
        if outflow_ratio > 0.95:
            flags.append({
                "severity": "warning", "penalty": 10,
                "flag": f"High outflow ratio ({outflow_ratio:.1%} of ETH sent out)",
            })

    # Single counterparty dominance
    if fund_flow["top_counterparties"]:
        total_vol = sum(c["total_volume"] for c in fund_flow["top_counterparties"])
        if total_vol > 0:
            top_vol = fund_flow["top_counterparties"][0]["total_volume"]
            if top_vol / total_vol > 0.7:
                flags.append({
                    "severity": "warning", "penalty": 10,
                    "flag": f"Single counterparty dominance (>{70}% volume)",
                })

    # Rapid address cycling: > 5 unique recipients within 1 hour
    outgoing = [tx for tx in txlist if tx.get("from", "").lower() == address]
    for i, tx in enumerate(outgoing):
        try:
            ts_start = int(tx.get("timeStamp", 0))
        except (ValueError, TypeError):
            continue
        recipients = set()
        for tx2 in outgoing[i:]:
            try:
                ts2 = int(tx2.get("timeStamp", 0))
            except (ValueError, TypeError):
                continue
            if ts2 - ts_start > 3600:
                break
            recipients.add(tx2.get("to", "").lower())
        if len(recipients) > 5:
            flags.append({
                "severity": "warning", "penalty": 10,
                "flag": "Rapid address cycling (>5 recipients within 1 hour)",
            })
            break

    return flags


def compute_risk_score(flags, wallet_age, tx_count):
    """Compute risk score 0-100 and confidence notes."""
    # Empty wallet — no data to assess
    if tx_count == 0 and wallet_age["days"] == 0:
        return {
            "score": "N/A", "tier": "Insufficient Data", "color": "#888899",
            "notes": ["No transaction history available"],
            "critical_count": 0, "warning_count": 0,
        }

    score = 100
    for f in flags:
        score -= f["penalty"]
    score = max(0, score)

    # Risk tier
    if score >= 70:
        tier = "Low Risk"
        color = "#00ff41"
    elif score >= 40:
        tier = "Medium Risk"
        color = "#ffaa00"
    else:
        tier = "High Risk"
        color = "#ff4444"

    notes = []
    if wallet_age["days"] < 30:
        notes.append("Insufficient history")
    if tx_count < 10:
        notes.append("Limited data")

    return {
        "score": score, "tier": tier, "color": color,
        "notes": notes,
        "critical_count": sum(1 for f in flags if f["severity"] == "critical"),
        "warning_count": sum(1 for f in flags if f["severity"] == "warning"),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Analyze raw wallet data for forensic insights."
    )
    parser.add_argument("input", help="Path to raw JSON from fetch step")
    parser.add_argument("--output", default="output/", help="Output directory")
    args = parser.parse_args()

    raw = load_raw_data(args.input)
    address = raw["address"].lower()
    balance_eth = raw.get("balance_eth", 0)
    txlist = raw.get("normal_transactions", [])
    token_txs = raw.get("token_transfers", [])
    internal_txs = raw.get("internal_transactions", [])
    addr_short = address[:8]

    print(f"Analyzing wallet {address}...")

    # Core metrics
    wallet_age = compute_wallet_age(txlist)
    tx_count = len(txlist)
    activity_freq = round(tx_count / max(wallet_age["months"], 1), 1)

    # Fund flow & counterparties
    fund_flow = compute_fund_flow(txlist, internal_txs, address)

    # Token profile
    token_profile = compute_token_profile(token_txs, address)

    # Monthly activity timeline
    monthly_activity = compute_monthly_activity(txlist)

    # Red flag scan
    flags = scan_red_flags(txlist, token_txs, address, wallet_age, balance_eth, fund_flow)

    # Risk score
    risk = compute_risk_score(flags, wallet_age, tx_count)

    # Build analysis result
    analysis = {
        "address": address,
        "balance_eth": balance_eth,
        "wallet_age": wallet_age,
        "tx_count": tx_count,
        "activity_frequency_per_month": activity_freq,
        "fund_flow": fund_flow,
        "token_profile": token_profile,
        "monthly_activity": monthly_activity,
        "red_flags": flags,
        "risk_score": risk,
        "analyzed_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }

    # Save output
    os.makedirs(args.output, exist_ok=True)
    output_path = os.path.join(args.output, f"wallet_{addr_short}_analysis.json")
    with open(output_path, "w") as f:
        json.dump(analysis, f, indent=2)

    # Print summary
    print(f"\nAnalysis Summary:")
    print(f"  Wallet age: {wallet_age['days']} days (since {wallet_age['first_tx_date']})")
    print(f"  Total txs: {tx_count} ({activity_freq}/month)")
    print(f"  ETH in: {fund_flow['total_eth_in']:.4f} | out: {fund_flow['total_eth_out']:.4f}")
    print(f"  Tokens held: {token_profile['unique_tokens']} (diversity: {token_profile['diversity_score']})")
    print(f"  Red flags: {risk['critical_count']} critical, {risk['warning_count']} warning")
    print(f"  Risk score: {risk['score']}/100 — {risk['tier']}")
    if risk["notes"]:
        print(f"  Notes: {', '.join(risk['notes'])}")
    print(f"  Saved: {output_path}")


if __name__ == "__main__":
    main()
