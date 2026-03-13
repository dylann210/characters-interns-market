---
name: dexscreener
description: Query DexScreener market data — hunt trending tokens or audit specific coins for rug-pull risk using on-chain liquidity, volume, and transaction metrics.
homepage: https://dexscreener.com
user-invocable: true
disable-model-invocation: true
metadata:
  openclaw:
    emoji: "📈"
    requires:
      bins: [python3]
---

# DexScreener — Gatekeeper Workflow

Two modes. Pick one per request. Never combine both in a single response.

---

## Mode Detection (MANDATORY)

Before executing anything, classify the user's intent:

| Intent Signal | Mode |
|---|---|
| "trending", "new coins", "what's hot", "top tokens", "boosted", "find me something" | **Hunter** |
| Specific token name, contract address, "is X safe", "check this coin", "audit", "risk" | **Auditor** |
| Ambiguous or mixed | **ASK the user** — do not guess. Say: "Do you want me to (1) hunt for trending tokens or (2) audit a specific token?" |

**CRITICAL:** Never run both modes automatically. Each mode consumes API calls and context. Ask first if unclear.

---

## Mode 1: The Hunter

**Trigger:** User wants to discover trending, new, or boosted tokens.

**Steps:**
1. Run the trending script:
   ```bash
   python3 {baseDir}/scripts/dexscreener-fetch-trending-boosted-tokens.py <command> [--limit N]
   ```
   Commands: `top_boosted` (default choice), `latest_boosted`, `latest_profiles`. Optional: `--limit N` (default: 20, max: 200)

2. Parse the JSON output. Present a curated list with these columns:
   - Token symbol & name
   - Chain & DEX
   - Price (USD)
   - Liquidity (USD)
   - 24h Volume (USD)
   - 24h Price Change (%)
   - Boost count (if available)

3. Sort by liquidity descending. Flag any token with liquidity < $10,000 as "LOW LIQ".

4. **Do NOT invent or hallucinate data.** Only use fields present in the script output. If a field is missing, display "N/A".

5. Offer: "Want me to audit any of these? Give me a token name or address."

---

## Mode 2: The Auditor

**Trigger:** User provides a specific token name, symbol, or contract address.

**Steps:**
1. Run the analytics script:
   ```bash
   python3 {baseDir}/scripts/dexscreener-fetch-pair-and-token-analytics.py <command> [OPTIONS]
   ```
   Commands:
   - `search_pairs --query "<name_or_address>" [--limit N]` — search by token name, symbol, or address
   - `get_pair --chain "<chain>" --pair "<pair_address>"` — fetch a specific trading pair
   - `pairs_by_tokens --token-addresses "<addr1>,<addr2>" [--limit N]` — get pairs for token addresses

2. Parse the JSON output. If multiple pairs are returned, evaluate the pair with the **highest `liquidity_usd`** as primary.

3. Apply **every rule** from `{baseDir}/references/risk-assessment-rules.md` mechanically:
   - Evaluate all RF-01 through RF-09 (Red Flags)
   - Evaluate all GF-01 through GF-06 (Green Flags)
   - Handle null/missing fields per Section 5 of the rules
   - Calculate net_score = green_flag_count - red_flag_count

4. Produce the **exact output format** specified in Section 4.2 of the risk assessment rules. No deviations.

5. **Do NOT make price predictions.** Do NOT soften the verdict. If it's AVOID, say AVOID.

6. **Do NOT invent or hallucinate data.** Every number in the assessment must come directly from the script output.

---

## Output Expectations

- **Hunter mode:** Markdown table of trending tokens, sorted by liquidity, with a follow-up prompt to audit.
- **Auditor mode:** Structured risk assessment box using the exact format from `references/risk-assessment-rules.md` Section 4.2.
- **Default output from scripts is JSON** — parse it; never dump raw JSON to the user.

---

## Security and Permissions

No API key required. Uses DexScreener public API (read-only).

**What this skill does:**
- Makes HTTPS GET requests to DexScreener API
- Reads public market/pair/profile/boost data
- Applies mechanical risk rules to on-chain data

**What this skill does NOT do:**
- No wallet connections
- No transactions or trading
- No credential handling
- No autonomous invocation (`disable-model-invocation: true`)
- No financial advice — outputs are risk labels based on snapshot data, not predictions

---

## Troubleshooting

### `ModuleNotFoundError: No module named 'requests'`

The scripts depend on the `requests` library. Install it before retrying:

```bash
python3 -m pip install requests
```

If the user has multiple Python versions, ensure `pip` matches `python3`:

```bash
python3 -m pip install --user requests
```

Then re-run the original command.

### API Rate Limit or Timeout

DexScreener public API may return HTTP 429 (rate limit) or timeout errors.

**Resolution:**
1. Wait **30 seconds**, then retry the exact same command once.
2. If it fails again, wait **2 minutes** and retry.
3. After 3 consecutive failures, inform the user: "DexScreener API is currently rate-limiting or unavailable. Try again in a few minutes."

Do NOT silently skip the API call or return stale/invented data.

### Invalid Contract Address Format

If the script returns an empty result or error for a contract address lookup, the address may be malformed.

**Check:** A valid EVM contract address is 42 characters long (prefix `0x` + 40 hex characters). Solana addresses are 32–44 base58 characters with no `0x` prefix.

**Action:** Ask the user to verify the address: "The contract address looks incorrect. EVM addresses should be 42 characters starting with `0x`. Solana addresses are 32–44 base58 characters. Please double-check and provide the correct address."
