# Polymarket Edge Scanner

Scan Polymarket for mispriced prediction markets. Applies 5 edge detection filters, outputs a ranked HTML report with conviction scores.

## Prerequisites

- Python 3.8+
- Internet connection (Gamma API — no API key required)

## Quick Start

```bash
# Scan by category
python3 scripts/scan-polymarket-edges.py --category crypto

# Scan by mode
python3 scripts/scan-polymarket-edges.py --mode expiring

# With custom limit
python3 scripts/scan-polymarket-edges.py --category politics --limit 30
```

Report saved to `scripts/output/edge-report-{scope}-{date}.html`.

## Modes

| Mode | Description |
|------|-------------|
| `--category crypto` | Filter markets by topic keyword matching |
| `--category politics` | Same for politics, sports, business, science, pop-culture |
| `--mode hot` | Top markets by trading volume |
| `--mode expiring` | Markets resolving within 48 hours |

## Edge Filters

5 signals applied to every scanned market:

1. **PAIR_COST_ARB** — YES+NO prices sum < $0.97 → risk-free gap
2. **MOMENTUM_DIV** — Price moved on thin volume → likely noise/reversion
3. **RESOLUTION_EDGE** — Resolves ≤72h but price not converged
4. **FIRST_MOVER** — New market (≤7d) with low crowd consensus
5. **CONTENTION** — Actively contested near 50¢ with high volume

Full filter logic: `references/edge-detection-filters.md`

## Output

HTML report columns: Market · YES/NO Price · Pair Cost · Edge Signals · Score

Conviction levels: 🔴 HIGH (≥3 signals) · 🟡 MEDIUM (2) · ⚪ LOW (1)

## Requirements

No third-party packages. Uses Python stdlib only (`urllib`, `json`, `argparse`).

## Pipeline

**Scanner → DD → Analysis**

Edge Scanner identifies candidate markets → `prediction-market-due-diligence` runs deep bull/bear research on flagged markets → `polymarket-analysis` confirms signals and monitors position.
