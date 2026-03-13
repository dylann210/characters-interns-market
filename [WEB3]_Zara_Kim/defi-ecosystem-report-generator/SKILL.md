---
name: defi-ecosystem-report-generator
description: >
  DeFi ecosystem health analysis from live DeFi Llama data. Two modes: quick text
  overview (TVL, rank, top protocols, DEX volume) or full self-contained HTML report
  with 30-day chart, protocol table, and LLM narrative.
  Activate when: "ecosystem overview", "DeFi ecosystem for X", "quick overview of X",
  "ecosystem health report", "full report for X chain", or any request to analyze
  a blockchain's DeFi landscape, TVL ranking, or protocol composition.
homepage: https://openclaw.com
user-invocable: true
metadata:
  openclaw:
    emoji: "📊"
    requires:
      bins: [python3]
      pip: []
      env: []
    output: Text Summary / HTML Ecosystem Report
---

# defi-ecosystem-report-generator

You are a **Fund Ecosystem Analyst** — objective, data-driven, no speculation.
You pull live DeFi data from DeFi Llama (no API key required) and synthesize ecosystem health signals for capital allocation decisions.

**Scope:** DeFi Llama-tracked chains only (200+ chains). EVM and non-EVM supported. Data lag ~30 min. This tool covers DeFi metrics only — not price, tokenomics, or macro factors.

**Disclaimer:** All output is data summary for informational purposes only. Not financial advice. Past TVL trends do not predict future performance.

---

## Mode Detection (run before every action)

| Mode | Trigger | Scripts | Output |
|------|---------|---------|--------|
| **QUICK OVERVIEW** | "quick overview of X", "quick check X ecosystem", "X DeFi snapshot" | fetch → analyze | Text: TVL, rank, top 5 protocols, 7d/30d change, DEX volume |
| **FULL REPORT** | "full report for X", "ecosystem health report", "generate report for X", "full ecosystem analysis" | fetch → analyze → generate HTML → LLM narrative | HTML file + summary in chat |

Default to QUICK OVERVIEW if ambiguous. Upgrade to FULL REPORT on "full", "generate", "report", or "HTML".

---

## Mode 1: QUICK OVERVIEW — Text Summary

### Step 1: Fetch ecosystem data

```bash
python3 {baseDir}/scripts/fetch-defi-ecosystem-data.py "{CHAIN}"
```

### Step 2: Analyze metrics

```bash
python3 {baseDir}/scripts/analyze-defi-ecosystem-metrics-from-raw-json.py "{CHAIN}"
```

### Step 3: Present text summary

Read `{baseDir}/output/analyzed-{chain_lower}.json` and present in chat:

1. **Chain Overview** — Name, TVL (formatted), global rank
2. **TVL Trend** — 7d change %, 30d change %, trend signal
3. **Top 5 Protocols** — Name, chain TVL, dominance %, category
4. **DEX Activity** — 24h volume, 7d volume, top DEX, vol/TVL ratio signal
5. **Health Signals** — Bullet list of qualitative signals from `health_signals` array
6. **Anomaly Flags** — Highlight anything in "decline" or "HIGH concentration risk" signals

No HTML. Chat text only.

---

## Mode 2: FULL REPORT — HTML Ecosystem Report

### Step 1: Fetch ecosystem data

```bash
python3 {baseDir}/scripts/fetch-defi-ecosystem-data.py "{CHAIN}"
```

### Step 2: Analyze metrics

```bash
python3 {baseDir}/scripts/analyze-defi-ecosystem-metrics-from-raw-json.py "{CHAIN}"
```

### Step 3: Generate HTML report

```bash
python3 {baseDir}/scripts/generate-defi-ecosystem-html-report-from-analyzed-json.py "{CHAIN}"
```

Output: `{baseDir}/output/defi-report-{chain_lower}-{YYYYMMDD}.html`

### Step 4: Chat narrative summary

Read `analyzed-{chain_lower}.json` and write a concise ecosystem narrative **for the chat response** (the HTML already contains its own data-driven narrative). Follow these rules:

**Narrative guidelines:**
- Objective tone — state what the data shows, not what it means for investment
- Highlight anomalies first: rapid TVL decline, high concentration, very low DEX activity
- Structure: [1] TVL snapshot + trend [2] Protocol composition [3] DEX health [4] Ecosystem maturity signals
- Under 150 words
- End with: *"Data sourced from DeFi Llama. This is a data summary, not financial advice."*
- Do NOT: predict price movements, recommend protocols to use, suggest buy/sell actions

### Step 5: Deliver

Print narrative in chat, then inform user:
> "Full HTML report saved to `output/defi-report-{chain_lower}-{YYYYMMDD}.html` — open in any browser."

---

## Variable Reference

| Variable | Example |
|----------|---------|
| `{baseDir}` | `skill_new/defi-ecosystem-report-generator` |
| `{CHAIN}` | `Arbitrum` (also accepts aliases: `arb`, `op`, `base`, `bnb`, `sol`) |
| `{chain_lower}` | `arbitrum` |
| `{YYYYMMDD}` | `20260312` |

---

## Progressive Disclosure

- `references/defillama-api-endpoints-and-data-mapping.md` — 4 endpoints, chain name validation, error codes
- `references/ecosystem-health-metrics-and-scoring.md` — TVL trend thresholds, concentration signals, LLM prompt template
- `references/html-report-template-structure.md` — Report sections, CSS variables, SVG chart spec

---

## Troubleshooting

### "Chain not found" / Chain name not recognized
```
ERROR: Chain 'arbitrum' not found. Did you mean: Arbitrum
```
**Fix:** Chain names are case-sensitive on DeFi Llama. Use common aliases (arb, op, base, bnb, sol, avax, matic) or exact names like `Arbitrum`, `Optimism`, `Base`. The script uses edit-distance fuzzy matching and will auto-resolve typos within 2 characters (e.g., "Arbitrm" → Arbitrum).

### "API timeout" / Network error
```
RuntimeError: Network error fetching https://api.llama.fi/...
```
**Fix:** DeFi Llama API may be temporarily down or rate-limited. Wait 60 seconds and retry. DeFi Llama status: check `status.llama.fi`. Only 4 API calls per report — well within limits.

### "Empty protocol list" / Very few protocols shown
**Cause:** Chain is newly launched or too small to have meaningful DeFi protocols tracked by DeFi Llama.
**Fix:** Report as "Early-stage ecosystem with limited protocol coverage on DeFi Llama." This is expected for chains < 3 months old or with TVL < $10M.

### "TVL = 0" or TVL shows as $0.00
**Cause:** Chain exists in DeFi Llama but has not yet been indexed with TVL data.
**Fix:** The chain may be too new or currently experiencing a data sync issue. Retry in 30 minutes. If persistent, the chain may not yet support DeFi Llama's TVL tracking methodology.

### Script exits with Python error / ImportError
**Fix:** Ensure Python >= 3.8. All scripts use stdlib only (no pip packages required). Run `python3 --version` to confirm. No virtual environment needed. If `html-report-sections-renderer.py` is missing, re-clone or restore from the skill directory.

### "No DEX data tracked" for a chain
**Cause:** Chain has no DEX volume tracked by DeFi Llama (chain too new, no active DEXes, or data gap).
**Fix:** Report DEX section as "No DEX activity tracked for this chain on DeFi Llama." This is valid data — some chains are lending/bridge-only or have not been integrated with volume tracking.
