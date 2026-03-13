# Real Test Report — viral-content-decoder End-to-End Validation

**Date:** 2026-03-12 | **Tester:** Task 71 | **Branch:** tiger

---

## Environment

| Item | Value |
|------|-------|
| Python | 3.14.3 |
| youtube_transcript_api | 1.2.4 (installed during test — API changed from static to instance method) |
| python-docx | 1.2.0 |
| YOUTUBE_API_KEY | Not set (transcript-only mode) |

**Fix applied:** `fetch-viral-content-data.py` line 32 — updated `YouTubeTranscriptApi.get_transcript(video_id)` (v0.x static API) → `YouTubeTranscriptApi().fetch(video_id)` (v1.x instance API).

---

## Test 1: fetch-viral-content-data.py

### 1a: decode --url (real YouTube video)

**Command:**
```bash
python3 scripts/fetch-viral-content-data.py decode --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

**Result:** PASS ✓

| Field | Value |
|-------|-------|
| video_id | dQw4w9WgXcQ |
| transcript words | 487 |
| title/stats | empty (no API key — expected) |
| fetched_at | 2026-03-12T03:30:06Z |

Evidence: Full Rick Astley lyrics returned in `transcript` field. JSON schema complete.

---

### 1b: decode --text (raw transcript paste)

**Command:**
```bash
python3 scripts/fetch-viral-content-data.py decode --text 'I built a $50k business in 30 days. Here is what I learned.'
```

**Result:** PASS ✓

| Field | Value |
|-------|-------|
| transcript | Exact text preserved |
| video_id/stats | empty (expected for text mode) |

Note: Use single quotes in shell to prevent `$` expansion.

---

### 1c: batch --urls (3 URLs)

**Command:**
```bash
python3 scripts/fetch-viral-content-data.py batch --urls "URL1,URL2,URL3"
```

**Result:** PASS ✓

| # | video_id | transcript words | Notes |
|---|----------|-----------------|-------|
| 1 | dQw4w9WgXcQ | 487 | EN transcript OK |
| 2 | 9bZkp7q19f0 | 0 | No EN captions — Korean only, graceful empty |
| 3 | kJQP7kiw5Fk | 581 | EN transcript OK |

Array returned all 3 items. Video without EN transcript returns empty `transcript` field (not an error — matches SKILL.md behavior).

---

### 1d: Error Cases

| Test | Command | Result | Exit Code |
|------|---------|--------|-----------|
| Invalid URL | `decode --url "https://notayoutube.com/video"` | `Error: Invalid YouTube URL` to stderr | 2 ✓ |
| No EN transcript | `decode --url "https://youtu.be/9bZkp7q19f0"` | Warning to stderr, empty transcript in JSON | 0 ✓ |
| Non-YouTube URL (TikTok) | `decode --url "https://www.tiktok.com/..."` | `Error: Invalid YouTube URL` | 2 ✓ |
| Batch with 1 invalid URL | `batch --urls "valid,invalid"` | Skips invalid, returns 1 valid item | 0 ✓ |

---

## Test 2: generate-viral-report-docx.py

### 2a: File input → DOCX

**Command:**
```bash
python3 scripts/generate-viral-report-docx.py \
  --markdown-file examples/example-decode-mrbeast-challenge-video.md \
  --output output/test-docx-output.docx
```

**Result:** PASS ✓

| Check | Value |
|-------|-------|
| File size | 38KB |
| Headings | 15 (correct hierarchy H1→H3) |
| Bullet items | 16 |
| Tables | 0 (source has no tables) |

---

### 2b: Markdown with tables + bullets + numbered lists

**Source:** `example-adapt-fitness-supplement-brand-from-viral-tasty-recipe-video-formula.md`

**Result:** PASS ✓

| Check | Value |
|-------|-------|
| Headings | 15 |
| Bullets | 14 |
| Numbered | 5 |
| Tables | 2 (Table Grid style, header row bold) |
| Table[0] cols | 2 — `['Field', 'Value']` |

---

### 2c: Inline --markdown-text (no file)

**Result:** PASS ✓

Headings: 3, Bullets: 2, Numbered: 2, Tables: 1 — all rendered correctly.

---

### 2d: DOCX Error Cases

| Test | Result | Exit Code |
|------|--------|-----------|
| `--output output.pdf` (wrong extension) | `Error: --output must be a .docx file.` | 2 ✓ |
| `--markdown-file nonexistent.md` | `Error: file not found: ...` | 2 ✓ |

---

## Test 3: Full Workflow (3 Modes)

### Mode 1 DECODE (URL → transcript → analysis ready)

**Flow:**
1. `fetch-viral-content-data.py decode --url "...dQw4w9WgXcQ"` → 487-word transcript JSON
2. LLM reads transcript, applies `viral-mechanics-hook-retention-cta-framework.md`
3. Output: markdown breakdown in chat

**Result:** PASS ✓ — Data pipeline functional. Transcript quality sufficient for LLM analysis.

---

### Mode 2 ADAPT (breakdown + brand context → DOCX playbook)

**Flow:**
1. DECODE output used as input
2. Brand context: InternsMarket / AI SaaS / YouTube Shorts
3. Markdown saved: `output/adapt-internsmarket-from-rickastley-2026-03-12.md`
4. DOCX generated: `output/adapt-internsmarket-from-rickastley-2026-03-12.docx` (37KB)

**Result:** PASS ✓ — DOCX opens with correct headings, table (5r×2c), bullet templates, numbered lists.

---

### Mode 3 BATCH (3 URLs → JSON array → pattern report → DOCX)

**Flow:**
1. `batch --urls "URL1,URL2,URL3"` → 3-item JSON array (487, 581, 131 words)
2. Cross-analysis markdown: `output/batch-music-viral-niche-pattern-report-2026-03-12.md`
3. DOCX: `output/batch-music-viral-niche-pattern-report-2026-03-12.docx`

**DOCX structure:** Headings: 8, Bullets: 10, Numbered: 3, Tables: 1 (4r×4c with video summary)

**Result:** PASS ✓

---

## Test 4: Edge Cases

| Case | Behavior | Result |
|------|----------|--------|
| Video with non-EN transcript only | Warning to stderr, empty `transcript` in JSON, valid JSON structure returned | PASS ✓ |
| `--text` with large input (2000 words) | All 2000 words preserved in transcript field | PASS ✓ |
| Non-YouTube URL (TikTok, Instagram) | `Error: Invalid YouTube URL` + exit 2 | PASS ✓ |
| Batch: 1 valid + 1 invalid URL | Invalid skipped with warning, valid returned | PASS ✓ |
| IP rate-limited by YouTube | Warning to stderr, empty transcript, valid JSON | PASS ✓ (graceful) |

**Long video (>30 min) note:** Could not test directly — IP rate-limited after batch tests. Long transcript via `--text` mode confirmed working at 2000 words (13KB). Script has no size limit; `YouTubeTranscriptApi` streams full transcript regardless of video length.

---

## Summary

| Test | Status |
|------|--------|
| 1a decode --url | PASS ✓ |
| 1b decode --text | PASS ✓ |
| 1c batch 3 URLs | PASS ✓ |
| 1d error handling | PASS ✓ (4/4 cases) |
| 2a DOCX from file | PASS ✓ |
| 2b DOCX with tables | PASS ✓ |
| 2c DOCX inline text | PASS ✓ |
| 2d DOCX error cases | PASS ✓ (2/2) |
| 3 Mode 1 DECODE flow | PASS ✓ |
| 3 Mode 2 ADAPT flow | PASS ✓ |
| 3 Mode 3 BATCH flow | PASS ✓ |
| 4 Edge cases | PASS ✓ (5/5) |

**Overall: 12/12 PASS**

---

## Bug Fixed During Test

**Script:** `fetch-viral-content-data.py:32`
**Issue:** `youtube_transcript_api` v1.x removed `YouTubeTranscriptApi.get_transcript()` static method
**Fix:** Changed to `YouTubeTranscriptApi().fetch(video_id)` instance call + iterate `.text` attribute instead of `["text"]` dict key
**Impact:** Without fix, all URL fetches silently returned empty transcripts

---

## Unresolved Questions

- Long video (>30 min) transcript not directly confirmed via live URL due to IP rate-limiting — test with fresh IP or `YOUTUBE_API_KEY` set
- `YOUTUBE_API_KEY` path untested (no key available) — stats fields (`views`, `likes`, `comments`) always 0 in this test run
