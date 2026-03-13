# Ecosystem Health Metrics & Scoring

Used by `analyze-ecosystem-metrics.py` to derive structured signals from raw DeFi Llama data.

---

## Core Metrics

### 1. TVL (Total Value Locked)

| Metric | Source | Formula |
|--------|--------|---------|
| TVL (current) | `/v2/chains` → `tvl` | Direct value |
| Global rank | `/v2/chains` array | Position after sort by TVL desc (1 = highest) |
| TVL change 7d % | `/v2/historicalChainTvl` | `(now - 7d_ago) / 7d_ago * 100` |
| TVL change 30d % | `/v2/historicalChainTvl` | `(now - 30d_ago) / 30d_ago * 100` |

**Display format:** `$12.3B`, `$890M`, `$45.2K` (auto-scale)

```python
def format_tvl(value):
    if value >= 1e9:
        return f"${value/1e9:.2f}B"
    elif value >= 1e6:
        return f"${value/1e6:.2f}M"
    elif value >= 1e3:
        return f"${value/1e3:.2f}K"
    return f"${value:.2f}"
```

---

### 2. Protocol Composition

| Metric | Source | Formula |
|--------|--------|---------|
| Protocol count | `/protocols` filtered | `len(chain_protocols)` |
| Top 5 protocols | `/protocols` filtered | Sort by chain TVL desc, take 5 |
| Dominance % (per protocol) | `/protocols` | `protocol_chain_tvl / chain_total_tvl * 100` |
| Top protocol dominance | Derived | `top_protocol_chain_tvl / chain_total_tvl * 100` |
| Category distribution | `/protocols` → `category` | Count protocols per normalized category |

**Category normalization mapping:**

```python
CATEGORY_MAP = {
    "Dexes": "DEX",
    "DEX": "DEX",
    "Lending": "Lending",
    "CDP": "Lending",
    "Bridge": "Bridge",
    "Cross Chain": "Bridge",
    "Yield": "Yield",
    "Yield Aggregator": "Yield",
    "Liquid Staking": "Staking",
    "Restaking": "Staking",
    "Derivatives": "Derivatives",
    "Options": "Derivatives",
    "Perpetuals": "Derivatives",
}
# Default unmapped categories → "Other"
```

---

### 3. DEX Activity

| Metric | Source | Formula |
|--------|--------|---------|
| DEX volume 24h | `/overview/dexs` → `total24h` | Direct |
| DEX volume 7d | `/overview/dexs` → `total7d` | Direct |
| Volume/TVL ratio | Derived | `dex_volume_24h / chain_tvl` |
| Top DEX by volume | `/overview/dexs` → `protocols` | Sort by `daily` desc |
| Top DEX dominance % | `/overview/dexs` → `protocols[0].dominance` | Direct |
| Active DEX count | `/overview/dexs` → `protocols` | `len([p for p in protocols if p.daily > 0])` |

---

## Health Indicators

Qualitative signals derived from metrics. Used in LLM summary prompt.

### TVL Trend

```
TVL 7d change → health signal:
  > +10%   → "Strong growth"
  +2% to +10% → "Moderate growth"
  -2% to +2%  → "Stable"
  -10% to -2% → "Moderate decline"
  < -10%  → "Significant decline — flag for investigation"
```

### Protocol Concentration Risk

```
Top protocol dominance % → concentration signal:
  > 50%  → "HIGH concentration risk — single protocol dominates"
  30–50% → "Moderate concentration — monitor for protocol risk"
  < 30%  → "Distributed — healthy diversification"
```

### DEX Activity Signal

```
Volume/TVL ratio (24h):
  > 0.15 → "High trading activity — deep liquidity utilization"
  0.05–0.15 → "Normal trading activity"
  0.01–0.05 → "Low trading activity"
  < 0.01 → "Very low DEX activity — possible low user engagement"
```

### Category Diversification

```
Count of represented categories (DEX, Lending, Bridge, Yield, Staking):
  5 categories → "Mature ecosystem — full DeFi stack present"
  3–4 categories → "Developing ecosystem"
  1–2 categories → "Early stage or specialized chain"
```

---

## Structured Output Schema

Output from `analyze-ecosystem-metrics.py` → JSON passed to `generate-ecosystem-report.py`:

```json
{
  "chain": "Arbitrum",
  "generated_at": "2026-03-12T10:30:00Z",
  "tvl": {
    "current_usd": 12345678901.23,
    "current_formatted": "$12.35B",
    "global_rank": 3,
    "change_7d_pct": 5.4,
    "change_30d_pct": -2.1,
    "trend_signal": "Moderate growth"
  },
  "protocols": {
    "total_count": 187,
    "top_5": [
      {
        "name": "Aave",
        "tvl_usd": 2345678901,
        "tvl_formatted": "$2.35B",
        "dominance_pct": 19.0,
        "category": "Lending"
      }
    ],
    "top_protocol_dominance_pct": 19.0,
    "concentration_signal": "Distributed — healthy diversification",
    "category_distribution": {
      "DEX": 34,
      "Lending": 21,
      "Bridge": 12,
      "Yield": 28,
      "Staking": 8,
      "Other": 84
    },
    "diversification_signal": "Mature ecosystem — full DeFi stack present"
  },
  "dex": {
    "volume_24h_usd": 1234567890,
    "volume_24h_formatted": "$1.23B",
    "volume_7d_usd": 8765432100,
    "volume_7d_formatted": "$8.77B",
    "volume_tvl_ratio": 0.10,
    "activity_signal": "Normal trading activity",
    "top_dex": "Uniswap V3",
    "top_dex_dominance_pct": 42.3,
    "active_dex_count": 18
  },
  "health_signals": [
    "Moderate growth",
    "Distributed — healthy diversification",
    "Normal trading activity",
    "Mature ecosystem — full DeFi stack present"
  ]
}
```

---

## LLM Summary Prompt Template

```
Summarize the following DeFi ecosystem data for {chain} objectively.
Do NOT make investment recommendations.
Highlight any anomalies (e.g., rapid TVL decline, high concentration).
Keep under 150 words.

Data:
- TVL: {tvl.current_formatted} (Rank #{tvl.global_rank} globally)
- 7d change: {tvl.change_7d_pct}% | 30d change: {tvl.change_30d_pct}%
- Top protocol: {protocols.top_5[0].name} ({protocols.top_5[0].dominance_pct}% dominance, {protocols.top_5[0].category})
- Protocol count: {protocols.total_count} | Categories: {category_distribution}
- DEX volume 24h: {dex.volume_24h_formatted} | Top DEX: {dex.top_dex} ({dex.top_dex_dominance_pct}%)
- Health signals: {health_signals}
```
