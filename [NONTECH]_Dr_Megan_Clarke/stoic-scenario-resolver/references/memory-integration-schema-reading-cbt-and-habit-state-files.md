# Memory Integration Schema — Reading CBT and Habit State Files

Defines what files to read, which fields to extract, and the combined output schema
used by the load script to feed personalization context into the Stoic character.

---

## Source File Paths

```
../deepwander-cbt-journal/state/user-profile.json    # CBT memory
../atomic-habit-architect/state/habit-data.json      # Habit memory
```

Paths are relative to the stoic-scenario-resolver skill base directory.
If a file does not exist, that context is skipped — no error thrown.

---

## CBT Memory Fields to Extract

From `deepwander-cbt-journal/state/user-profile.json`:

```json
{
  "top_distortions": ["catastrophizing", "all-or-nothing"],
  "recent_themes": ["work stress", "relationship anxiety"],
  "emotional_patterns": ["overwhelmed on Sundays", "avoidance when tired"]
}
```

| Field | Source key | Fallback |
|---|---|---|
| `top_distortions` | `distortions` or `top_distortions` | `[]` |
| `recent_themes` | `themes` or `recent_themes` | `[]` |
| `emotional_patterns` | `patterns` or `emotional_patterns` | `[]` |

---

## Habit Memory Fields to Extract

From `atomic-habit-architect/state/habit-data.json`:

```json
{
  "active_habit": "micro_habit name + anchor",
  "current_streak": 0,
  "consecutive_misses": 2,
  "top_obstacles": ["trigger 1", "trigger 2"],
  "avg_friction_trend": "increasing"
}
```

| Field | Source key | Fallback |
|---|---|---|
| `active_habit` | `habit.name` or `active_habit` | `null` |
| `current_streak` | `streak.current` or `current_streak` | `0` |
| `consecutive_misses` | `streak.consecutive_misses` or `consecutive_misses` | `0` |
| `top_obstacles` | `obstacles` (first 2) or `top_obstacles` | `[]` |
| `avg_friction_trend` | `friction.trend` or `avg_friction_trend` | `null` |

---

## Combined Output Schema

What the load script outputs to stdout (JSON):

```json
{
  "memory_available": true,
  "cbt_context": {
    "top_distortions": [],
    "recent_themes": [],
    "emotional_patterns": [],
    "has_data": false
  },
  "habit_context": {
    "active_habit": null,
    "streak": 0,
    "consecutive_misses": 0,
    "top_obstacles": [],
    "friction_trend": null,
    "has_data": false
  },
  "personalization_level": "none|partial|full"
}
```

**`personalization_level` values:**
- `none` — neither file found → generic mode
- `partial` — exactly 1 file found and has data
- `full` — both files found and have data

---

## Principle-to-Pattern Matching Table

How the character uses combined context to select the most relevant principle:

| Stoic Principle | If CBT has... | If Habit has... |
|---|---|---|
| Dichotomy of Control | anxiety distortions, external-outcome worry | obstacles flagged as environmental/external |
| Premeditatio Malorum | catastrophizing (reactive) | obstacle pre-plans already exist in habit data |
| Amor Fati | rumination, guilt distortions | broken streak, consecutive_misses > 1 |
| View from Above | all-or-nothing thinking | single-miss obsession, streak reset grief |
| Obstacle is the Way | avoidance patterns | high friction trend = "increasing" |
| Memento Mori | perfectionism, over-analysis | over-engineered habit system, unclear why |

**Usage rule:** When both CBT and Habit data are present and point to the same principle,
reference both explicitly in the response. When they point to different principles,
weight toward the user's stated current distress, not the data.
