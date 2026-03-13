# Wallet Analysis Framework & Red Flags

## Core Metrics

### Identity & Age
- **Wallet age**: `now - first_tx.timeStamp` (days). Fresh = < 7 days.
- **Total tx count**: len(txlist) — proxy for activity level
- **Activity frequency**: tx_count / wallet_age_months → tx/month average

### Fund Flow
- **Total ETH in**: sum of `value` where `to == address` across txlist + internal
- **Total ETH out**: sum of `value` where `from == address`
- **Net position**: ETH in - ETH out (should match current balance ± gas)
- **Top 10 counterparties**: group txs by counterparty address, sort by total ETH volume

### Token Profile
- **Unique tokens held**: count distinct `contractAddress` in tokentx with net positive balance
- **Token diversity score**: min(unique_tokens / 20, 1.0) × 100 — capped at 100
- **Current balances**: for each token, sum incoming - outgoing values (adjusted by decimal)

### DeFi Interactions
Known protocol router addresses to detect:
- Uniswap V2: `0x7a250d5630B4cF539739dF2C5dAcb4c659F2488D`
- Uniswap V3: `0xE592427A0AEce92De3Edee1F18E0157C05861564`
- Aave V2: `0x7d2768dE32b0b80b7a3454c06BdAc94A69DDc7A9`
- Compound: `0x3d9819210A31b4961b30EF54bE2aeD79B9c9Cd3B`
- 1inch: `0x1111111254fb6c44bAC0beD2854e76F90643097d`

---

## Red Flags

### Critical (score penalty: -25 each)
| Flag | Detection Method |
|------|-----------------|
| Tornado Cash usage | `to` or `from` in known TC contracts: `0x910Cbd523D972eb0a6f4cAe4618aD62622b39DbF`, `0x47CE0C6eD5B0Ce3d3A51fdb1C52DC66a7c3c2936` |
| Wash trading loop | A→B→A pattern in txlist within 24h window, same or similar value |
| Pump-dump pattern | Large inflow (> 5 ETH) followed by full token sell within 48h |
| Known scam contract | `to` address in community blacklist (check against flagged list) |

### Warning (score penalty: -10 each)
| Flag | Detection Method |
|------|-----------------|
| Fresh wallet + large funds | wallet_age < 7 days AND ETH balance > 10 ETH |
| Unlimited token approvals | Internal tx to token contract with max uint256 approval value |
| High outflow ratio | ETH out / ETH in > 0.95 (near-complete drain pattern) |
| Single counterparty dominance | One address > 70% of total tx volume |
| Rapid address cycling | > 5 unique receiving addresses within 1 hour |

---

## Risk Scoring Algorithm

```
base_score = 100
for each critical_flag found: base_score -= 25
for each warning_flag found:  base_score -= 10
risk_score = max(0, base_score)
```

### Risk Tiers
| Score | Tier | Color |
|-------|------|-------|
| 70–100 | Low Risk | Green `#00ff41` |
| 40–69 | Medium Risk | Yellow `#ffaa00` |
| 0–39 | High Risk | Red `#ff4444` |

### Confidence Modifiers
- wallet_age < 30 days → append "(Insufficient history)" note
- tx_count < 10 → append "(Limited data)" note
- API data partial → append "(Incomplete data — treat with caution)"
