# Exit Signal Scoring — Dimensions & Thresholds

## Health Score System

Each position scored 0–100. Lower = more danger = exit pressure increases.

---

## Scoring Dimensions (100 pts total)

| Dimension | Weight | Healthy (full pts) | Warning (half pts) | Danger (0 pts) |
|-----------|--------|-------------------|-------------------|----------------|
| Holder Trend | 25 | Unique holders ↑ 24h | Flat (±5%) | Dropped >10% 24h |
| Whale Behavior | 25 | Top 10 holders holding/accumulating | Sold <5% of holdings | Sold >10% supply |
| Liquidity Depth | 25 | Liquidity stable or increasing | Dropped <10% 24h | Dropped >20% 24h |
| Volume Momentum | 25 | Vol 24h > 7d avg | Vol ≈ 7d avg (±20%) | Vol < 50% of 7d avg |

---

## Exit Signal Levels

| Health Score | Signal | Action |
|-------------|--------|--------|
| 80–100 | 🟢 HEALTHY | Hold. No exit pressure detected. |
| 60–79 | 🟡 CAUTION | Tighten stop loss. Consider partial TP. |
| 40–59 | 🟠 WARNING | Take 50%+ profits. Set tight SL. |
| 20–39 | 🔴 DANGER | Exit majority. Keep small moonbag only. |
| 0–19 | ⚫ DUMP ALERT | Exit immediately. Multiple red flags active. |

---

## Default TP/SL Levels

User-overridable defaults based on entry price:

| Level | Multiplier | Action |
|-------|-----------|--------|
| TP1 | 2× entry | Take 25% |
| TP2 | 5× entry | Take 50% |
| TP3 | 10× entry | Take 75% remaining |
| SL | 0.5× entry | Cut loss (−50%) |

---

## Score Calculation Logic

```
health_score = holder_score + whale_score + liquidity_score + volume_score

holder_score:  +25 (growing) | +12 (flat) | +0 (declining >10%)
whale_score:   +25 (holding) | +12 (selling <5%) | +0 (selling >10%)
liquidity_score: +25 (stable) | +12 (drop <10%) | +0 (drop >20%)
volume_score:  +25 (above avg) | +12 (at avg) | +0 (below 50%)
```

Bonus/penalty modifiers applied on top (see position-health-indicators reference).

---

## Notes

- Score refreshes every 15 min by default (configurable)
- Score changes >20pts in 1 refresh = trigger immediate alert
- Historical score trend tracked for momentum analysis
- DUMP ALERT requires 2+ dimensions at 0 simultaneously
