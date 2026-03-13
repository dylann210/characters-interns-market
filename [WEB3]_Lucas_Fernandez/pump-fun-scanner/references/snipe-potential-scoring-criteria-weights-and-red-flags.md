# Snipe Potential Scoring — Criteria, Weights & Red Flags

## Overview
Composite score 0–100 across 4 dimensions. Higher = stronger snipe signal.
Each dimension scored independently, then summed. Red flag penalties applied after.

---

## Scoring Dimensions (100 pts total)

### 1. Bonding Curve Progress (25 pts)
How close the token is to graduating to Raydium.

| Curve % | Score | Rationale |
|---------|-------|-----------|
| 50–80% | 25 | Sweet spot — enough momentum, still time to enter |
| 30–49% | 18 | Early but showing traction |
| 80–90% | 12 | Risky — may graduate before you buy |
| 20–29% | 10 | Very early, low conviction signal |
| >90% | 5 | Too late for pre-graduation play |
| <20% | 3 | Just launched, no signal yet |

```python
def score_bonding_curve(pct: float) -> int:
    if 50 <= pct <= 80: return 25
    if 30 <= pct < 50: return 18
    if 80 < pct <= 90: return 12
    if 20 <= pct < 30: return 10
    if pct > 90: return 5
    return 3  # < 20%
```

---

### 2. Creator Reputation (25 pts)
Track record of the wallet that deployed the token.

| Signal | Score | Notes |
|--------|-------|-------|
| First token ever deployed | 15 | Unknown — neutral, not penalized |
| 1–3 prior tokens, no rugs | 25 | Small history, clean |
| 4–10 prior tokens, no rugs | 20 | Experienced, slight caution |
| >10 prior tokens | 10 | Prolific deployer = factory risk |
| Any confirmed rug in history | 0 | Immediate disqualify for this dimension |
| Wallet age < 7 days | 8 | Fresh wallet = higher risk |
| Wallet age > 90 days | +5 bonus | Add to base score, cap at 25 |

```python
def score_creator(prior_tokens: int, has_rug: bool, wallet_age_days: int) -> int:
    if has_rug:
        return 0
    if prior_tokens == 0:
        base = 15
    elif prior_tokens <= 3:
        base = 25
    elif prior_tokens <= 10:
        base = 20
    else:
        base = 10
    if wallet_age_days < 7:
        base = min(base, 8)
    elif wallet_age_days > 90:
        base = min(base + 5, 25)
    return base
```

---

### 3. Holder Distribution (25 pts)
Concentration risk — are whales setting up a dump?

| Signal | Score |
|--------|-------|
| Top 10 holders < 30% supply | 25 |
| Top 10 holders 30–50% supply | 18 |
| Top 10 holders 50–70% supply | 10 |
| Top 10 holders > 70% supply | 3 |
| Top 1 holder > 50% supply | 0 |

Also check: bonding curve contract itself should hold majority early on — exclude it from holder calc.

```python
def score_holder_distribution(top10_pct: float, top1_pct: float) -> int:
    if top1_pct > 50:
        return 0
    if top10_pct < 30: return 25
    if top10_pct < 50: return 18
    if top10_pct < 70: return 10
    return 3
```

---

### 4. Momentum (25 pts)
Trade velocity, volume trend, buyer quality.

| Signal | Score | Notes |
|--------|-------|-------|
| >20 trades/hour AND >10 unique buyers | 25 | Strong momentum |
| 10–20 trades/hour, 5–10 unique buyers | 18 | Healthy traction |
| 5–10 trades/hour, 3–5 unique buyers | 12 | Emerging signal |
| <5 trades/hour | 5 | Weak, wait for more data |
| 0 unique buyers after 1h | 0 | Dead on arrival |
| Volume trending UP (last 30 min > prior 30 min) | +3 bonus | Cap at 25 |

```python
def score_momentum(trades_per_hour: float, unique_buyers: int, volume_trending_up: bool) -> int:
    if unique_buyers == 0:
        return 0
    if trades_per_hour > 20 and unique_buyers > 10:
        base = 25
    elif trades_per_hour >= 10 and unique_buyers >= 5:
        base = 18
    elif trades_per_hour >= 5 and unique_buyers >= 3:
        base = 12
    else:
        base = 5
    if volume_trending_up:
        base = min(base + 3, 25)
    return base
```

---

## Snipe Potential Rating

```python
def get_rating(score: int) -> tuple[str, str]:
    if score >= 75: return "🔴 HIGH",   "Ape-worthy — multiple strong signals"
    if score >= 50: return "🟡 MEDIUM", "Watch closely — some positive signs"
    if score >= 25: return "⚪ LOW",    "Skip or monitor only"
    return "⚫ AVOID", "Red flags detected"
```

| Score | Rating | Suggested Action |
|-------|--------|-----------------|
| 75–100 | 🔴 HIGH | Ape-worthy — enter now or set alert |
| 50–74 | 🟡 MEDIUM | Watch closely, wait for confirmation |
| 25–49 | ⚪ LOW | Monitor only, skip unless nothing else |
| 0–24 | ⚫ AVOID | Red flags — pass |

---

## Red Flag Penalties (applied after dimension scoring)

These are hard deductions on the TOTAL score:

| Red Flag | Penalty | Detection Method |
|----------|---------|-----------------|
| Creator has confirmed rug pull history | −25 pts | Creator dimension returns 0 + extra deduct |
| Top 1 holder > 50% supply (non-curve) | −20 pts | Holder dimension + extra signal |
| 0 unique buyers after 60 min of launch | −15 pts | Momentum = 0 + extra deduct |
| Token name/symbol exact copy of top-100 token | −10 pts | String match against known list |
| Wallet funded from known scam address | −15 pts | Cross-ref blacklist (manual/community) |

```python
def apply_red_flag_penalties(base_score: int, flags: dict) -> int:
    score = base_score
    if flags.get("creator_rug_history"):     score -= 25
    if flags.get("top1_holder_over_50pct"):  score -= 20
    if flags.get("zero_buyers_after_1h"):    score -= 15
    if flags.get("name_copy_known_token"):   score -= 10
    if flags.get("funded_from_scam_wallet"): score -= 15
    return max(score, 0)  # floor at 0
```

---

## Final Score Calculation

```python
def calculate_snipe_score(data: dict) -> dict:
    dim1 = score_bonding_curve(data["bonding_curve_pct"])
    dim2 = score_creator(data["prior_tokens"], data["has_rug"], data["wallet_age_days"])
    dim3 = score_holder_distribution(data["top10_pct"], data["top1_pct"])
    dim4 = score_momentum(data["trades_per_hour"], data["unique_buyers"], data["volume_up"])

    raw = dim1 + dim2 + dim3 + dim4
    final = apply_red_flag_penalties(raw, data.get("flags", {}))
    rating, label = get_rating(final)

    return {
        "score": final,
        "rating": rating,
        "label": label,
        "breakdown": {
            "bonding_curve": dim1,
            "creator": dim2,
            "holders": dim3,
            "momentum": dim4,
        }
    }
```

---

## Notes & Caveats
- Scores are signals, not guarantees. Memecoins are inherently high-risk.
- Bonding curve % calculation is approximate — treat ±5% as margin of error.
- Creator rug detection relies on Helius data quality; false negatives possible.
- "Unique buyers" dedup should exclude bot patterns (same wallet buy/sell within 1 min).
