# Example: Deep Dive — AAVE Full Due Diligence Report

## User Input

```
Deep dive AAVE, contract 0x7Fc66500c84A76Ad7e9c93437bFc5Ac33E2DDaE9, GitHub aave/aave-v3-core
```

## Agent Process

**Mode detected:** DEEP DIVE (triggers: "deep dive" + contract address + GitHub repo provided)

### Script 1: CoinGecko Market Data

```bash
python3 scripts/crypto-project-fetch-coingecko-market-data.py "aave" --output output/
```

```
Resolved coin ID: aave
Saved: output/coingecko_aave.json
```

Key data: Price $284.17 | MC $4.26B (Rank #38) | Volume $312M | 7d +6.8% | 42 exchanges

### Script 2: DeFi Llama TVL & Revenue

```bash
python3 scripts/crypto-project-fetch-defillama-tvl-and-revenue.py "aave" --output output/
```

```
Saved: output/defillama_aave.json
```

Key data: TVL $18.4B | Category: Lending | Chains: Ethereum, Polygon, Arbitrum, Optimism, Avalanche | Fees 24h $1.2M | Revenue 7d $4.8M | TVL 7d change +3.2%

### Script 3: Etherscan Contract & Holders

```bash
python3 scripts/crypto-project-fetch-etherscan-contract-and-holders.py "0x7Fc66500c84A76Ad7e9c93437bFc5Ac33E2DDaE9" --output output/
```

```
Contract verified: True
Top holders fetched: 10
Token transfers (30d): 8742
Saved: output/etherscan_0x7fc665.json
```

Key data: Contract verified | 30d transfers: 8,742 | Top 10 holders tracked

### Script 4: GitHub Dev Activity

```bash
python3 scripts/crypto-project-fetch-github-dev-activity.py "aave/aave-v3-core" --output output/
```

```
Repo: aave/aave-v3-core (3412 stars)
Commits (30d): 12
Contributors: 47
Saved: output/github_aave-v3-core.json
```

Key data: 3,412 stars | 892 forks | 12 commits (30d) | 47 contributors | Solidity

### Report Generation

```bash
python3 scripts/crypto-project-generate-html-due-diligence-report.py output/ --output output/
```

```
Loaded 4/4 data sources
Risk Score: 78/100 (LOW RISK)
Saved: output/aave-analysis-20260312.html
```

## Risk Score Breakdown

| Dimension | Score | Key Factors |
|-----------|-------|-------------|
| Market Health | 22/25 | Rank #38 (10pts) + Vol/MC 7.3% (6pts) + 42 exchanges (5pts) |
| On-chain Health | 20/25 | Contract verified (8pts) + Mid concentration (5pts) + 8,742 txs (7pts) |
| DeFi Metrics | 23/25 | TVL $18.4B (10pts) + TVL growing +3.2% (5pts) + Revenue $4.8M/7d (7pts) |
| Dev Activity | 13/25 | 12 commits (3pts) + 47 contributors (8pts) + Last commit 5d ago (5pts) |
| **Total** | **78/100** | **LOW RISK** |

## Agent Analysis Output

---

### AAVE — Due Diligence Summary

**Risk Score: 78/100 — LOW RISK**

Market cap rank #38 with $4.26B valuation. Price up 6.8% (7d). TVL $18.4B across 5 chains, growing 3.2% (7d). 12 commits from 47 contributors (30d). Overall risk assessment: low risk (score 78/100).

**Strengths:**
- Strong market position (rank #38) with deep liquidity across 42 exchanges
- Dominant DeFi TVL ($18.4B) with consistent fee generation ($4.8M revenue/7d)
- Contract source code verified on Etherscan

**Red Flags:**
- Development velocity moderate — 12 commits/30d suggests maintenance mode, not active feature development
- V3 core repo may not capture all dev activity (check aave/aave-v3-periphery, governance repos)
- Token holder concentration warrants deeper analysis with full supply context

**Verdict:** AAVE is a battle-tested DeFi lending protocol with strong fundamentals. Top-tier TVL, verified contracts, and revenue generation indicate a mature, sustainable project. The moderate commit count is expected for a stable v3 codebase — not a red flag in isolation. Primary risk is systemic (DeFi exploit, smart contract vulnerability), not project-level.

Full report saved to `output/aave-analysis-20260312.html` — open in any browser.

---

### HTML Report Description

The generated HTML file is a single-page, self-contained report with dark theme (navy/red accent). Sections:

1. **Header** — "Aave (AAVE)" with timestamp
2. **Risk Score Hero** — Large circular badge showing "78" in green, "LOW RISK" label, verdict paragraph
3. **4 Card Grid** — Market Overview, On-chain Health, DeFi Metrics, Dev Activity — each with metric rows and dimension score badge
4. **Strengths & Red Flags** — Two-column layout with green/red bullet points
5. **Footer** — Source attribution and generation timestamp

Responsive design: 2-column grid on desktop, stacked on mobile. No external dependencies.

---

*Data source: CoinGecko, DeFi Llama, Etherscan, GitHub | Fetched: 2026-03-12T08:22:17Z*
