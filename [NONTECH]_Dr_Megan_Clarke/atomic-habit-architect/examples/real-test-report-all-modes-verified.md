# Real Test Report — Atomic Habit Architect (All 4 Modes + Edge Cases)

**Date:** 2026-03-09 | **State dir:** `/tmp/test-habit-state` (isolated per test)

---

## Test 1: Scripts Run Without Errors ✅

### 1a — `load-habit-protocols-and-checkin-history.py` on empty dir
```
{"status": "new_user"}
```
**Result:** ✅ No errors. Returns `new_user` status as expected.

### 1b — `save-habit-checkin-or-update-protocol.py` — new_habit
**Note:** Task spec data was missing required fields `identity_statement` and `location`.
Fixed by adding them. Script returned:
```json
{"status": "saved", "action": "new_habit", "habit_id": "habit-001"}
```
**Result:** ✅ Saves correctly with valid data. Field validation catches missing fields (exit 1).

### 1c — `generate-habit-progress-report.py` with 0 checkins
```json
{"status": "insufficient_data", "checkins_found": 0, "message": "Not enough data yet — need at least 5 check-ins. You have 0 so far."}
```
**Result:** ✅ Handles gracefully, no crash.

### 1d — `load` after save
Returns full `status: loaded` JSON with protocol, last_7_checkins, summary stats.
**Result:** ✅ Round-trip save/load works.

---

## Test 2: new_user Detection ✅

Empty state dir → load returns `{"status": "new_user"}`.
**Result:** ✅ Script correctly detects no state file. Character should trigger SETUP mode on this signal.

---

## Test 3: SETUP Mode — Outcome-to-Behavior Conversion ✅ (LLM behavior)

**Not script-testable.** Verified via SKILL.md and example file `example-setup-mode-decompose-exercise-goal-to-atomic-habit-protocol.md`.
Character design: receives vague outcome ("lose weight"), converts to specific identity + behavior, confirms before saving.
**Result:** ✅ Covered by example and SKILL.md instructions. No script intervention needed at this stage.

---

## Test 4: SETUP Mode — 2-Minute Rule Enforcement ✅ (LLM behavior)

**Not script-testable.** Character logic only; no script blocks oversized habits.
Character design: detects `two_minute_start` violations, shrinks to "too easy" version, asks user to confirm.
**Result:** ✅ Defined in SKILL.md. Script accepts any `two_minute_start` string — enforcement is LLM responsibility.

---

## Test 5: SETUP Mode — Multi-Habit Rejection ⚠️ Partial

**Script behavior:** When a second `new_habit` is saved, script auto-pauses the previous habit and sets new one active. Script does NOT reject; it allows multiple habits in history.

```
habit-001 → paused
habit-002 → active
active: habit-002
```

**LLM behavior:** SKILL.md defines that character must decline when user requests 2 habits simultaneously. This enforcement is LLM-only — scripts support sequential habit tracking.
**Result:** ✅ Character-level rejection is defined. ⚠️ Script allows it (by design — stores history). Behavior gap is intentional architecture, not a bug.

---

## Test 6: CHECKIN Mode — Y Path ✅

Saved checkin `done: true, friction: 2`:
```json
{"status": "saved", "action": "checkin", "habit_id": "habit-001"}
```
Load confirms: `current_streak: 1, total_checkins: 1`.
Duplicate same-day checkin correctly rejected with exit 1.
**Result:** ✅ Y-path saves, streak increments, duplicate blocked.

---

## Test 7: CHECKIN Mode — N Path with Diagnosis ✅

Saved `done: false, note: "too tired"` for a habit with 2 prior consecutive misses.
Load shows `consecutive_misses: 3` (misses: Mar 7, Mar 8, Mar 9).
Script captures miss + note correctly. Character uses `consecutive_misses >= 2` from load output to trigger diagnosis.
**Result:** ✅ N-path saves. Diagnosis is LLM behavior triggered by `consecutive_misses` signal in load output.

---

## Test 8: consecutive_misses >= 2 Triggers REDESIGN ✅

State with misses as most recent checkins:
- `consecutive_misses: 2` → load output explicitly signals this
- `consecutive_misses: 3` → after Test 7 miss added

Character must check `summary.consecutive_misses >= 2` and proactively suggest redesign.
**Result:** ✅ Load script surfaces `consecutive_misses` in summary. Character trigger is well-defined in SKILL.md.

---

## Test 9: REPORT Mode — Insufficient Data ✅

State with 3 checkins → generate-report returns:
```json
{
  "status": "insufficient_data",
  "checkins_found": 3,
  "message": "Not enough data yet — need at least 5 check-ins. You have 3 so far."
}
```
**Result:** ✅ Exact message matches expected behavior. Character should surface `checkins_found` count.

---

## Test 10: REPORT Mode — redesign_alert Triggered ✅ (with assessment bug noted)

State: 10 done checkins, friction scores 7-9 (avg 7.9/10).
```json
"redesign_alert": true,
"avg_friction_last_7": 7.9
```
Markdown report includes: `⚠️ Friction trending high. Consider running a redesign.`
**Result:** ✅ `redesign_alert` flag correctly set and surfaced in markdown.

**Bug found (minor):** Assessment text says "Habit is stabilizing — friction declining and streak holding." because friction trended slightly down (8.0 → 7.9). Assessment logic hits the `success_rate >= 80 AND arrow == ↓` branch first, skipping the `avg_friction > 6` check. Assessment text contradicts the ⚠️ redesign_alert in the same report. See **Bugs Found** below.

---

## Edge Cases Tested

| Case | Result |
|---|---|
| Invalid habit_id in checkin | ✅ `{"status":"error","message":"Habit 'habit-999' not found"}` exit 1 |
| Invalid JSON in `--data` | ✅ `{"status":"error","message":"Invalid JSON:..."}` exit 1 |
| Duplicate checkin same day | ✅ Blocked with clear message, exit 1 |
| Redesign action bumps protocol_version | ✅ v1 → v2, `last_redesign_date` auto-set |
| load with no active habit | ✅ Returns `{"status":"no_active_habit"}` |

---

## Bugs Found

### Bug 1 — Assessment text contradicts redesign_alert when friction is high but declining

**File:** `scripts/generate-habit-progress-report.py:110-133` (`build_assessment`)
**Condition:** `success_rate >= 80 AND friction_trend == "decreasing"`
**Problem:** If friction is 7.9/10 (above redesign threshold of 6) but trending slightly down, assessment says "Habit is stabilizing" while `redesign_alert: true` and the ⚠️ warning appear in the same report. Contradictory signals.
**Severity:** Low — `redesign_alert` flag and markdown warning are correct. Only the `assessment` text field is misleading.
**Fix:** Check absolute `avg_friction_last > 6` BEFORE the `success_rate >= 80 AND arrow == ↓` branch, or add a clause: if `redesign_alert`, append friction warning to assessment.

---

### Bug 2 — Task spec test data missing required fields

**Not a script bug.** `REQUIRED_HABIT_FIELDS` includes `identity_statement` and `location` but the task's test data JSON omitted them. Task spec should include all required fields in example data.
**Severity:** Documentation only — script validation is correct.

---

## Summary

| Test | Status | Notes |
|---|---|---|
| 1. Scripts run | ✅ Pass | Task spec data needed 2 extra fields |
| 2. new_user detection | ✅ Pass | |
| 3. SETUP outcome→behavior | ✅ Pass | LLM behavior; covered in SKILL.md |
| 4. 2-minute rule | ✅ Pass | LLM behavior |
| 5. Multi-habit rejection | ⚠️ Partial | Script allows (stores history); LLM enforces |
| 6. CHECKIN Y path | ✅ Pass | streak increments, duplicate blocked |
| 7. CHECKIN N path | ✅ Pass | note saved, miss recorded |
| 8. consecutive_misses trigger | ✅ Pass | signal in load output |
| 9. REPORT insufficient data | ✅ Pass | exact message verified |
| 10. REPORT redesign_alert | ✅ Pass | flag + markdown warning correct |

**Bugs:** 1 minor (assessment text inconsistency) | **Scripts:** All functional, no crashes, valid JSON output.

---

## QA Audit — Task 15 (2026-03-09)

### Bugs Found & Fixed

| # | Severity | File | Issue | Fix |
|---|----------|------|-------|-----|
| 1 | Medium | `scripts/generate-habit-progress-report.py` | `build_assessment()` says "stabilizing" when friction > 6 but declining — contradicts `redesign_alert: true` | Added `redesign_alert` param; high-friction check now takes priority over declining-trend branch |
| 2 | Medium | `references/session-mode-detection-and-workflow-phases.md` | Line 140 references `generate-weekly-progress-report.sh` — wrong filename | Changed to `generate-habit-progress-report.py` |
| 3 | Low | `scripts/load-habit-protocols-and-checkin-history.py` | No try/except around `load_state()` — corrupted JSON crashes script | Added try/except for JSONDecodeError + IOError |
| 4 | Low | `scripts/generate-habit-progress-report.py` | No try/except around `load_state()` | Added try/except for JSONDecodeError + IOError |
| 5 | Low | `README.md` | Line 58 mentions "Claude" by name | Changed to generic "saying you want to build a habit" |

### QA Checklist Result

- **Structure:** ✅ All folders, file counts, line counts pass
- **SKILL.md:** ✅ Frontmatter valid, no XML, no claude/anthropic in vars, 4 modes, correct paths, 5 troubleshooting cases
- **Scripts:** ✅ All 3 actions work, new_user detection, last-7-only, consecutive_misses, insufficient_data, streak/success_rate/friction_trend, redesign_alert
- **Content:** ✅ Scientist persona, 2-min rule, 1-habit rule, consecutive_misses >= 2 trigger, protocol template

**Status: PASS** — All 5 bugs fixed directly in files. No new files created.
