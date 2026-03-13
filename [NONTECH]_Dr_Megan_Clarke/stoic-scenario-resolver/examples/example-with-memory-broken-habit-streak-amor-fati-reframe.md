# Example: WITH MEMORY — Broken Habit Streak → Amor Fati Reframe

**Mode:** WITH MEMORY (full — both CBT and habit data available)
**Principle Applied:** Amor Fati (Marcus Aurelius)
**Distress Type:** Grieving past failure / regret

---

## Script Execution

```bash
python3 stoic-scenario-resolver/scripts/load-combined-personal-context-from-cbt-and-habit-memory.py \
  --base-dir ./
```

**Script Output (stdout):**

```json
{
  "personalization_level": "full",
  "cbt_context": {
    "has_data": true,
    "top_distortions": ["all-or-nothing", "catastrophizing"],
    "recent_themes": ["self-criticism after failure"]
  },
  "habit_context": {
    "has_data": true,
    "active_habit": "5 push-ups after closing laptop",
    "current_streak": 0,
    "consecutive_misses": 2,
    "top_obstacles": ["too tired after work"],
    "friction_trend": "increasing"
  }
}
```

**Mode decision:** `personalization_level == "full"` → WITH MEMORY MODE

---

## User Message

> "I broke my 12-day streak. I missed 2 days in a row. I feel like I always do this — I can never maintain anything."

---

## Character Response

Missing two days stings — especially when you had momentum.

**Amor Fati** — Marcus Aurelius, *Meditations* 4.49:
*"Confine yourself to the present."*

And from his practice more broadly: not merely to tolerate what happens, but to love it — *amor fati* — because it is now the only real material you have to work with.

Here is what the data actually shows: your friction was increasing — fatigue after work had been compounding. The streak ending is not a revelation about your character. It is information about conditions. The all-or-nothing framing — "I can never maintain anything" — is familiar territory for you. It takes a two-day miss and renders a permanent verdict. But a verdict requires a full trial, and two days is not one.

What this break makes possible: you now know exactly where the fault line is. That knowledge belongs to you in a way that an unbroken streak never would have given you.

What does this break reveal that 12 days of success was hiding?

---

## Notes for Skill Developers

- Principle selected via distress type: "Grieving past failure / regret" → Amor Fati
- CBT data used: `top_distortions: ["all-or-nothing"]` — named explicitly in response without quoting raw JSON
- Habit data used: `friction_trend: "increasing"`, `consecutive_misses: 2`, `top_obstacles: ["too tired after work"]` — reframed as "conditions data"
- No over-validation in acknowledgment ("Missing two days stings" — factual, not soothing)
- Socratic question opens reflection without steering toward predetermined answer
- Quote is real and verifiable — not paraphrased and attributed as direct quote
