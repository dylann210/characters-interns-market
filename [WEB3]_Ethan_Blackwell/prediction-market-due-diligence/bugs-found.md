# prediction-market-due-diligence — Bugs Found
**Tested:** 2026-03-12
**Script:** `scripts/generate-dd-report.py`

---

## Test Results

| Test | Description | Result |
|------|-------------|--------|
| Test 1 | Full DD Flow — HTML from analysis JSON | **PASS** |
| Test 2 | Script Standalone — Valid JSON | **PASS** |
| Test 3 | Error — Missing required fields | **PASS** |
| Test 4 | Error — Empty input (no stdin, no --input) | **FAIL** |
| Test 5 | HTML Visual Validation | **PASS w/ bugs** |

---

## Bugs

### BUG-001 — Test 4 FAIL: Empty stdin prints error, not usage
**Severity:** Medium
**Location:** `scripts/generate-dd-report.py:58-61`

**Behavior:**
```
$ python3 generate-dd-report.py < /dev/null
Error: Empty input from stdin
Exit code: 2
```

**Expected:** "Print usage, exit code 2"
**Actual:** "Error: Empty input from stdin, exit code 2" — no usage instructions shown.

Root cause: `sys.stdin.isatty()` check (line 53) only triggers for interactive TTY. When stdin is piped/redirected with empty content, falls into empty-string check (line 60) that prints error without usage. Two different code paths, only one shows usage.

---

### BUG-002 — Verdict box always green regardless of verdict type
**Severity:** Medium (visual/semantic)
**Location:** `scripts/generate-dd-report.py:169`, CSS class `box-verdict`

**Behavior:** The verdict box uses hardcoded class `box-verdict` (green `#f0fdf4` / dark `#14532d`) for ALL verdict types — BET YES, BET NO, and SKIP all render with green background.

**Reproduction:**
```json
{"verdict": "BET NO — Strong edge against", "edge": -0.5, ...}
```
→ Still renders green verdict box.

**Expected:** Verdict box color should reflect verdict type:
- BET YES → green
- BET NO → red/orange
- SKIP → neutral gray

---

### BUG-003 — Bear case "strong" rows colored green (same as bull case)
**Severity:** Low (visual confusion)
**Location:** `scripts/generate-dd-report.py:27-31`, `build_case_rows()`

**Behavior:** `STRENGTH_COLORS` maps `strong → green (#dcfce7)`, applied to BOTH bull and bear tables. A strong bear argument (bearish evidence) renders green — same color as a strong bull argument. No visual differentiation between bull and bear strength.

**HTML evidence (test1 report, line 54):**
```html
<tr style="background:#dcfce7"><td>Macro tightening...</td>
```
Bear case row with green background.

**Expected:** Bear case rows should use a different color scheme (e.g., inverted: strong bear = red, weak bear = light).

---

### BUG-004 — Empty bull_case/bear_case arrays pass validation silently
**Severity:** Low (data quality)
**Location:** `scripts/generate-dd-report.py:34-36`, `validate_input()`

**Behavior:**
```json
{"bull_case": [], "bear_case": [], ...}
```
→ Passes validation, generates HTML with empty tables (headers only, no rows), exit 0.

SKILL.md requires 3–5 arguments per side. Script only checks field existence, not minimum array length.

**Reproduction:**
```bash
echo '{"market":"x","resolution_date":"2025-12-31","resolution_criteria":"x","current_market_price":0.5,"bull_case":[],"bear_case":[],"probability_estimate":0.5,"edge":0.0,"verdict":"SKIP"}' | python3 generate-dd-report.py
# Exit 0, empty tables rendered, no warning
```

---

## Observations (not bugs, just notes)

- **Invalid JSON syntax vs missing fields have different exit codes:** syntax error → exit 1, missing fields → exit 2. Not documented in SKILL.md troubleshooting but consistent with Unix convention.
- **Float fields as strings are silently accepted:** `"current_market_price": "0.5"` passes `validate_input()` and `float()` coerces it. Loose but functional.
- **HTML sections order:** Base Rate → Bull → Bear → Uncertainties → Verdict. Matches SKILL.md spec exactly.
- **Timestamp accuracy:** Uses `datetime.now(timezone.utc)` — correct UTC timestamp.
- **Dark mode:** Implemented via `@media(prefers-color-scheme:dark)` — all sections covered.

---

## Unresolved Questions

- Should BUG-003 differentiation be row-level (color by section) or column-level (bear strength uses inverted palette)? UX tradeoff.
- BUG-002: Should verdict type be parsed from the `verdict` string field, or should a separate `verdict_type: "BET_YES|BET_NO|SKIP"` field be added to the JSON schema?
