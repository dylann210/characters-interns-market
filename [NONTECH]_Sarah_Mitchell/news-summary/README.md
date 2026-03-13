# News Summary

A dual-mode news intelligence skill for OpenClaw / ZeroClaw agents — delivers structured web news digests and YouTube video summaries with source attribution and actionable takeaways.

---

## What is this skill?

**News Summary** operates in two distinct modes depending on user input:

| Mode | Trigger | Description |
|------|---------|-------------|
| **Mode 1: Web News Digest** | Any news/trend query | Runs parallel WebSearch queries, cross-references results, and synthesizes a structured digest with headlines, analysis, and action items |
| **Mode 2: YouTube Summary** | YouTube URL detected (`youtube.com/` or `youtu.be/`) | Calls the VidCap API to extract key points, notable quotes, and actionable takeaways from video content |

---

## Who is this for?

| Character Role | Primary Use Case |
|----------------|-----------------|
| **Content Writers** | Track trending topics and surface story angles before writing |
| **Market Analysts** | Monitor industry shifts, competitor moves, and emerging signals |
| **Researchers** | Get cross-verified summaries of breaking developments across multiple sources |
| **Social Media Managers** | Stay current on what's trending to inform post timing and messaging |
| **Executives / Decision Makers** | Consume dense news quickly with clear "what to do with this" guidance |
| **Video Consumers** | Skip long YouTube videos — get timestamped key points and quotes in minutes |

---

## Setup

### Mode 1 — Web News Digest

No setup required. Uses the platform's native `WebSearch` tool.

### Mode 2 — YouTube Summary

Requires the VidCap dependency and API key.

**Install dependencies:**

```bash
pip install -r requirements.txt
```

**Set environment variable:**

```bash
# .env
VIDCAP_API_KEY=your_api_key_here
```

> If `VIDCAP_API_KEY` is not set, the skill will inform the user and offer to fall back to Mode 1 (web search coverage of the video topic).

---

## How it works

**Mode 1 (Web News Digest):**
The agent decomposes the topic into 3-5 search queries covering different angles (breaking news, expert analysis, data, regional impact, outlook), runs them in parallel via `WebSearch`, cross-references recency and source overlap, then synthesizes a structured digest.

**Mode 2 (YouTube Summary):**
The agent detects the YouTube URL, runs `vidcap.py summary-custom` with a structured extraction prompt, then parses the API response into a timestamped key points format with notable quotes and actionable takeaways.

---

## Script Reference

All scripts live in `scripts/`.

| Command | Description |
|---------|-------------|
| `python scripts/vidcap.py summary-custom "<URL>" --prompt "<prompt>"` | Generate a custom summary from a YouTube video using a user-defined extraction prompt |
| `python scripts/vidcap.py info "<URL>"` | Fetch basic video metadata (title, duration, channel) without full transcription — used as fallback when summary fails |

---

## Output Format

**Mode 1 — Web News Digest:**

```
## [Topic] — News Digest

### 1. [Headline]
[2-3 sentence summary of the core development]
Source: [Publication Name](URL)

### 2. [Headline]
...

### Analysis
[What pattern emerges across stories; signal vs. noise]

### What to do with this
- [Actionable recommendation #1]
- [Actionable recommendation #2]
```

**Mode 2 — YouTube Summary:**

```
## Video Summary: [Video Title]

### Key Points
- [Timestamp] — [1-2 sentence point summary]
- [Timestamp] — ...

### Notable Quotes
> "[Verbatim quote]" — [Speaker, if identifiable]

### Worth Your Time?
[Who should watch; whether reading the summary is sufficient]

### What to do with this
- [Actionable recommendation #1]
- [Actionable recommendation #2]
```

---

## Quick Examples

**Mode 1 — Web news query:**

```
What's happening with AI regulation in the EU this week?
Focus on new legislation, enforcement actions, and industry responses.
```

**Mode 2 — YouTube video:**

```
https://www.youtube.com/watch?v=dQw4w9WgXcQ
Summarize this — I need key points and any actionable insights.
```

---

Powered by **OpenClaw / ZeroClaw**.
