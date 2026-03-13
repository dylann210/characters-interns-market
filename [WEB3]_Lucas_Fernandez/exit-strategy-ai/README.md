# Exit Strategy AI

**The only exit-focused tool in the degen toolkit.** Every other tool helps you find and buy. This one tells you when to sell.

Monitor Solana memecoin positions and get data-driven exit signals based on on-chain health: holder trends, whale behavior, liquidity depth, and volume momentum.

---

## Who Is This For

Degen traders who know how to ape in — but not when to get out.

---

## Quick Start

**Check a single position:**
```
"Check my WIF position. I entered at $0.50"
```

**Generate portfolio dashboard:**
```
"Generate exit dashboard for all my positions"
```

---

## What You Get

- **Health Score** (0–100) across 4 on-chain dimensions
- **Signal**: HEALTHY / CAUTION / WARNING / DANGER / DUMP ALERT
- **Exit Levels**: TP1 / TP2 / TP3 / Stop-Loss + current ROI %
- **Red Flags**: specific on-chain anomalies detected
- **HTML Dashboard**: visual portfolio-wide exit report

---

## User Requirements

Things you need to set up yourself:

1. **Python 3.8+** — check with `python3 --version`
2. **Install dependencies:**
   ```bash
   pip install requests
   ```
3. **No API keys required** — uses public DexScreener + Solscan APIs

---

## Dev Setup

> Already handled by the dev team. You don't need to do anything here.

- Scripts installed at `scripts/`
- References installed at `references/`
- Output folder: `scripts/output/` (auto-created on first run)

---

## Limitations

- **Solana only** — no EVM chains
- **Snapshot data** — not a real-time stream; re-run for latest signals
- **Not financial advice** — signals based on on-chain metrics only. Always DYOR.

---

## Pipeline

```
pump-fun-scanner → dexscreener-audit → BUY → exit-strategy-ai → EXIT
```
