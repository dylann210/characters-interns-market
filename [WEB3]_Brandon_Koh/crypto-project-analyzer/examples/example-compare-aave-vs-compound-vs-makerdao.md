# Example: Compare — AAVE vs Compound vs MakerDAO

## User Input

```
Compare AAVE vs COMP vs MKR
```

## Agent Process

**Mode detected:** COMPARE (triggers: "compare" + 3 coin symbols)

### Quick Scan × 3

**Coin 1: AAVE**
```bash
python3 scripts/crypto-project-fetch-coingecko-market-data.py "aave" --output output/
```
```
Resolved coin ID: aave
Saved: output/coingecko_aave.json
```

**Coin 2: COMP** (3-second delay for rate limit)
```bash
python3 scripts/crypto-project-fetch-coingecko-market-data.py "compound-governance-token" --output output/
```
```
Resolved coin ID: compound-governance-token
Saved: output/coingecko_compound-governance-token.json
```

**Coin 3: MKR** (3-second delay for rate limit)
```bash
python3 scripts/crypto-project-fetch-coingecko-market-data.py "maker" --output output/
```
```
Resolved coin ID: maker
Saved: output/coingecko_maker.json
```

### Raw Data Summary

| Field | AAVE | COMP | MKR |
|-------|------|------|-----|
| price | $284.17 | $52.38 | $1,847.92 |
| market_cap | $4.26B | $442M | $1.62B |
| rank | #38 | #112 | #58 |
| volume_24h | $312M | $68M | $94M |
| vol/mc ratio | 7.3% | 15.4% | 5.8% |
| change_7d | +6.8% | +2.1% | +4.5% |
| change_30d | +14.2% | -3.8% | +8.7% |
| exchanges | 42 | 31 | 36 |

## Agent Output

---

## Comparison: AAVE vs COMP vs MKR

| Metric | AAVE | COMP | MKR |
|--------|------|------|-----|
| Price | $284.17 | $52.38 | $1,847.92 |
| Market Cap | $4.26B | $442M | $1.62B |
| MC Rank | #38 | #112 | #58 |
| 24h Volume | $312M | $68M | $94M |
| Vol/MC Ratio | 7.3% | 15.4% | 5.8% |
| 7d Change | +6.8% | +2.1% | +4.5% |
| 30d Change | +14.2% | -3.8% | +8.7% |
| Exchanges | 42 | 31 | 36 |

### Key Insights

1. **AAVE dominates by market cap** — 9.6× larger than COMP and 2.6× larger than MKR. Rank #38 vs #112 and #58 respectively. This reflects AAVE's multi-chain expansion and TVL leadership in lending.

2. **COMP has the highest Vol/MC ratio (15.4%)** — indicates higher relative trading activity, but this can also signal speculative positioning rather than organic demand. Its 30d decline (-3.8%) while the others gained suggests weaker holder conviction.

3. **MKR shows steady strength** — 30d gain of +8.7% with moderate volatility. MKR's unique position as the governance token of the DAI stablecoin system gives it a different risk profile than pure lending protocols.

### Verdict

**Market leadership:** AAVE clearly leads in market cap, exchange coverage, and short-term momentum (+14.2% 30d). It's the default choice for DeFi lending exposure.

**Value play:** COMP at rank #112 is significantly undervalued relative to its protocol's TVL if Compound v3 adoption accelerates. However, the negative 30d trend is a caution signal — momentum is against it.

**Differentiated bet:** MKR is not a direct AAVE/COMP competitor — it governs the DAI stablecoin ecosystem. Comparing it purely on lending metrics undersells its role. MKR offers exposure to decentralized stablecoin demand rather than lending volume.

**Bottom line:** For pure DeFi lending exposure, AAVE has the strongest fundamentals. COMP is higher risk/reward. MKR is a different thesis entirely. Consider running Deep Dive on each for full risk scoring before making decisions.

---

*Data source: CoinGecko | Fetched: 2026-03-12T08:30:05Z*
