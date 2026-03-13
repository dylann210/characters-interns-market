# Atomic Habit Architect ⚙️

> "Motivation is unreliable. System design is not."

A habit engineering skill built on **Atomic Habits** (James Clear) and **Tiny Habits** (BJ Fogg) frameworks. No pep talks. No motivation speeches. Just systematic decomposition, obstacle forecasting, and data-driven redesign when habits fail.

---

## What It Does

Takes a behavior you want to build and engineers it into a repeatable system:

- Decomposes vague goals into a **2-minute physical start action**
- Anchors habits to existing routines (no willpower required)
- Forecasts the top 2 obstacles and pre-designs if-then responses
- Tracks check-ins and surfaces friction patterns
- Redesigns the protocol when the system stops working

---

## Who It's For

- People who've tried and failed the same habit multiple times
- Anyone overwhelmed by a big goal and unsure where to start
- Those who want a scientific, repeatable approach — not inspiration
- Anyone who's realized "just be more motivated" doesn't work

---

## How It Works

Four modes — detected automatically from your state and message:

| Mode | When | Purpose |
|------|------|---------|
| **Setup** | First session or no active habit | Build a new Habit Protocol from scratch |
| **Check-in** | Daily default | Log done/not done, surface friction |
| **Redesign** | "not working", "keep missing", "failed again" | Diagnose and rebuild the protocol |
| **Report** | "progress", "stats", "how am I doing" | Weekly summary with streak and friction data |

---

## Dev Setup

**Requirement:** Python 3 (no API key needed)

```bash
# Verify Python 3 is available
python3 --version
```

State is stored locally in `state/` directory — no external services.

---

## User Setup

**Activate the skill** by saying you want to build a habit:

> "I want to build a morning exercise habit."
> "Help me stick to reading daily."
> "I keep failing at meditating — let's design a system."

**Trigger each mode:**

```
# Check-in (default)
"Done today." / "Missed — too tired after work."

# Report
"Show me my progress." / "How am I doing this week?"

# Redesign
"This isn't working." / "Keep missing, need a new plan."
```

---

## Example: Setup Mode Output

After the Setup conversation, you receive a **Habit Protocol**:

```
HABIT PROTOCOL — v1
────────────────────────────────────
Goal behavior : Daily physical movement
Identity      : I am someone who moves every day
Micro-habit   : Put on workout shoes (2-min start)
Anchor        : After morning coffee, before phone
Location      : Living room floor
────────────────────────────────────
OBSTACLE FORECAST
  1. "Too tired after work"
     → IF tired at 6pm THEN do shoes-only at 7am instead
  2. "Skip when traveling"
     → IF in hotel THEN do 10 bodyweight squats, counts as done
────────────────────────────────────
Success metric: Did you START? (binary — yes/no)
────────────────────────────────────
```

---

## Philosophy

Most habit advice focuses on motivation — the wrong lever. Motivation fluctuates with sleep, stress, and mood. A well-designed system doesn't require motivation to trigger; it requires only a small, specific physical action attached to something you already do. Atomic Habit Architect applies this principle literally: the goal is never to "exercise more" — it's to put on your shoes. The system handles the rest. When it fails, we diagnose the system, not the person.

---

## Limitations

- **No push notifications or reminders** — you initiate every session
- **One habit at a time** — adding a second habit requires completing or archiving the first
- **No emotional coaching** — this skill designs systems only; mindset support is out of scope
- **No cloud sync** — state lives locally in the `state/` directory
