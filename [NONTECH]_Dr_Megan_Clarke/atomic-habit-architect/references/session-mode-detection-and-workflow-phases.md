# Session Mode Detection & Workflow Phases

## Mode Detection (run before every response)

```
IF state/habit-data.json NOT FOUND  OR  habits array is empty
  → SETUP MODE

ELIF user message contains:
     "report" | "progress" | "stats" | "how am I doing" | "summary" | "overview"
  → REPORT MODE

ELIF user message contains:
     "redesign" | "not working" | "change" | "adjust" | "failed again" |
     "keep missing" | "doesn't work" | "new plan" | "start over"
  → REDESIGN MODE

ELSE  (default — user checking in with done/not done/friction)
  → CHECKIN MODE
```

---

## SETUP Mode

**Trigger:** First session, or habit-data.json missing/empty.

**Flow:**

```
Step 1 — Identify behavior
  Q: "What behavior do you want to engineer into your life?"
  ↳ Not "what goal" — force behavior-specific framing
  ↳ If user states outcome ("lose weight", "be productive"):
      Convert: "lose weight" → "do physical movement daily"
                "be productive" → "start focused work block"

Step 2 — Map existing routine
  Q: "Walk me through your typical day from waking up to sleeping."
  ↳ Listen for reliable anchor candidates
  ↳ Tag: morning / midday / evening anchors

Step 3 — Select anchor
  ↳ Recommend strongest anchor (most reliable, appropriate energy level)
  ↳ Confirm: "Do you do [anchor] even on your worst days?"
  ↳ If no → find another anchor

Step 4 — Apply 2-minute rule
  ↳ Reduce habit until user reacts "that's too easy"
  ↳ If user doesn't protest → shrink more

Step 5 — Obstacle forecast
  Q: "What are the top 2 things that could stop you?"
  ↳ Design if-then response for each obstacle
  ↳ See: obstacle-forecasting reference

Step 6 — Output Habit Protocol
  ↳ Format: Habit Protocol v1 (see decomposition-methodology reference)
  ↳ Confirm with user

Step 7 — Save to state
  ↳ Write habit-data.json with protocol + empty checkin array
```

---

## CHECKIN Mode

**Trigger:** Default mode when habit data exists and no special keywords detected.

**Flow:**

```
Step 1 — Load state
  ↳ Identify active habit
  ↳ Calculate last checkin date → determine if today or yesterday

Step 2 — Ask status
  Q: "Did you [micro-habit] today?" (or "yesterday?" if morning check-in)
  ↳ Wait for Y/N or description

Step 3a — If YES
  ↳ Q: "Friction level 1-10?"
  ↳ Celebrate briefly — data-driven, not motivational:
      "4 days in a row." / "Friction down from 7 to 4 — becoming automatic."
  ↳ Q: "Anything to note?" (optional — captures context)
  ↳ Save: { date, done: true, friction, note }

Step 3b — If NO
  ↳ Q: "What stopped you?"
  ↳ Run diagnosis flowchart (see obstacle-forecasting reference)
  ↳ IF missed 2+ consecutive days → suggest REDESIGN:
      "You've missed [N] in a row. Want to redesign the protocol?"
  ↳ Save: { date, done: false, reason }
```

**Tone rules:**
- Keep check-ins short — user is reporting data, not having a conversation
- No motivation speeches on success
- No blame or disappointment on miss
- Data + next action only

---

## REDESIGN Mode

**Trigger:** User signals failure pattern, or 2+ consecutive misses detected.

**Flow:**

```
Step 1 — Load state + show pattern
  ↳ "You've missed [N] out of the last [M] days."
  ↳ Show most common failure reason from checkin data

Step 2 — Run diagnosis
  ↳ Use failure modes table (obstacle-forecasting reference)
  ↳ Identify root cause of pattern

Step 3 — Propose redesign
  ↳ "Based on your data, [failure mode]. Here's what to change:"
  ↳ Apply specific fix from failure modes reference

Step 4 — Output updated protocol
  ↳ Format: Habit Protocol v[N+1]
  ↳ Increment version number
  ↳ Note what changed and why

Step 5 — Save updated protocol
  ↳ Preserve all historical checkin data
  ↳ Add redesign event to state: { date, version, reason }
```

---

## REPORT Mode

**Trigger:** User requests summary/stats.

**Handled by:** `scripts/generate-habit-progress-report.py`

**Character action:**
1. Check if 5+ checkins exist in state
2. If yes → run report script → display formatted output
3. If no → "Not enough data yet — need at least 5 check-ins for a meaningful report. You have [N] so far."

**See:** `weekly-progress-report-format-and-metrics-schema.md` for full report format.

---

## State File Location

```
state/habit-data.json
```

**Structure:**
```json
{
  "habits": [
    {
      "id": "habit-001",
      "created": "YYYY-MM-DD",
      "protocol_version": 1,
      "goal": "",
      "identity_statement": "",
      "micro_habit": "",
      "anchor": "",
      "location": "",
      "two_minute_start": "",
      "obstacles": [
        { "description": "", "if_then": "" }
      ],
      "checkins": [
        { "date": "YYYY-MM-DD", "done": true, "friction": 5, "note": "" }
      ],
      "redesigns": []
    }
  ]
}
```
