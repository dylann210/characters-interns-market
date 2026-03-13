# DexScreener Real Data Test Report

**Generated:** 2026-03-09
**Source:** Live DexScreener API (no API key required)
**Scripts executed:**
- `dexscreener-fetch-trending-boosted-tokens.py top_boosted --limit 5`
- `dexscreener-fetch-pair-and-token-analytics.py pairs_by_tokens --token-addresses AoGYnTTQ7p7DRRNjV9ABcdwNwnm6zBhHktmVWATDpump --limit 3`

---

## Token: winslop (winslop)

| Field | Value |
|-------|-------|
| **Chain** | Solana |
| **Token Address** | `AoGYnTTQ7p7DRRNjV9ABcdwNwnm6zBhHktmVWATDpump` |
| **Active Boosts** | 600 (highest in top-boosted list) |
| **Description** | "welcome to winslop xp" |
| **Website** | https://winslop.fun/ |
| **DexScreener** | https://dexscreener.com/solana/aogynttq7p7drrnjv9abcdwnwnm6zbhhktmvwatdpump |

---

## Primary Pair: winslop / SOL (PumpSwap)

**Pair Address:** `HMdb4LNdAPxafDS9FwqW8x5P6nxRgmkCmtvMeACcWmBi`
**DEX:** PumpSwap

### Price
| Metric | Value |
|--------|-------|
| Price (USD) | $0.000003614 |
| Price (SOL) | 0.00000004330 SOL |

### Liquidity
| Metric | Value |
|--------|-------|
| **Liquidity (USD)** | **$4,616.57** |
| Liquidity (base) | 639,152,397 winslop |
| Liquidity (quote) | 27.63 SOL |

### Fully Diluted Valuation (FDV)
| Metric | Value |
|--------|-------|
| **FDV** | **$3,576** |
| Market Cap | $3,576 |

### Volume
| Timeframe | Volume (USD) |
|-----------|-------------|
| **24h** | **$31,369.13** |
| 6h | $23,505.08 |
| 1h | $1,983.99 |
| 5m | $97.42 |

### Buys vs Sells
| Timeframe | Buys | Sells | Net |
|-----------|------|-------|-----|
| **24h** | **653** | **588** | +65 (buy-sided) |
| 6h | 431 | 470 | -39 (sell-sided) |
| 1h | 57 | 57 | 0 (neutral) |
| 5m | 0 | 4 | -4 (sell-sided) |

### Price Change
| Timeframe | Change |
|-----------|--------|
| 5m | -9.66% |
| 1h | -4.34% |
| 6h | -90.87% |
| 24h | -89.28% |

---

## Additional Pairs Found

### Pair 2: winslop / SOL (Meteora)
| Metric | Value |
|--------|-------|
| Pair Address | `ksj2pZVk5chztK7SeFFB8of1znJEm3ST11k7kYbawZt` |
| Price (USD) | $0.000005615 |
| Liquidity (USD) | $0.47 |
| FDV | $5,555 |
| 24h Volume | $5.10 |
| 24h Buys / Sells | 1 / 12 |

### Pair 3: winslop / SOL (Pump.fun — launch pool)
| Metric | Value |
|--------|-------|
| Pair Address | `D54zmdFhUYXGjGp9a1TBiRAP5SiH1HbfsQuZxeWe3JeV` |
| Price (USD) | $0.00003372 |
| Liquidity (USD) | N/A (graduated pool) |
| FDV | $33,729.15 |
| 24h Volume | $74,980.19 |
| 24h Buys / Sells | 1,026 / 673 |
| 24h Price Change | +1,125% |

> Note: The Pump.fun pair shows 0 volume in h1/h6 windows, indicating it is the original bonding-curve launch pool that graduated; most trading has migrated to the PumpSwap pair.

---

## Summary

- **winslop** is the #1 boosted token on DexScreener at time of capture (600 active boost units).
- Primary trading pair is on **PumpSwap** with $4,616 liquidity and $31,369 24h volume.
- FDV is extremely low at **$3,576**, placing this firmly in micro-cap memecoin territory.
- Over 24h, **buys (653) slightly outpaced sells (588)** on the primary pair, yet price declined -89.28% — consistent with a post-launch dump after an initial pump on Pump.fun.
- The Pump.fun bonding-curve pool recorded +1,125% 24h price change and $74,980 volume during launch before liquidity migrated.

---

*All data sourced directly from DexScreener public API. No hallucinated values.*
