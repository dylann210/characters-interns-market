# Macro Economic Dashboard

US macroeconomic intelligence powered by Federal Reserve (FRED) data. Tracks 8 key indicators — Fed rate, CPI, Core CPI, GDP, unemployment, 10Y/2Y yields, and USD index — and generates an interactive Plotly dashboard with multi-asset impact analysis.

**Character:** Derek Calloway (#5) — Market Analyst / Multi-Asset Trader
**Pipeline position:** Skill #3 of Derek's macro-to-market workflow:
`market-pulse-analyzer` → `stock-fundamental-analyzer` → **`macro-economic-dashboard`**

---

## User Requirements

You need one thing: a **free FRED API key** from the Federal Reserve.

### Get your FRED API key (2 minutes)
1. Go to [fred.stlouisfed.org](https://fred.stlouisfed.org)
2. Click **My Account** → **Register** (free, no credit card)
3. After login → **My Account** → **API Keys** → **Request API Key**
4. Copy your key and set it as an environment variable:

```bash
# Add to ~/.zshrc or ~/.bashrc
export FRED_API_KEY=your_key_here

# Reload shell
source ~/.zshrc
```

That's it. The skill handles everything else.

---

## Usage

```
"What's the macro outlook this week?"
→ Full dashboard: 8 indicators, macro stance, impact on stocks/gold/forex/bonds

"Show me inflation trends for the past 6 months"
→ Deep dive on CPI + Core CPI with 6-month history

"Yield curve status?"
→ 10Y-2Y spread analysis, inversion check, bond market implications

"What does the current GDP data say?"
→ GDP growth context with historical comparison
```

---

## Dev Setup

Python 3.10+ required. Install dependencies:

```bash
pip install fredapi pandas plotly
```

Scripts location: `scripts/`
- `fred_data_fetcher.py` — FRED API wrapper, series config, derived metrics
- `macro_dashboard_builder.py` — Plotly dashboard builder, JSON summary generator

Output: `scripts/output/` (created automatically)
- `macro_dashboard.html` — interactive 4-panel chart
- `macro_summary.json` — structured data for commentary

---

## Limitations

- **US only** — FRED = Federal Reserve Economic Data, US indicators exclusively
- **GDP lag** — quarterly data, released ~1 month after quarter end; recent quarter may be absent
- **Not financial advice** — macro analysis for informational purposes only
- **Free tier** — FRED API has generous limits (120 requests/minute); rarely an issue
