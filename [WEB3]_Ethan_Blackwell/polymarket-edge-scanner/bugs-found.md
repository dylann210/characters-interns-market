# Polymarket Edge Scanner — Bugs Found
Date: 2026-03-12 | Tester: Task 110

---

## Test Results Summary

| Test | Desc | Status | Notes |
|------|------|--------|-------|
| T1 | `--category crypto --limit 20` | PASS* | Runs, but only 1/20 markets matched |
| T2 | `--mode hot --limit 10` | PASS* | Runs, but hot logic is broken (see Bug 3) |
| T3 | `--mode expiring` | PASS* | Runs, but 0 results always (see Bug 4) |
| T4 | `--category invalid_xyz` | PASS | Exit 2 + valid categories listed |
| T5 | HTML validation | PARTIAL | Renders, links work, but scores all LOW (see Bug 6) |

*Runs without error but output is misleading/wrong

---

## Bugs

### BUG-01: `tags` field is `null` in API response — category filter degraded
**Severity:** High
**File:** `scripts/scan-polymarket-edges.py:105-114` (`get_market_tags`)

API returns `"tags": null` for all markets (verified). `get_market_tags()` expects a list but receives `None`, returns `[]`. Category matching falls back to keyword-only matching in question text. Result: only 1/20 markets matched for `--category crypto --limit 20` (vs. expected ~5-10 of 100 total).

**Evidence:**
```
Sample tags: [None, None, None]
crypto --limit 20 → only 1 match
```

---

### BUG-02: `--mode hot` fetches only `--limit` markets then sorts locally
**Severity:** High
**File:** `scripts/scan-polymarket-edges.py:161-167` (`filter_hot`) + `main()` L407

`fetch_markets(limit)` fetches exactly `--limit` markets in API default order. `filter_hot()` then sorts those N markets by volume. This does NOT return the globally hottest markets.

**Evidence:**
- `--mode hot --limit 10` → max volume seen: **$10.5M**
- Global top in 100-market fetch: **$33.8M** ($25.6M, $22.2M also missed)
- User expects "top 10 highest-volume markets globally", gets "sort of whatever first 10 the API returned"

---

### BUG-03: `--mode expiring` always returns 0 markets
**Severity:** High
**File:** `scripts/scan-polymarket-edges.py:170-180` (`filter_expiring`)

`filter_expiring()` correctly looks for markets resolving in 0–48h. But with default `--limit 50`, the API returns markets whose nearest `endDate` is 2026-03-31 (19 days away). No markets expire within 48h in any fetch tested.

**Additional:** 8 of 100 fetched markets have *past* `endDate` values yet are still marked `active=true` by the API — these are silently dropped by `filter_expiring()`'s `0 < hours_left` check with no warning.

**Evidence:**
```
Expiring in 48h (from 100 markets): 0
Nearest endDate: 2026-03-31T12:00:00Z  (19 days away)
Past-dated but "active": 8/100
```

Script exits 0 with an HTML report containing "No edge opportunities found" — no stderr warning, no non-zero exit code to indicate data problem.

---

### BUG-04: `PAIR_COST_ARB` and score bonus never fire — dead code in practice
**Severity:** Medium
**File:** `scripts/scan-polymarket-edges.py:196-198, 240-242`

All binary markets return `outcomePrices` summing to exactly `1.000`. The `PAIR_COST_ARB` filter requires sum < 0.97 and `score_market()` bonus requires < 0.95. These conditions never occur for normal binary markets.

**Evidence:**
```
All pair costs in hot report: ['1.000', '1.000', '1.000', '1.000', '1.000', '1.000', '1.000', '1.000']
```

---

### BUG-05: All edge scores are LOW (1) — scoring system ineffective
**Severity:** Medium
**File:** `scripts/scan-polymarket-edges.py:186-244`

Every market in hot report scores 1 (LOW). Reason: filter thresholds conflict with the data being scanned:

- `MOMENTUM_DIV`: requires `volume < 5000` — hot markets have $82K–$10.5M volume, never triggers
- `RESOLUTION_EDGE`: requires `endDate within 72h` — no markets resolve that soon
- `FIRST_MOVER`: requires `volume < 10000` AND `age ≤ 7d` — hot markets excluded by volume
- `CONTENTION`: requires `volume > 50000` AND `0.40 ≤ price ≤ 0.60` — only fires when price is contentious

Result: most markets only trigger `CONTENTION` (score=1) or nothing. HIGH conviction (score≥3) is practically unreachable with current thresholds.

---

### BUG-06: HTML subtitle claims "UTC" but uses local time
**Severity:** Low
**File:** `scripts/scan-polymarket-edges.py:262`

```python
date_str = datetime.now().strftime("%Y-%m-%d %H:%M")
```
`datetime.now()` returns local time. HTML says `Generated 2026-03-12 15:xx UTC` but value is machine local time (Asia/Saigon = UTC+7), not UTC.

---

### BUG-07: No stderr output for 0-result scans
**Severity:** Low
**File:** `scripts/scan-polymarket-edges.py` (main, ~L428)

When `--mode expiring` returns 0 markets and 0 edges, script exits 0 silently. No warning that "no expiring markets found" vs "potential API issue". A non-zero exit or stderr warning would help callers detect data problems.

---

## Unresolved Questions

1. Does Gamma API support server-side category/tag filtering via query params (e.g. `?tags=crypto`)? If yes, server-side filter would fix BUG-01 and BUG-02 together.
2. Why are 8 markets with past `endDate` still returned with `active=true`? API inconsistency or intended?
3. Is there a Polymarket endpoint that returns markets sorted by volume natively? Would fix BUG-02 without large pagination.
