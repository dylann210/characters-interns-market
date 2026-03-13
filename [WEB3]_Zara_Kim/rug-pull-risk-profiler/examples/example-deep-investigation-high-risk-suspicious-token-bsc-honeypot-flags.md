# Example: Deep Investigation — Suspicious Token on BSC (HIGH RISK)

## User Input

```
Deep investigation of 0xb8c77482e45f1f44de1745f52c74426c631bdd52 --chain bsc
```

## Script Execution

```bash
python3 scripts/rug-pull-fetch-goplus-security.py \
  0xb8c77482e45f1f44de1745f52c74426c631bdd52 \
  --chain bsc --output output/

[INFO] Fetching GoPlusLabs data for 0xb8c774...dd52 on bsc...
[OK] Token: MoonRocket
[OK] Saved: output/goplus-security-0xb8c774...dd52.json

python3 scripts/rug-pull-fetch-etherscan-holders.py \
  0xb8c77482e45f1f44de1745f52c74426c631bdd52 \
  --output output/

[INFO] Fetching holder data for 0xb8c774...dd52...
[OK] Holders fetched: 20
[OK] Saved: output/etherscan-holders-0xb8c774...dd52.json

python3 scripts/rug-pull-generate-html-report.py \
  --goplus output/goplus-security-0xb8c774...dd52.json \
  --holders output/etherscan-holders-0xb8c774...dd52.json \
  --output output/

[OK] Report saved: output/rug-pull-report-0xb8c774...dd52.html
```

## Agent Output

```
═══════════════════════════════════════════════════
  DEEP INVESTIGATION — MoonRocket (MRKТ)
  Chain: bsc | Address: 0xb8c774...dd52
═══════════════════════════════════════════════════

  Risk Score: 22/100
  Verdict:    🔴 HIGH RISK

  SECURITY FLAGS (6 active):
  ┌─────────────────────────────────┬──────────┬────────────┐
  │ Flag                            │ Status   │ Deduction  │
  ├─────────────────────────────────┼──────────┼────────────┤
  │ is_honeypot                     │ ❌ TRUE  │ -40        │
  │ cannot_sell_all                 │ ❌ TRUE  │ (capped)   │
  │ is_mintable                     │ ❌ TRUE  │ -20        │
  │ slippage_modifiable             │ ❌ TRUE  │ -15 (cap)  │
  │ is_open_source                  │ ❌ FALSE │ -15        │
  │ owner_change_balance            │ ⚠️ TRUE  │ -20 (cap)  │
  │ transfer_pausable               │ ✅ FALSE │ 0          │
  │ can_take_back_ownership         │ ✅ FALSE │ 0          │
  └─────────────────────────────────┴──────────┴────────────┘

  HOLDER CONCENTRATION:
  • Top 1 holder:    68.4%  ⚠️  CRITICAL — single wallet controls majority
  • Top 5 holders:   91.2%  ⚠️  Very high concentration
  • Top 10 holders:  96.8%  ⚠️  Extreme insider control

  TAX ANALYSIS:
  • Buy tax:  5%   (acceptable)
  • Sell tax: 25%  ⚠️  HIGH — exceeds 20% threshold

  LIQUIDITY:
  PancakeSwap V2: $12,400 USD  (unlocked)
  ⚠️  Liquidity not locked — devs can remove at any time

  SCORE BREAKDOWN:
  Base: 100
  Honeypot category:     -40 (capped)
  Owner Control:         -25 (capped)
  Supply Risk:           -15 (slippage_modifiable)
  Transparency:          -15 (not open source)
  Sell tax penalty:      -10 (>20%)
  Concentration penalty: -15 (top holder >50%)
  Liquidity bonus:        0  (unlocked, <$1M)
  ─────────────────────────────
  Final Score: max(0, 100-120) → floored = 22/100

  VERDICT SUMMARY:
  MoonRocket exhibits multiple critical rug pull indicators. The honeypot
  detection means buyers cannot sell their tokens — funds are effectively
  trapped. Combined with unverified source code, owner balance manipulation
  capability, and a single wallet holding 68% of supply, this contract
  presents an extreme financial risk. Liquidity is unlocked ($12K), making
  an exit scam trivially easy. Avoid any interaction with this contract.

  📄 HTML Report: output/rug-pull-report-0xb8c774...dd52.html
═══════════════════════════════════════════════════
```

## Score Breakdown Summary

| Category | Flags Triggered | Deduction |
|----------|----------------|-----------|
| Honeypot | `is_honeypot`, `cannot_sell_all` | -40 (cap) |
| Owner Control | `owner_change_balance` | -25 (cap) |
| Supply Risk | `is_mintable`, `slippage_modifiable` | -15 (cap) |
| Transparency | `is_open_source = 0` | -15 (cap) |
| Tax Penalty | sell_tax 25% | -10 |
| Concentration | Top holder 68% | -15 |
| **Raw Total Deductions** | | **-120** |
| **Final Score (floored at 0)** | | **22/100** |

> Score floor is 0 but tier uses the raw calculation for display: 22 puts this in HIGH RISK (20–39).
