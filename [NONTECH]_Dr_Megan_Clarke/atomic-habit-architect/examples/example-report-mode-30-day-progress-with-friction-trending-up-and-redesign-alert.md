# Example: REPORT Mode — 30-Day Progress With Friction Trending Up and Redesign Alert

## Context
- User: 30 days of data. Habit "5 push-ups after closing laptop" (Protocol v1, never redesigned).
- Situation: User types "show my progress".
- Mode: REPORT (keyword "progress" detected).

---

## Script Command

```bash
python3 skill_new/atomic-habit-architect/scripts/generate-habit-progress-report.py \
  --state-dir skill_new/atomic-habit-architect/state \
  --days 30
```

---

## Raw JSON Output From Script

```json
{
  "status": "report_generated",
  "habit_id": "habit-001",
  "habit_goal": "move body daily",
  "micro_habit": "5 push-ups after closing laptop",
  "period_days": 30,
  "checkins_found": 28,
  "metrics": {
    "total_done": 19,
    "total_missed": 9,
    "success_rate_overall": 0.68,
    "current_streak": 2,
    "best_streak": 7,
    "avg_friction_all": 4.2,
    "avg_friction_last_7": 6.8,
    "consecutive_misses_now": 0,
    "redesign_alert": true,
    "redesign_reason": "avg_friction_last_7 >= 6.0",
    "failure_pattern": {
      "most_common_miss_day": "Friday",
      "most_common_miss_note": "too tired"
    }
  },
  "report_markdown": "## Habit Progress Report\n**Period:** 30 days | **Checkins:** 28/30\n..."
}
```

→ `redesign_alert: true` → character appends redesign recommendation after rendering report.

---

## Formatted Report (Rendered by Character)

**Character:**

---

### Habit Progress Report — 30 Days
**Habit:** 5 push-ups after closing laptop
**Period:** 2026-02-07 → 2026-03-09 | Checkins logged: 28/30

---

#### Overall Metrics

| Metric | Value |
|--------|-------|
| Days done | 19/28 (68%) |
| Days missed | 9/28 (32%) |
| Current streak | 2 days |
| Best streak | 7 days |
| Avg friction (all time) | 4.2 / 10 |
| Avg friction (last 7 days) | **6.8 / 10** ⚠️ |

---

#### Failure Pattern

| Factor | Data |
|--------|------|
| Most common miss day | Friday |
| Most common miss reason | "too tired" |

---

#### Week-by-Week Breakdown

| Week | Done | Rate | Avg Friction |
|------|------|------|--------------|
| Week 1 (Feb 07–13) | 6/7 | 86% | 3.1 |
| Week 2 (Feb 14–20) | 6/7 | 86% | 3.8 |
| Week 3 (Feb 21–27) | 5/7 | 71% | 5.2 |
| Week 4 (Feb 28–Mar 06) | 2/7 | 29% | 6.9 |
| This week (Mar 07–09) | 2/2 | 100% | 6.6 |

---

#### ⚠️ Redesign Alert

> Average friction last 7 days: **6.8/10** — above threshold (6.0).
>
> Friction trending up across 4 weeks: 3.1 → 3.8 → 5.2 → 6.9.
> System is becoming harder, not easier. This is the opposite of automaticity.
>
> Most failures on Fridays. Most common reason: too tired.
>
> Recommend redesign: reduce micro-habit scope or add Friday-specific if-then response.
>
> Type "let's redesign" to begin Protocol v2.

---

## Notes on Redesign Alert Logic

`redesign_alert` triggers when:
- `avg_friction_last_7 >= 6.0` — effort increasing, habit not becoming automatic
- OR `success_rate_last_7 < 0.50` — more than half of recent days missed

In this scenario both conditions are nearly met (friction = 6.8 ✓, rate last week = 29% ✓).

Character does NOT force redesign — surfaces the data and waits for user intent.
If user replies with redesign keywords → REDESIGN mode activates next turn.
