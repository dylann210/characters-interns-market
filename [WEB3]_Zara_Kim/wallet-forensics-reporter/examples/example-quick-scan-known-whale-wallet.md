# Example: Quick Scan — Known Whale Wallet

Demonstrates Quick Scan mode on a well-known high-activity Ethereum wallet.

---

## User Prompt

```
Quick scan 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045
```

## Agent Execution

### Step 1: Fetch wallet data

```bash
python3 skill_new/wallet-forensics-reporter/scripts/wallet-forensics-fetch-etherscan-data.py \
  "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045" \
  --output skill_new/wallet-forensics-reporter/output/
```

**Script output:**
```
Fetching data for 0xd8da6bf26964af9d7eed9e03e53415d37aa96045...
  Balance: 1,247.8392 ETH
  Normal txs: page 1 → 10000 records
  Normal txs: page 2 → 10000 records
  Normal txs: page 3 → 4821 records
  Token txs: page 1 → 10000 records
  Token txs: page 2 → 8342 records
  Internal txs: page 1 → 10000 records
  Internal txs: page 2 → 3104 records

Summary:
  Balance: 1247.8392 ETH
  Normal txs: 24821
  Token transfers: 18342
  Internal txs: 13104
  Saved: output/wallet_0xd8da6b_raw.json
```

### Step 2: Analyze transactions

```bash
python3 skill_new/wallet-forensics-reporter/scripts/wallet-forensics-analyze-transactions.py \
  skill_new/wallet-forensics-reporter/output/wallet_0xd8da6b_raw.json \
  --output skill_new/wallet-forensics-reporter/output/
```

**Script output:**
```
Analyzing wallet 0xd8da6bf26964af9d7eed9e03e53415d37aa96045...

Analysis Summary:
  Wallet age: 3287 days (since 2015-07-30)
  Total txs: 24821 (230.4/month)
  ETH in: 389,412.0391 | out: 388,164.2001
  Tokens held: 47 (diversity: 100.0)
  Red flags: 0 critical, 0 warning
  Risk score: 100/100 — Low Risk
  Saved: output/wallet_0xd8da6b_analysis.json
```

### Step 3: Agent presents text summary

---

## Agent Response

**Wallet Forensics — Quick Scan**

| Field | Value |
|-------|-------|
| Address | `0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045` |
| ETH Balance | 1,247.8392 ETH |
| Wallet Age | 3,287 days (since July 30, 2015) |
| Total Transactions | 24,821 (230.4/month avg) |
| Activity Frequency | Highly active — consistent monthly usage |

**Top Counterparties:**

| Address | Label | Volume (ETH) | Txs |
|---------|-------|-------------|-----|
| `0x7a25...488d` | Uniswap V2 Router | 42,318.21 | 847 |
| `0xe592...1564` | Uniswap V3 Router | 38,104.55 | 1,203 |
| `0x7d27...c7a9` | Aave V2 | 18,442.10 | 312 |
| `0x1111...097d` | 1inch Router | 9,871.33 | 198 |
| `0x3d98...cd3b` | Compound | 7,204.88 | 156 |

**Red Flags:** None detected.

**Risk Score:** 100/100 — **Low Risk**

**Quick Verdict:** Long-established wallet (8+ years) with extremely high activity and diverse DeFi interactions. Top counterparties are all legitimate DeFi protocols. No suspicious patterns detected. This is a power user wallet with a clean transaction history.

---

## Key Observations

- Quick Scan runs only 2 scripts (fetch + analyze), skipping HTML generation
- High-activity wallets with 50k+ total records may take 20-30 seconds to fetch due to pagination
- Known protocol addresses are auto-labeled — Uniswap, Aave, Compound, 1inch all correctly identified
- Risk score 100/100 indicates zero red flags across all 6 detection checks
- Token diversity score 100.0 (47 unique tokens held, cap reached at 20)
