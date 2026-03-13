# Example: Inflation Deep Dive — 6-Month Indicator Mode

## User Input
> "Show me inflation trends for the past 6 months"

---

## Agent Action

1. Detects: "inflation" + "6 months" → **INDICATOR mode** + custom range
2. Runs: `python3 scripts/macro_dashboard_builder.py --months 6`
3. Reads: `scripts/output/macro_summary.json`
4. Focuses commentary on CPI + Core CPI only

---

## Agent Output

## Inflation Deep Dive — Past 6 Months (Sep 2024 – Mar 2025)

### CPI & Core CPI Trend
| Month | CPI YoY | Core CPI YoY | MoM Change (CPI) |
|-------|---------|--------------|------------------|
| Sep 2024 | 2.4% | 3.3% | +0.2% |
| Oct 2024 | 2.6% | 3.3% | +0.2% |
| Nov 2024 | 2.7% | 3.3% | +0.3% |
| Dec 2024 | 2.9% | 3.2% | +0.4% |
| Jan 2025 | 3.0% | 3.3% | +0.5% ⚠️ |
| Feb 2025 | 3.2% | 3.8% | +0.2% |

### What This Means

**Trend: Re-acceleration.** CPI has risen for 6 consecutive months, from 2.4% in September to 3.2% in February. The pace has not been uniform — January's +0.5% MoM was the hottest monthly print since mid-2023, driven by shelter and services components.

**Core CPI is the Fed's focus.** Core (ex-food, energy) remained sticky in the 3.2–3.3% band for Q4 2024, then jumped to 3.8% in February. This is the key concern: core inflation is re-accelerating, not just headline. The Fed's 2% target remains distant.

**Fed implications.** The FOMC had penciled in two 25 bps cuts in H1 2025. The January and February prints effectively rule out a March cut. Markets are now pricing first cut in Q3 2025. If March CPI comes in above 3.2%, a "no cut in 2025" scenario becomes plausible.

**Asset impact:**
- **Bonds:** 2Y yield likely range-bound 4.2–4.5% until CPI shows sustained deceleration
- **Gold:** Sticky inflation is structurally supportive long-term, but rising real yields cap upside near-term
- **Equities:** Growth stocks vulnerable to P/E compression; energy and materials may outperform as inflation hedge
- **USD:** Sticky US inflation relative to peers (ECB already cutting) supports USD strength vs EUR, JPY

### Risk Watch
- ⚠️ Jan 2025 MoM +0.5% — single-month spike or new trend? March print will clarify
- ⚠️ Core CPI at 3.8% is highest since mid-2024 — services inflation proving persistent
- ✅ Energy prices not a major contributor — this is demand-side inflation, harder to resolve

> Dashboard saved: `output/macro_dashboard.html` (6-month view)
> *Data: Federal Reserve Economic Data (FRED). Not financial advice.*
