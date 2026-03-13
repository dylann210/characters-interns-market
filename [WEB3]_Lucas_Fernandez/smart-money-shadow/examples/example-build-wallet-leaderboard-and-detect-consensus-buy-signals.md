# Example: Build Wallet Leaderboard + Detect Consensus Buy Signals

## User Prompt

> "Build a smart money leaderboard from the wallets we scored. Any consensus signals?"

---

## Agent Response

Found 6 scored wallet JSONs in `scripts/output/`. Building leaderboard...

```
python3 scripts/smart-money-generate-leaderboard-report.py scripts/output/
```

---

**SMART MONEY LEADERBOARD**
```
═══════════════════════════════════════════════════════════════
Rank  Wallet        Score  Tier     Win Rate  Avg ROI  Avg Entry
 1    7xKp...mN93    91    ELITE      78%     +6,200%   Day 0.4
 2    AbCd...Yz12    83    PROVEN     72%     +1,840%   Day 0.9
 3    QrSt...Uv34    76    PROVEN     65%     +920%     Day 1.3
 4    WxYz...Ab56    61    DECENT     55%     +280%     Day 2.1
 5    EfGh...Ij78    54    DECENT     50%     +190%     Day 2.8
 6    KlMn...Op90    38    UNPROVEN   41%     +74%      Day 4.2
═══════════════════════════════════════════════════════════════
```

---

**⚠️ CONSENSUS SIGNALS DETECTED**

```
⚠️  3 smart wallets currently hold $POPCAT
    → 7xKp...mN93 (ELITE), AbCd...Yz12 (PROVEN), QrSt...Uv34 (PROVEN)
    → All entered within the last 72h

⚠️  2 smart wallets entered $BOME in last 48h
    → 7xKp...mN93 (ELITE), WxYz...Ab56 (DECENT)
```

**Interpretation:**
- `$POPCAT` signal is strong — two PROVEN + one ELITE wallet converging. Worth monitoring.
- `$BOME` signal is weaker — one ELITE but the second is only DECENT tier.

---

**Wallet Spotlight — Rank #1 (ELITE)**
```
Wallet:   7xKp...mN93
Score:    91 / 100
Win Rate: 78%  (14 wins / 18 tokens)
Avg ROI:  +6,200%
Entry:    Avg Day 0.4 after launch (enters in first 10 hours)

Best trades:
  • BONK  — Entry: Day 0.1 — ROI: +12,880%
  • WIF   — Entry: Day 0.3 — ROI: +4,100%
  • MYRO  — Entry: Day 0.6 — ROI: +780%
```

---

Full interactive leaderboard saved to:
`scripts/output/smart-money-leaderboard-20240315.html`

Open in browser for charts, wallet drill-down, and current holdings map.

---

**Next steps:**

- "Find who else bought POPCAT early — expand the signal"
- "Score more wallets to improve consensus accuracy"
- "What did wallet 7xKp...mN93 buy in the last 7 days?"
