# Example: ADAPT Mode — Fitness Supplement Brand from Viral Tasty Recipe Video Formula

**Mode:** ADAPT
**Persona:** Naomi Brooks, GenZ Content Strategist
**Scenario:** User has a prior DECODE breakdown of a Tasty recipe video and wants to adapt the formula for their fitness protein powder brand on Instagram Reels.

---

## User Input

```
I want to adapt this for my brand. We sell fitness protein powder, targeting gym-goers 20-35.
Platform: Instagram Reels.

Prior DECODE breakdown:
- Hook: Extreme Transformation hook — "3 ingredients → restaurant-quality pasta in 10 minutes"
- Retention: Speed + visual progression (raw → plated in 60s)
- Body: Problem-Solution-Result (lazy cooking → cheat code → beautiful dish)
- Emotional triggers: Desire (food porn), Achievement (I can do this), Surprise (this easy?)
- CTA: "Save this for later" at the 55s mark
- Viral Score: 8.5/10
```

---

## Step 1: Brand Context Collected

| Field | Value |
|-------|-------|
| Brand/niche | Fitness protein powder |
| Target audience | Gym-goers, 20-35, male/female split |
| Platform | Instagram Reels |
| Product angle | Quick, high-protein meals that don't suck |

---

## Step 2: Core Formula Extracted from DECODE

| Element | Tasty Original Formula |
|---------|----------------------|
| Hook type | Extreme Transformation ("X ingredients → Y result") |
| Body pattern | Problem-Solution-Result |
| Emotional triggers | Desire + Achievement + Surprise |
| CTA approach | Save-for-later at ~55s (end, pre-exit) |

---

## Step 3: LLM Adaptation (Internal Reasoning)

**Hook mapping:** Replace "3 ingredients → restaurant pasta" with "1 scoop → [fitness dream outcome]". Same transformation structure, swap food desire for physique desire.

**Body mapping:** Problem (eating bland chicken rice daily) → Solution (protein powder hack) → Result (macro-perfect meal that actually tastes good). Same arc, gym-specific pain points.

**Emotional trigger swap:**
- Desire (food porn) → Desire (physique envy / aesthetic food porn that's also healthy)
- Achievement → Achievement (I can hit macros without suffering)
- Surprise → Surprise (wait, this tastes like dessert?)

**CTA swap:** "Save this recipe" → "Save this hack" (same save behavior, gym-native language).

---

## Step 4: Adaptation Output (Chat)

```markdown
## 🎬 Adaptation Playbook: Viral Tasty Formula → Fitness Protein Powder (Instagram Reels)

**Source formula:** Extreme Transformation + Problem-Solution-Result + Save CTA
**Your niche:** Fitness protein powder | Gym-goers 20-35 | Instagram Reels

---

### 5 Hook Templates (0-3s)

1. "1 scoop + 3 ingredients = 40g protein, zero suffering." *(transformation hook)*
2. "POV: You stopped dreading meal prep." *(POV + desire hook)*
3. "This is what 600 calories of not hating your life looks like." *(curiosity + aesthetic hook)*
4. "I replaced bland chicken rice with THIS — and my macros got better." *(personal story + surprise)*
5. "Gym nutrition hack that actually tastes like a cheat meal." *(contrarian + desire)*

---

### Content Structure Outline (Instagram Reels, 30-60s)

**[0-3s] Hook**
Show end result first (visually stunning high-protein meal). Text overlay: Hook #1 or #3.

**[3-10s] Problem**
3-second montage: bland chicken, sad salad, plain oats. Text: "Tired of eating cardboard for gains?"

**[10-40s] Solution — Step-by-step (fast cuts)**
- Show mixing protein powder into recipe (pancakes, mousse, sauce, etc.)
- Keep cuts every 2-3 seconds (match Tasty's speed)
- On-screen text for each step: ingredient + macro callout (e.g., "27g protein")

**[40-55s] Result**
Beauty shot of finished meal. Pull-back reveal. Text: "40g protein. 10 minutes. Zero excuses."

**[55-60s] CTA**
Text overlay: "Save this hack." + verbal: "Drop a 💪 if you want more recipes like this."

---

### Caption Template

```
[Hook line from video] 🔥

Full recipe in bio link → [link]

Macros per serving:
• Protein: Xg
• Carbs: Xg
• Fat: Xg
• Calories: X

#ProteinRecipes #MealPrep #GymNutrition #HighProtein #FitnessFood #MealPrepIdeas #GainsKitchen
```

---

### Thumbnail / Cover Frame Concept

**Visual:** Split-frame — left: sad meal prep container / right: beautiful plated dish
**Text overlay:** "Same macros. Actually good." (white bold sans-serif on dark background)
**Visual direction:** Warm lighting, overhead shot, fitness props (dumbbells off to side — subtle)

---

### Emotional Arc Recommendation

**For gym-goer 20-35:**
Frustration (I hate eating for gains) → Curiosity (wait, how?) → Desire (that looks amazing) → Achievement (I can make this) → Loyalty (I need more of these)

Stack triggers in this order: frustration → desire → achievement. Skip pure "food porn" — gym audience rewards practicality over indulgence.
```

---

## Step 5: Files Saved

- Markdown: `output/adapt-fitness-protein-tasty-formula-2026-03-12.md`
- DOCX Playbook: `output/adapt-fitness-protein-tasty-formula-2026-03-12.docx`

---

## Script Execution (DOCX Generation)

```bash
python3 skill_new/viral-content-decoder/scripts/generate-viral-report-docx.py \
  --markdown-file "skill_new/viral-content-decoder/output/adapt-fitness-protein-tasty-formula-2026-03-12.md" \
  --output "skill_new/viral-content-decoder/output/adapt-fitness-protein-tasty-formula-2026-03-12.docx"
```

```
✅ DOCX saved: skill_new/viral-content-decoder/output/adapt-fitness-protein-tasty-formula-2026-03-12.docx
```

---

## Key Takeaway for Skill Users

ADAPT does not copy-paste the original formula — it **transplants** the psychological mechanics into your niche. The hook shape, body rhythm, and CTA behavior stay identical; only the pain points, desire objects, and language change.
