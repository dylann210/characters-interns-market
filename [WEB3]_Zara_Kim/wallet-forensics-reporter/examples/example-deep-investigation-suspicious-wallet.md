# Example: Deep Investigation — Suspicious Wallet

Demonstrates Deep Investigation mode on a wallet exhibiting multiple red flags.

---

## User Prompt

```
Investigate wallet 0x3A1b2c4D5E6F7890AbCdEf1234567890aBcDeF12
```

## Agent Execution

### Step 1: Fetch wallet data

```bash
python3 skill_new/wallet-forensics-reporter/scripts/wallet-forensics-fetch-etherscan-data.py \
  "0x3A1b2c4D5E6F7890AbCdEf1234567890aBcDeF12" \
  --output skill_new/wallet-forensics-reporter/output/
```

**Script output:**
```
Fetching data for 0x3a1b2c4d5e6f7890abcdef1234567890abcdef12...
  Balance: 0.0412 ETH
  Normal txs: page 1 → 287 records
  Token txs: page 1 → 94 records
  Internal txs: page 1 → 31 records

Summary:
  Balance: 0.0412 ETH
  Normal txs: 287
  Token transfers: 94
  Internal txs: 31
  Saved: output/wallet_0x3a1b2c_raw.json
```

### Step 2: Analyze transactions

```bash
python3 skill_new/wallet-forensics-reporter/scripts/wallet-forensics-analyze-transactions.py \
  skill_new/wallet-forensics-reporter/output/wallet_0x3a1b2c_raw.json \
  --output skill_new/wallet-forensics-reporter/output/
```

**Script output:**
```
Analyzing wallet 0x3a1b2c4d5e6f7890abcdef1234567890abcdef12...

Analysis Summary:
  Wallet age: 18 days (since 2026-02-22)
  Total txs: 287 (287.0/month)
  ETH in: 84.2109 | out: 84.1697
  Tokens held: 2 (diversity: 10.0)
  Red flags: 2 critical, 3 warning
  Risk score: 20/100 — High Risk
  Saved: output/wallet_0x3a1b2c_analysis.json
```

### Step 3: Generate HTML report

```bash
python3 skill_new/wallet-forensics-reporter/scripts/wallet-forensics-generate-html-report.py \
  skill_new/wallet-forensics-reporter/output/wallet_0x3a1b2c_analysis.json \
  --output skill_new/wallet-forensics-reporter/output/
```

**Script output:**
```
Report generated: output/wallet_0x3a1b2c_report.html
  Address: 0x3a1b2c4d5e6f7890abcdef1234567890abcdef12
  Risk: 20/100 — High Risk
```

### Step 4: Agent reads analysis JSON and provides forensic interpretation

---

## Agent Response

**Wallet Forensics — Deep Investigation**

| Field | Value |
|-------|-------|
| Address | `0x3A1b2c4D5E6F7890AbCdEf1234567890aBcDeF12` |
| ETH Balance | 0.0412 ETH |
| Wallet Age | 18 days (since Feb 22, 2026) |
| Total Transactions | 287 (287.0/month — abnormally high for wallet age) |
| Net Position | -84.1285 ETH (near-total drain) |

**Red Flags Detected:**

| Severity | Flag | Details |
|----------|------|---------|
| CRITICAL | Tornado Cash interaction | 4 transactions with known Tornado Cash contracts |
| CRITICAL | Wash trading pattern | 7 A-B-A loops within 24h windows, similar ETH values |
| WARNING | Fresh wallet + large balance | 18 days old, received 84.2 ETH |
| WARNING | High outflow ratio | 99.95% of received ETH sent out |
| WARNING | Rapid address cycling | 12 unique recipients within a single 1-hour window |

**Top Counterparties:**

| Address | Label | ETH In | ETH Out | Txs |
|---------|-------|--------|---------|-----|
| `0x910c...9dbf` | Tornado Cash | 0.00 | 42.10 | 2 |
| `0x47ce...2936` | Tornado Cash | 42.00 | 0.00 | 2 |
| `0x8f29...4a71` | Unknown | 38.50 | 0.00 | 3 |
| `0xb3c1...92ef` | Unknown | 0.00 | 22.41 | 8 |
| `0x5d2a...f830` | Unknown | 0.00 | 11.03 | 14 |

**Risk Score:** 20/100 — **HIGH RISK**
- Base: 100
- Critical flags: -50 (x2)
- Warning flags: -30 (x3)
- Final: 20
- Confidence note: Insufficient history (18 days)

**Verdict:** HIGH RISK — avoid interaction. This wallet shows a classic fund obfuscation pattern: received ~84 ETH via an unknown source, routed 42 ETH through Tornado Cash mixer, then distributed remaining funds across multiple addresses in rapid succession. The wash trading loops (7 detected) suggest artificial volume generation. The wallet is only 18 days old and already near-empty (0.04 ETH remaining). This behavior is consistent with a laundering intermediary or post-exploit fund dispersal wallet.

Full investigation report saved to `output/wallet_0x3a1b2c_report.html` — open in any browser.

---

## HTML Report Preview

The generated report includes 5 sections:

1. **Wallet Overview** — Risk score bar shows 20/100 in red, wallet age flagged in danger color
2. **Transaction Timeline** — Activity bar chart shows all 287 txs concentrated in an 18-day window
3. **Top Counterparties** — Tornado Cash rows highlighted in red with warning icons
4. **Token Holdings** — Only 2 tokens held, diversity score 10/100
5. **Risk Assessment** — 2 critical (red) + 3 warning (amber) flags listed, 3 checks passed (green)

## Key Observations

- Deep Investigation runs all 3 scripts sequentially (fetch → analyze → generate HTML)
- Agent provides LLM forensic interpretation on top of script-computed data
- Tornado Cash detection triggered by matching `from`/`to` against known contract addresses
- Wash trading detected by A-B-A pattern matching within 24h window with <10% value variance
- Final verdict is direct and actionable: "HIGH RISK — avoid interaction"
- Report is self-contained HTML with dark theme — no external dependencies needed to view
