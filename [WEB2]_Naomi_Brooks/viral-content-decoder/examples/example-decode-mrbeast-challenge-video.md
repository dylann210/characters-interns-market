# Example: DECODE Mode — MrBeast Challenge Video

**Mode:** DECODE
**Persona:** Naomi Brooks, GenZ Content Strategist
**Scenario:** User pastes a MrBeast challenge video URL. No brand context provided — skill defaults to DECODE.

---

## User Input

```
https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

*(Illustrative URL — represents a typical MrBeast challenge video: "Last To Leave Circle Wins $500,000")*

---

## Step 1: Script Execution

```bash
python3 skill_new/viral-content-decoder/scripts/fetch-viral-content-data.py decode \
  --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

---

## Step 2: Script Output (JSON)

```json
{
  "video_id": "dQw4w9WgXcQ",
  "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
  "title": "Last To Leave Circle Wins $500,000",
  "channel": "MrBeast",
  "publish_date": "2024-09-14T18:00:03Z",
  "views": 187423901,
  "likes": 4821043,
  "comments": 312887,
  "duration": "PT21M34S",
  "transcript": "Today I buried 100 people in circles drawn on the ground. The last person to step outside their circle wins $500,000. Sounds simple right? Wrong. We put the circles on a cliff. We filled them with ice. We hired a professional tickler. If you leave your circle for any reason, you're eliminated. Let's go. Okay so the rules are simple, last person standing wins half a million dollars. But here's the twist — every 10 minutes something insane happens to make you want to leave. Challenge accepted? Let's find out who wants $500,000 bad enough. Round one, everyone's comfortable. Round two, we drop the temperature to freezing. You can see people already starting to crack. Jimmy look — that guy just left for a sandwich. A sandwich! Round three, professional ticklers enter the arena...",
  "fetched_at": "2026-03-12T03:25:45Z"
}
```

---

## Step 3: LLM Analysis (Internal Reasoning)

**Hook analysis (0-3s):** "Today I buried 100 people in circles" — Stakes-first hook. Instant visual premise. Pattern-interrupt (buried ≠ circles). Hook score: 9/10.

**Retention bridge (3-30s):** "Sounds simple right? Wrong." — Classic pivot/subversion. Escalates stakes with three surprise elements (cliff, ice, tickler). Forces viewer to mentally commit ("what's the insane twist?"). Score: 9/10.

**Body structure:** Pure Escalating Challenge Arc. Every 10 minutes = new obstacle = new tension reset. Eliminates cognitive fatigue. Competitor Elimination pattern drives social proof ("who's going to crack next"). Score: 9/10.

**Emotional arc:** Curiosity → Disbelief → Schadenfreude → Anticipation → Awe (final reveal). Triggers stacked: social proof (100 participants), loss aversion ($500K stakes), humor (sandwich, tickler), vicarious endurance. Score: 10/10.

**CTA:** Implicit mid-video ("Challenge accepted?") + end-card subscribe. Buried in entertainment — not interruptive. Like-to-view ratio: 2.57% (benchmark: 1-2% = good). Score: 8/10.

---

## Step 4: Final Output (Chat)

```
## 🎬 Viral Breakdown: Last To Leave Circle Wins $500,000
**Channel:** MrBeast | **Views:** 187.4M | **Duration:** 21:34

### Hook (0-3s) — Score: 9/10
- **Type:** Stakes-First + Pattern-Interrupt
- **What happens:** "Today I buried 100 people in circles" — absurd premise delivered as mundane fact
- **Why it works:** Brain needs to reconcile "buried" + "circles" + "100 people" simultaneously. Cognitive dissonance = can't look away.

### Retention Bridge (3-30s) — Score: 9/10
- **Mechanic:** Pivot ("Sounds simple right? Wrong") + Escalating Stakes Preview
- **How:** Reveals 3 obstacles in rapid fire before the challenge starts. Viewer commits to finding out which one breaks people first.

### Body Structure — Score: 9/10
- **Pattern:** Escalating Challenge Arc (10-minute tension resets)
- **Pacing:** New obstacle every ~630 seconds. Elimination events provide micro-tension spikes between resets.
- **Key content blocks:** Premise → Twist reveal → Round 1 (comfort) → Round 2 (cold) → Round 3 (tickler) → Round 4-N (escalation) → Final 2 → Winner

### Emotional Arc — Score: 10/10
- **Triggers:** Curiosity → Disbelief → Schadenfreude → Anticipation → Awe
- **Arc template:** "Impossible Gauntlet" — audience roots for underdogs while enjoying failures

### CTA — Score: 8/10
- **Placement:** Embedded mid-video ("Challenge accepted?") + end-card
- **Type:** Parasocial participation invite + subscribe
- **Effectiveness:** Non-interruptive. Feels like part of the story, not an ad.

---
### Viral Score: 9.0/10
**Verdict:** Perfectly engineered tension machine — absurd premise + social proof (100 people) + escalating obstacles = no natural exit point for the viewer.

### Steal This Formula
- **Hook template:** "Today I got [large number] people to [absurd action]. Sounds [simple adjective], right? Wrong."
- **Body pattern:** Escalating obstacle every [X] minutes. Each round harder = each elimination more satisfying.
- **CTA:** "[Challenge framing phrase]? Let's find out." — invite viewer into the experiment, not out of it.
```

---

## Key Takeaway for Skill Users

The DECODE output gives you the "formula skeleton." Next step: use ADAPT mode with this breakdown + your brand context to generate 5 hooks, a content outline, and a caption template specific to your niche.
