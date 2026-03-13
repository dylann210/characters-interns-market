# DexScreener — Token Hunter & Risk Auditor

Query live DEX market data to discover trending tokens or audit specific coins for rug-pull risk — no API key, no wallet, no setup.

**Scope:** Read-only market analysis. No trade execution, no wallet connections, no financial advice.

---

## Architecture Overview

```
dexscreener/
├── SKILL.md                                   # Agent workflow prompt (mode detection + execution rules)
├── README.md                                  # This file
├── scripts/
│   ├── dexscreener-fetch-trending-boosted-tokens.py   # Hunter mode — trending/boosted token lists
│   └── dexscreener-fetch-pair-and-token-analytics.py  # Auditor mode — pair analytics & metrics
└── references/
    └── risk-assessment-rules.md               # RF/GF rulebook for mechanical risk scoring
```

### Component Roles

| Component | Role |
|---|---|
| `SKILL.md` | Agent prompt — mode detection, execution workflow, output rules |
| `scripts/dexscreener-fetch-trending-boosted-tokens.py` | Calls DexScreener profiles/boosts endpoints; returns ranked token list as JSON |
| `scripts/dexscreener-fetch-pair-and-token-analytics.py` | Calls DexScreener pairs/search endpoints; returns pair metrics as JSON |
| `references/risk-assessment-rules.md` | 9 Red Flags + 6 Green Flags + net-score → risk label mapping |

---

## Setup

### Zero Setup Required

This skill uses the **DexScreener public API** — no account, no API key, no authentication.

**Only requirement:** Python 3 must be available in your environment.

```bash
# Verify Python is available
python3 --version
```

Both scripts use only Python standard library modules (`urllib`, `json`, `sys`, `argparse`). No `pip install` needed.

---

## Two-Mode Architecture

Every request is classified into exactly one mode before any script is run. The agent never combines both modes in a single response.

```
User intent
    │
    ├── "trending", "what's hot", "top tokens", "find me something"
    │       └──▶  Mode 1: Hunter
    │
    ├── Token name / symbol / contract address, "is X safe", "audit", "risk"
    │       └──▶  Mode 2: Auditor
    │
    └── Ambiguous or mixed
            └──▶  Agent asks: "Do you want me to (1) hunt for trending tokens or (2) audit a specific token?"
```

---

## Mode 1: The Hunter

Discovers trending, new, or boosted tokens across DEXes.

**Script:**
```bash
python3 scripts/dexscreener-fetch-trending-boosted-tokens.py [OPTIONS]
```

| Option | Values | Default | Description |
|---|---|---|---|
| `--mode` | `latest_profiles` \| `latest_boosted` \| `top_boosted` | `top_boosted` | Which DexScreener feed to query |
| `--limit` | integer | script default | Max tokens to return |

**Output:** Markdown table sorted by liquidity descending, with a follow-up prompt to audit any listed token.

| Column | Notes |
|---|---|
| Token symbol & name | — |
| Chain & DEX | — |
| Price (USD) | — |
| Liquidity (USD) | Tokens < $10,000 flagged as **LOW LIQ** |
| 24h Volume (USD) | — |
| 24h Price Change (%) | — |
| Boost count | Shown only if available |

### Example Prompts — Hunter Mode

```
"What's trending on DEXes right now?"
"Show me the top boosted tokens"
"Find new coins on Solana"
"What are the hottest meme coins today?"
"List the latest token launches"
```

---

## Mode 2: The Auditor

Evaluates a specific token or pair for rug-pull and dump risk using live on-chain metrics.

**Script:**
```bash
python3 scripts/dexscreener-fetch-pair-and-token-analytics.py [OPTIONS]
```

| Option | Values | Description |
|---|---|---|
| `--mode` | `search_pairs` \| `get_pair` | Search by name/symbol or fetch a specific pair address |
| `--query` | string | Token name, symbol, or contract address |
| `--chain` | string | Chain ID (e.g. `solana`, `ethereum`, `bsc`) |
| `--pair` | string | Pair address (used with `get_pair` mode) |

**Output:** Structured risk assessment box (see [Risk Assessment Rules](#risk-assessment-rules) below).

### Example Prompts — Auditor Mode

```
"Is BONK safe to buy?"
"Audit this token: 7xKX..."
"Check the risk on PEPE"
"Is this contract a rug? 0x1234..."
"How risky is WIF on Solana?"
```

---

## Risk Assessment Rules

`references/risk-assessment-rules.md` is the rulebook the agent applies mechanically during every Auditor run. It defines:

### Red Flags (RF-01 – RF-09)

Nine conditions that indicate rug-pull or dump risk, each with a severity level:

| Rule | Condition | Severity |
|---|---|---|
| RF-01 | Liquidity < 10% of FDV | HIGH |
| RF-02 | Liquidity < $10,000 (absolute) | CRITICAL |
| RF-03 | 24h sells > 2× buys (with real market cap) | HIGH |
| RF-04 | 1h sells > 3× buys (acute dump) | HIGH |
| RF-05 | Price −20% (1h) AND −40% (6h) | CRITICAL |
| RF-06 | Pair < 24h old AND FDV > $1M | MEDIUM |
| RF-07 | 24h volume < $1,000 or no 1h volume | MEDIUM |
| RF-08 | FDV > 10× market cap (large unlocked supply) | MEDIUM |
| RF-09 | Active paid boosts AND liquidity < $20,000 | MEDIUM |

### Green Flags (GF-01 – GF-06)

Six conditions that indicate healthy liquidity, momentum, or buy pressure:

| Rule | Condition |
|---|---|
| GF-01 | Liquidity ≥ 20% of FDV |
| GF-02 | 1h volume ≥ 50% of liquidity |
| GF-03 | 24h buys > 1.5× sells |
| GF-04 | Price positive across 1h, 6h, and 24h |
| GF-05 | Liquidity ≥ $100,000 |
| GF-06 | More buys than sells in last hour, with real volume |

### Scoring & Verdict

```
net_score = green_flag_count − red_flag_count
```

| net_score | Risk Level | Label | Recommendation |
|---|---|---|---|
| ≤ −3 | CRITICAL | **AVOID** | Do not enter. Exit any existing position immediately. |
| −2 to −1 | HIGH | **HIGH RISK** | Extreme caution. Only risk capital you can afford to lose entirely. |
| 0 | NEUTRAL | **CAUTION** | Mixed signals. Monitor closely before committing capital. |
| 1 to 2 | LOW-MEDIUM | **WATCH** | Early positive signals. Wait for confirmation before sizing up. |
| ≥ 3 | LOW | **POSITIVE SIGNAL** | Momentum and liquidity support participation. Apply normal position sizing rules. |

### Why the Rulebook Matters for User Safety

- **No hallucination:** every flag and number in the output must come directly from script JSON. The rules file makes this explicit.
- **No softening:** verdicts use fixed phrases from the rules — the agent cannot hedge an AVOID into a CAUTION.
- **No predictions:** rules are applied to snapshot data only. The agent is explicitly prohibited from forecasting price.
- **Null handling:** the rules define exactly what to skip when fields are missing, preventing phantom flags.
- **Scope limits:** rules apply to meme coins and low-cap tokens only — stablecoins, wrapped assets, and LP tokens are out of scope.

---

## Output Formats

### Hunter Output (example)

| Token | Chain | DEX | Price | Liquidity | 24h Vol | 24h Δ | Boosts |
|---|---|---|---|---|---|---|---|
| BONK | solana | raydium | $0.000021 | $4.2M | $18M | +12.4% | 3 |
| WIF | solana | raydium | $1.84 | $2.1M | $9.3M | +5.1% | — |
| PEPE | ethereum | uniswap-v2 | $0.0000091 | $890K | $42M | −2.3% | — |

*Want me to audit any of these? Give me a token name or address.*

### Auditor Output (example)

```
══════════════════════════════════════════════
RISK ASSESSMENT: BONK / 6YJh...xQ3r
Chain: solana | DEX: raydium
Price: $0.000021 | MCap: $1,380,000 | FDV: $1,450,000
Liquidity: $4,200,000 | 24h Vol: $18,000,000
──────────────────────────────────────────────
RED FLAGS (0):
  (none)

GREEN FLAGS (4):
  ✅ GF-01: Liquidity ($4,200,000) covers ≥20% of FDV ($1,450,000).
  ✅ GF-03: 24h buys (48,200) exceed sells (21,000) by 1.5×.
  ✅ GF-05: Liquidity ≥$100,000.
  ✅ GF-06: More buys than sells in the last hour with real volume.

VERDICT: LOW — POSITIVE SIGNAL
RECOMMENDATION: Momentum and liquidity support participation. Apply normal position sizing rules.
══════════════════════════════════════════════
```

---

## Security & Permissions

| Property | Value |
|---|---|
| API key required | **None** |
| Network access | HTTPS GET to `api.dexscreener.com` (read-only) |
| Wallet connections | **None** |
| Trade execution | **None** |
| Autonomous invocation | Disabled (`disable-model-invocation: true`) |
| Credential handling | **None** |
| Financial advice | **None** — outputs are risk labels based on snapshot data |

---

## References

- [`references/risk-assessment-rules.md`](references/risk-assessment-rules.md) — Full RF/GF rulebook, scoring table, output format spec, null handling, scope limits
- [`SKILL.md`](SKILL.md) — Agent skill configuration and execution workflow
