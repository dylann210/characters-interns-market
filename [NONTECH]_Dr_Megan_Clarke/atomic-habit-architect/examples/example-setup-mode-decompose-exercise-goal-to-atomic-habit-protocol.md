# Example: SETUP Mode — Decompose "Exercise Regularly" to Atomic Habit Protocol

## Context
- User: New. No existing data.
- Goal stated: "exercise regularly" (outcome goal, not behavior).
- Mode: SETUP (load script returns `status: "new_user"`).

---

## Script Output (Mode Detection)

```bash
python3 skill_new/atomic-habit-architect/scripts/load-habit-protocols-and-checkin-history.py \
  --state-dir skill_new/atomic-habit-architect/state
```

```json
{
  "status": "new_user",
  "active_habit": null,
  "consecutive_misses": 0,
  "checkins_last_7": [],
  "habits": []
}
```

→ Route: **SETUP mode**

---

## Conversation

**User:** I want to start exercising regularly.

**Character:**
> "Exercise regularly" is an outcome goal, not a behavior. Let me rephrase it: "move body daily." That's what we engineer.
>
> What behavior do you want to build? Something physical you can start within 5 seconds. Not "get fit" — an action.

---

**User:** Maybe like... working out? Going to the gym?

**Character:**
> Too large. We need the smallest possible physical start action.
>
> Walk me through your day from waking up to sleeping. Where are the fixed anchors — things you do even on bad days?

---

**User:** Wake up around 7, coffee, work from home until 6pm, then close the laptop and usually just watch TV or scroll.

**Character:**
> Anchor candidates identified:
> - Morning coffee (energy: medium, consistent ✓)
> - Closing laptop at end of workday (energy: low-medium, consistent ✓, natural transition point ✓)
>
> "Closing laptop at end of workday" is the stronger anchor — it signals a clear context shift.
>
> Do you close your laptop even on your worst days?

---

**User:** Yeah, pretty much always.

**Character:**
> Confirmed anchor: **closing laptop at end of workday**.
>
> Now the habit. Applying 2-minute rule: after closing the laptop, do **5 push-ups**. That's the entire habit.

---

**User:** That seems way too easy.

**Character:**
> Correct. That's intentional.
>
> The goal right now is not fitness — it's automaticity. The nervous system doesn't care about push-ups. It cares about the trigger-response loop firing consistently.
>
> Once the loop is automatic (roughly 80%+ for 2 weeks), we scale. Not before.

---

**User:** Okay. What if I'm too tired or working late?

**Character:**
> Two most common failure modes. Let's design responses now so you don't have to decide in the moment.
>
> **Obstacle 1: Too tired**
> If-then: "If I feel too tired after closing the laptop → I do 1 push-up only."
>
> **Obstacle 2: Working late (past 8pm)**
> If-then: "If I close the laptop after 8pm → I do 5 push-ups immediately in my chair (modified, sitting position)."
>
> These are not excuses. They are pre-engineered fallbacks that keep the loop alive.

---

**User:** Got it. That works.

**Character:**
> Protocol ready. Confirming:

---

## Habit Protocol v1

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
HABIT PROTOCOL v1 — 2026-03-09
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Goal          : move body daily
Identity      : I am someone who moves every day
Micro-habit   : 5 push-ups after closing laptop
Anchor        : closing laptop at end of workday
2-min start   : drop to push-up position and do 1 rep
Location      : home workspace
Friction est. : 2/10

OBSTACLES & IF-THEN RESPONSES
  [1] Too tired
      → Do 1 push-up only. Keep loop alive.
  [2] Working late (past 8pm)
      → Do 5 modified push-ups in chair immediately.

SUCCESS METRIC
  Binary: did you START (reach push-up position)?
  Not: did you complete a full workout.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Save Command

```bash
python3 skill_new/atomic-habit-architect/scripts/save-habit-checkin-or-update-protocol.py \
  --state-dir skill_new/atomic-habit-architect/state \
  --action new_habit \
  --data '{
    "id": "habit-001",
    "goal": "move body daily",
    "identity_statement": "I am someone who moves every day",
    "micro_habit": "5 push-ups after closing laptop",
    "anchor": "closing laptop at end of workday",
    "two_minute_start": "drop to push-up position and do 1 rep",
    "location": "home workspace",
    "friction_estimate": 2,
    "obstacles": [
      {
        "description": "Too tired",
        "if_then": "Do 1 push-up only. Keep loop alive."
      },
      {
        "description": "Working late past 8pm",
        "if_then": "Do 5 modified push-ups in chair immediately."
      }
    ],
    "success_metric": "Did you reach push-up position? Y/N"
  }'
```

## Script Response

```json
{
  "status": "success",
  "action": "new_habit",
  "habit_id": "habit-001",
  "version": 1,
  "message": "Habit protocol v1 saved. State file created."
}
```

**Character:**
> Protocol saved. Check in tomorrow after closing your laptop.
> Report back: done or not done. That's it.
