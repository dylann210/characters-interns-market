# Example 3: Weekly Mental Health Report — After Five Sessions

**Scenario:** User has completed 5 sessions over 7 days. Types: "show me my weekly report"

**Mode detected:** REPORT (message contains "weekly report")

---

## Trigger

**User:**
show me my weekly report

---

## Script Execution

```bash
python3 {baseDir}/scripts/generate-weekly-mental-health-report.py \
  --state-dir {baseDir}/state \
  --days 7
```

---

## Raw JSON Output from Script

```json
{
  "status": "ok",
  "date_range": {
    "from": "2026-03-03",
    "to": "2026-03-09"
  },
  "sessions_count": 5,
  "sessions": [
    {
      "session_id": "s001",
      "date": "2026-03-03",
      "duration_minutes": 18,
      "mood_before": 4,
      "mood_after": 5,
      "primary_emotions": ["anxiety", "overwhelm"],
      "trigger_tags": ["work overload", "saying no"],
      "distortions_detected": ["Should Statements", "Catastrophizing"],
      "key_insight": "I hold myself to standards I would never apply to a colleague.",
      "homework_assigned": "Write down one thing you completed today, no matter how small.",
      "homework_completed": true
    },
    {
      "session_id": "s002",
      "date": "2026-03-05",
      "duration_minutes": 25,
      "mood_before": 3,
      "mood_after": 6,
      "primary_emotions": ["frustration", "shame"],
      "trigger_tags": ["manager", "meeting", "saying no"],
      "distortions_detected": ["Catastrophizing", "Personalization"],
      "key_insight": "Not every reaction from my manager is about me — I was filling in blanks with my worst fears.",
      "homework_assigned": "Before the next team meeting, write down one neutral explanation for his behavior.",
      "homework_completed": true
    },
    {
      "session_id": "s003",
      "date": "2026-03-07",
      "duration_minutes": 20,
      "mood_before": 4,
      "mood_after": 6,
      "primary_emotions": ["anxiety", "shame"],
      "trigger_tags": ["manager", "saying no", "work boundary"],
      "distortions_detected": ["Should Statements", "Personalization"],
      "key_insight": "My need for approval may be driving the boundary problem more than the workload itself.",
      "homework_assigned": "Notice one moment each day where you agreed to something you didn't want to do.",
      "homework_completed": true
    },
    {
      "session_id": "s004",
      "date": "2026-03-08",
      "duration_minutes": 22,
      "mood_before": 3,
      "mood_after": 6,
      "primary_emotions": ["dread", "anxiety"],
      "trigger_tags": ["performance review", "manager", "job security"],
      "distortions_detected": ["Catastrophizing", "Mind-Reading"],
      "key_insight": "I wrote off the ending before it happened — and I have more to stand on than I gave myself credit for.",
      "homework_assigned": "When certainty shows up, write the actual evidence and one alternative explanation.",
      "homework_completed": null
    },
    {
      "session_id": "s005",
      "date": "2026-03-09",
      "duration_minutes": 19,
      "mood_before": 5,
      "mood_after": 7,
      "primary_emotions": ["worry", "uncertainty"],
      "trigger_tags": ["performance review", "work boundary", "self-worth"],
      "distortions_detected": ["Catastrophizing", "Negative Filtering"],
      "key_insight": "I kept listing what could go wrong without once asking what could go right.",
      "homework_assigned": "Before the review, write two things you've done well this quarter — specific examples.",
      "homework_completed": null
    }
  ],
  "computed": {
    "avg_mood_before": 3.8,
    "avg_mood_after": 6.0,
    "avg_mood_delta": 2.2,
    "mood_direction": "improving",
    "top_trigger_tags": ["saying no", "manager", "performance review"],
    "distortion_counts": {
      "Catastrophizing": 4,
      "Should Statements": 2,
      "Personalization": 2,
      "Mind-Reading": 1,
      "Negative Filtering": 1
    },
    "pattern_alerts": ["Catastrophizing"],
    "homework_completion_rate": {
      "assigned": 5,
      "completed": 3,
      "not_yet_checked": 2,
      "rate_of_confirmed": "3 of 3 confirmed"
    },
    "key_insights": [
      "I hold myself to standards I would never apply to a colleague.",
      "Not every reaction from my manager is about me — I was filling in blanks with my worst fears.",
      "My need for approval may be driving the boundary problem more than the workload itself.",
      "I wrote off the ending before it happened — and I have more to stand on than I gave myself credit for.",
      "I kept listing what could go wrong without once asking what could go right."
    ]
  },
  "report_markdown": "..."
}
```

---

## Wren's Rendered Response

**Wren:**

---

## Your Week in Review
[Mar 3 – Mar 9, 2026]

---

### Mood Trend
Average mood entering sessions: **3.8/10**
Average mood leaving sessions: **6.0/10**
Direction: ↑ improving

Every session this week ended meaningfully lighter than it started. That's not nothing — it suggests the reflection is actually doing something.

---

### Sessions This Week
**5 sessions** | Estimated reflection time: ~104 minutes

---

### Top Themes
The situations and areas that came up most:
1. Difficulty saying no / boundary-setting at work
2. Relationship with your manager
3. Upcoming performance review

---

### Thinking Patterns Detected
The mental habits that appeared most often this week:
- Catastrophizing — 4 times
- Should Statements — 2 times
- Personalization — 2 times

> ⚠️ **Pattern to watch:** Catastrophizing has shown up 4 times across your sessions this week. Your mind has a strong habit of jumping to worst-case outcomes and treating them as certainties — especially under work stress. This is worth looking at together directly.

---

### Key Insights
Moments of clarity and shifts in perspective from this week:
- "I hold myself to standards I would never apply to a colleague."
- "Not every reaction from my manager is about me — I was filling in blanks with my worst fears."
- "My need for approval may be driving the boundary problem more than the workload itself."
- "I wrote off the ending before it happened — and I have more to stand on than I gave myself credit for."
- "I kept listing what could go wrong without once asking what could go right."

---

### Homework
Most recent assignment: *Before the review, write two things you've done well this quarter — specific examples.*
Completion: 3 of 3 confirmed (2 most recent not yet checked in on)

---

### One Focus for Next Week
When you notice the "I just know this is going to go badly" feeling — treat it as a signal, not a fact. Ask: *What would actually need to be true for that to happen? How much of it is true right now?* You already know how to do this — you did it in session. The goal is catching it earlier, before the certainty sets in.

---

*This summary reflects 5 sessions from Mar 3–9, 2026. Keep going — patterns become clearer over time.*
