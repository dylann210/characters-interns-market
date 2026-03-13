# Market Pulse Analyzer

Daily multi-asset market overview for US indices, commodities, and forex. Calculates technical indicators (MA20, MA50, RSI-14, volume) and delivers cross-asset sentiment commentary. Two modes: Quick Scan (terminal summary) or Full Dashboard (interactive HTML).

**Character:** Derek Calloway (#5) — Market Analyst / Multi-Asset Trader

---

## User Requirements

**No API key needed.** This skill uses Yahoo Finance via `yfinance` — zero registration, zero cost.

Nothing to set up as a user. Just trigger the skill and it fetches live market data automatically.

---

## Usage

### Quick Scan (default)
Terminal-only summary. Fast, concise.

```
scan market
market pulse
morning briefing
what happened in the market today
```

### Full Dashboard
Generates interactive HTML report with Plotly charts.

```
full dashboard
market report
generate HTML report
```

### Custom Tickers
Add any valid Yahoo Finance symbol alongside the default 9 assets.

```
scan market, also check AAPL and NVDA
morning briefing, add BTC-USD
full dashboard, include NG=F and TSLA
```

---

## Default Coverage

| Asset Class | Tickers |
|-------------|---------|
| Indices | S&P 500 (^GSPC), Nasdaq (^IXIC), Dow Jones (^DJI) |
| Commodities | Gold (GC=F), Silver (SI=F), Crude Oil (CL=F) |
| Forex | EUR/USD, GBP/USD, USD/JPY |

---

## Limitations

- **US market focus (v1)** — all indices and commodities quoted in USD
- **~15 min data delay** — yfinance is not real-time; not suitable for HFT or scalping
- **Weekend/holiday** — shows last available trading day data (labeled clearly in output)
- **Yahoo Finance dependency** — occasional rate limits or downtime; retry if fetch fails
- **MA50 signal** requires 50+ trading days of history (about 2.5 months); new tickers may show "N/A"

---

## Dev Setup

Pre-installed by the OpenClaw dev team. Users do not need to run these steps.

**Python 3.10+** required.

```bash
pip install yfinance pandas pandas_ta plotly
```

**Scripts:**

| Script | Purpose |
|--------|---------|
| `scripts/market-pulse-fetch-and-calculate.py` | Fetches OHLCV data, calculates MA20/MA50/RSI-14/volume, outputs `market_pulse_data.json` |
| `scripts/market-pulse-generate-html-dashboard.py` | Reads JSON, generates self-contained interactive HTML dashboard |

**Output directory:** `scripts/output/`
