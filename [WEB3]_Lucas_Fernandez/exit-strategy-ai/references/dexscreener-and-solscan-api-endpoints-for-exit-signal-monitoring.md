# DexScreener & Solscan API — Endpoints for Exit Signal Monitoring

## DexScreener API (price, volume, liquidity)

**No API key required. Rate limit: ~300 req/min.**

### Fetch token pairs
```
GET https://api.dexscreener.com/latest/dex/tokens/{mint}
```

Response fields used for exit scoring:

| Field | Used For |
|-------|---------|
| `priceUsd` | Current price reference |
| `priceChange.h1` / `h6` / `h24` | Short/mid momentum |
| `volume.h1` / `h6` / `h24` | Volume momentum scoring |
| `liquidity.usd` | Liquidity depth scoring |
| `txns.h1.buys` / `txns.h1.sells` | Buy/sell ratio |
| `fdv` | Fully diluted valuation context |

### Example response shape
```json
{
  "pairs": [{
    "priceUsd": "0.00042",
    "priceChange": { "h1": -5.2, "h6": -12.1, "h24": 8.3 },
    "volume": { "h1": 45000, "h6": 180000, "h24": 620000 },
    "liquidity": { "usd": 85000, "base": 12000000, "quote": 42500 },
    "txns": { "h1": { "buys": 45, "sells": 120 } },
    "fdv": 420000
  }]
}
```

---

## Solscan Public API (holder distribution)

**No API key for basic endpoints. Rate limit: ~10 req/min.**

### Fetch top holders
```
GET https://public-api.solscan.io/v2/token/holders?tokenAddress={mint}&limit=20
```

Response fields used:

| Field | Used For |
|-------|---------|
| `address` | Wallet identity (cross-ref known dev/whale wallets) |
| `amount` | Token amount held |
| `decimals` | For normalizing amount |
| `owner` | Program owner (detect LP vs wallet) |

### Fetch token metadata (total supply)
```
GET https://public-api.solscan.io/v2/token/meta?tokenAddress={mint}
```

Fields used: `supply`, `decimals`

---

## Data Pipeline per Position Check

```
1. DexScreener call  → price, volume, liquidity, buy/sell ratio  (1 call)
2. Solscan holders   → top 20 holders + amounts                  (1 call)
3. Solscan meta      → total supply for concentration calc        (1 call)
─────────────────────────────────────────────────────────────────
Total: 3 API calls per position check
```

### Concentration calculation
```python
top10_total = sum(holder["amount"] for holder in holders[:10])
total_supply = token_meta["supply"]
top10_pct = top10_total / total_supply * 100
# >40% concentration = warning, >60% = danger
```

### Change detection (requires cached previous state)
```python
prev = load_cache(mint)  # last check snapshot
delta_liquidity = (current_liq - prev_liq) / prev_liq  # % change
delta_holders = current_holder_count - prev_holder_count
whale_delta = {addr: current_amt - prev.get(addr, 0) for addr in top10}
```

---

## Helius API (optional — richer on-chain events)

For liquidity removal events and dev wallet tracking, Helius provides enhanced data.

**Requires API key: https://dev.helius.xyz (free tier: 100k credits/month)**

```
GET https://api.helius.xyz/v0/addresses/{wallet}/transactions?api-key={key}&type=SWAP
```

Use case: detect if deployer wallet is executing swaps (selling).

---

## Rate Limit Strategy

| Scenario | Calls/check | Max positions @ 10 req/min |
|---------|------------|---------------------------|
| Solscan only | 2/position | 5 positions |
| DexScreener + Solscan | 3/position | 3 positions |
| With Helius | 4/position | 2 positions |

**Recommended:** Cache results 15 min. Stagger checks across positions.
