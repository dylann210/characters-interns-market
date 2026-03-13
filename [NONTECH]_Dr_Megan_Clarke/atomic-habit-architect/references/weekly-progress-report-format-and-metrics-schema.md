# Weekly Progress Report — Format & Metrics Schema

## Minimum Data Requirement

- **Minimum:** 5 checkins before generating a report
- If fewer than 5: respond with "Not enough data yet — need at least 5 check-ins. You have [N] so far."
- Do not generate partial or estimated reports — data integrity over encouragement

---

## Metrics to Calculate

| Metric | Formula | Notes |
|--------|---------|-------|
| Success rate | `done_count / total_checkins × 100` | % — primary KPI |
| Average friction | `sum(friction scores) / friction_count` | Lower = more automatic |
| Current streak | Consecutive done=true from today backwards | Resets on any miss |
| Best streak | Historical max consecutive done=true | Persisted in state |
| Friction trend | Compare avg of last 3 vs previous 3 sessions | ↓ = becoming automatic |
| Failure pattern | Group misses by day-of-week / time-of-day | Detect clusters |
| Miss reason distribution | Count by reason category from checkin notes | Top failure mode |

**Friction trend interpretation:**
- ↓ decreasing → habit becoming automatic → good signal
- ↑ increasing → friction growing → consider redesign
- Flat at 7+ for 5+ sessions → trigger redesign warning

---

## Report Format

```markdown
## Habit Progress Report
**Habit:** [micro-habit name]
**Period:** [first checkin date] — [last checkin date] | **Active days:** [N]

### Performance
Success rate: [X]% ([done_count]/[total_checkins] checkins)
Current streak: [N] days
Best streak: [N] days
Avg friction: [X]/10 ([↓/↑/→] from [prev_avg] — [interpretation])

### Failure Analysis
Missed [N] times. Pattern: [day/time cluster if detectable, else "no clear pattern"]
Most common reason: [top reason from checkin notes, or "not recorded"]

### Protocol Version
Current: v[N] — last redesigned [date or "never redesigned"]
[CONDITIONAL — show only if avg friction > 6 for last 5+ sessions]:
⚠️ Friction trending high. Consider running a redesign.

### Assessment
[1-2 sentences: data-driven assessment only]
[Examples:]
  "Habit is stabilizing — friction declining and streak holding."
  "Success rate below 60% with no clear failure pattern — protocol may need simplification."
  "Strong compliance but friction not decreasing — habit may need environmental adjustment."
```

**Assessment rules:**
- No motivational language ("You're doing great!", "Keep it up!")
- No blame language ("You need to try harder")
- Data interpretation only — what the numbers indicate
- If data is mixed, say so plainly

---

## Failure Pattern Detection Logic

```
Group misses by day of week:
  IF 3+ misses on same day → "Misses cluster on [day]"
  ELSE → "No clear day pattern"

Group misses by time context (if recorded in notes):
  IF pattern detectable → "Misses tend to occur [morning/evening/when traveling]"
  ELSE → "No time pattern detected"

Top reason:
  Count reason field from done=false checkins
  Return most frequent category
  IF reasons not recorded → "Not recorded — add notes during check-ins for better analysis"
```

---

## State Schema Reference

Report script reads from `state/habit-data.json`:

```json
{
  "habits": [
    {
      "id": "habit-001",
      "micro_habit": "string",
      "protocol_version": 1,
      "checkins": [
        {
          "date": "YYYY-MM-DD",
          "done": true,
          "friction": 5,
          "note": "string or empty"
        },
        {
          "date": "YYYY-MM-DD",
          "done": false,
          "friction": null,
          "note": "forgot"
        }
      ],
      "redesigns": [
        { "date": "YYYY-MM-DD", "version": 2, "reason": "string" }
      ]
    }
  ]
}
```

**Field rules:**
- `friction` is null when `done=false`
- `note` is optional but encouraged — enables failure pattern analysis
- `date` is ISO 8601 format `YYYY-MM-DD`
- One checkin per calendar day maximum
