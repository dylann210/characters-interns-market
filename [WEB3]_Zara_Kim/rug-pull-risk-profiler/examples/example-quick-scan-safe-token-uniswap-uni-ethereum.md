# Example: Quick Scan — Uniswap (UNI) on Ethereum

## User Input

```
Check contract 0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984
```

## Script Execution

```bash
python3 scripts/rug-pull-fetch-goplus-security.py \
  0x1f9840a85d5af5bf1d1762f925bdaddc4201f984 \
  --chain eth \
  --output output/

[INFO] Fetching GoPlusLabs data for 0x1f9840a85d5af5bf1d1762f925bdaddc4201f984 on eth...
[OK] Token: Uniswap
[OK] Saved: output/goplus-security-0x1f9840a85d5af5bf1d1762f925bdaddc4201f984.json
```

## Agent Output

```
═══════════════════════════════════════
  RUG PULL RISK SCAN — Uniswap (UNI)
  Chain: eth | Address: 0x1f9840...f984
═══════════════════════════════════════

  Risk Score: 92/100
  Verdict:    ✅ SAFE

  KEY FLAGS:
  ✅ Contract is open source (verified on Etherscan)
  ✅ Not a honeypot — buying and selling confirmed functional
  ✅ No ownership over balance — devs cannot modify wallets
  ✅ Not mintable — fixed supply, no inflation risk
  ✅ No transfer pause mechanism
  ✅ Listed on multiple DEXs (Uniswap V2, V3)
  ⚠️  Proxy contract detected — logic theoretically upgradeable
      (mitigated: governance-controlled, timelock in place)

  TAXES:     Buy 0% | Sell 0%
  HOLDERS:   325,000+ unique wallets
  LIQUIDITY: Uniswap V3: $48,200,000 USD
             Uniswap V2: $3,100,000 USD

  RECOMMENDATION:
  This token shows no significant rug pull indicators. The proxy flag
  is expected for governance contracts and is mitigated by Uniswap's
  public timelock. Standard caution applies for any DeFi position.
═══════════════════════════════════════
```

## Score Breakdown

| Category | Flags Active | Deduction |
|----------|-------------|-----------|
| Honeypot | None | 0 |
| Owner Control | None | 0 |
| Supply Risk | None | 0 |
| Transparency | `is_proxy = 1` | -8 |
| Tax Penalty | 0% / 0% | 0 |
| **Final Score** | | **92/100** |
