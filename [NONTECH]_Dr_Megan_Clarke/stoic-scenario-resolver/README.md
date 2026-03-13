# Stoic Scenario Resolver

Applies Stoic philosophy to real-life scenarios — calm, precise reframes grounded in the six core principles. No platitudes, no vague inspiration. Just clear thinking when you need it most.

---

## Best Used With

> **This is a companion skill.** It works standalone, but delivers maximum value alongside:

| Skill | What it reads |
|---|---|
| **Deepwander CBT Journal** | Your cognitive distortion patterns (catastrophizing, black-and-white thinking, etc.) |
| **Atomic Habit Architect** | Your habit obstacles, streak data, and friction points |

**Without companion skills:** Stoic Scenario Resolver applies principles generically based on distress type — still useful, but not personalized.

**With companion skills:** It reads your known patterns and selects the Stoic principle most relevant to *your specific* recurring distortions and habit struggles.

All three skills must be in the same parent directory for memory reading to work. See [Directory Structure](#directory-structure) below.

---

## Who It's For

- People stuck in their heads — ruminating, replaying, catastrophizing
- Anyone facing setbacks, failures, broken streaks, or unexpected outcomes
- Perfectionists caught in avoidance loops
- People in existential spirals ("what's the point?")
- Anyone who wants philosophy applied to real situations — not motivational quotes

---

## How It Works

### WITH memory (companion skills installed + have data)

1. Reads CBT state file → identifies your dominant distortion patterns
2. Reads Habit state file → identifies your recurring obstacles and friction points
3. Maps your scenario to the most relevant Stoic principle
4. Delivers a reframe targeted at *your* specific known patterns

**Example response (WITH memory):**
```
Based on your patterns — particularly the catastrophizing you've noted around work
outcomes — this is a moment for Dichotomy of Control. The result isn't yours to
own. Your preparation was. These are not the same thing.
```

### WITHOUT memory

1. Analyzes distress type from your scenario description
2. Selects the best-fit principle from the six
3. Applies it generically
4. Prompts you to install companion skills for personalization

---

## The Six Principles

| Principle | When it applies |
|---|---|
| **Dichotomy of Control** | Anxiety about outcomes you cannot determine |
| **Premeditatio Malorum** | Avoidance through fear of what might go wrong |
| **Amor Fati** | Resistance to what has already happened |
| **View from Above** | Over-magnification of local events |
| **Obstacle is the Way** | Treating friction as failure rather than path |
| **Memento Mori** | Deferral, procrastination, misplaced priorities |

---

## Directory Structure

For memory reading to work, skills must share a parent directory:

```
your-skills-folder/
├── deepwander-cbt-journal/      ← optional but recommended
├── atomic-habit-architect/      ← optional but recommended
└── stoic-scenario-resolver/     ← this skill
```

If companion skills are in a different location, memory integration falls back gracefully — the skill runs in generic mode without errors.

---

## Dev Setup

- **Python 3** required for memory integration
- No API key needed
- No internet connection required
- Falls back to generic mode automatically if Python is unavailable or state files are missing

---

## Philosophy

Stoicism is not detachment. It is clarity. The goal is not to feel less — it is to act from reason rather than reaction. These principles were not written for monks or philosophers. They were written by a general, a slave, and an emperor — people under real pressure, making real decisions. That is the tradition this skill draws from.

---

## Limitations

- **No persistent state** — sessions are not saved; this skill reads memory but does not write it
- **Requires Python 3** for memory integration; falls back gracefully without it
- **Personalization requires data** — companion skills must be installed *and* have existing entries for pattern-based reframes to work
- **Not a replacement for therapy** — this is a thinking tool, not clinical mental health support; if you are in crisis, seek professional help
