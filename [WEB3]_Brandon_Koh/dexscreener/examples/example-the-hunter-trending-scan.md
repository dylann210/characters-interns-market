# Example: The Hunter — Trending Token Scan

> Illustrates **Mode 1 (Hunter)** of the DexScreener skill.
> The user asks for trending coins. The AI runs the trending script, parses the output, and highlights the strongest momentum token.

---

## Conversation

**User:**
> What are the hottest tokens on Solana right now? Show me the top boosted ones.

---

**AI (mode detection):**

Intent: "hottest", "top boosted" → **Hunter mode**. Running trending scan.

```bash
python3 scripts/dexscreener-fetch-trending-boosted-tokens.py --mode top_boosted --limit 5
```

*(Script fetches top boosted pairs from DexScreener public API and returns JSON.)*

---

**AI (parsed output — markdown table):**

Here are the **top boosted tokens** on Solana right now, sorted by liquidity:

| # | Token | Chain / DEX | Price (USD) | Liquidity | 24h Volume | 24h Change | Boosts |
|---|---|---|---|---|---|---|---|
| 1 | **BONK** | solana / raydium | $0.00002341 | $2,140,000 | $18,700,000 | +12.4% | 8 |
| 2 | **WIF** | solana / raydium | $0.8821 | $1,890,000 | $14,200,000 | +8.7% | 5 |
| 3 | **POPCAT** | solana / orca | $0.1243 | $740,000 | $5,900,000 | +21.3% | 12 |
| 4 | **MYRO** | solana / raydium | $0.03412 | $310,000 | $2,100,000 | +4.1% | 3 |
| 5 | **TURBO** | solana / raydium | $0.00891 | $8,200 | $41,000 | -3.2% | 6 |

> ⚠️ **LOW LIQ** — TURBO: Liquidity is only $8,200 (below $10,000 threshold).

---

**Strongest Momentum: POPCAT**

POPCAT stands out with the highest 24h price change (+21.3%) across all timeframes, the most active boost count (12), and solid liquidity ($740,000) to support the move. Volume-to-liquidity ratio is healthy at ~8×, suggesting genuine buying pressure rather than thin-pool manipulation.

---

Want me to **audit any of these tokens** for rug-pull risk?
Just give me a token name or contract address and I'll run a full risk check.

---

## What Happened (Workflow Summary)

1. User signal `"hottest"` + `"top boosted"` → AI classifies as **Hunter mode** (no ambiguity, no prompt needed).
2. AI runs `dexscreener-fetch-trending-boosted-tokens.py --mode top_boosted --limit 5`.
3. Script returns JSON; AI parses and renders a sorted markdown table.
4. TURBO flagged automatically: `liquidity_usd ($8,200) < $10,000` → "LOW LIQ" label.
5. AI highlights POPCAT as strongest momentum based on multi-signal analysis (price change, boost count, liquidity, volume ratio).
6. AI offers Auditor follow-up — does **not** auto-run both modes.
