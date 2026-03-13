# Example: Check Single Position Health (WIF, entry price provided)

## User Input

> "Check my WIF position. I bought at $0.50"

---

## Agent Action

Runs:
```bash
python3 skill_new/exit-strategy-ai/scripts/exit-check-position-health.py "EKpQGSJtjMFqKZ9KQanSqYXRcF8fBopzLHYxdM65zcjm" --entry-price 0.50
```

---

## Agent Output

```
🏥 Position Health: WIF (EKpQGS...zcjm)

Health Score: 61/100 — ⚠️ CAUTION

Dimension        Score    Status
──────────────────────────────────
Holder Trend     18/25    ✅ Growing steadily (+4.2% holders/24h)
Whale Behavior   14/25    ⚠️ Top 10 wallets hold 38% of supply
Liquidity Depth  17/25    ✅ $2.1M liquidity — healthy depth
Volume Momentum  12/25    ⚠️ Volume declining 22% vs 24h avg

⚠️ Red Flags:
  • WHALE_CONCENTRATION — top 10 wallets: 38%
  • VOLUME_DECLINING — vol/mcap ratio dropping

Exit Levels (entry: $0.50):
  TP1 → $1.00   (+100%)
  TP2 → $2.50   (+400%)
  TP3 → $5.00   (+900%)
  SL  → $0.25   (-50%)
  Current ROI: +124% 🎉  (current price: $1.12)
```

**Verdict:**
Some early weakness in volume and whale concentration. You're up 124% — consider taking partial profits at TP1 ($1.00). Tighten your stop to $0.75 to lock in gains. Keep a moonbag for TP3.

---

## Notes

- Health score 61 = CAUTION zone (60–79 range)
- Two red flags but no critical signals yet
- With 124% ROI, already past TP1 (2x) — consider partial exit
