# Example 01: Crypto Category Scan

## User
> "Scan crypto markets for edges"

## Agent
> "Scanning crypto markets. Running edge detection across active Polymarket crypto markets..."

```bash
python3 scripts/scan-polymarket-edges.py --category crypto --limit 50
```

```
Fetching up to 50 active markets...
  Fetched 50 markets
  12 markets after crypto filter
  7 markets with edge signals, showing top 7

Report saved: scripts/output/edge-report-crypto-20260312.html
```

---

## HTML Report (Top 5 Results)

| # | Market | Price | Pair Cost | Signals | Score |
|---|--------|-------|-----------|---------|-------|
| 1 | Will Bitcoin ETF daily inflow exceed $500M before April? | YES 34% / NO 58% | $0.920 | PAIR_COST_ARB · RESOLUTION_EDGE | 🔴 4 (HIGH) |
| 2 | Will ETH staking yield drop below 3% in Q2 2026? | YES 48% / NO 49% | $0.970 | FIRST_MOVER · MOMENTUM_DIV | 🔴 3 (HIGH) |
| 3 | Will Solana hit new ATH above $350 by June 2026? | YES 41% / NO 56% | $0.970 | CONTENTION · MOMENTUM_DIV | 🟡 2 (MEDIUM) |
| 4 | Will a BTC spot ETF launch in Brazil by end of 2026? | YES 22% / NO 71% | $0.930 | PAIR_COST_ARB · FIRST_MOVER | 🟡 2 (MEDIUM) |
| 5 | Will Ethereum gas fees average below 5 gwei in March? | YES 67% / NO 28% | $0.950 | RESOLUTION_EDGE | ⚪ 1 (LOW) |

---

## Agent Commentary

**Market 1 — Bitcoin ETF inflow (🔴 HIGH)**
Pair cost at $0.920 = 8% gap. Mechanically: buy YES + NO for $0.92, collect $1.00 at resolution = ~8.7% return. Risk: check order book depth — mid price rarely equals executable price on thin books. Volume traction moderate. Also resolves in ~11 days with price at 34% — market may not have repriced on recent ETF flow data.
→ **Recommend DD:** Run `prediction-market-due-diligence` on this before sizing. Verify current ETF inflow numbers vs threshold.

**Market 2 — ETH staking yield (🔴 HIGH)**
3 days old, $4,200 volume. Classic first-mover miscalibration — creator anchored price without broad information aggregation. Price hovering at 48% is suspicious: staking yield data is publicly available, this should have converged faster. Momentum divergence confirms thin book moved without real signal.
→ **Recommend DD:** Check current Ethereum staking yield on Rated.network or Beaconcha.in. If yield is clearly above 4%, the YES at 48% is rich — sell side opportunity.

**Market 3 — Solana ATH (🟡 MEDIUM)**
High contention around 41-43% range with active trading. Informed traders disagree — this is a research opportunity, not a mechanical arb. Momentum divergence suggests recent price spike on low volume (likely one large order).
→ **Monitor:** No action without external research. Check Solana on-chain metrics and broader altcoin cycle positioning.

**Market 4 — Brazil BTC ETF (🟡 MEDIUM)**
Pair cost $0.930 + first-mover combo. New market (5 days old) in a niche regulatory category. Few traders have domain expertise on Brazilian SEC timelines.
→ **Risk flag:** Regulatory markets have ambiguous resolution criteria. Check exact resolution rules before trading.

**Market 5 — ETH gas fees (⚪ LOW)**
Single signal, resolves in ~20 days. Gas at 67% is directionally plausible but single filter = low conviction. Monitor only.
