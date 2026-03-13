# Example: The Auditor — High-Risk Rug Pull Flag for Low-Liquidity Coin ($SCAM)

> Illustrates **Mode 2 (Auditor)** of the DexScreener skill.
> The user asks about a specific low-liquidity coin. The AI runs the analytics script,
> applies all rules from `risk-assessment-rules.md` mechanically, and issues an AVOID verdict.

---

## Conversation

**User:**
> Can you check $SCAM for me? Someone in my Telegram group is shilling it hard.

---

**AI (mode detection):**

Intent: specific token name `$SCAM` + "check" → **Auditor mode**. Running token audit.

```bash
python3 scripts/dexscreener-fetch-pair-and-token-analytics.py \
  --mode search_pairs \
  --query "SCAM" \
  --chain solana
```

*(Script queries DexScreener pairs API and returns JSON. Multiple pairs found — AI selects the one with highest `liquidity_usd` as primary per rules Section 5.)*

---

**AI (risk assessment output):**

```
══════════════════════════════════════════════
RISK ASSESSMENT: SCAM / 7xK9...f3Qp
Chain: solana | DEX: raydium
Price: $0.00000412 | MCap: $164,800 | FDV: $4,120,000
Liquidity: $3,240 | 24h Vol: $18,700
──────────────────────────────────────────────
RED FLAGS (6):

  🚨 RF-02: Liquidity ($3,240) below $10,000. Extreme rug risk — any large sell crashes price.
  ⚠️ RF-01: Liquidity ($3,240) is under 10% of FDV ($4,120,000). Pool can be drained cheaply.
  ⚠️ RF-06: Pair is under 24h old with FDV of $4,120,000. Early hype — team may dump before liquidity builds.
  ⚠️ RF-08: FDV ($4,120,000) is 10× market cap ($164,800). Large undistributed supply — unlock events can crash price.
  ⚠️ RF-09: Token has active paid boosts but only $3,240 liquidity. Marketing without backing — common shill pattern.
  ⚠️ RF-04: 1h sells (312) are 3× buys (94). Active dump in progress.

GREEN FLAGS (0):
  (none)

VERDICT: CRITICAL — AVOID
RECOMMENDATION: Do not enter. High probability of loss. Exit any existing position immediately.
══════════════════════════════════════════════
```

Other pairs found: 2 (evaluated highest-liquidity pair as primary)

---

**What Happened (Workflow Summary)**

1. User signal: specific token name `$SCAM` + "check" → AI classifies as **Auditor mode**.
2. AI runs `dexscreener-fetch-pair-and-token-analytics.py --mode search_pairs --query "SCAM" --chain solana`.
3. Multiple pairs returned; AI selects the pair with the highest `liquidity_usd` as primary (per Section 5 null-handling rules).
4. AI applies all 9 red flag rules and all 6 green flag rules **mechanically** — no guessing, no softening.
5. Rules triggered:
   - **RF-02** (CRITICAL): `liquidity_usd ($3,240) < $10,000`
   - **RF-01** (HIGH): `$3,240 < $4,120,000 × 0.10 = $412,000`
   - **RF-06** (MEDIUM): pair age < 24h AND FDV > $1,000,000
   - **RF-08** (MEDIUM): `$4,120,000 > $164,800 × 10`
   - **RF-09** (MEDIUM): `boosts_active > 0` AND `liquidity_usd < $20,000`
   - **RF-04** (HIGH): `312 sells > 94 buys × 3.0 = 282`
6. `net_score = 0 green − 6 red = −6` → **CRITICAL / AVOID**
7. AI outputs exact format from Section 4.2. Does **not** predict price, does **not** soften verdict.
8. Telegram shill context is noted by the user but has no effect on the mechanical assessment.
