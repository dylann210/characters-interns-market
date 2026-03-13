# defi-ecosystem-report-generator — Bugs Found
**Date:** 2026-03-12 | **Tester:** Task 102

---

## Test Results Summary

| Test | Status | Notes |
|------|--------|-------|
| Test 1: Script Pipeline — Arbitrum | PASS | Pipeline runs end-to-end, HTML renders |
| Test 2: Quick Overview — Ethereum | PASS | TVL $55.69B (>$10B ✓), Rank #1 ✓ |
| Test 3: Full Report — Base | PASS | 5 sections ✓, disclaimer ✓, no investment thesis ✓ |
| Test 4: Chain Name Validation | PARTIAL FAIL | Case-insensitive ✓, FakeChain ✓, Typo "Arbitrm" FAIL |
| Test 5: Edge Cases | PARTIAL FAIL | Canto renders ✓, timeout handled ✓, empty DEX display BUG |

---

## Bugs Found

### BUG-01 (HIGH) — Active DEX Count Always 0, Top DEX Table Empty
**File:** `scripts/analyze-defi-ecosystem-metrics-from-raw-json.py` — `analyze_dex()`, line 165
**Severity:** High — completely breaks DEX section accuracy

**Root cause:** Script reads `p.get("volumeStats", {}).get("daily", 0)` to find active protocols, but the DeFi Llama `/overview/dexs/{chain}` API does **not** return a `volumeStats` field. Actual daily volume is at `p.get("total24h", 0)`.

**Impact:**
- `active_dex_count` = 0 for ALL chains (including Arbitrum with $327M/day volume)
- `top_5_dexes` always returns empty `[]`
- `top_dex` always `None`
- HTML report shows "No DEX activity tracked for this chain" even for Arbitrum

**Evidence:**
```
Arbitrum analyzed-arbitrum.json:
  active_dex_count: 0
  top_5_dexes: []
  top_dex: null
```
Arbitrum raw-arbitrum.json DEX protocol[0]:
```json
{ "total24h": 2063896, "volumeStats": null }
```

---

### BUG-02 (HIGH) — Protocol TVL Inflated / Exceeds Chain TVL
**File:** `scripts/analyze-defi-ecosystem-metrics-from-raw-json.py` — `analyze_protocols()`, lines 120–131
**Severity:** High — misleading data, wrong dominance %

**Root cause:** `chainTvls[chain]` for bridge protocols includes assets locked in bridge contracts **on the source chain**, not actual deployed DeFi TVL on that chain. No filtering applied.

**Impact for Arbitrum:**
- Hyperliquid Bridge shows `chainTvls["Arbitrum"] = $3.96B` but actual chain TVL = $2.01B
- Top protocol TVL ($3.96B) > entire chain TVL ($2.01B) — impossible ratio
- Dominance % calculation is broken: `3960 / 2011 * 100 = 196%`
- Actual top DeFi protocol on Arbitrum should be Aave V3 ($742M)

**Evidence:**
```
Arbitrum chain TVL: $2.01B
Hyperliquid Bridge "Arbitrum" chainTvls: $3.96B (197% of chain TVL)
```

---

### BUG-03 (MEDIUM) — Fuzzy Match Fails for Typical Typos ("Arbitrm")
**File:** `scripts/fetch-defi-ecosystem-data.py` — `resolve_chain_name()`, lines 46–73
**Severity:** Medium — poor UX, no suggestion shown

**Root cause:** Fuzzy logic uses only substring matching. "Arbitrm" neither contains "Arbitrum" nor is contained by "Arbitrum" → falls through all 4 strategies → returns no suggestions.

**SKILL.md claim (Troubleshooting section):**
> `ERROR: Chain 'arbitrum' not found. Did you mean: Arbitrum`

**Actual output:**
```
ERROR: Chain 'Arbitrm' not found in DeFi Llama.
Run without args to see examples of valid chain names.
```
No suggestion given, despite "Arbitrm" being 1 character deletion away from "Arbitrum".

---

### BUG-04 (MEDIUM) — CEX Protocols Included in DeFi Rankings
**File:** `scripts/analyze-defi-ecosystem-metrics-from-raw-json.py` — `analyze_protocols()`, lines 120–131
**Severity:** Medium — misleading category classification

**Root cause:** No filter excludes CEX category protocols. DeFi Llama tracks CEX deposits under chain TVL but CEX are not DeFi.

**Impact:**
- Ethereum #1 protocol: "Binance CEX" ($63.7B, category=CEX) — not a DeFi protocol
- Ethereum #5: "OKX" ($9.69B, category=CEX)
- These protocols dominate the top 10 and distort concentration signals and narrative

---

### BUG-05 (LOW) — Empty DEX Data: $200 Volume Shown but Active DEXs = 0 (Inconsistent UI)
**File:** `scripts/html-report-sections-renderer.py` — `render_dex_section()`
**Severity:** Low — confusing display

**Impact for Canto:**
- Cards show: `24h Volume: $200.00`, `Active DEXs: 0`
- Table shows: "No DEX activity tracked for this chain"
- $200 comes from `total24h` in DEX API but no protocol has `volumeStats.daily > 0` (BUG-01)
- User sees contradictory data: volume exists but "no DEX activity"

---

### BUG-06 (LOW) — SKILL.md Step 4 Redundant: HTML Already Has Static Narrative
**File:** `SKILL.md` — Step 4 of Mode 2: FULL REPORT
**Severity:** Low — documentation inconsistency

**Issue:** SKILL.md instructs Claude to generate an LLM narrative and overlay it on the HTML. But `html-report-sections-renderer.py` `render_summary_section()` already generates a static narrative from data and embeds it in the HTML.

**Effect:** LLM produces a narrative that is printed in chat only. The HTML report's built-in narrative from the script is never updated. Two narratives exist (HTML internal + LLM chat text), but HTML one is never replaced.

---

### BUG-07 (LOW) — `datetime.utcnow()` Deprecation Warning (Python 3.12+)
**Files:** All 3 scripts
**Severity:** Low — no functional impact currently, will break on Python 3.14

All scripts emit:
```
DeprecationWarning: datetime.datetime.utcnow() is deprecated...
```
Same for `datetime.utcfromtimestamp()` in the HTML generator.

---

## Unresolved Questions

1. Is Hyperliquid Bridge's `chainTvls["Arbitrum"]` a known DeFi Llama data quirk for cross-chain bridges, or a data model issue? Fixing BUG-02 requires understanding if we should use `chainTvls` or filter by category.
2. Should CEX protocols be excluded from the DeFi ranking entirely, or flagged separately? (BUG-04)
3. Should BUG-06 be fixed by having the HTML report use a placeholder that Claude replaces, or by removing the SKILL.md Step 4 instruction?
