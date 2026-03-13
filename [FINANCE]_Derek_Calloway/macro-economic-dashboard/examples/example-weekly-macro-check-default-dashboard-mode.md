# Example: Weekly Macro Check — Default Dashboard Mode

## User Input
> "What's the macro outlook this week?"

---

## Agent Action

1. Detects: no specific indicator → **DASHBOARD mode**
2. Runs: `python3 scripts/macro_dashboard_builder.py`
3. Reads: `scripts/output/macro_summary.json`
4. Presents full analysis:

---

## Agent Output

## Macro Economic Overview — March 10, 2025

### Key Indicators
| Indicator | Current | Prev | Change | Signal |
|-----------|---------|------|--------|--------|
| Fed Rate | 4.25% | 4.50% | -25 bps | 🟡 |
| CPI YoY | 3.2% | 3.0% | +20 bps | 🔴 |
| Core CPI YoY | 3.8% | 3.7% | +10 bps | 🔴 |
| GDP Growth | 2.3% | 3.1% | Q4 2024 | 🟡 |
| Unemployment | 4.1% | 3.9% | +20 bps | 🟡 |
| 10Y Yield | 4.62% | — | — | — |
| 2Y Yield | 4.38% | — | — | — |
| Yield Spread (10Y-2Y) | +0.24% | — | Normal | 🟢 |
| USD Index | 103.4 | 104.1 | -0.7 | 🟡 |

### Macro Stance: MIXED

### Impact Analysis
- **Stocks:** CPI re-acceleration at 3.2% YoY — up from 3.0% — reduces probability of near-term Fed cuts. Growth stocks (high P/E, long duration) face multiple compression. Value and dividend names relatively favored.
- **Gold:** Real yields still elevated at ~0.8% (10Y nominal minus CPI). Gold needs either rate cuts or a risk-off shock to break higher. Neutral to slightly bearish near-term.
- **Forex (USD):** USD softening (-0.7 on DXY) despite sticky inflation — market pricing in 2 cuts by year-end. If CPI surprises higher next print, expect USD reversal. EUR/USD watching 1.09 level.
- **Bonds:** Yield curve now slightly positive (+24 bps). Recession signal fading. Short-end (2Y at 4.38%) offers attractive carry vs duration risk. Prefer 2Y over 10Y until curve steepens further.

### Risk Flags
- ⚠️ CPI accelerating for 2nd consecutive month (2.8% → 3.0% → 3.2%) — watch next print
- ⚠️ Unemployment ticking up (3.9% → 4.1%) — labor market softening, but not alarming yet
- ✅ Yield curve no longer inverted — recession signal diminished

### Fed Outlook
**Hold at 4.25%** at next meeting. CPI re-acceleration reduces urgency to cut. Fed needs 2-3 consecutive CPI prints showing disinflation before resuming cuts. First cut now pushed to Q3 2025 at earliest.

> Dashboard saved: `output/macro_dashboard.html`
> *Data: Federal Reserve Economic Data (FRED). Not financial advice.*
