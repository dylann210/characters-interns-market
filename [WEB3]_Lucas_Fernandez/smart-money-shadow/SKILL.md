---
name: smart-money-shadow
description: >
  Find and track proven "smart money" wallets on Solana — wallets that caught winning tokens early.
  Score wallets by win rate, ROI, and entry timing. Detect consensus buy signals when multiple smart wallets converge.
  Activate when: "smart money", "find early buyers", "who bought early", "wallet leaderboard",
  "copy trade", "alpha wallets", "consensus buy", "shadow wallets".
character: Lucas Fernandez
---

# Smart Money Shadow

Track and score proven Solana wallets that caught winners early. Three modes: discover who bought a token early, score individual wallet performance, or generate a leaderboard with consensus buy signals.

---

## Modes

| Mode | Trigger keywords | What it does |
|------|-----------------|--------------|
| DISCOVER | "who bought early", "find buyers", "early buyers of [TOKEN]" | Find wallets that entered a winning token in its first hours |
| SCORE | wallet address + "score", "analyze wallet", "track record" | Score a wallet's historical win rate, avg ROI, and tier |
| LEADERBOARD | "leaderboard", "top wallets", "consensus", "what are smart wallets buying" | Rank scored wallets + detect consensus buy signals |

---

## Mode 1: DISCOVER — Find Early Buyers of a Token

**When to activate:** User mentions a token name or mint address and asks who bought early, found it first, or is behind it.

**Step 1:** Ask user for the winning token.
- "What token do you want to trace? Give me the name (e.g. BONK) or the mint address."

**Step 2:** Resolve to mint address if only name given, then run:
```
python3 {baseDir}/scripts/smart-money-find-early-buyers.py "{MINT}" --top 20
```
Replace `{baseDir}` with the absolute path to `skill_new/smart-money-shadow`.

**Step 3:** Parse the JSON output. Present as table:

| # | Wallet | First Buy | Entry Amount | Est. Current Value | Est. ROI |
|---|--------|-----------|-------------|-------------------|---------|
| 1 | AbCd...XyZ1 | 2024-01-02 03:14 UTC | 2.4 SOL | ~$18,200 | +7,480% |

- Truncate wallet addresses: first 4 + "..." + last 4 chars.
- Sort by earliest first-buy timestamp.

**Step 4:** Offer next steps:
- "Want me to score any of these wallets? Paste the address and I'll analyze their full track record."
- "Or should I score all top 5 and build a leaderboard?"

---

## Mode 2: SCORE — Analyze a Single Wallet

**When to activate:** User provides a Solana wallet address (44-char base58) and asks to score, analyze, or check its track record.

**Warning:** Inform user upfront:
> "Scoring takes 2–5 minutes due to Solscan rate limits (10 req/min on free tier). I'll update you as it runs."

**Run:**
```
python3 {baseDir}/scripts/smart-money-score-wallet-performance.py "{WALLET}"
```

**Parse JSON output and present:**

```
Wallet: AbCd...XyZ1
Score:  78 / 100
Tier:   PROVEN  (ELITE ≥80 | PROVEN 60–79 | DECENT 40–59 | UNPROVEN <40)

Win Rate:   71%  (12 wins / 17 tokens)
Avg ROI:    +340%
Avg Entry:  Day 1.8 after launch

Top 3 trades:
  • BONK  — Entry: Day 0.5 — ROI: +4,200%
  • WIF   — Entry: Day 1.2 — ROI: +890%
  • MYRO  — Entry: Day 0.8 — ROI: +320%
```

**Verdict:**
- ELITE → "This is a top-tier early detector. Strong follow candidate."
- PROVEN → "Solid track record. Worth monitoring — not guaranteed alpha."
- DECENT → "Hit-and-miss. Check individual trade quality before following."
- UNPROVEN → "Not enough data or too many losses. Don't copy blindly."

Score JSON auto-saved to `scripts/output/wallet-score-{ADDRESS_SHORT}-{date}.json`.

---

## Mode 3: LEADERBOARD — Rank Wallets + Consensus Signals

**When to activate:** User asks for a leaderboard, wants to see what top wallets are buying, or mentions "consensus."

**Prerequisite:** At least 3 wallet score JSONs must exist in `scripts/output/`. If fewer, prompt:
> "I need scores for at least 3 wallets first. Run SCORE mode on wallets you want to rank."

**Run:**
```
python3 {baseDir}/scripts/smart-money-generate-leaderboard-report.py {baseDir}/scripts/output/
```

**Present in chat — top 5 wallets:**

```
SMART MONEY LEADERBOARD
═══════════════════════════════════════════════
Rank  Wallet        Score  Tier     Win Rate  Avg ROI
 1    AbCd...XyZ1    87    ELITE      74%     +580%
 2    EfGh...Mn12    79    PROVEN     68%     +290%
 3    OpQr...St34    71    PROVEN     61%     +210%
 4    UvWx...Yz56    58    DECENT     52%     +88%
 5    AbCd...Ef78    47    DECENT     48%     +62%
```

**Consensus Buy Signals** — highlight if ≥2 wallets share a current holding:
```
⚠️  CONSENSUS SIGNAL: 3 smart wallets currently hold $POPCAT
⚠️  CONSENSUS SIGNAL: 2 smart wallets entered $BOME in last 48h
```

**Inform user:**
> "Full interactive leaderboard saved to `scripts/output/smart-money-leaderboard-{date}.html` — open in browser for charts and wallet drill-down."

---

## Typical Workflow

```
Step 1 — DISCOVER
  "Find who bought BONK early"
  → Get list of 20 early buyers with ROI estimates

Step 2 — SCORE
  "Score the top 5 wallets from that list"
  → Run score on each, get tier + track record per wallet

Step 3 — LEADERBOARD
  "Build a leaderboard from those wallets"
  → Rank them + see consensus signals on what they hold NOW
```

---

## Troubleshooting

**Solscan 429 / rate limit:**
Script auto-waits 60s and retries once. If it fails again, wait 5 minutes before re-running. Set `HELIUS_API_KEY` env var to bypass Solscan and use Helius RPC (much faster).

**DexScreener: token not found:**
Token not listed on DexScreener yet. Paste the mint address directly instead of the token name.

**Scoring takes too long:**
Solscan free API = 10 req/min. Each wallet needs 2–5 min. For faster results: `export HELIUS_API_KEY=your_key_here` before running.

**No consensus signals in leaderboard:**
Need ≥5 scored wallets to detect meaningful convergence. Score more wallets and re-run leaderboard.

**Python module missing:**
```
pip install requests
```

**Empty output / no trades found:**
Token may be too new or too old for Solscan's indexed history. Memecoins older than 90 days may have gaps.
