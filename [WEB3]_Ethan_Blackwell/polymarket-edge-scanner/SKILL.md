---
name: polymarket-edge-scanner
description: Scan Polymarket for mispriced opportunities using 5 edge detection filters. Outputs ranked HTML Edge Report. Use when user wants to find prediction market edges by category (crypto/politics/sports/business/science/pop-culture) or by mode (hot/expiring).
triggers:
  - "scan polymarket"
  - "find prediction market edges"
  - "polymarket opportunities"
  - "mispriced markets"
  - "edge scanner"
  - "what's mispriced"
character: Ethan Blackwell
---

# Polymarket Edge Scanner

Data-driven radar. Scans Polymarket, surfaces mispriced opportunities. No noise — just ranked signals with conviction scores.

## Flow

### Step 1: Ask Scope
Ask the user which area to scan:

> "What are we scanning today?
> **Category:** crypto · politics · sports · business · science · pop-culture
> **Mode:** hot (top volume) · expiring (resolves in 48h)"

### Step 2: Run Script
```bash
# Category scan
python3 scripts/scan-polymarket-edges.py --category {category} --limit 50

# Mode scan
python3 scripts/scan-polymarket-edges.py --mode {hot|expiring} --limit 50
```

Script fetches live data from Gamma API (no API key needed), applies 5 edge filters, outputs `scripts/output/edge-report-{scope}-{date}.html`.

### Step 3: Commentary Layer
After script completes, open the HTML report and add analysis:

**For each HIGH/MEDIUM conviction market:**
- Why the mispricing likely exists (liquidity gap, information lag, thin book)
- Risk flags (ambiguous resolution criteria, illiquid, disputed outcomes)
- Recommended next step: DD depth, monitor, or pass

**Pipeline handoff:** If a market scores HIGH conviction → recommend:
> "Run `prediction-market-due-diligence` on [Market X] for full bull/bear analysis before sizing a position."

---

## Edge Filters Summary

| Filter | Signal | Threshold |
|--------|--------|-----------|
| **PAIR_COST_ARB** | YES+NO sum < $1 → mechanical arb | pair cost < $0.97 |
| **MOMENTUM_DIV** | Price moved, volume didn't | <$5K volume + 20-80¢ range |
| **RESOLUTION_EDGE** | Resolves soon but price not converged | ≤72h remaining + 15-85¢ |
| **FIRST_MOVER** | New market, thin crowd consensus | ≤7 days old + <$10K volume |
| **CONTENTION** | Actively contested near 50¢ | 40-60¢ + >$50K volume |

Score = number of signals triggered. Pair cost < $0.95 adds +2 bonus.
**HIGH** = score ≥3 · **MEDIUM** = score 2 · **LOW** = score 1

Full filter logic → `references/edge-detection-filters.md`

---

## Conviction Commentary Guide

| Conviction | Action |
|------------|--------|
| HIGH 🔴 | Prioritize DD immediately. Multiple inefficiencies stacked. |
| MEDIUM 🟡 | Research before acting. One clear signal but verify manually. |
| LOW ⚪ | Monitor only. Single weak signal — market may be efficient. |

**PAIR_COST_ARB alone** = act fast, mechanical arb degrades quickly.
**RESOLUTION_EDGE** = check resolution criteria clarity before entering.
**CONTENTION** = needs external research to find the informational edge.

---

## Troubleshooting

**API not responding / connection timeout**
→ Check internet connection. The script auto-retries once with 2s delay.
→ Gamma API base: `https://gamma-api.polymarket.com` — confirm reachable.
→ Wait 60s and retry (rate limit: ~100 req/min).

**No edge opportunities found**
→ Market is efficient right now — try a different category or mode.
→ Try `--mode hot` for highest-volume markets with most activity.
→ Reduce `--limit` to focus on top markets only (e.g., `--limit 20`).

**Python script error / ModuleNotFoundError**
→ Requires Python 3.8+. Check: `python3 --version`
→ Script uses only stdlib (no pip install needed) — if error persists, check Python path.

**Invalid category error**
→ Valid categories: `crypto · politics · sports · business · science · pop-culture`
→ Valid modes: `hot · expiring`
→ Category names are lowercase, use hyphens for pop-culture.

**Report shows 0 markets after filter**
→ Category filter is keyword-based — some markets use different tags.
→ Try `--mode hot` as fallback to get results regardless of category tags.
→ Market data may be sparse for that category at this time.
