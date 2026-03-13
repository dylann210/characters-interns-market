# DeFi Llama API — Endpoints & Data Mapping

Base URL: `https://api.llama.fi`
Auth: None (public API)
Rate limit: ~30 req/min (undocumented, 4 calls/report = safe)
Format: JSON, GET only

---

## Endpoint 1: `/v2/chains`

**Purpose:** Fetch TVL for all tracked chains — used to rank target chain globally.

**Request:**
```
GET https://api.llama.fi/v2/chains
```

**Response structure (array of objects):**
```json
[
  {
    "gecko_id": "ethereum",
    "tvl": 58234567890.12,
    "tokenSymbol": "ETH",
    "cmcId": "1027",
    "name": "Ethereum",
    "chainId": 1
  },
  ...
]
```

**Key fields:**
- `name` — canonical chain name used in other endpoints (case-sensitive)
- `tvl` — current TVL in USD
- Array is NOT pre-sorted; sort client-side by `tvl` descending to get rank

**Chain name validation:**
```python
# Normalize: strip whitespace, title-case
# Match against `name` field in response
# Fuzzy fallback: check if input is substring of any name (case-insensitive)
# Common aliases mapping:
CHAIN_ALIASES = {
    "eth": "Ethereum",
    "arb": "Arbitrum",
    "op": "Optimism",
    "matic": "Polygon",
    "bnb": "BSC",
    "avax": "Avalanche",
    "sol": "Solana",
}
```

---

## Endpoint 2: `/protocols`

**Purpose:** Fetch all protocols with TVL — filter client-side by chain to get top protocols on target chain.

**Request:**
```
GET https://api.llama.fi/protocols
```

**Response structure (array of objects):**
```json
[
  {
    "id": "1",
    "name": "Lido",
    "symbol": "LDO",
    "category": "Liquid Staking",
    "tvl": 23456789012.34,
    "chainTvls": {
      "Ethereum": 20000000000,
      "Arbitrum": 1500000000
    },
    "chains": ["Ethereum", "Arbitrum", "Optimism"]
  },
  ...
]
```

**Key fields:**
- `name` — protocol display name
- `category` — protocol type: `DEX`, `Lending`, `Bridge`, `Yield`, `Liquid Staking`, `CDP`, etc.
- `chainTvls` — TVL breakdown per chain (key = chain name from `/v2/chains`)
- `tvl` — total cross-chain TVL (not filtered — use `chainTvls[chain]` for chain-specific)

**Filtering logic:**
```python
# Filter protocols that have target chain in chainTvls
chain_protocols = [
    p for p in protocols
    if chain_name in (p.get("chainTvls") or {})
]
# Sort by chainTvls[chain_name] descending
chain_protocols.sort(key=lambda p: p["chainTvls"][chain_name], reverse=True)
# Take top 10 for report (display top 5 prominently)
```

**Category grouping for report:**
```
DEX / Dexes → "DEX"
Lending / CDP → "Lending"
Bridge / Cross Chain → "Bridge"
Yield / Yield Aggregator → "Yield"
Liquid Staking / Restaking → "Staking"
All others → "Other"
```

---

## Endpoint 3: `/v2/historicalChainTvl/{chain}`

**Purpose:** TVL history for trend calculation and chart rendering.

**Request:**
```
GET https://api.llama.fi/v2/historicalChainTvl/{chain}
```
- `{chain}` = canonical name from `/v2/chains` (e.g., `Arbitrum`, `Ethereum`, `Base`)

**Response structure:**
```json
{
  "tvl": [
    { "date": 1704067200, "tvl": 8234567890.12 },
    { "date": 1704153600, "tvl": 8345678901.23 },
    ...
  ]
}
```

**Key fields:**
- `date` — Unix timestamp (seconds), daily granularity
- `tvl` — TVL at that date in USD

**Trend calculation:**
```python
import datetime

def calc_change_pct(history, days):
    """Returns % change over last N days. history = sorted list of {date, tvl}"""
    now_tvl = history[-1]["tvl"]
    cutoff = history[-1]["date"] - (days * 86400)
    past = next((h for h in reversed(history) if h["date"] <= cutoff), None)
    if not past or past["tvl"] == 0:
        return None
    return ((now_tvl - past["tvl"]) / past["tvl"]) * 100

change_7d = calc_change_pct(tvl_history, 7)
change_30d = calc_change_pct(tvl_history, 30)
```

**Chart data:** Use last 30 data points for SVG line chart in HTML report.

---

## Endpoint 4: `/overview/dexs/{chain}`

**Purpose:** DEX volume breakdown on target chain.

**Request:**
```
GET https://api.llama.fi/overview/dexs/{chain}?excludeTotalDataChartBreakdown=true&excludeTotalDataChart=true
```
- Query params reduce response size by excluding chart arrays

**Response structure:**
```json
{
  "totalDataChartBreakdown": [],
  "protocols": [
    {
      "name": "Uniswap",
      "disabled": false,
      "total24h": 234567890.12,
      "total7d": 1456789012.34,
      "dominance": 45.6
    },
    ...
  ],
  "total24h": 512345678.9,
  "total7d": 3234567890.12
}
```

**Key fields:**
- `protocols[].name` — DEX name
- `protocols[].total24h` — 24h volume USD (per-protocol)
- `protocols[].total7d` — 7d volume USD (per-protocol)
- `protocols[].dominance` — % share of chain's total DEX volume
- `total24h` — chain total DEX volume last 24h
- `total7d` — chain total DEX volume last 7d

**Error handling:** Some chains have no DEX data. Check if `protocols` array is empty or response returns 400. In that case, show "No DEX activity tracked" in report.

---

## Error Handling Summary

| Scenario | Detection | Action |
|----------|-----------|--------|
| Chain not found | `/v2/chains` name mismatch | Print suggestions, exit |
| API timeout | `urllib.error.URLError` | Print error, suggest retry |
| No DEX data | Empty `protocols` or HTTP 400 | Show "No DEX data" section |
| Protocol missing chainTvls | `KeyError` on `chainTvls` | Skip protocol, continue |
| Stale/missing TVL history | Empty array | Skip trend calc, show "N/A" |
