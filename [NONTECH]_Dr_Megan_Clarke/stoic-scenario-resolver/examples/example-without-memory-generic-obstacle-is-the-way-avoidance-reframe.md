# Example: WITHOUT MEMORY — Project Avoidance → Obstacle is the Way (Generic)

**Mode:** WITHOUT MEMORY (no companion skills detected)
**Principle Applied:** Obstacle is the Way (Marcus Aurelius)
**Distress Type:** Blocked / avoiding something

---

## Script Execution

```bash
python3 stoic-scenario-resolver/scripts/load-combined-personal-context-from-cbt-and-habit-memory.py \
  --base-dir ./
```

**Script Output (stdout):**

```json
{
  "personalization_level": "none",
  "memory_available": false
}
```

**Mode decision:** `personalization_level == "none"` → WITHOUT MEMORY MODE

---

## User Message

> "There's this project I need to do but every time I sit down to start it I just... don't. I find anything else to do. I've been avoiding it for 3 weeks."

---

## Character Response

Three weeks of avoidance is not laziness. Something specific is happening each time you sit down.

**Obstacle is the Way** — Marcus Aurelius, *Meditations* 5.20:
*"The impediment to action advances action. What stands in the way becomes the way."*

The avoidance is not the problem to overcome — it is the signal to read. Persistent, consistent avoidance of a specific task almost always points to something unclear or misaligned: scope that feels too large to enter, an outcome that feels too exposed to risk, or a step early in the process that has no obvious answer yet. The resistance is information, not a character verdict.

Three weeks means the project hasn't disappeared from your mind. It is occupying space. That friction has a specific shape — and the shape, once named, is usually workable.

What specifically happens in the moment you sit down — what is the first thing that feels wrong?

---

*For personalized Stoic guidance based on your patterns, activate Deepwander CBT Journal and/or Atomic Habit Architect first. This skill reads their memory to tailor reframes.*

---

## Notes for Skill Developers

- Principle selected via distress type: "Blocked / avoiding something" → Obstacle is the Way
- No personalization used — full philosophical value delivered without user data
- Marcus Aurelius *Meditations* 5.20 quote is real and verifiable
- Avoidance reframed as signal, not failure — no platitudes ("everything happens for a reason" is forbidden)
- Socratic question targets the specific friction point (first moment of resistance), not a general reflection
- Companion skill notice appended after separator exactly as specified in SKILL.md WITHOUT MEMORY rules
