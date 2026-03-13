# Example: Quick Scan — Ethereum Market Overview

## User Input

```
Quick scan ETH
```

## Agent Process

**Mode detected:** QUICK SCAN (trigger: "quick scan")

**Step 1:** Resolve coin ID via CoinGecko search API.
```
Resolved coin ID: ethereum
```

**Step 2:** Run CoinGecko market data script.
```bash
python3 scripts/crypto-project-fetch-coingecko-market-data.py "ethereum" --output output/
```

**Step 3:** Script fetches market data + ticker data, saves to `output/coingecko_ethereum.json`.

### Raw JSON Output (key fields)

```json
{
  "coin_id": "ethereum",
  "name": "Ethereum",
  "symbol": "ETH",
  "market_cap_rank": 2,
  "current_price_usd": 3487.52,
  "market_cap_usd": 419800000000,
  "total_volume_usd": 14920000000,
  "ath_usd": 4878.26,
  "atl_usd": 0.432979,
  "price_change_24h_pct": 1.83,
  "price_change_7d_pct": 4.21,
  "price_change_30d_pct": -2.67,
  "exchange_count": 87,
  "top_exchanges": [
    {"name": "Binance", "volume": 3210000},
    {"name": "Coinbase Exchange", "volume": 1890000},
    {"name": "Bybit", "volume": 1450000}
  ]
}
```

## Agent Output

---

## Ethereum (ETH) — Quick Scan

| Metric | Value |
|--------|-------|
| Price | $3,487.52 |
| Market Cap | $419.80B (Rank #2) |
| 24h Volume | $14.92B |
| 24h Change | +1.83% |
| 7d Change | +4.21% |
| 30d Change | -2.67% |
| ATH | $4,878.26 |
| Exchanges | 87 |

**Quick Take:** ETH holds the #2 position with strong liquidity — volume/MC ratio at 3.6% indicates healthy trading activity. Short-term momentum positive (7d +4.21%) despite mild 30d pullback. Listed on 87 exchanges, providing deep liquidity across markets. Currently trading 28.5% below ATH.

---

*Data source: CoinGecko | Fetched: 2026-03-12T08:15:42Z*
