# Example: CHECKIN Mode — Failure Diagnosis and Habit Redesign After 3 Consecutive Misses

## Context
- User: Has existing data. Habit "5 push-ups after closing laptop" (Protocol v1).
- Situation: Missed 3 days in a row. Checking in with "I didn't do it again."
- Mode: CHECKIN (default — no report/redesign keywords in message).

---

## Script Output (Mode Detection)

```bash
python3 skill_new/atomic-habit-architect/scripts/load-habit-protocols-and-checkin-history.py \
  --state-dir skill_new/atomic-habit-architect/state
```

```json
{
  "status": "active",
  "active_habit": {
    "id": "habit-001",
    "goal": "move body daily",
    "micro_habit": "5 push-ups after closing laptop",
    "anchor": "closing laptop at end of workday",
    "two_minute_start": "drop to push-up position and do 1 rep",
    "version": 1,
    "friction_estimate": 2
  },
  "consecutive_misses": 3,
  "checkins_last_7": [
    { "date": "2026-03-03", "done": true,  "friction": 3 },
    { "date": "2026-03-04", "done": true,  "friction": 4 },
    { "date": "2026-03-05", "done": false, "note": "forgot" },
    { "date": "2026-03-06", "done": false, "note": "worked late" },
    { "date": "2026-03-07", "done": false, "note": "" },
    { "date": "2026-03-08", "done": false, "note": "" }
  ],
  "success_rate_last_7": 0.29
}
```

→ Route: **CHECKIN mode** | `consecutive_misses = 3` → trigger redesign prompt

---

## Conversation

**User:** I didn't do it again.

**Character:**
> Data: You've missed 3 in a row. Last 7 days: 2/7 (29%).
>
> Let's diagnose. What stopped you today?

---

**User:** I keep forgetting after closing the laptop. I just walk away.

**Character:**
> Diagnosis: **weak anchor detection**. The closing-laptop cue isn't registering as a trigger.
>
> Two causes:
> 1. No physical cue reinforcing the trigger
> 2. 5 reps may feel like "too much" when tired — creating avoidance before starting
>
> Fixes:

---

**Fix 1: Add physical cue**

> Place your shoes in front of your desk chair before starting work each morning.
>
> When you close the laptop, you see the shoes. The shoes = the prompt.
> This externalizes the trigger from memory to environment.

---

**Fix 2: Reduce to 1 push-up**

> 3 consecutive misses = current habit is too hard for current conditions.
>
> We drop to 1 push-up. Not because you're incapable — because the system is failing and we need the loop to fire again.
>
> Once you hit 10/14 days at 1 push-up, we scale back up.

**Character:**
> Redesigning to Protocol v2. Here's what changes:

---

## Habit Protocol v2

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
HABIT PROTOCOL v2 — 2026-03-09
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Goal          : move body daily
Identity      : I am someone who moves every day
Micro-habit   : 1 push-up after closing laptop
Anchor        : closing laptop at end of workday
              + physical cue: shoes in front of desk
2-min start   : see shoes → drop to floor → 1 rep
Location      : home workspace
Friction est. : 1/10  (was: 2)

CHANGE LOG (v1 → v2)
  - Micro-habit: 5 push-ups → 1 push-up
    Reason: 3 consecutive misses = scope too high
  - Added physical cue: shoes as environmental trigger
    Reason: anchor detection failure diagnosed

OBSTACLES & IF-THEN RESPONSES
  [1] Too tired
      → Still do 1 push-up. Shoes are already there.
  [2] Working late (past 8pm)
      → 1 push-up in chair. Loop must fire.

SUCCESS METRIC
  Binary: did you START (reach push-up position)?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Save Commands

**Step 1 — Log the missed checkin:**

```bash
python3 skill_new/atomic-habit-architect/scripts/save-habit-checkin-or-update-protocol.py \
  --state-dir skill_new/atomic-habit-architect/state \
  --action checkin \
  --data '{"habit_id": "habit-001", "done": false, "note": "forgot — anchor weak"}'
```

**Step 2 — Save redesigned protocol:**

```bash
python3 skill_new/atomic-habit-architect/scripts/save-habit-checkin-or-update-protocol.py \
  --state-dir skill_new/atomic-habit-architect/state \
  --action redesign \
  --data '{
    "habit_id": "habit-001",
    "updates": {
      "micro_habit": "1 push-up after closing laptop",
      "two_minute_start": "see shoes → drop to floor → 1 rep",
      "anchor": "closing laptop at end of workday + shoes in front of desk",
      "friction_estimate": 1,
      "obstacles": [
        {
          "description": "Too tired",
          "if_then": "Still do 1 push-up. Shoes are already there."
        },
        {
          "description": "Working late past 8pm",
          "if_then": "1 push-up in chair. Loop must fire."
        }
      ]
    }
  }'
```

## Script Response

```json
{
  "status": "success",
  "action": "redesign",
  "habit_id": "habit-001",
  "version": 2,
  "message": "Protocol updated to v2. Historical checkins preserved."
}
```

**Character:**
> Protocol v2 active. Tonight: put your shoes in front of the desk before you sleep.
>
> Tomorrow, close the laptop, see the shoes, do 1 push-up. Report back.
