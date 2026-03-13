# defi-ecosystem-report-generator

Generate DeFi ecosystem health reports from live DeFi Llama data — no API key, no setup, Python stdlib only.

## Overview

Pulls real-time TVL, protocol composition, and DEX volume for any DeFi Llama-tracked chain (200+). Outputs either a quick text summary or a full self-contained HTML report with a 30-day TVL chart, protocol table, and LLM-written narrative.

## Prerequisites

- Python 3.8+
- No pip packages — stdlib only (`urllib`, `json`, `os`, `sys`)
- No API key required (DeFi Llama is public)
- Internet connection (4 API calls per report)

## Supported Chains

200+ chains tracked by DeFi Llama. Common aliases accepted:

| Alias | Resolves to |
|-------|-------------|
| `arb` | Arbitrum |
| `op` | Optimism |
| `base` | Base |
| `bnb` / `bsc` | BSC |
| `sol` | Solana |
| `avax` | Avalanche |
| `matic` / `poly` | Polygon |
| `eth` | Ethereum |

Use exact DeFi Llama names for other chains (e.g., `zkSync Era`, `Linea`, `Scroll`).

## Usage

### Quick Overview (text summary in chat)

> "Quick overview of Arbitrum's DeFi ecosystem"
> "Quick check Base ecosystem"
> "Arbitrum DeFi snapshot"

Returns: TVL, global rank, 7d/30d change, top 5 protocols, DEX volume — as plain text.

### Full Report (HTML file)

> "Generate full ecosystem health report for Base"
> "Full DeFi ecosystem analysis for Optimism"
> "Ecosystem health report for Solana"

Returns: Self-contained HTML report saved to `output/` + narrative summary in chat.

## Output

### Quick Overview
Plain text with 5 sections: Chain Overview, TVL Trend, Top 5 Protocols, DEX Activity, Health Signals.

### Full HTML Report (`output/defi-report-{chain}-{date}.html`)
Five sections:
1. Overview cards — TVL, rank, 7d/30d change, protocol count
2. 30-day TVL trend chart (inline SVG)
3. Top 10 protocols table with dominance %
4. DEX activity breakdown — top 5 DEXes by volume
5. Ecosystem health summary — qualitative signals + LLM narrative

Self-contained single HTML file. No external dependencies.

## Data Source

All data from [DeFi Llama](https://defillama.com) public API (`api.llama.fi`). Data lag ~30 minutes. 4 endpoints per report: `/v2/chains`, `/protocols`, `/v2/historicalChainTvl/{chain}`, `/overview/dexs/{chain}`.

## Limitations

- **Data lag:** ~30 min behind real-time
- **DeFi only:** No price data, tokenomics, or on-chain tx analysis
- **Coverage:** Chains/protocols must be indexed by DeFi Llama
- **Narrative:** LLM-written summary is a data interpretation, not financial advice
- **New chains:** May show zero TVL or empty protocol list if not yet fully indexed
