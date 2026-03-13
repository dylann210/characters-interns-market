# Position Health — Red Flags, Green Flags & Risk Level Patterns

## Red Flag Patterns (score penalties)

| Pattern | Detection Method | Severity | Score Impact |
|---------|-----------------|----------|-------------|
| Liquidity rug | LP tokens removed >30% in 1h | ⚫ CRITICAL | −50 pts |
| Dev wallet sells | Creator/deployer wallet sells any amount | 🔴 HIGH | −25 pts |
| Whale dump | Top 5 wallets sell >20% of their holdings | 🔴 HIGH | −30 pts |
| Holder exodus | Unique holders drops >15% in 24h | 🟠 MEDIUM | −15 pts |
| Volume cliff | Volume drops >70% vs 24h avg | 🟠 MEDIUM | −20 pts |
| Sell/buy ratio spike | Sells > 3× buys in last 1h | 🟡 LOW | −10 pts |
| Price/volume divergence | Price up but volume declining 3+ hours | 🟡 LOW | −8 pts |

---

## Green Flag Patterns (score bonuses)

| Pattern | Detection Method | Impact |
|---------|-----------------|--------|
| Whale accumulation | Top 10 wallets increase holdings 24h | +10 pts |
| Organic holder growth | Steady +5% unique holders daily | +10 pts |
| Volume surge (healthy) | Volume 3×+ avg without price dump | +5 pts |
| Community LP add | New LP added by non-dev wallets | +5 pts |
| Buy pressure dominance | Buys > 2× sells sustained 4h+ | +5 pts |

---

## Critical Instant-Exit Triggers

These override Health Score — exit regardless of overall score:

1. **Liquidity removal >50% in any 1h window** → immediate DUMP ALERT
2. **Dev/deployer wallet moves tokens** → immediate 🔴 DANGER
3. **Top holder (>10% supply) dumps entire position** → immediate 🔴 DANGER
4. **Honeypot detected** (0 sells in 30 min despite buys) → immediate ⚫ CRITICAL

---

## Risk Level Definitions

### 🟢 LOW RISK
- Health Score 80–100
- No red flags active
- Holder count growing or stable
- Liquidity locked or steadily growing

### 🟡 MODERATE RISK
- Health Score 60–79
- 1 minor red flag or 2+ yellow signals
- Volume slowing but not crashed
- Action: trail stop loss up, no new entries

### 🟠 HIGH RISK
- Health Score 40–59
- 1 major red flag OR 3+ minor flags
- Holder distribution concentrating at top
- Action: take profits, reduce position size

### 🔴 CRITICAL RISK
- Health Score 20–39
- 2+ major red flags
- Liquidity declining + whale selling simultaneously
- Action: exit majority, keep 5–10% moonbag max

### ⚫ EXIT NOW
- Health Score 0–19 OR instant-exit trigger hit
- Multiple critical signals simultaneously
- Action: market sell everything, do not wait

---

## Disclaimer

Signals based solely on on-chain data snapshots. Not financial advice.
Degen traders are solely responsible for their own decisions.
