# Risk Scoring Framework & Criteria

## Overview
Risk Score: **1–100** (higher = safer project)
4 dimensions × 25 points each = 100 max.
If a dimension's data unavailable, exclude it and reweight remaining dimensions proportionally.

---

## Dimension 1: Market Health (25 pts)

| Metric | Data Source | Scoring |
|---|---|---|
| MC Rank | CoinGecko `market_cap_rank` | Top 50 → 10pts; Top 200 → 7pts; Top 500 → 4pts; else → 0pts |
| Volume/MC Ratio | `total_volume / market_cap` | >10% → 8pts; >5% → 6pts; >1% → 3pts; else → 0pts |
| Exchange Count | CoinGecko tickers | >20 → 7pts; >10 → 5pts; >3 → 2pts; else → 0pts |

**Max: 25pts.** Low volume/MC (<1%) signals low liquidity — high risk.

---

## Dimension 2: On-chain Health (25 pts)

| Metric | Data Source | Scoring |
|---|---|---|
| Holder Concentration | Etherscan top10 holders | top10 < 20% → 10pts; < 40% → 7pts; < 60% → 3pts; else → 0pts |
| Contract Verified | Etherscan ABI check | Verified → 8pts; Not verified → 0pts |
| 30d Tx Activity | Etherscan token txs | >10000 → 7pts; >1000 → 5pts; >100 → 2pts; else → 0pts |

**Max: 25pts.** Unverified contracts are major red flag regardless of other metrics.

---

## Dimension 3: DeFi Metrics (25 pts)

| Metric | Data Source | Scoring |
|---|---|---|
| TVL Size | DeFi Llama `tvl` | >$100M → 10pts; >$10M → 7pts; >$1M → 3pts; else → 0pts |
| TVL Trend 7d | `change_7d` | >+10% → 8pts; >0% → 5pts; >-10% → 2pts; else → 0pts |
| Revenue | DeFi Llama `revenue7d` | >$100k → 7pts; >$10k → 5pts; >$0 → 2pts; else → 0pts |

**Max: 25pts.** Negative TVL trend + zero revenue = distressed protocol signal.
**Skip if:** Not a DeFi protocol (pure L1/L2 native token). Reweight remaining 3 dims to 33.3pts each.

---

## Dimension 4: Development Activity (25 pts)

| Metric | Data Source | Scoring |
|---|---|---|
| Commits (30d) | GitHub `/commits?since=` | >50 → 10pts; >20 → 7pts; >5 → 3pts; else → 0pts |
| Contributor Count | GitHub `/contributors` | >20 → 8pts; >5 → 6pts; >1 → 2pts; else → 0pts |
| Last Commit Age | GitHub latest commit date | <3 days → 7pts; <7 days → 5pts; <30 days → 2pts; else → 0pts |

**Max: 25pts.** Zero commits + single contributor = abandoned project signal.
**Skip if:** No public GitHub repo found. Reweight remaining 3 dims proportionally.

---

## Risk Score Bands

| Score | Band | Label | Color |
|---|---|---|---|
| 70–100 | Low Risk | Bullish signal, strong fundamentals | Green `#00b894` |
| 40–69 | Medium Risk | Mixed signals, proceed with caution | Yellow `#fdcb6e` |
| 1–39 | High Risk | Major red flags detected | Red `#e17055` |

---

## LLM Scoring Instructions

1. Fetch all data from APIs (see `api-endpoints-and-data-mapping.md`)
2. Score each sub-metric per table above
3. Sum dimension totals; reweight if any dimension skipped
4. Round final score to nearest integer
5. Map score to Risk Band
6. Generate **Verdict**: 2–3 sentences explaining the dominant factors driving the score
7. List top 3 **Strengths** and top 3 **Red Flags** as bullet points

**Verdict tone:** Direct, no hype, no FUD. State facts. Example: *"Strong market position (top 100 MC) with active development, but high holder concentration (top 10 hold 62%) and declining TVL (-18% 7d) signal distribution risk."*

---

## Reweighting Formula

When N dimensions available (N < 4):
```
adjusted_max_per_dim = 100 / N
score_per_dim = (raw_score / 25) * adjusted_max_per_dim
total = sum(all adjusted scores)
```
