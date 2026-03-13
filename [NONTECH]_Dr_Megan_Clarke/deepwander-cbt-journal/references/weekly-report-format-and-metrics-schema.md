# Weekly Report Format and Metrics Schema

> **Triggered when:** user says "report," "weekly," "summary," "progress," or "how am I doing"
> **Data source:** `state/user-profile.json` → `sessions` array, filtered to last 7 days
> **Minimum sessions required:** 3 (if fewer, respond: "I need at least 3 sessions to generate a meaningful report. You've had [N] so far — keep going, and I'll have something useful for you soon.")

---

## Data Schema: What to Read from user-profile.json

Each session entry in the `sessions` array should contain:

```json
{
  "session_id": "string",
  "date": "ISO 8601 date string",
  "duration_minutes": "number (estimated)",
  "mood_before": "number 1-10",
  "mood_after": "number 1-10",
  "primary_emotions": ["string"],
  "trigger_tags": ["string"],
  "distortions_detected": ["string"],
  "key_insight": "string (1 sentence)",
  "homework_assigned": "string",
  "homework_completed": "boolean | null (null = not yet checked)"
}
```

**Date filter for weekly report:** sessions where `date` falls within last 7 calendar days from today.

---

## Report Generation Logic

### 1. Mood Trend
- Compute average `mood_before` across filtered sessions
- Compute average `mood_after` across filtered sessions
- Compute per-session delta: `mood_after - mood_before`
- Overall direction:
  - Average delta > +1 → ↑ trending up
  - Average delta < -1 → ↓ trending down
  - Otherwise → → stable

### 2. Top Recurring Themes
- Flatten all `trigger_tags` from filtered sessions
- Count frequency, return top 3
- If tie: list both

### 3. Most Frequent Distortions
- Flatten all `distortions_detected` from filtered sessions
- Count frequency, return top 2–3
- **Pattern alert:** if any single distortion appears 4+ times → trigger explicit flag section

### 4. Progress Comparison
- If a previous weekly report exists in `state/` → compare:
  - Average mood delta (this week vs. last)
  - Top distortion frequency (increasing / decreasing / new)
  - Homework completion rate (this week vs. last)
- If no prior report: skip this section

### 5. Homework Completion Rate
- Count sessions where `homework_completed === true`
- Rate = completed / total sessions with homework assigned
- Display as fraction and plain language (e.g., "2 out of 3")

---

## Report Output Format

Output as markdown in chat. Readable, warm tone. Emoji used sparingly (max 1 per section header for scannability).

---

```markdown
## Your Week in Review
[Date range: Mon DD – Sun DD]

---

### Mood Trend
Average mood entering sessions: **[X]/10**
Average mood leaving sessions: **[X]/10**
Direction: [↑ improving / ↓ declining / → stable]

[1-sentence plain-language interpretation, e.g.: "Most sessions ended on a lighter note than they started — that's worth noticing."]

---

### Sessions This Week
**[N] sessions** | Estimated reflection time: ~[N × avg_duration] minutes

---

### Top Themes
The situations and areas that came up most:
1. [Theme 1]
2. [Theme 2]
3. [Theme 3]

---

### Thinking Patterns Detected
The mental habits that appeared most often this week:
- [Distortion 1] — [N] times
- [Distortion 2] — [N] times
[if applicable: - [Distortion 3] — [N] times]

[If pattern alert triggered:]
> ⚠️ **Pattern to watch:** [Distortion name] has shown up [N] times across your sessions. This is worth looking at together — it may be a habitual lens your mind defaults to under stress.

---

### Key Insights
Moments of clarity and shifts in perspective from this week:
- "[key_insight from session 1]"
- "[key_insight from session 2]"
[list all non-null key insights from filtered sessions]

---

### Homework
[If homework assigned this week:]
Assigned: [homework_assigned from most recent session]
Completion: [N] of [N] completed

[If no homework assigned:] *(No between-session practice assigned this week.)*

---

### Since Last Week
[Only render this section if prior report exists]
- Mood trend: [better / similar / harder] compared to last week
- [Distortion X]: [appearing more / less / about the same]
- Homework follow-through: [up / down / same]

---

### One Focus for Next Week
[Single, specific, actionable suggestion derived from the most frequent distortion or theme]
Example: "This week, when you catch yourself using 'always' or 'never' language, pause and ask: 'Is this actually always true, or does it feel that way right now?'"

---

*This summary reflects [N] sessions from [date range]. Keep going — patterns become clearer over time.*
```

---

## Edge Cases

| Situation | Response |
|---|---|
| Fewer than 3 sessions in last 7 days | "I need at least 3 sessions to generate a meaningful report. You've had [N] so far — keep going." |
| No distortions detected across all sessions | Omit distortion section; note "No strong cognitive patterns flagged this week." |
| All mood_before and mood_after are identical | Note "Mood ratings were consistent across sessions — hard to draw a trend from that alone." |
| No key insights recorded | Omit insights section silently |
| homework_completed is null on all entries | Report as "Not yet checked in on" rather than "incomplete" |
