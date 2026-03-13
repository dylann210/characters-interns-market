# Example 01: Quick Overview — Arbitrum Ecosystem

**Scenario:** Fund analyst needs a fast Arbitrum DeFi snapshot before a weekly portfolio meeting. No time for a full report — just the key numbers.

**Character:** Zara Kim (Fund Ecosystem Analyst)

---

## User Prompt

> "Quick overview of Arbitrum's DeFi ecosystem"

---

## What Happens

1. LLM detects trigger: "quick overview" → selects **QUICK OVERVIEW** mode
2. Runs `fetch-defi-ecosystem-data.py Arbitrum` — pulls 4 DeFi Llama endpoints
3. Runs `analyze-defi-ecosystem-metrics-from-raw-json.py Arbitrum` — computes health signals
4. Reads `output/analyzed-arbitrum.json` and formats text summary in chat

No HTML file generated. No browser needed.

---

## LLM Response (Example Output)

**Arbitrum DeFi Ecosystem — Quick Overview**
*Data: DeFi Llama | Fetched: 2026-03-12 10:31 UTC*

**Chain Overview**
- TVL: $12.35B — Global Rank #3

**TVL Trend**
- 7d change: +5.4% | 30d change: -2.1%
- Signal: Moderate growth

**Top 5 Protocols**
| Protocol | TVL | Dominance | Category |
|----------|-----|-----------|----------|
| Aave V3 | $2.35B | 19.0% | Lending |
| GMX | $1.87B | 15.1% | Derivatives |
| Uniswap V3 | $1.12B | 9.1% | DEX |
| Radiant | $890M | 7.2% | Lending |
| Camelot | $420M | 3.4% | DEX |

**DEX Activity**
- 24h volume: $1.23B | 7d volume: $8.77B
- Vol/TVL ratio: 0.10 — Normal trading activity
- Top DEX: GMX (42.3% dominance)

**Health Signals**
- Moderate growth (TVL 7d +5.4%)
- Distributed — healthy diversification (top protocol <20% dominance)
- Normal trading activity
- Mature ecosystem — full DeFi stack present (5 categories)

---

## Notes

- No anomaly flags in this run — clean signal set
- If TVL trend had shown "Significant decline", LLM would flag it prominently at the top
- Analyst can follow up with "Generate full report for Arbitrum" to get the HTML version
