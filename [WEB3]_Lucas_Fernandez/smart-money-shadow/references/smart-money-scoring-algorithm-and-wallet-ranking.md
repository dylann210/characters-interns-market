# Smart Money Scoring Algorithm & Wallet Ranking

## Concept

A "smart money" wallet = one that has **proven early entry** on multiple high-ROI tokens.
NOT the biggest whale — the **best trader**. A wallet with $5k that turned 10 memecoins into 3-100x
beats a $10M whale with 1 good call and 20 rugs.

## Scoring Dimensions (100 points total)

| Dimension | Weight | Criteria |
|-----------|--------|----------|
| Win Rate | 30pts | % tokens bought that reached ≥2x ROI |
| Average ROI | 25pts | Mean ROI across winning trades |
| Entry Timing | 25pts | How early vs ATH on average |
| Consistency | 20pts | Volume of winning trades (track record depth) |

### Win Rate (30 pts)
- > 60% win rate → **30 pts**
- 40–60% win rate → **20 pts**
- < 40% win rate → **10 pts**

*Win = token reached ≥2x from wallet's avg buy price*

### Average ROI (25 pts)
- > 10x average on winners → **25 pts**
- 5–10x → **20 pts**
- 2–5x → **15 pts**
- < 2x → **5 pts**

*Calculated on completed trades (sold) + open positions using current price*

### Entry Timing (25 pts)
- Entered in **top 10% of price range** before ATH → **25 pts**
- Top 25% → **15 pts**
- Top 50% → **8 pts**
- After 50% of ATH already in → **3 pts**

*Formula: `entry_percentile = buy_price / ath_price`*
*Lower percentile = earlier entry = better score*

### Consistency (20 pts)
- ≥ 10 winning trades → **20 pts**
- 5–9 winning trades → **10 pts**
- 2–4 winning trades → **5 pts**
- < 2 winning trades → **0 pts** (insufficient track record)

## Smart Money Tiers

| Score | Tier | Badge | Meaning |
|-------|------|-------|---------|
| 80–100 | ELITE | 🏆 | Top-tier alpha wallet — follow closely |
| 60–79 | PROVEN | 🥈 | Consistent winner — worth monitoring |
| 40–59 | DECENT | 🥉 | Some good calls, some noise |
| 0–39 | UNPROVEN | ⚫ | Poor track record or insufficient data |

## Disqualification Rules (Red Flags)

Exclude wallet entirely from ranking if any condition met:

1. **Bot/Contract** — address is a program (not EOA). Check via `account/meta` type field.
2. **Wash trading** — buys and sells same token ≥3 times within 24h window.
3. **Thin data** — fewer than 5 total distinct token trades → skip, label as "insufficient data".
4. **Bundler pattern** — always buys in same block as token launch (sniper bot) → exclude.

## Scoring Implementation Notes

```python
def score_wallet(trades: list[dict]) -> dict:
    """
    trades: list of {token_mint, buy_price, sell_price_or_current, ath_price, timestamp}
    Returns: {score: int, tier: str, win_rate: float, avg_roi: float}
    """
    if len(trades) < 5:
        return {"score": 0, "tier": "UNPROVEN", "reason": "insufficient_data"}

    wins = [t for t in trades if t["sell_price_or_current"] / t["buy_price"] >= 2.0]
    win_rate = len(wins) / len(trades)

    avg_roi = sum(t["sell_price_or_current"] / t["buy_price"] for t in wins) / max(len(wins), 1)

    avg_entry_pct = sum(t["buy_price"] / t["ath_price"] for t in trades) / len(trades)

    # Score each dimension
    wr_score = 30 if win_rate > 0.6 else (20 if win_rate > 0.4 else 10)
    roi_score = 25 if avg_roi > 10 else (20 if avg_roi > 5 else (15 if avg_roi > 2 else 5))
    timing_score = 25 if avg_entry_pct < 0.1 else (15 if avg_entry_pct < 0.25 else (8 if avg_entry_pct < 0.5 else 3))
    consistency_score = 20 if len(wins) >= 10 else (10 if len(wins) >= 5 else (5 if len(wins) >= 2 else 0))

    total = wr_score + roi_score + timing_score + consistency_score
    tier = "ELITE" if total >= 80 else ("PROVEN" if total >= 60 else ("DECENT" if total >= 40 else "UNPROVEN"))

    return {"score": total, "tier": tier, "win_rate": win_rate, "avg_roi": avg_roi}
```

## Leaderboard Refresh Strategy

- Full rescore: once per 24h (expensive — reads all trades)
- Incremental: check recent activity every 4h, update only changed wallets
- Cache scored wallets in local JSON: `~/.smart_money_cache.json`
- Seed wallet list: start from known alpha callers, expand via "co-buyer" network
  (if wallet X and wallet Y often buy same tokens early, Y is candidate for list)
