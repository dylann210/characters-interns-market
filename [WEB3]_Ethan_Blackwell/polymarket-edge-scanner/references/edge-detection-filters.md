# Edge Detection Filters

5 signal types for identifying mispriced or inefficient Polymarket markets.

---

## 1. Pair Cost Arbitrage

**What it is:** YES + NO prices for the same market sum to less than $1.00, creating risk-free profit.

**Threshold:** YES_price + NO_price < $0.97 (after ~1-2% gas/fee buffer)

**Why it signals edge:**
Polymarket YES + NO should always sum to exactly $1.00. When they don't, liquidity imbalance or stale quotes create a direct arbitrage: buy both sides for < $1.00, collect $1.00 at resolution.

**How to detect:**
```
sum = market.outcomes[YES].price + market.outcomes[NO].price
if sum < 0.97: flag as PAIR_COST_ARB
```

**False positive risks:**
- Thin order books: mid price ≠ executable price; slippage kills the arb
- Markets near resolution with disputed outcomes (both sides legitimately < $1)
- Fee structures eating the spread

**Combine with:** Check `volume` > $5K to confirm executable liquidity.

---

## 2. Momentum Divergence

**What it is:** Price moved sharply but volume didn't follow — suggests thin manipulation or noise rather than genuine information.

**Threshold:** Price Δ > 10% in last 24h AND volume < rolling 7-day average

**Why it signals edge:**
Real information-driven moves attract volume. A large price swing on low volume often means a single large order moved a thin book — price will likely revert once normal flow resumes.

**How to detect:**
```
price_delta = abs(current_price - price_24h_ago) / price_24h_ago
if price_delta > 0.10 and current_volume < avg_7d_volume: flag as MOMENTUM_DIV
```

**False positive risks:**
- Genuine breaking news with delayed volume (volume catches up in hours)
- Low-liquidity markets where any trade = large % move
- Weekend/holiday low-volume periods skewing average

**Combine with:** Verify no recent news event; check order book depth.

---

## 3. Resolution Edge

**What it is:** Market resolving within 72h but price hasn't converged toward 0¢ or 100¢ — mispricing relative to near-certain outcome.

**Threshold:** Resolution ≤ 72h away AND price in 15¢–85¢ range

**Why it signals edge:**
As resolution approaches, uncertainty should collapse. A market resolving tomorrow at 50¢ means either the market is genuinely uncertain (rare for verifiable events) or participants haven't updated on available information.

**How to detect:**
```
hours_to_resolve = (end_date - now) / 3600
if hours_to_resolve <= 72 and 0.15 <= price <= 0.85: flag as RESOLUTION_EDGE
```

**False positive risks:**
- Truly ambiguous outcomes (e.g., "Will X happen by EOD?" with unclear criteria)
- Markets where resolution criteria are disputed
- Binary events that remain uncertain until the last moment (sports, elections)

**Combine with:** Manual check of resolution criteria clarity.

---

## 4. First-Mover

**What it is:** Newly created market with low volume — early price set by one or few participants, likely miscalibrated.

**Threshold:** Market created ≤ 7 days ago AND total volume < $10,000

**Why it signals edge:**
Initial market prices are often anchored by the creator or first few traders without broad information aggregation. Early movers who've done research can exploit stale priors before the crowd corrects.

**How to detect:**
```
days_old = (now - created_at) / 86400
if days_old <= 7 and total_volume < 10000: flag as FIRST_MOVER
```

**False positive risks:**
- Markets intentionally seeded at correct price by informed creator
- Niche markets that stay low-volume indefinitely (no correction coming)
- Low volume because event is far out and price is already efficient

**Combine with:** Compare price to base rate / prior probability of similar past events.

---

## 5. Contention

**What it is:** Price oscillating around 50¢ with high trade frequency — market is being actively contested, implying high uncertainty AND high information flow.

**Threshold:** Price in 40¢–60¢ range AND trade count > 2× market average in last 24h

**Why it signals edge:**
High contention around 50¢ means informed traders disagree. This is not an arb — it's a signal to do research: whoever has better information wins. High trade count confirms active attention.

**How to detect:**
```
if 0.40 <= price <= 0.60 and trade_count_24h > 2 * avg_trade_count: flag as CONTENTION
```

**False positive risks:**
- Random noise around 50¢ with no real information asymmetry
- Market makers artificially inflating trade count
- Genuine 50/50 events (coin flip equivalent) — no edge exists

**Combine with:** News search, sentiment analysis, or domain expertise to find the actual informational edge.

---

## Combining Filters

| Priority | Combination | Signal Strength |
|----------|-------------|-----------------|
| Highest | PAIR_COST_ARB alone | Mechanical arb — act fast |
| High | RESOLUTION_EDGE + low trade count | Market hasn't repriced yet |
| Medium | FIRST_MOVER + base rate divergence | Research-based edge |
| Medium | MOMENTUM_DIV + no news | Reversion play |
| Lower | CONTENTION alone | Needs additional research |

Stacking 2+ filters on same market = stronger conviction signal.
