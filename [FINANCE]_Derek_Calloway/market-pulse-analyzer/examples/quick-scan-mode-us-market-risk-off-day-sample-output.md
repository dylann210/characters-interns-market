# Example: Quick Scan Mode — Risk-Off Day

Demonstrates Quick Scan output for a typical US market risk-off session.
Data is illustrative (not live). Format mirrors real agent output exactly.

---

## User Prompt

```
Scan the market for me
```

---

## Agent Output

## Market Pulse — 2026-03-11

**Sentiment: risk-off**

### Indices
- S&P 500:   5,614.32 (-0.87%) | RSI 41.2 | bearish (MA20 < MA50)
- Nasdaq:    17,482.10 (-1.24%) | RSI 38.5 | bearish (MA20 < MA50)
- Dow Jones: 41,938.45 (-0.52%) | RSI 44.7 | bearish (MA20 < MA50)

### Commodities
- Gold:      2,931.40 (+1.15%) | RSI 63.8 | bullish (MA20 > MA50)
- Silver:    32.84 (+0.73%) | RSI 57.1 | bullish (MA20 > MA50)
- Crude Oil: 66.12 (-1.43%) | RSI 36.9 | bearish (MA20 < MA50)

### Forex
- EUR/USD: 1.0892 (+0.31%) | RSI 52.4
- GBP/USD: 1.2941 (+0.18%) | RSI 49.6
- USD/JPY: 147.23 (-0.44%) | RSI 43.1

### Key Takeaways
1. Cross-asset pattern confirms risk-off: all three US indices sold off while Gold gained over 1% — textbook flight-to-safety rotation. USD/JPY declining adds to the defensive read.
2. Gold was the session's strongest performer (+1.15%); Nasdaq led losses (-1.24%) on elevated tech selling.
3. Nasdaq RSI at 38.5 is approaching oversold territory — watch for short-term bounce attempts near the 50-day MA. Crude Oil RSI at 36.9 suggests persistent demand concern.

> Data as of 2026-03-11T16:05:22. Not financial advice.

---

## Notes

- `risk-off` sentiment derived from: Indices ↓ + Gold ↑ pattern (Cross-Asset Sentiment Framework)
- RSI values in 30–45 range → bearish zone but not yet oversold extreme
- Oil decline alongside equities suggests "Recession Fear" overlay (see `references/market-indicators-guide.md`)
- To generate an interactive HTML version of this output, use: "full dashboard"
