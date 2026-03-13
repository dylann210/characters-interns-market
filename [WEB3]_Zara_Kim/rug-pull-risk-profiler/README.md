# Rug Pull Risk Profiler

On-chain security scanner for EVM token contracts. Detects honeypots, owner control risks, supply manipulation, and holder concentration using GoPlusLabs and Etherscan APIs.

## Two Modes

| Mode | What it does | Output |
|------|-------------|--------|
| **Quick Scan** | GoPlusLabs flags + automated score | Text summary in chat |
| **Deep Investigation** | GoPlusLabs + Etherscan holders + concentration analysis | Text summary + HTML report |

## Usage Examples

```
Check contract 0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984
Scan token 0x...  --chain bsc
Deep investigation of 0x... on arbitrum
Is this token safe? 0x...
Rug pull risk check 0x...
```

## Supported Chains

`eth` (Ethereum) · `bsc` (BNB Chain) · `arb` (Arbitrum) · `polygon` (Polygon)

---

## User Requirements

### 1. Get a Free Etherscan API Key

Required for **Deep Investigation** mode only. Quick Scan works without it.

**Steps:**
1. Go to [etherscan.io/apis](https://etherscan.io/apis)
2. Click **"Sign In"** → create a free account
3. Go to **"My API Keys"** → click **"Add"**
4. Copy the generated API key

### 2. Set the Environment Variable

```bash
export ETHERSCAN_API_KEY=your_key_here
```

To persist across sessions, add to your shell profile (`~/.zshrc` or `~/.bashrc`):
```bash
echo 'export ETHERSCAN_API_KEY=your_key_here' >> ~/.zshrc
source ~/.zshrc
```

**Note:** GoPlusLabs (Quick Scan data source) is completely free — no key needed.

---

## Dev Setup

> This section is for the development team. Users do not need to read this.

### System Requirements
- Python 3.8+
- `requests` package: `pip install requests`

### Scripts
| Script | Purpose |
|--------|---------|
| `scripts/rug-pull-fetch-goplus-security.py` | Fetch security flags from GoPlusLabs (no auth) |
| `scripts/rug-pull-fetch-etherscan-holders.py` | Fetch top holder list from Etherscan |
| `scripts/rug-pull-generate-html-report.py` | Generate self-contained HTML report from JSON outputs |

### Output Directory
Scripts write JSON and HTML files to `output/` inside the skill directory. Directory is created automatically.

### Testing
```bash
# Quick test — Uniswap (UNI) on Ethereum
python3 scripts/rug-pull-fetch-goplus-security.py \
  0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984 \
  --chain eth --output output/

# Holder fetch test
python3 scripts/rug-pull-fetch-etherscan-holders.py \
  0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984 \
  --output output/
```
