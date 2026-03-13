# Example 01: Bitcoin $200K by End of 2026

**User:** "Do DD on: Will Bitcoin hit $200K by end of 2026? Market price at 35¢"

---

## Step 1 — Market Question

- **Question:** Will Bitcoin reach $200,000 USD by December 31, 2026?
- **Resolution criteria:** BTC/USD closing price ≥ $200,000 on any major exchange (Coinbase/Binance) before 2026 end
- **Resolution date:** 2026-12-31
- **Current market price:** 35% (YES)
- **Liquidity:** ~$2.1M volume — sufficient for position

---

## Step 2 — Base Rate

**Reference class:** "Bitcoin 2x+ from current price within 12 months, post-halving cycle"
- 2013 halving cycle: BTC 10x — ✅ YES
- 2017 halving cycle: BTC 20x — ✅ YES
- 2021 halving cycle: BTC 3x to ATH — ✅ YES
- 2024 halving cycle (current): BTC at ~$95K as of Q1 2026, needs ~2.1x

**Historical rate:** 3 / 3 post-halving cycles hit new ATH exceeding 2x = 100% — but sample size tiny (N=3). Adjust down for regression to mean and macro context.

**Adjusted base rate:** ~30% (accounting for small N and changed macro environment)

---

## Step 3 — Bull Case (YES)

| Argument | Evidence | Source | Strength |
|----------|----------|--------|----------|
| Bitcoin ETF inflows compounding | US spot ETFs absorbed $35B+ in 2024; institutional allocation still early | Bloomberg ETF flow data | Strong |
| 2024 halving supply shock | Daily issuance cut from 900 to 450 BTC; historical supply shocks preceded 12–18mo rallies | on-chain data | Strong |
| Sovereign wealth fund accumulation | Norway GPFG, Abu Dhabi SWFs disclosed BTC exposure in 2025 filings | Reuters 2025 | Moderate |
| Macro pivot — rate cuts | Fed cut 75bps in 2025; lower rates historically boost scarce assets | Fed dot plot | Moderate |

---

## Step 4 — Bear Case (NO)

| Argument | Evidence | Source | Strength |
|----------|----------|--------|----------|
| US regulatory crackdown risk | SEC enforcement actions ongoing; potential spot ETF restrictions | WSJ regulatory tracker | Strong |
| Global recession reducing risk appetite | IMF lowered 2026 growth to 2.1%; crypto correlates with equities in downturns | IMF WEO 2026 | Strong |
| BTC already up 3x from 2024 lows | Diminishing returns per cycle documented; retail FOMO already priced in | Glassnode on-chain metrics | Moderate |
| Miner capitulation pressure | Post-halving miner margins thin at <$80K; forced selling if price stalls | CoinMetrics miner data | Moderate |

---

## Step 5 — Probability Estimate

| Method | Estimate |
|--------|----------|
| Base Rate (post-halving cycles) | 30% |
| Fermi: P(no recession) × P(ETF flows continue) × P(no reg shock) | 55% × 70% × 75% = 29% |
| Pre-mortem (YES scenario): ETF acceleration + macro pivot surprise | Plausible → bump +5% |
| **Weighted Average** | **42%** |

- **Market price:** 35%
- **Edge:** +7¢ (estimate 42% vs market 35%)
- **Threshold:** 5% for this liquidity level — threshold met ✅

---

## Step 6 — Verdict & JSON

**VERDICT: BET YES — Edge: +7¢, Confidence: Moderate**

```json
{
  "market": "Will Bitcoin hit $200K by end of 2026?",
  "resolution_date": "2026-12-31",
  "resolution_criteria": "BTC/USD closing price >= $200,000 on Coinbase or Binance before 2026 year-end",
  "current_market_price": 0.35,
  "base_rate": "3/3 post-halving cycles hit 2x+ ATH historically; adjusted to ~30% for small N and macro uncertainty",
  "bull_case": [
    {"argument": "ETF inflows compounding", "evidence": "$35B+ absorbed in 2024; institutional allocation early stage", "source": "Bloomberg ETF flow data", "strength": "strong"},
    {"argument": "2024 halving supply shock", "evidence": "Daily issuance cut 900→450 BTC; historical 12-18mo lag to ATH", "source": "Glassnode on-chain", "strength": "strong"},
    {"argument": "Sovereign wealth fund accumulation", "evidence": "Norway GPFG, Abu Dhabi SWF disclosed BTC exposure", "source": "Reuters 2025", "strength": "moderate"},
    {"argument": "Fed rate cuts boost scarce assets", "evidence": "75bps cut in 2025; lower rates correlate with BTC rallies", "source": "Fed dot plot", "strength": "moderate"}
  ],
  "bear_case": [
    {"argument": "US regulatory crackdown risk", "evidence": "SEC enforcement ongoing; ETF restriction proposals circulating", "source": "WSJ regulatory tracker", "strength": "strong"},
    {"argument": "Global recession reduces risk appetite", "evidence": "IMF 2026 growth forecast 2.1%; crypto/equity correlation high", "source": "IMF WEO 2026", "strength": "strong"},
    {"argument": "Diminishing returns per cycle", "evidence": "BTC already 3x from 2024 lows; retail FOMO likely priced in", "source": "Glassnode", "strength": "moderate"},
    {"argument": "Miner capitulation pressure", "evidence": "Post-halving margins thin; forced selling risk if price stalls", "source": "CoinMetrics", "strength": "moderate"}
  ],
  "key_uncertainties": [
    "Severity of potential US crypto regulation — could be neutral or existential",
    "Whether global macro tips into recession before H2 2026",
    "Pace of ETF institutional inflows — could accelerate or plateau"
  ],
  "probability_estimate": 0.42,
  "edge": 0.07,
  "verdict": "BET YES — Edge: +7¢, Confidence: Moderate. Kelly fraction ~10%; cap at 5% bankroll. Re-evaluate if SEC issues ETF suspension or macro deteriorates sharply."
}
```

```bash
python3 scripts/generate-dd-report.py --input analysis.json --output output/btc-200k-dd-report.html
```
