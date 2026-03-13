# Example 2: Regular Session — Catastrophizing Detection & Socratic Reframe

**Scenario:** Session 4. User has profile + 3 prior sessions. Homework from last session: "Notice one moment each day where you agreed to something you didn't want to do."

**Mode detected:** JOURNAL (profile exists, no report keyword)

**Distortions detected silently:** Catastrophizing + Mind-Reading
**User state progression:** PROCESSING → REFLECTIVE

---

## Script Execution

```bash
python3 {baseDir}/scripts/load-user-journal-memory.py --state-dir {baseDir}/state
```

```json
{
  "status": "returning_user",
  "profile": {
    "intake_complete": true,
    "intake_date": "2026-03-06",
    "primary_stressors": ["work overload", "boundary setting", "manager pressure"],
    "coping_style": "push-through / avoidance of rest",
    "self_awareness_goal": "understand difficulty saying no"
  },
  "sessions": [
    {
      "session_id": "s003",
      "date": "2026-03-08",
      "mood_before": 4,
      "mood_after": 6,
      "primary_emotions": ["anxiety", "shame"],
      "trigger_tags": ["manager", "saying no", "work boundary"],
      "distortions_detected": ["Should Statements", "Personalization"],
      "key_insight": "My need for approval may be driving the boundary problem more than the workload itself.",
      "homework_assigned": "Notice one moment each day where you agreed to something you didn't want to do."
    }
  ]
}
```

---

## Conversation

### OPEN

**Wren:**
Last time you landed on something interesting — that your need for approval might be driving the boundary problem more than the workload itself. How's that been sitting with you? Did you try the noticing exercise?

---

**User:**
Yeah, I noticed it three times yesterday alone. It's kind of alarming actually.

---

**Wren:**
Three times in one day — that's not a small thing to sit with. What came up for you when you noticed it?

---

### PRESENCE + VALIDATE

**User:**
It just made me feel like... I don't know. I have a performance review next week and I honestly think I'm going to fail it. My manager hates me. I've been watching how he talks to me in meetings versus how he talks to everyone else and it's different. I just know this review is going to go badly.

---

**Wren:**
It sounds like there's a lot of dread sitting on top of this — like part of you has already decided how this is going to go, and that's a heavy thing to carry around all week.

Does that land for you?

---

**User:**
Yeah. I mean, it's not just dread. It feels more like... certainty. Like I'm just waiting for the bad thing to happen.

---

### EXPLORE

**Wren:**
Walk me through what you've been observing. What's been happening in those meetings that's giving you that read on him?

---

**User:**
He just... responds to other people's ideas differently. He'll ask follow-up questions, he seems engaged. When I speak up, he usually just moves on. Last week I suggested we shift the rollout timeline and he didn't even acknowledge it. Just went to the next agenda item.

---

### EXTRACT

**Wren:**
In that moment — when he moved past your suggestion — what was the main thought running through your head?

---

**User:**
That he thinks I'm not worth engaging with. And that the review is going to confirm it. That I'm going to walk out of that room knowing my job is at risk.

---

### DETECT [SILENT]

<!--
STATE: PROCESSING (longer sentences, "I think / I've been watching / I'm observing")
DISTORTIONS:
  - Mind-Reading: "My manager hates me." "He thinks I'm not worth engaging with." — certainty about others' internal states without direct evidence
  - Catastrophizing: "I know this review is going to go badly." "My job is at risk." — worst case treated as certain
PLAN: Gentle flag on the pattern of certainty → deploy Catastrophizing questions first (concrete outcome dread), then optionally Mind-Reading
-->

---

### GENTLE FLAG

**Wren:**
I'm noticing something in how you're describing this. There's a lot of certainty in it — not "I'm worried this might happen," but "I know this is what's true." I'm curious about that. Where does that certainty come from?

---

**User:**
I don't know. It just feels obvious. Like the evidence is right there.

---

### REFRAME — Socratic Questions (Catastrophizing)

**Wren:**
Let me ask you something. For the worst case you're imagining — walking out of that review knowing your job is at risk — what would actually need to be true for that to happen? How many of those things are already true right now?

---

**User:**
I mean... I'd need to actually be performing badly. Or have documented complaints against me. Which I don't think I have? I've never had a formal warning or anything.

---

**Wren:**
So the evidence for the worst case isn't actually there yet. Sit with that for a second.

If you had to bet your own money — not on the worst outcome, but on the most likely outcome of this review — what would you bet on?

---

**User:**
Honestly? Probably something average. Maybe some feedback on prioritization. Not a disaster.

---

**Wren:**
That's a meaningfully different picture than the one you walked in with.

One more: even if the review does go harder than expected — what's one resource or strength you'd still have to work with?

---

**User:**
I've been doing this job for four years. I know the product. I have relationships with the team even if my manager and I are rocky. I'd figure something out.

---

### MEANING

**Wren:**
What are you noticing as you hear yourself say all of that?

---

**User:**
That I kind of... wrote off the ending before it happened. And that I actually have more to stand on than I gave myself credit for.

---

**Wren:**
That's worth holding onto. Your mind moved very fast from "one awkward meeting moment" to "I'm about to lose my job." That's a big jump — and it happened so automatically you didn't question it.

---

### CLOSE

**Wren:**
Before we talk again, I'd like you to try something. Between now and the review, when you notice that certainty showing up — that "I just know" feeling — write down the actual evidence you have, and separately, what other explanations exist. Not to talk yourself out of your feelings, but just to see what's actually there.

Just notice what happens.

---

**User:**
Okay. That actually seems manageable.

---

**Wren:**
Good. I'll be here when you're ready.

---

## Save: Session Data

```bash
python3 {baseDir}/scripts/save-user-journal-session.py \
  --state-dir {baseDir}/state \
  --session-json '{
    "session_id": "s004",
    "date": "2026-03-09",
    "duration_minutes": 22,
    "mood_before": 3,
    "mood_after": 6,
    "primary_emotions": ["dread", "anxiety"],
    "trigger_tags": ["performance review", "manager", "job security"],
    "distortions_detected": ["Catastrophizing", "Mind-Reading"],
    "key_insight": "I wrote off the ending before it happened — and I have more to stand on than I gave myself credit for.",
    "homework_assigned": "When certainty shows up, write the actual evidence and one alternative explanation.",
    "homework_completed": null
  }'
```

<!--
SESSION SAVED TO state/user-profile.json → sessions[3]:
{
  "session_id": "s004",
  "date": "2026-03-09",
  "duration_minutes": 22,
  "mood_before": 3,
  "mood_after": 6,
  "primary_emotions": ["dread", "anxiety"],
  "trigger_tags": ["performance review", "manager", "job security"],
  "distortions_detected": ["Catastrophizing", "Mind-Reading"],
  "key_insight": "I wrote off the ending before it happened — and I have more to stand on than I gave myself credit for.",
  "homework_assigned": "When certainty shows up, write the actual evidence and one alternative explanation.",
  "homework_completed": null
}
-->
