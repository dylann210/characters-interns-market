# Example 02: Full Report — Base Chain Ecosystem Health

**Scenario:** Fund evaluating Base ecosystem before deploying LP capital. Needs a structured HTML report to share with the investment committee — complete with 30-day TVL chart, protocol breakdown, and written narrative.

**Character:** Zara Kim (Fund Ecosystem Analyst)

---

## User Prompt

> "Generate full ecosystem health report for Base"

---

## What Happens

1. LLM detects trigger: "full ecosystem health report" → selects **FULL REPORT** mode
2. Runs `fetch-defi-ecosystem-data.py Base` — fetches all 4 DeFi Llama endpoints
3. Runs `analyze-defi-ecosystem-metrics-from-raw-json.py Base` — computes metrics + signals
4. Runs `generate-defi-ecosystem-html-report-from-analyzed-json.py Base` — builds HTML file
5. LLM reads `output/analyzed-base.json` and writes ecosystem narrative (≤150 words)
6. Prints narrative in chat + reports HTML file path

---

## Script Pipeline Output (Console)

```
Fetching DeFi ecosystem data for: Base
==================================================
[1/4] Fetching all chains from DeFi Llama...
  Resolved chain: Base
[2/4] Fetching all protocols...
[3/4] Fetching historical TVL for Base...
[4/4] Fetching DEX volume for Base...
Saving raw data...
  Saved: output/raw-base.json

Analyzing ecosystem metrics for: Base
==================================================
[1/3] Analyzing TVL metrics...
[2/3] Analyzing protocol composition...
[3/3] Analyzing DEX activity...
Saved: output/analyzed-base.json

Generating HTML report for: Base
==================================================
Saved: output/defi-report-base-20260312.html
```

---

## LLM Response (Example Output)

**Base Ecosystem — Health Narrative**
*Data: DeFi Llama | 2026-03-12*

Base holds $8.2B TVL, ranked #5 globally, with strong 7-day growth of +12.3% — the highest weekly inflow among top-10 chains this period. The ecosystem is lending-dominated: Aave V3 controls 31% of chain TVL, a moderate concentration signal worth monitoring if Aave experiences a governance or liquidity event.

Protocol diversification is developing (4 core categories present: DEX, Lending, Yield, Bridge), with derivatives absent — a gap relative to Arbitrum and Optimism at the same stage. DEX activity is high: $1.8B 24h volume against $8.2B TVL yields a 0.22 vol/TVL ratio, indicating deep liquidity utilization. Top DEX is Aerodrome with 58% volume dominance — significant DEX concentration.

*Data sourced from DeFi Llama. This is a data summary, not financial advice.*

---

## HTML Report Sections

The generated `output/defi-report-base-20260312.html` contains:

1. **Header** — Chain name, fetch timestamp, global rank badge
2. **Overview Cards** — TVL, rank, 7d change, 30d change, protocol count, DEX 24h volume
3. **30-Day TVL Chart** — Inline SVG line chart with min/max/mid y-axis labels
4. **Top 10 Protocols Table** — Name, TVL, dominance %, category badge
5. **DEX Activity** — Top 5 DEXes by 24h volume, vol/TVL ratio, activity signal
6. **Health Summary** — Qualitative signal list + LLM narrative paragraph
7. **Footer** — Disclaimer: data-only, not financial advice; DeFi Llama attribution

---

## LLM Delivery Message

> Full HTML report saved to `output/defi-report-base-20260312.html` — open in any browser.
> Self-contained file, no internet connection required to view.
