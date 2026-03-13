# Example 02: Expiring Mode Scan

## User
> "Show me markets expiring soon"

## Agent
> "Scanning for markets resolving within 48 hours..."

```bash
python3 scripts/scan-polymarket-edges.py --mode expiring --limit 50
```

```
Fetching up to 50 active markets...
  Fetched 50 markets
  8 markets after expiring filter
  5 markets with edge signals, showing top 5

Report saved: scripts/output/edge-report-expiring-20260312.html
```

---

## HTML Report (Top 3 Results)

| # | Market | Price | Pair Cost | Signals | Score |
|---|--------|-------|-----------|---------|-------|
| 1 | Will the Fed announce a rate cut at the March 2026 FOMC meeting? | YES 18% / NO 74% | $0.920 | PAIR_COST_ARB · RESOLUTION_EDGE | 🔴 4 (HIGH) |
| 2 | Will FIFA announce 2030 World Cup host cities by March 14, 2026? | YES 52% / NO 44% | $0.960 | RESOLUTION_EDGE · CONTENTION | 🔴 3 (HIGH) |
| 3 | Will Bitcoin close above $95,000 on March 13, 2026? | YES 44% / NO 53% | $0.970 | RESOLUTION_EDGE · MOMENTUM_DIV | 🟡 2 (MEDIUM) |

---

## Agent Commentary

**Market 1 — Fed rate cut March FOMC (🔴 HIGH)**
Resolves in ~18 hours. Pair cost $0.920 — mechanical gap exists. Price at 18% YES is directionally reasonable (Fed has signaled pause), but $0.920 pair cost means the book is stale or illiquid.
→ **Risk flag:** FOMC markets often have thin liquidity in final hours — slippage will eat the arb spread. Check order book depth before executing. Executable pair cost (best ask YES + best ask NO) likely higher than mid price.
→ **Recommend:** Validate via `references/gamma-api-scanner-endpoints.md` order book endpoint before sizing.

**Market 2 — FIFA 2030 host cities announcement (🔴 HIGH)**
Resolves in ~31 hours. Price at 52% YES — genuinely contested. CONTENTION signal confirms active informed trading. Resolution criteria risk: "announce host cities" is ambiguous — does a press leak count? Does it need official FIFA communication channel?
→ **Risk flag:** Ambiguous resolution criteria on short-dated market = admin dispute risk. If resolution is contested, funds locked during arbitration.
→ **Recommend DD:** Check FIFA official communications and resolution criteria wording on Polymarket before entering. High risk of dispute even if event occurs.

**Market 3 — Bitcoin close above $95K (🟡 MEDIUM)**
Resolves in ~14 hours (EOD March 13). Price at 44% with momentum divergence — recent price spike likely noise. BTC currently trading near $92K based on market pricing.
→ **Monitor:** Single strong signal but direction uncertain. If you have a BTC price view, this is a short-dated expression. Otherwise pass — coin flip equivalent with fees.

---

## Notes on Expiring Mode

- Expiring scan = highest time pressure. Signals decay faster.
- PAIR_COST_ARB in expiring markets: validate order book *before* acting — slippage often kills the gap in final hours.
- RESOLUTION_EDGE near ambiguous events: always check resolution criteria wording — vague criteria = dispute risk.
- Best use: morning scan to catch overnight mispricings before market corrects.
