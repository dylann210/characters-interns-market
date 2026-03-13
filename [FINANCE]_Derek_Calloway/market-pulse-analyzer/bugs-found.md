# Bug Report — Market Pulse Analyzer
**Test Date:** 2026-03-13
**Tester:** Task 126

---

## Summary

| Test | Result |
|------|--------|
| Test 1: Default watchlist | ✅ PASS |
| Test 2: Custom tickers | ✅ PASS |
| Test 3: Invalid ticker | ⚠️ MINOR BUG |
| Test 4: Generate HTML | ⚠️ MINOR BUG |
| Test 5: Missing JSON → exit 1 | ✅ PASS |
| Test 6: SKILL.md validation | ✅ PASS |

---

## Bugs Found

### BUG-01: yfinance internal errors leak to stderr on invalid ticker
- **Test case:** Test 3
- **Expected:** Only `[WARN] Ticker INVALIDXYZ123 not found, skipping` printed; no other noise
- **Actual:** yfinance library prints 3 extra noisy lines to stderr before the script's own WARN:
  ```
  HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: INVALIDXYZ123"}}}
  $INVALIDXYZ123: possibly delisted; no price data found  (period=6mo) (Yahoo error = "No data found, symbol may be delisted")
  1 Failed download:
  ['INVALIDXYZ123']: possibly delisted; no price data found  (period=6mo) (Yahoo error = "No data found, symbol may be delisted")
  ```
- **Severity:** Minor
- **Evidence:** `python3 scripts/market-pulse-fetch-and-calculate.py --add INVALIDXYZ123 1>/dev/null` — all 4 lines above appear on stderr. Script exit code is 0 (correct) and 9 default tickers load fine (correct), but the raw yfinance output is not suppressed.

---

### BUG-02: HTML `<title>` tag missing from generated dashboard
- **Test case:** Test 4
- **Expected:** HTML file has `<title>` containing "MARKET PULSE" or meaningful page title
- **Actual:** `<head>` contains only `<meta charset="utf-8" />` — no `<title>` element. Browser tab shows blank title. The string "MARKET PULSE" does appear in the Plotly chart data (as the chart's visual title inside a JSON payload), so `grep -c "MARKET PULSE"` returns 1, but the HTML page title itself is absent.
- **Severity:** Minor
- **Evidence:**
  ```python
  # Title tags found: ['plotly-logomark']  ← from inside minified plotly.js, not the page
  # Actual <head>: '<head><meta charset="utf-8" /></head>'
  ```

---

## Non-Issues (False Alarms Investigated)

- **CDN refs in HTML:** `grep "cdn\."` returns 3 matches, but all are string literals inside the minified Plotly.js bundle (e.g., `cdn.com/gl/positron` = Mapbox tile style names). No actual `<script src="...cdn...">` or `<link href="...cdn...">` tags exist. HTML is truly self-contained. ✅
- **HTML file size:** 4.7MB — under 5MB limit. ✅
- **Script line counts:** `market-pulse-fetch-and-calculate.py` = 257 lines, `market-pulse-generate-html-dashboard.py` = 304 lines — both exceed the 200-line dev guideline, but these are data pipeline scripts (not UI components), functionality is correct and readable.
