# Smart Money Shadow

Find and track proven "smart money" wallets on Solana — wallets that consistently caught winning tokens early.

**vs whale trackers:** This skill filters by *quality* (win rate, ROI, early entry timing), not just wallet size. A wallet with $500 that caught 8 out of 10 tokens early outranks a $10M wallet that mostly holds blue chips.

---

## What It Does

- **DISCOVER** — Given a winning token, find the wallets that entered in its first hours
- **SCORE** — Analyze a wallet's full track record: win rate, avg ROI, entry speed tier
- **LEADERBOARD** — Rank scored wallets and detect consensus signals (multiple smart wallets converging on same token)

---

## Quick Start

```
# Step 1: Find who bought BONK early
"Who bought BONK early? Find the smart money behind it"

# Step 2: Score the interesting wallets
"Score this wallet: 7xKp...mN93"

# Step 3: Build leaderboard + see what they hold now
"Build a leaderboard from the wallets we scored. Any consensus signals?"
```

---

## User Requirements

### 1. Python 3.8+
```bash
python3 --version  # must be 3.8+
```

### 2. Install dependency
```bash
pip install requests
```

### 3. (Optional but recommended) Helius API Key
Free tier at [helius.dev](https://helius.dev) — eliminates Solscan rate limits, scores wallets 5–10x faster.

```bash
export HELIUS_API_KEY=your_key_here
```

Add to `~/.zshrc` or `~/.bashrc` to persist across sessions.

---

## Dev Setup

- Scripts located in `scripts/` — no compilation needed
- Output files saved to `scripts/output/` (JSON scores + HTML leaderboard)
- No database required — all data fetched live from DexScreener + Solscan APIs

---

## Limitations

- **Solana only** — EVM chains not supported
- **Solscan free tier** — 10 req/min; scoring one wallet takes 2–5 min
- **Historical depth** — tokens older than ~90 days may have incomplete trade history on Solscan
- **Not financial advice** — past smart money performance does not guarantee future results
