# Risk Assessment Rules — DexScreener Meme Coin Evaluator

> **Red Flag / Green Flag Rulebook** for the AI Agent.
> All rules map directly to fields returned by `dexscreener-fetch-pair-and-token-analytics.py`.
> The AI must NOT guess or infer risk; it must apply these rules mechanically to the script output.

---

## 1. Data Field Reference

Fields available from the DexScreener API (all pairs endpoints):

| Field | Path in JSON | Type | Description |
|---|---|---|---|
| `liquidity_usd` | `pairs[].liquidity.usd` | float | Total liquidity in USD |
| `fdv` | `pairs[].fdv` | float | Fully Diluted Valuation |
| `market_cap` | `pairs[].marketCap` | float | Current market cap |
| `price_usd` | `pairs[].priceUsd` | string→float | Current token price |
| `price_change_1h` | `pairs[].priceChange.h1` | float | % price change, 1h |
| `price_change_6h` | `pairs[].priceChange.h6` | float | % price change, 6h |
| `price_change_24h` | `pairs[].priceChange.h24` | float | % price change, 24h |
| `volume_1h` | `pairs[].volume.h1` | float | Volume (USD), last 1h |
| `volume_6h` | `pairs[].volume.h6` | float | Volume (USD), last 6h |
| `volume_24h` | `pairs[].volume.h24` | float | Volume (USD), last 24h |
| `buys_1h` | `pairs[].txns.h1.buys` | int | Buy txns, last 1h |
| `sells_1h` | `pairs[].txns.h1.sells` | int | Sell txns, last 1h |
| `buys_24h` | `pairs[].txns.h24.buys` | int | Buy txns, last 24h |
| `sells_24h` | `pairs[].txns.h24.sells` | int | Sell txns, last 24h |
| `pair_created_at` | `pairs[].pairCreatedAt` | timestamp ms | When the pair was listed |
| `dex_id` | `pairs[].dexId` | string | DEX name (e.g. raydium) |
| `chain_id` | `pairs[].chainId` | string | Chain (e.g. solana) |
| `boosts_active` | `pairs[].boosts.active` | int | Active paid boost count |

---

## 2. Red Flags — Rug Pull / Dump Risk

Apply each rule independently. Each triggered rule = one red flag. Three or more red flags = HIGH RISK.

### RF-01 — Thin Liquidity vs. FDV
```
condition: liquidity_usd < (fdv * 0.10)
severity:  HIGH
message:   "⚠️ RF-01: Liquidity ({liquidity_usd}) is under 10% of FDV ({fdv}). Pool can be drained cheaply."
```

### RF-02 — Micro Liquidity (Absolute)
```
condition: liquidity_usd < 10_000
severity:  CRITICAL
message:   "🚨 RF-02: Liquidity ({liquidity_usd}) below $10,000. Extreme rug risk — any large sell crashes price."
```

### RF-03 — Sell Pressure Dominance (24h)
```
condition: sells_24h > (buys_24h * 2.0)   AND   market_cap > 100_000
severity:  HIGH
message:   "⚠️ RF-03: 24h sells ({sells_24h}) are 2× or more buys ({buys_24h}) despite a non-trivial market cap. Holders exiting."
```

### RF-04 — Sell Pressure Dominance (1h — Acute)
```
condition: sells_1h > (buys_1h * 3.0)
severity:  HIGH
message:   "⚠️ RF-04: 1h sells ({sells_1h}) are 3× buys ({buys_1h}). Active dump in progress."
```

### RF-05 — Negative Price Cascade
```
condition: price_change_1h < -20   AND   price_change_6h < -40
severity:  CRITICAL
message:   "🚨 RF-05: Price dropped {price_change_1h}% (1h) and {price_change_6h}% (6h). Collapse pattern detected."
```

### RF-06 — Newly Listed + High FDV
```
condition: pair_age_hours < 24   AND   fdv > 1_000_000
severity:  MEDIUM
message:   "⚠️ RF-06: Pair is under 24h old with FDV of {fdv}. Early hype — team may dump before liquidity builds."
note:      "pair_age_hours = (now_ms - pairCreatedAt) / 3_600_000"
```

### RF-07 — Zero or Stale Volume
```
condition: volume_24h < 1_000   OR   volume_1h == 0
severity:  MEDIUM
message:   "⚠️ RF-07: Volume is dead ({volume_24h} 24h / {volume_1h} 1h). Token may be abandoned."
```

### RF-08 — FDV >> Market Cap (Massive Unlocked Supply)
```
condition: fdv > (market_cap * 10)   AND   market_cap > 50_000
severity:  MEDIUM
message:   "⚠️ RF-08: FDV ({fdv}) is 10× market cap ({market_cap}). Large undistributed supply — unlock events can crash price."
```

### RF-09 — Paid Boost Without Substance
```
condition: boosts_active > 0   AND   liquidity_usd < 20_000
severity:  MEDIUM
message:   "⚠️ RF-09: Token has active paid boosts but only {liquidity_usd} liquidity. Marketing without backing — common shill pattern."
```

---

## 3. Green Flags — Momentum / Healthy Signal

Each triggered rule = one green flag. Three or more green flags = POSITIVE SIGNAL.

### GF-01 — Strong Liquidity Ratio
```
condition: liquidity_usd >= (fdv * 0.20)
message:   "✅ GF-01: Liquidity ({liquidity_usd}) covers ≥20% of FDV. Pool is well-backed relative to valuation."
```

### GF-02 — High Volume-to-Liquidity Ratio (1h)
```
condition: volume_1h >= (liquidity_usd * 0.50)
message:   "✅ GF-02: 1h volume ({volume_1h}) ≥50% of liquidity ({liquidity_usd}). Strong short-term trading activity."
```

### GF-03 — Sustained Buy Pressure (24h)
```
condition: buys_24h > (sells_24h * 1.5)
message:   "✅ GF-03: 24h buys ({buys_24h}) exceed sells ({sells_24h}) by 1.5×. Sustained accumulation."
```

### GF-04 — Positive Multi-Timeframe Momentum
```
condition: price_change_1h > 5   AND   price_change_6h > 10   AND   price_change_24h > 0
message:   "✅ GF-04: Price up {price_change_1h}% (1h), {price_change_6h}% (6h), {price_change_24h}% (24h). Momentum across all timeframes."
```

### GF-05 — Healthy Absolute Liquidity
```
condition: liquidity_usd >= 100_000
message:   "✅ GF-05: Liquidity ≥$100,000. Sufficient depth to absorb normal sell pressure without major slippage."
```

### GF-06 — Active 1h Buy Pressure
```
condition: buys_1h > sells_1h   AND   volume_1h > 5_000
message:   "✅ GF-06: More buys than sells in the last hour with real volume. Fresh momentum signal."
```

---

## 4. Risk Scoring & Summary Output Format

### 4.1 Score Calculation

```
red_flag_count  = number of RF rules triggered
green_flag_count = number of GF rules triggered
net_score = green_flag_count - red_flag_count
```

| net_score | Risk Level | Label |
|---|---|---|
| ≤ -3 | CRITICAL | AVOID |
| -2 to -1 | HIGH | HIGH RISK |
| 0 | NEUTRAL | CAUTION |
| 1 to 2 | LOW-MEDIUM | WATCH |
| ≥ 3 | LOW | POSITIVE SIGNAL |

### 4.2 Required Output Format

The AI must always produce output in the following structure. No deviations.

```
══════════════════════════════════════════════
RISK ASSESSMENT: <TOKEN_SYMBOL> / <PAIR_ADDRESS_SHORT>
Chain: <chainId> | DEX: <dexId>
Price: $<priceUsd> | MCap: $<marketCap> | FDV: $<fdv>
Liquidity: $<liquidity_usd> | 24h Vol: $<volume_24h>
──────────────────────────────────────────────
RED FLAGS (<red_flag_count>):
  <list each triggered RF message, one per line>
  (none) ← if zero flags

GREEN FLAGS (<green_flag_count>):
  <list each triggered GF message, one per line>
  (none) ← if zero flags

VERDICT: <Risk Level> — <Label>
RECOMMENDATION: <one of the phrases below>
══════════════════════════════════════════════
```

### 4.3 Recommendation Phrases (use exactly as written)

| Label | Recommendation |
|---|---|
| AVOID | "Do not enter. High probability of loss. Exit any existing position immediately." |
| HIGH RISK | "Extreme caution. Only risk capital you can afford to lose entirely." |
| CAUTION | "Mixed signals. Monitor closely before committing capital." |
| WATCH | "Early positive signals. Wait for confirmation before sizing up." |
| POSITIVE SIGNAL | "Momentum and liquidity support participation. Apply normal position sizing rules." |

---

## 5. Edge Cases & Null Handling

| Situation | Rule |
|---|---|
| `fdv` is `null` or `0` | Skip RF-01, RF-06, RF-08, GF-01. Note "FDV unavailable" in output. |
| `market_cap` is `null` | Skip RF-03, RF-08. Note "Market cap unavailable". |
| `pairCreatedAt` is `null` | Skip RF-06. |
| `boosts` field absent | Skip RF-09. |
| `volume.*` all zero | Trigger RF-07 automatically. |
| Multiple pairs returned | Evaluate the pair with the **highest `liquidity_usd`** as the primary pair. List secondary pairs as "Other pairs found: N". |

---

## 6. Scope Limitations

- These rules apply to meme coins and low-cap tokens only.
- Do not apply to stablecoins, wrapped assets, or LP tokens.
- Rules are based on snapshot data — they reflect current state, not future price.
- The AI must not make price predictions. Recommendations are risk labels only.
