# wallet-forensics-reporter

On-chain wallet forensic analysis tool. Pulls transaction history from Etherscan, analyzes fund flow patterns, detects red flags, and generates a risk-scored investigation report.

Two modes: **Quick Scan** (text summary) and **Deep Investigation** (full HTML report with 5 sections).

## Prerequisites

- **Python 3.8+**
- **requests** library: `pip install requests`
- **Etherscan API key** (free tier) — required for all operations

## Setup

### Install dependencies

```bash
pip install requests
```

### Configure API key

```bash
# Required — get a free key at etherscan.io/apis
export ETHERSCAN_API_KEY="your-key-here"
```

Free tier provides 5 calls/sec — sufficient for all wallet analysis operations.

## Usage

### Quick Scan — Text summary of wallet activity

```
User: "Quick scan 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045"
```

Runs fetch + analyze scripts. Returns wallet age, transaction count, top counterparties, red flags, and risk score as formatted chat text.

### Deep Investigation — Full HTML forensic report

```
User: "Investigate wallet 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045"
```

Runs full 3-script pipeline:
1. `wallet-forensics-fetch-etherscan-data.py` — Fetch ETH balance, normal txs, token transfers, internal txs
2. `wallet-forensics-analyze-transactions.py` — Compute fund flow, counterparties, token profile, red flags, risk score
3. `wallet-forensics-generate-html-report.py` — Generate self-contained HTML report

## Output

### HTML Report (Deep Investigation mode)

Saved to `output/wallet_{addr_short}_report.html`. Self-contained, no external dependencies — open in any browser.

**Report sections:**
1. **Wallet Overview** — Address, balance, age, tx count, risk score bar
2. **Transaction Timeline** — Monthly activity bar chart (last 24 months)
3. **Top Counterparties & Fund Flow** — Top 10 by volume with protocol labels, ETH in/out
4. **Token Holdings** — Token grid with diversity score, balances, contract addresses
5. **Risk Assessment** — Red flags with severity badges, score breakdown

### Risk Score Bands

| Score | Band | Meaning |
|-------|------|---------|
| 70-100 | Low Risk | Normal activity, no significant flags |
| 40-69 | Medium Risk | Some suspicious patterns, proceed with caution |
| 0-39 | High Risk | Critical red flags detected, avoid interaction |

### Red Flags Detected

**Critical (-25 pts each):** Tornado Cash interaction, wash trading loops.

**Warning (-10 pts each):** Fresh wallet with large balance, high outflow ratio, single counterparty dominance, rapid address cycling.

## Scripts

| Script | Input | Output |
|--------|-------|--------|
| `wallet-forensics-fetch-etherscan-data.py` | Wallet address | `wallet_{addr}_raw.json` |
| `wallet-forensics-analyze-transactions.py` | Raw JSON | `wallet_{addr}_analysis.json` |
| `wallet-forensics-generate-html-report.py` | Analysis JSON | `wallet_{addr}_report.html` |

## Limitations

- **EVM chains only** — Supports Ethereum mainnet via Etherscan API. Does not cover Solana, Bitcoin, Cosmos, or other non-EVM chains.
- **Free tier rate limits** — Etherscan free tier: 5 calls/sec. Wallets with 50k+ transactions may take 30+ seconds to fetch.
- **Not real-time** — Data reflects Etherscan's indexed state, which may lag by a few blocks.
- **No cross-chain tracking** — Cannot follow funds bridged to other networks.
- **Known address labels limited** — Only major DeFi protocols (Uniswap, Aave, Compound, 1inch) and Tornado Cash are pre-labeled. Other contracts appear as "Unknown".
- **Token balances approximate** — Computed from transfer history, not live contract calls. May diverge for rebasing tokens.

## Synergy

Combine with other on-chain analysis tools for comprehensive wallet research:
- **whalecli** — Track whale movements and smart money flow for addresses flagged by forensics
- **crypto-project-analyzer** — Research tokens found in wallet holdings for project fundamentals
- **rug-pull-risk-profiler** — Check token contracts held by the wallet for rug pull indicators

Pipeline example: wallet-forensics-reporter (wallet scan) → whalecli (track whale counterparties) → crypto-project-analyzer (research held tokens).
