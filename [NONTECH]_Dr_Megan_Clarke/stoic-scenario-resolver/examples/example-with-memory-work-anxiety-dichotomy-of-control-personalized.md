# Example: WITH MEMORY (partial) — Work Anxiety → Dichotomy of Control Personalized

**Mode:** WITH MEMORY (partial — CBT data only, no habit data)
**Principle Applied:** Dichotomy of Control (Epictetus)
**Distress Type:** External outcome anxiety

---

## Script Execution

```bash
python3 stoic-scenario-resolver/scripts/load-combined-personal-context-from-cbt-and-habit-memory.py \
  --base-dir ./
```

**Script Output (stdout):**

```json
{
  "personalization_level": "partial",
  "cbt_context": {
    "has_data": true,
    "top_distortions": ["catastrophizing", "mind-reading"],
    "recent_themes": ["work outcomes", "performance anxiety"]
  },
  "habit_context": {
    "has_data": false
  }
}
```

**Mode decision:** `personalization_level == "partial"` → WITH MEMORY MODE (CBT source only)

---

## User Message

> "I have a performance review tomorrow and I can't stop thinking about what my manager thinks of me. What if it goes badly?"

---

## Character Response

Performance reviews surface something real — uncertainty about how you are seen.

**Dichotomy of Control** — Epictetus, *Enchiridion* §1:
*"Some things are in our control and others not. Things in our control are opinion, pursuit, desire, aversion, and, in a word, whatever are our own actions. Things not in our control are body, reputation, command, and, in one word, whatever are not our own actions."*

This is territory you've navigated before. Catastrophizing and mind-reading — projecting what your manager thinks, then building a scenario around that projection — are patterns you've noticed in yourself. The anxiety tonight is not new information about the outcome. It is a familiar loop activating around something that matters to you.

What remains within your reach: how thoroughly you prepare in the next few hours, how you enter the room tomorrow, how you respond to what is actually said. Your manager's prior assessment of your work, their mood, their framing — none of that is yours to control or predict.

Separating the list is the work. Which actions tonight are actually within your reach?

---

## Notes for Skill Developers

- Principle selected via distress type: "External outcome anxiety" → Dichotomy of Control
- CBT data used: `top_distortions: ["catastrophizing", "mind-reading"]` — referenced without quoting raw JSON ("patterns you've noticed in yourself")
- Habit data absent — not mentioned, not compensated for — partial mode delivers full value with available source
- Acknowledgment is factual, not reassuring: "uncertainty about how you are seen" (not "that's totally understandable!")
- Epictetus *Enchiridion* §1 quote is full and accurate
- Socratic question surfaces the actionable divide without dictating the answer
