# pump-fun-scanner

Scan pump.fun for new Solana memecoin launches **before** they graduate to Raydium DEX.
Score snipe potential using bonding curve position, creator reputation, and momentum signals.

**Character:** Lucas Fernandez — Crypto-native degen, Solana ecosystem specialist

---

## What It Does

- Fetches tokens launched in the last N hours from pump.fun's API
- Ranks by bonding curve progress (optimal snipe zone: 50–80%)
- Scores creator wallets for reputation and rug risk
- Generates a scored HTML report with snipe potential ratings (HIGH / MEDIUM / LOW / AVOID)

---

## Quick Start

```bash
# 1. Scan latest launches (last 6 hours)
"scan pump.fun for new launches in the last 6 hours"

# 2. Audit a specific creator wallet
"audit creator wallet 7xKX..."

# 3. Full pipeline report
"generate a full snipe report for today's launches"
```

---

## Modes

| Mode | Trigger | Output |
|------|---------|--------|
| **SCAN** | "scan", "new launches", "what's launching" | Ranked markdown table |
| **AUDIT** | wallet address, "audit this token" | Creator score + verdict |
| **REPORT** | "full report", "snipe report" | Top 5 summary + HTML file |

---

## User Requirements

Things **you** need to set up:

**Required (SCAN mode):**
- Nothing — pump.fun public API requires no key

**Required (AUDIT + REPORT modes):**
1. Get a free Helius API key at [https://dev.helius.xyz](https://dev.helius.xyz)
2. Set the environment variable:
   ```bash
   export HELIUS_API_KEY=your_key_here
   ```
   Or add to `~/.zshrc` / `~/.bashrc` to persist across sessions.

---

## Dev Setup

Dependencies already installed by the dev team:

```bash
pip install requests
```

Scripts location: `skill_new/pump-fun-scanner/scripts/`
Output location: `skill_new/pump-fun-scanner/scripts/output/`

---

## Limitations

- pump.fun API is unofficial — subject to rate limits (429) and breaking changes
- Solana / pump.fun only — no Ethereum or other chains
- Creator scoring requires Helius API key (free tier available)
- Bonding curve % is estimated from virtual SOL reserves, not exact
- Graduated tokens (already on Raydium) are flagged but not analyzed — use dexscreener for those
- **Not financial advice.** Memecoins are high-risk. Do your own research.
