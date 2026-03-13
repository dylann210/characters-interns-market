# Portfolio Performance Analyzer

Free local alternative to CoinTracker/Koinly. No account, no upload, no subscription — your trade data stays on your machine.

## Prerequisites

- Python 3.8+ (stdlib only — no pip install required)
- Trade history CSV exported from Binance, OKX, or Bybit

## Setup — Export CSV from Exchange

| Exchange | Steps |
|----------|-------|
| **Binance** | Orders → Trade History → Export → Select date range → Download |
| **OKX** | Trade → Orders → Filled Orders → Export |
| **Bybit** | Orders → Trade History → Export Records |

Exchange format is auto-detected from the CSV header row. Use `--exchange` flag if auto-detect fails.

## Usage

**Quick Stats** — text summary in seconds:
```bash
python3 scripts/portfolio-parse-trade-history-csv.py trades.csv
python3 scripts/portfolio-calculate-performance-metrics.py
```

**Full Dashboard** — HTML report with charts:
```bash
python3 scripts/portfolio-parse-trade-history-csv.py trades.csv
python3 scripts/portfolio-calculate-performance-metrics.py
python3 scripts/portfolio-generate-html-dashboard.py
```

Or just ask Zara: *"Analyze my trades"* / *"Full dashboard for Q4 review"*

## Output

- `output/trades_normalized.json` — Unified trade schema (intermediate)
- `output/metrics_summary.json` — All calculated metrics
- `output/dashboard_{date}.html` — Self-contained HTML dashboard (Full Dashboard mode only)

Dashboard sections: KPI cards · Equity curve · Monthly PnL heatmap · Top/Bottom 5 trades

## Limitations

- **FIFO cost basis only** — no LIFO/HIFO/ACB methods
- **Spot trades only** — futures, margin, options not supported
- **Realized PnL only** — open positions excluded from all metrics
- **Single exchange per file** — merge CSVs manually for multi-exchange analysis
- Supported pairs: USDT/USDC/BTC/ETH/BNB quote currencies

## Privacy

100% local execution. No data is uploaded, transmitted, or logged anywhere.
All output files written to `output/` directory on your machine.
