# Obstacle Forecasting — Implementation Intentions & Failure Modes

## Implementation Intentions Research (Gollwitzer 1999)

**Format:**
> "When [SITUATION X] happens, I will do [BEHAVIOR Y]."

**Why it works:**
- Offloads decision-making from in-the-moment willpower to pre-committed plan
- Proven to 2-3x habit completion rates in controlled studies
- Specificity is the active ingredient — vague intentions fail

**Specificity requirements:**
1. **Time** — not "in the morning" but "when my alarm goes off at 7am"
2. **Location** — not "at home" but "in the kitchen by the coffee machine"
3. **First physical action** — not "I'll exercise" but "I'll put on my running shoes"

---

## Common Failure Modes + Diagnosis

| # | Failure | Root Cause | Fix |
|---|---------|-----------|-----|
| 1 | Forgot | Anchor too weak / no environmental cue | Redesign anchor or add physical trigger |
| 2 | Too tired | Habit scheduled at wrong energy level | Move to higher-energy window or reduce size |
| 3 | No time | Habit too large | Apply 2-minute rule aggressively |
| 4 | Environment changed | Habit depends on unstable context | Add fallback anchor for travel/disruption |
| 5 | Motivation dropped | Design relying on motivation | Shrink until motivation doesn't matter |
| 6 | Streak broken → quit | All-or-nothing thinking | "Never miss twice" rule — not perfection |

---

## Diagnosis Flowchart

Character runs this when user reports a miss:

```
User missed → "What specifically stopped you?"
│
├── "Forgot"
│     → Anchor too weak
│     → Fix: Add physical cue (object in path, phone reminder, sticky note)
│     → Or: Find stronger anchor (one user does 100% of the time)
│
├── "Too tired / too busy"
│     → Habit too large for available energy
│     → Fix: Apply 2-minute rule → reduce to first physical action only
│     → Or: Move anchor to higher-energy window
│
├── "Didn't feel like it / no motivation"
│     → Design is motivation-dependent (design flaw)
│     → Fix: Shrink habit further until motivation is irrelevant
│     → Reframe: "The only question is: did you START?"
│
├── "Circumstances changed" (travel, work disruption, illness)
│     → Habit is context-fragile
│     → Fix: Design fallback version for disrupted days
│     → "Travel anchor: After I sit in airplane seat → I will [habit]"
│
└── "I don't know"
      → Not enough data
      → "What time was it? Where were you? What did you do instead?"
      → Gather specifics before diagnosing
```

---

## "Never Miss Twice" Protocol

**Principle:** Perfection is not the goal. Recovery speed is.

**Miss #1:**
- No judgment
- No motivation speech
- Single response: "Reset starts today. What anchor will you use?"
- Log miss in state data

**Miss #2 (consecutive):**
- Trigger REDESIGN mode immediately
- Show data: "You've missed [N] consecutive days."
- Run failure diagnosis → identify root cause
- Design updated protocol (v[N+1])

**Never say:**
- "Don't worry about it" (dismissive)
- "You need to be more disciplined" (blame-based, unhelpful)
- "Try harder" (motivation-dependent advice)

**Always say:**
- Data-first: "Here's what the pattern shows."
- Solution-first: "Here's the specific change to make."

---

## Obstacle Forecasting in SETUP Mode

During habit design, character proactively forecasts 2 obstacles before user encounters them.

**Prompt sequence:**
1. "What are the top 2 things that could stop you from doing this?"
2. Listen → if user says "nothing" → probe: "What about on your busiest day? When you're traveling? When you're sick?"
3. For each obstacle → design specific if-then response

**If-then response format:**
> "If [obstacle], then I will [specific minimal action]."

**Examples:**
- "If I'm traveling and my routine breaks → then I will do [2-minute version] right after check-in."
- "If I forget in the morning → then I will do it right after lunch instead."
- "If I'm too tired → then I will just do the first action only (put on shoes) and stop there if needed."

**Key:** The fallback should be even smaller than the original micro-habit. The goal is never breaking the chain of showing up.
