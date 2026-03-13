# 🎬 Viral Content Decoder — Reverse-Engineer Why Videos Go Viral

## What

Viral Content Decoder reverse-engineers viral videos to extract the exact formulas behind their success — then turns those formulas into actionable templates your brand can steal. Drop a YouTube URL, get a structural breakdown of hooks, retention mechanics, emotional arcs, and CTAs. Then adapt the formula for your niche or batch-compare multiple videos to find niche-wide patterns.

## Who

**Content creators** looking to understand what makes their niche tick before spending hours filming
**Small business owners** wanting to replicate viral formats without guessing what works
**Marketing teams** needing systematic frameworks to brief video creators at scale

---

## Features

### 🔍 Mode 1: DECODE — "Why Did This Go Viral?"

Full structural autopsy of a single video. Works with YouTube URLs (auto-fetch transcript + stats) or manual text paste (TikTok, Instagram, any platform).

- Scores Hook (0–3s), Retention Bridge (3–30s), Body Structure, Emotional Arc, and CTA — each out of 10
- Identifies hook type (Shock, Curiosity Gap, Contrarian, Social Proof, etc.)
- Maps emotional trigger sequence across the video
- Produces a **"Steal This Formula"** section with adaptable hook and CTA templates
- Chat output only — fast, no files

### 🎨 Mode 2: ADAPT — "Make This Work For My Brand"

Transforms a decoded formula into a brand-specific content playbook.

- Requires a completed DECODE breakdown + your brand/niche context
- Generates 5–7 hook templates tailored to your specific niche (not generic)
- Maps the viral body pattern to your topic with a full content outline
- Adds caption/description templates, thumbnail concept, and emotional arc recommendation — per platform
- Saves DOCX Adaptation Playbook to `output/adapt-{slug}-{date}.docx`

### 📊 Mode 3: BATCH — "Find The Niche Formula"

Cross-analyze 2–10 YouTube videos to extract the dominant formula for your niche.

- Identifies dominant hook types, body patterns, and emotional triggers across all videos
- Finds the engagement sweet spot (duration range, like/comment ratios)
- Flags outliers and explains why they broke the mold
- Outputs a **"The Niche Formula"** summary + 3 prioritized actionable takeaways
- Saves DOCX Pattern Report to `output/batch-{slug}-{date}.docx`

---

## Dev Setup

### Requirements

- **Python:** 3.7 or higher
- **pip packages:** `youtube_transcript_api`, `python-docx`, `google-api-python-client`
- **YouTube Data API key** (optional — for view counts, likes, comment counts)

### Installation

1. **Install Python dependencies:**
   ```bash
   pip install youtube_transcript_api python-docx google-api-python-client
   ```

2. **Verify installation:**
   ```bash
   python3 -c "from youtube_transcript_api import YouTubeTranscriptApi; print('✓ youtube_transcript_api installed')"
   python3 -c "import docx; print('✓ python-docx installed')"
   ```

3. **(Optional) Set up YouTube API key for full stats:**
   ```bash
   export YOUTUBE_API_KEY="your_api_key_here"
   ```
   Get a free key at [Google Cloud Console](https://console.cloud.google.com/) → APIs & Services → YouTube Data API v3.

   Without an API key, transcript analysis still works. View/like/comment counts will be unavailable.

4. **Test fetch script:**
   ```bash
   python3 skill_new/viral-content-decoder/scripts/fetch-viral-content-data.py decode \
     --url "https://youtube.com/watch?v=dQw4w9WgXcQ"
   ```

   Expected output (JSON):
   ```json
   {
     "title": "Rick Astley - Never Gonna Give You Up",
     "channel": "Rick Astley",
     "views": 1400000000,
     "duration": "3:33",
     "transcript": "...",
     "publish_date": "2009-10-25"
   }
   ```

---

## User Setup

### Activation Keywords

OpenClaw recognizes these to trigger Viral Content Decoder:

- `"decode video"` — e.g., "Decode this video for me: [URL]"
- `"why is this viral"` — e.g., "Why is this video viral?"
- `"analyze video"` — e.g., "Analyze this YouTube video"
- `"adapt content"` — e.g., "Adapt this formula for my fitness brand"
- `"compare videos"` — e.g., "Compare these 5 videos and find the pattern"
- `"viral formula"` — e.g., "Find the viral formula in this niche"

### How to Use

1. **Open OpenClaw** and select **Viral Content Decoder** from the character menu
2. **Paste a YouTube URL** or **describe your request** using an activation keyword
3. For TikTok or Instagram content, **paste the caption or transcript text** directly — script fetch is YouTube-only
4. For ADAPT mode, **provide your brand context** (niche, target audience, platform) when prompted
5. **Receive analysis** in chat — ADAPT and BATCH modes also save DOCX reports to `output/`

---

## Usage Examples

### Mode 1: DECODE

**Request:**
> "Decode this video: https://youtube.com/watch?v=abc123"

**What you get in chat:**
```
## 🎬 Viral Breakdown: "10 Money Habits That Changed My Life"
Channel: Graham Stephan | Views: 4.2M | Duration: 12:34

### Hook (0-3s) — Score: 9/10
- Type: Curiosity Gap + Social Proof
- What happens: "I went from $0 to $4M in 6 years using these 10 habits..."
- Why it works: Quantified transformation + implied exclusivity

### Viral Score: 8.4/10
Verdict: Listicle + aspirational arc with strong CTA placement — textbook personal finance format.

### Steal This Formula
- Hook template: "I went from [starting point] to [result] in [timeframe] using these [N] [topic]..."
- Body pattern: Numbered listicle, 60-90s per item, personal story per point
- CTA: Subscribe ask at 70% mark before last item reveal
```

---

### Mode 2: ADAPT

**Request:**
> "Adapt the Graham Stephan formula for my skincare brand targeting Gen Z women in the UK"

**What you get:**
- 5 hook templates for skincare niche (e.g., "I switched to 3-step routines and my skin cleared in 4 weeks...")
- Content outline mapping the listicle pattern to skincare topics
- Caption template for TikTok and YouTube Shorts
- DOCX Adaptation Playbook saved to `output/adapt-skincare-genz-uk-2026-03-12.docx`

---

### Mode 3: BATCH

**Request:**
> "Compare these 5 productivity videos and find the pattern: [URL1], [URL2], [URL3], [URL4], [URL5]"

**What you get:**
```
## 🎬 Niche Pattern Report: Productivity / Self-Improvement
Videos analyzed: 5 | Date: 2026-03-12

### The Niche Formula
> Hook: "I [did extreme thing] for [timeframe] and here's what happened..."
> Body: Before/After Story Arc → 3-5 tactical takeaways → personal revelation
> Emotion: Curiosity → Aspiration → Hope
> CTA: Soft subscribe + related video teaser
```

- DOCX Pattern Report saved to `output/batch-productivity-2026-03-12.docx`

---

## Output

### What You Get Per Mode

#### DECODE
- 📝 **Viral Breakdown** in chat — scored across 5 dimensions, "Steal This Formula" section included
- No file downloads

#### ADAPT
- 📝 **Adaptation report** in chat — niche-specific hooks, content outline, caption templates, thumbnail concept
- 📄 **DOCX Adaptation Playbook** at `output/adapt-{slug}-{date}.docx`
  - Formatted for sharing with video creators or social media managers
  - Includes all hook templates, content structure, and platform-specific notes

#### BATCH
- 📝 **Niche Pattern Report** in chat — dominant patterns, outliers, "The Niche Formula"
- 📄 **DOCX Pattern Report** at `output/batch-{slug}-{date}.docx`
  - Summary table of all analyzed videos
  - Consolidated formula + 3 prioritized takeaways

---

## Limitations

### What Viral Content Decoder Can Do
✅ YouTube videos with auto-generated or manual captions
✅ TikTok, Instagram, Twitter/X — via manual transcript/caption paste
✅ Structural analysis (hook, retention, body, CTA scoring)
✅ Emotional arc mapping using proven engagement psychology frameworks
✅ Brand adaptation and platform-specific content templates
✅ Batch comparison of 2–10 YouTube videos

### What Viral Content Decoder Cannot Do
❌ **Predict future virality** — analysis is diagnostic, not predictive
❌ **Guarantee views or engagement** — formula extraction improves odds, not outcomes
❌ **Auto-fetch TikTok or Instagram** — no public transcript API; manual paste only
❌ **Non-video content** — not designed for blog posts, podcasts, or image carousels

### Technical Limitations

#### 1. YouTube Only for Auto-Fetch
- Transcript + stats auto-fetch works via YouTube API and `youtube_transcript_api`
- TikTok/Instagram/Reels: paste caption or transcript text manually using `--text` mode
- Short-form videos (<60s) may have sparse transcripts — hook analysis still works, body analysis may be limited

#### 2. YouTube API Quota
- YouTube Data API has a free daily quota (~10,000 units/day)
- Each video stats request costs ~5 units; batch of 10 = ~50 units — well within quota for normal use
- **If quota is exceeded:** script auto-falls back to transcript-only; stats unavailable until midnight Pacific
- **Error:** HTTP 403 `quotaExceeded`

#### 3. Transcripts Disabled
- Some creators disable auto-captions (common for music videos, highly edited content)
- **Error:** `TranscriptsDisabled`
- **Workaround:** Paste transcript manually using `--text` mode

#### 4. DOCX Generation Requires python-docx
- DECODE mode works without `python-docx`
- ADAPT and BATCH modes require it for report generation
- **Fix:** `pip install python-docx`

#### 5. Batch Mode: 2–10 Videos
- Fewer than 2 URLs: not enough data for pattern analysis — skill will ask for more
- More than 10 URLs: reduces cross-analysis quality — skill will ask you to narrow down

---

## Troubleshooting

| Error | Fix |
|-------|-----|
| `TranscriptsDisabled` | Captions unavailable. Paste transcript text manually, use `--text` mode. |
| `Invalid YouTube URL` | URL format not recognized. Verify it's a valid youtube.com URL. For TikTok/Instagram, use `--text` mode. |
| `quotaExceeded` (HTTP 403) | Daily YouTube API quota hit. Script auto-falls back to transcript-only. Stats return after midnight Pacific. |
| `ModuleNotFoundError: python-docx` | Run `pip install python-docx`. DECODE mode still works without it. |
| No `YOUTUBE_API_KEY` set | Stats unavailable; transcript analysis still works. Set `export YOUTUBE_API_KEY="..."` for full stats. |
| `ConnectionError` / `TimeoutError` | Check internet. Retry once. If persistent, YouTube may be temporarily unavailable. |

---

## Support & Feedback

**Found a bug?** Check the `### Troubleshooting` section in `SKILL.md` for detailed error handling.

**Want to contribute?** Viral Content Decoder is part of the OpenClaw ecosystem. Feedback on accuracy, usability, or new features is welcome.

---

**Last updated:** March 2026
**Status:** Production-ready
**Version:** 1.0
