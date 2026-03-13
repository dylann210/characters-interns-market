# crypto-project-analyzer

Multi-API cryptocurrency project due diligence tool. Pipeline: **Screen → Track → Analyze**.

Pulls live data from 4 sources (CoinGecko, DeFi Llama, Etherscan, GitHub), scores projects across 4 risk dimensions, and generates a self-contained HTML report with a 1–100 Risk Score.

## Prerequisites

- **Python 3.8+**
- **requests** library: `pip install requests`
- **Etherscan API key** (free tier) — required only for Deep Dive mode with contract analysis

Optional:
- `GH_TOKEN` env var — increases GitHub API rate limit from 60 to 5000 requests/hour

## Setup

### Install dependencies

```bash
pip install requests
```

### Configure API keys

```bash
# Required for Etherscan contract analysis (free at etherscan.io/apis)
export ETHERSCAN_API_KEY="your-key-here"

# Optional: GitHub token for higher rate limits
export GH_TOKEN="your-github-token"
```

**No API key needed for:** CoinGecko (free tier), DeFi Llama (public API), GitHub (60 req/hr unauthenticated).

## Usage

### Quick Scan — Market overview for any coin

```
User: "Quick scan ETH"
```

Runs CoinGecko script only. Returns price, market cap, volume, rank, price changes, and exchange count as formatted text.

### Deep Dive — Full due diligence report

```
User: "Deep dive AAVE, contract 0x7Fc66500c84A76Ad7e9c93437bFc5Ac33E2DDaE9, GitHub aave/aave-v3-core"
```

Runs 4 scripts sequentially:
1. `crypto-project-fetch-coingecko-market-data.py` — Market data
2. `crypto-project-fetch-defillama-tvl-and-revenue.py` — TVL & revenue
3. `crypto-project-fetch-etherscan-contract-and-holders.py` — Contract verification & holders
4. `crypto-project-fetch-github-dev-activity.py` — Commits, contributors, repo health

Then generates an HTML report via `crypto-project-generate-html-due-diligence-report.py`.

### Compare — Head-to-head comparison

```
User: "Compare AAVE vs COMP vs MKR"
```

Runs Quick Scan for each coin, then produces a comparison table with key insights and verdict.

## Output

### HTML Report (Deep Dive mode)

Saved to `output/{symbol}-analysis-{YYYYMMDD}.html`. Self-contained, no external dependencies — open directly in any browser.

**Report sections:**
1. **Risk Score Hero** — Score badge (1–100), risk band (Low/Medium/High), verdict
2. **Market Overview** — Price, market cap, volume, rank, price changes
3. **On-chain Health** — Contract verification, holder concentration, 30d transfer activity
4. **DeFi Metrics** — TVL, TVL trend, fees, revenue, chains
5. **Development Activity** — Stars, forks, commits (30d), contributors, last commit
6. **Strengths & Red Flags** — Top 3 each, auto-identified from data

### Risk Score Bands

| Score | Band | Meaning |
|-------|------|---------|
| 70–100 | Low Risk | Strong fundamentals across dimensions |
| 40–69 | Medium Risk | Mixed signals, proceed with caution |
| 1–39 | High Risk | Major red flags detected |

Missing dimensions are excluded and remaining ones reweighted proportionally. See `references/risk-scoring-framework-and-criteria.md` for full scoring criteria.

## Scripts

| Script | API Source | Output |
|--------|-----------|--------|
| `crypto-project-fetch-coingecko-market-data.py` | CoinGecko | `coingecko_{id}.json` |
| `crypto-project-fetch-defillama-tvl-and-revenue.py` | DeFi Llama | `defillama_{slug}.json` |
| `crypto-project-fetch-etherscan-contract-and-holders.py` | Etherscan | `etherscan_{addr}.json` |
| `crypto-project-fetch-github-dev-activity.py` | GitHub | `github_{repo}.json` |
| `crypto-project-generate-html-due-diligence-report.py` | Local JSONs | `{symbol}-analysis-{date}.html` |

## Limitations

- **EVM chains only** for on-chain analysis — Etherscan covers Ethereum mainnet. Solana, Avalanche, etc. require different explorers (not supported).
- **CoinGecko free tier** — 30 calls/min rate limit. Deep Dive with multiple coins may hit limits.
- **Not real-time** — Data has inherent API delay (minutes to hours depending on source).
- **GitHub public repos only** — Private repositories are inaccessible without elevated tokens.
- **No price prediction** — This is a fundamentals analysis tool, not a trading signal generator.

## Synergy

Combine with other on-chain analysis tools for comprehensive research:
- **dexscreener** — Real-time DEX trading pairs, new token launches, liquidity analysis
- **whalecli** — Large wallet tracking, whale movement alerts, smart money flow
- **rug-pull-risk-profiler** — Contract-level rug pull risk detection and token safety scoring

Pipeline example: Quick Scan (market overview) → Deep Dive (fundamentals) → whalecli (whale activity) → rug-pull-risk-profiler (safety check).
