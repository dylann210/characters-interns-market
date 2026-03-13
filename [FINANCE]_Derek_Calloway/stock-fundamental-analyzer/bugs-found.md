# Bug Report — stock-fundamental-analyzer
**Date:** 2026-03-13 | **Tester:** Sam | **Branch:** tiger

---

## Summary

| Test | Result | Notes |
|------|--------|-------|
| Test 1: AAPL large-cap | ✅ PASS | All 9 metrics, 4 peers, exit 0 |
| Test 2: JPM Financial | ⚠️ PARTIAL | Exit 0, sector correct, but 3 null metrics + gross_margin=0 |
| Test 3: AAPL --no-peers | ✅ PASS | peers: null, exit 0 |
| Test 4: Invalid ticker | ⚠️ PARTIAL | Exit 1, message clear, but HTTP 404 leaks to stderr |
| Test 5: HTML with peers | ✅ PASS | 3 charts generated, peer tickers in HTML |
| Test 6: HTML no-peers | ✅ PASS | 2 charts, skips peer chart gracefully |
| Test 7: Missing JSON | ✅ PASS | Exit 1, error message clear |
| Test 8: SKILL.md validation | ✅ PASS | 172 lines, YAML OK, Troubleshooting present, no XML tags |
| Test 9: E2E NVDA quick | ✅ PASS | Fetch + JSON OK |
| Test 10: E2E TSLA full | ✅ PASS | HTML generated, exit 0 |

**Bugs found: 3**

---

### BUG-1: earnings_history `quarter` field always empty string
- **Test case:** Test 1, 2, 9, 10
- **Expected:** `"quarter": "Q1 2025"` or `"4Q2025"` etc.
- **Actual:** `"quarter": ""` for all 4 earnings entries on every ticker
- **Severity:** Minor
- **Evidence:**
  ```json
  {"quarter": "", "estimate": 1.62253, "actual": 1.65, "surprise_pct": 1.69}
  ```
  Quarter label is missing — yfinance `earnings_dates` index not being formatted and written to field.

---

### BUG-2: Financial sector (JPM) yields 3 null metrics + gross_margin = 0.0
- **Test case:** Test 2
- **Expected:** Null or N/A label for bank-incompatible metrics; gross_margin shows actual value or N/A
- **Actual:** `ev_ebitda: null`, `debt_equity: null`, `current_ratio: null`, `gross_margin_pct: 0.0`
- **Severity:** Minor
- **Evidence:**
  ```json
  "metrics": {
    "ev_ebitda": null,
    "debt_equity": null,
    "current_ratio": null,
    "gross_margin_pct": 0.0
  }
  ```
  `gross_margin_pct: 0.0` is misleading (not the same as "not applicable"). For banks, yfinance doesn't return gross profit — the script should output `null` rather than `0.0`. The other three null metrics are structurally expected for banks but not documented in SKILL.md or README.

---

### BUG-3: HTTP 404 error printed to stderr before clean error message on invalid ticker
- **Test case:** Test 4
- **Expected:** Only clean error: `Error: Ticker 'INVALIDXYZ123' not found on Yahoo Finance`
- **Actual:** Two raw HTTP 404 JSON lines printed to stderr first, then clean message
- **Severity:** Minor
- **Evidence:**
  ```
  HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: INVALIDXYZ123"}}}
  HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: INVALIDXYZ123"}}}
  Fetching fundamentals for INVALIDXYZ123...
  Error: Ticker 'INVALIDXYZ123' not found on Yahoo Finance
  EXIT: 1
  ```
  yfinance internals print HTTP errors before script-level error handling kicks in. Noisy UX.

---

### BUG-4: HTML report not self-contained — CDN dependency
- **Test case:** Test 5, 6, 10
- **Expected:** Self-contained HTML (no external network dependency)
- **Actual:** HTML loads Plotly from CDN: `<script src="https://cdn.plot.ly/plotly-latest.min.js">`
- **Severity:** Major
- **Evidence:**
  ```html
  <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
  ```
  Report fails to render charts when offline. `include_plotlyjs=False` is set on all chart `to_html()` calls while main HTML template only links CDN. README claims "self-contained HTML."

---

## No Bugs (as verified)

- SKILL.md: valid YAML, 172 lines (< 300), no XML tags, Troubleshooting section present ✅
- Description contains all required keywords: stock, fundamental, analyze, valuation, peer ✅
- `--no-peers` flag works correctly, `peers: null` in JSON ✅
- Peer chart skipped gracefully when peers is null ✅
- Peer tickers excluded from own-peer list (AAPL not in AAPL peers) ✅
- Exit codes correct on all error paths ✅
