# Consensus Buy Signal Detection & Convergence Scoring

## Concept

"Consensus Buy" = when ≥2 smart money wallets independently buy the **same token**
within the same time window. The key word: **independently** — not a coordinated pump,
but multiple skilled traders arriving at the same conviction.

Single smart wallet buy = interesting.
Multiple elite wallets converging = actionable signal.

## Detection Algorithm

### Step 1: Collect Recent Buys per Wallet

For each wallet in smart money list (score ≥ 60 / tier PROVEN or ELITE):
- Fetch last 24–72h of buy activity (SPL transfers, `changeType == "inc"`)
- Filter: only tokens bought for first time or after a gap (not DCA into known position)
- Output: `{wallet_address, token_mint, buy_timestamp, estimated_usd_value}`

### Step 2: Group by Token Mint

```python
from collections import defaultdict

def find_consensus_buys(wallet_buys: list[dict], window_hours: int = 48) -> list[dict]:
    """
    wallet_buys: [{wallet, token_mint, buy_timestamp, tier, score}, ...]
    Returns tokens with ≥2 smart wallets buying within window.
    """
    now = time.time()
    cutoff = now - (window_hours * 3600)

    recent = [b for b in wallet_buys if b["buy_timestamp"] >= cutoff]

    # Group by token
    by_token = defaultdict(list)
    for buy in recent:
        by_token[buy["token_mint"]].append(buy)

    signals = []
    for mint, buyers in by_token.items():
        # Deduplicate: one entry per wallet per token
        unique_wallets = {b["wallet"]: b for b in buyers}
        if len(unique_wallets) < 2:
            continue

        signals.append({
            "token_mint": mint,
            "buyer_count": len(unique_wallets),
            "buyers": list(unique_wallets.values()),
            "earliest_buy": min(b["buy_timestamp"] for b in unique_wallets.values()),
            "latest_buy": max(b["buy_timestamp"] for b in unique_wallets.values()),
        })

    return sorted(signals, key=lambda x: x["buyer_count"], reverse=True)
```

### Step 3: Score Convergence Strength

```python
def score_convergence(signal: dict) -> dict:
    buyers = signal["buyers"]
    buyer_count = signal["buyer_count"]

    # Time spread: tighter = more independent conviction
    time_spread_hours = (signal["latest_buy"] - signal["earliest_buy"]) / 3600

    # Elite wallet count bonus
    elite_count = sum(1 for b in buyers if b["tier"] == "ELITE")
    proven_count = sum(1 for b in buyers if b["tier"] == "PROVEN")

    # Combine wallet scores
    combined_score = sum(b["score"] for b in buyers)

    # Strength classification
    if buyer_count >= 4 or (buyer_count >= 3 and elite_count >= 2):
        strength = "STRONG"
        badge = "🔴"
    elif buyer_count >= 3 or (buyer_count >= 2 and elite_count >= 1):
        strength = "MODERATE"
        badge = "🟡"
    else:
        strength = "WEAK"
        badge = "⚪"

    return {**signal, "strength": strength, "badge": badge,
            "elite_count": elite_count, "time_spread_hours": time_spread_hours,
            "combined_wallet_score": combined_score}
```

## Consensus Strength Reference

| # Smart Wallets | Elite Among Them | Strength | Badge | Suggested Action |
|-----------------|-----------------|----------|-------|-----------------|
| ≥ 4 | any | STRONG | 🔴 | High conviction — research immediately |
| 3 | ≥ 2 ELITE | STRONG | 🔴 | High conviction |
| 3 | < 2 ELITE | MODERATE | 🟡 | Notable — worth researching |
| 2 | ≥ 1 ELITE | MODERATE | 🟡 | Notable convergence |
| 2 | 0 ELITE | WEAK | ⚪ | Monitor only, don't act |

## Output Fields per Consensus Signal

```
Token:      BONK2 (mint: AbC...xyz)
Buyers:     3 wallets (2 ELITE 🏆, 1 PROVEN 🥈)
Strength:   MODERATE 🟡
Time span:  buys within 6.2 hours of each other
Avg entry:  $0.000042
Combined score: 247/300
Wallets:
  - Wallet A (ELITE, score 91) — bought 4h ago
  - Wallet B (ELITE, score 85) — bought 6h ago
  - Wallet C (PROVEN, score 71) — bought 2h ago
```

## False Positive Filters

Apply these to reduce noise before surfacing a signal:

1. **Token age check** — if token launched < 1h ago: flag as VERY_NEW risk, don't hide but warn
2. **Liquidity check** — DexScreener `liquidity.usd` < $10k → skip (too easy to manipulate)
3. **Honeypot heuristic** — if sell tax > 10% on-chain → skip
4. **Same-block buys** — if all buys in same block → likely coordinated/bot, reduce to WEAK
5. **Known scam list** — cross-check mint against community-maintained denylist (optional)

## Monitoring Window Options

| Window | Use Case | Trade-off |
|--------|----------|-----------|
| 12h | Fast alpha, very fresh | More noise, less confirmation |
| 24h | Balanced (default) | Good signal/noise ratio |
| 48h | Broader consensus | Might be late for micro-caps |
| 72h | Trend confirmation | Useful for mid-cap breakouts |

Default: **24h window** for memecoin plays, **48h** for mid-cap tokens.
