---
name: pump-fun-scanner
description: >
  Scan pump.fun for new Solana memecoin launches before DEX graduation.
  Score snipe potential by bonding curve progress, creator reputation, and momentum.
  Activate when: "scan pump.fun", "new launches", "memecoin scanner", "snipe tokens",
  "what's launching", "pump fun", "pre-graduation tokens", "bonding curve".
character: Lucas Fernandez
---

# pump-fun-scanner

Scan pump.fun for new Solana memecoins before they graduate to Raydium. Score snipe
potential using bonding curve position, creator reputation, and momentum signals.

## Modes

| Mode | Trigger | Action |
|------|---------|--------|
| SCAN | "scan", "new launches", "what's launching" | Fetch recent launches → ranked table |
| AUDIT | Specific token mint or creator address | Creator score + bonding curve analysis |
| REPORT | "full report", "snipe report" | Full pipeline: fetch → score → HTML |

---

## Mode 1: SCAN — New Launches

Triggered by: "scan pump.fun", "new launches", "what's launching", "show me tokens"

### Steps

1. Ask for time window and limit if not specified (defaults: 6h, 30 tokens):
   > "How many hours back should I scan? (default: 6h, max 48h)"

2. Run fetch script:
   ```
   cd {baseDir}/scripts && python3 pump-fun-fetch-new-launches.py --hours {N} --limit {N} --output output/
   ```

3. Parse the output JSON from `scripts/output/pump-fun-launches-*.json`

4. Present as markdown table sorted by `bonding_curve_progress` descending:

   | Token | Symbol | Bonding % | Mkt Cap (USD) | Age | Status |
   |-------|--------|-----------|---------------|-----|--------|
   | ...   | ...    | ...       | ...           | ... | ...    |

   - Flag `complete: true` tokens as **GRADUATED** — use dexscreener for on-chain audit
   - Tokens at 80–95% bonding curve: flag as **CLOSE TO GRADUATION**

5. After table, offer:
   > "Want a full snipe report with creator scoring? Or audit a specific token?"

---

## Mode 2: AUDIT — Creator Reputation

Triggered by: providing a Solana wallet/mint address, "audit this token", "check creator"

### Steps

1. If user gives token mint (not creator wallet), note: creator wallet must be extracted
   from the launches JSON or user must provide it directly.

2. Run creator score script (requires `HELIUS_API_KEY`):
   ```
   cd {baseDir}/scripts && python3 pump-fun-score-creator-wallet.py {CREATOR_WALLET} --output output/
   ```

3. Parse `output/creator-score-{wallet_short}.json` and present:

   **Creator Reputation: {wallet_short}...**
   - Score: {score}/25
   - Prior tokens deployed: {prior_tokens}
   - Wallet age: {wallet_age_days} days
   - Rug pattern detected: {yes/no}

   **Flags:**
   - Serial deployer (>10 tokens): {yes/no}
   - Fresh wallet (<7 days): {yes/no}

4. Cross-reference with bonding curve data if available from a recent SCAN.

5. Give verdict:
   - Score 20-25 → **APE** — Strong creator history, low risk signals
   - Score 13-19 → **WATCH** — Moderate rep, verify momentum before entry
   - Score 8-12  → **SKIP** — Weak signals, better opportunities elsewhere
   - Score 0-7 or rug detected → **AVOID** — High risk of loss

---

## Mode 3: REPORT — Full Snipe Pipeline

Triggered by: "full report", "snipe report", "generate report", "pipeline"

### Steps

1. Confirm parameters:
   > "Run full pipeline? I'll fetch last 6h launches, score top creators, and generate HTML report."

2. Step 1 — Fetch launches:
   ```
   cd {baseDir}/scripts && python3 pump-fun-fetch-new-launches.py --hours 6 --limit 50 --output output/
   ```

3. Step 2 — Score top 5 creators (by bonding curve progress):
   Extract creator wallets from the launches JSON, then for each:
   ```
   cd {baseDir}/scripts && python3 pump-fun-score-creator-wallet.py {WALLET} --output output/
   ```

4. Step 3 — Generate HTML report:
   ```
   cd {baseDir}/scripts && python3 pump-fun-generate-snipe-report.py output/ --output output/
   ```

5. Present top 5 tokens summary in chat:

   | Rank | Token | Score | Rating | Bonding % | Creator Score |
   |------|-------|-------|--------|-----------|---------------|
   | 1    | ...   | ...   | HIGH   | ...       | ...           |

6. Inform user:
   > "Full HTML report saved to `scripts/output/snipe-report-{date}.html`"

7. Pipeline handoff:
   > "For tokens showing GRADUATED status, pivot to the `dexscreener` skill to audit
   > on-chain risk, liquidity locks, and holder concentration."

---

## Scoring Reference (for transparency)

| Dimension | Max | Logic |
|-----------|-----|-------|
| Bonding curve position | 25 | 50-80% = optimal snipe zone |
| Creator reputation | 25 | Via Helius DAS API; 0 if rug detected |
| Holder distribution | 25 | Estimated from mcap/curve position |
| Momentum | 25 | mcap relative to curve stage |
| **Total** | **100** | HIGH ≥75, MEDIUM ≥50, LOW ≥25, AVOID <25 |

Penalties: rug pattern (-25), serial deployer >10 tokens (-10)

---

## Troubleshooting

**pump.fun API 429 / timeout**
> "pump.fun API is rate limiting. The script waits 30s and retries once automatically.
> If it still fails, wait 1-2 minutes and run again."

**Solscan / Helius API fail**
> "HELIUS_API_KEY is not set or quota exceeded. Set key: `export HELIUS_API_KEY=your_key`.
> Get a free key at: https://dev.helius.xyz"

**No new launches found in window**
> "No new tokens found in the last {N}h. Try expanding: `--hours 12` or `--hours 24`."

**Python module missing: requests**
> Run: `pip install requests`

**creator-score script exits with code 1**
> HELIUS_API_KEY missing. Mode 2 (AUDIT) requires Helius API key. Mode 1 (SCAN) works
> without it — bonding curve data comes from pump.fun public API.

**HTML report shows no creator scores**
> Creator score step (Step 2 in REPORT mode) must complete before running generate-snipe-report.py.
> Check that `output/creator-score-*.json` files exist.
