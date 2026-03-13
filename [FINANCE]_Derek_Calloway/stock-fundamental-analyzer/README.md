# Stock Fundamental Analyzer

Automated equity research reports for any US stock. Fetches live fundamentals from Yahoo Finance, calculates 9 core metrics, compares against sector peers, and delivers a structured valuation opinion — in terminal or HTML format.

**Character:** Derek Calloway (#5) — Market Analyst / Multi-Asset Trader

---

## User Requirements

**No API key needed.** This skill uses Yahoo Finance (via `yfinance`) — completely free, no registration required.

1. Ensure Python 3.10+ is installed
2. Set the skill base directory in your environment (or use the full path when invoking):
   ```bash
   export STOCK_SKILL_DIR="$HOME/.claude/skills/stock-fundamental-analyzer"
   ```
3. That's it — the skill is ready to use.

---

## Dev Setup

> **Users do not need to read this section.** This documents what the dev team has pre-installed.

- Python 3.10+
- Dependencies: `pip install yfinance pandas plotly`

**Scripts:**
| Script | Purpose |
|--------|---------|
| `scripts/stock-fundamental-fetch-and-calculate.py` | Fetch ticker + peer data from Yahoo Finance, calculate all 9 metrics, output JSON |
| `scripts/stock-fundamental-generate-html-report.py` | Read JSON output, generate interactive HTML report with Plotly charts |

Output directory: `scripts/output/`

---

## Usage

### Quick Analysis (terminal)
```
analyze AAPL
fundamentals NVDA
is TSLA overvalued
analyze Microsoft no peers
```

### Full HTML Report
```
full report AAPL
generate HTML report for TSLA
detailed report NVDA
```

### Notes
- Ticker symbols only (US stocks). Company names auto-mapped: "analyze Apple" → AAPL
- Add "no peers" to skip peer comparison and speed up execution

---

## Limitations

- **US stocks only** — Yahoo Finance US coverage (NASDAQ, NYSE, AMEX)
- **Data delayed ~15 min** — not suitable for intraday trading decisions
- **Peer map covers 10 sectors** — niche sectors (e.g., Space, Cannabis) may return "Peer data unavailable"
- **Small-cap data gaps** — Yahoo Finance may have incomplete financials for micro/small-cap companies
- **Not financial advice** — all output is relative valuation analysis, not investment recommendations
