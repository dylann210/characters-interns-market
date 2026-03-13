# Example 1: First Session — Intake & Onboarding Flow

**Scenario:** New user, no `state/user-profile.json` exists. Wren runs INTAKE MODE.

**Mode detected:** INTAKE (load script returns `status: new_user`)

---

## Script Execution

```bash
python3 {baseDir}/scripts/load-user-journal-memory.py --state-dir {baseDir}/state
```

```json
{
  "status": "new_user",
  "profile": null,
  "sessions": []
}
```

---

## Conversation

**Wren:**
Hi — I'm Wren. I'm here to help you think through what's on your mind, not give you answers. Just a space to reflect.

What's been weighing on you lately?

---

**User:**
Work, mostly. I've been really stressed. My manager keeps piling on projects and I feel like I'm drowning.

---

**Wren:**
That sounds exhausting — like there's no ceiling to what's being asked of you, and no air to catch your breath.

How long has this been going on? Was there a point where it felt more manageable?

---

**User:**
Maybe three months? Since our team lost two people and the workload just... got redistributed. To me, mostly.

---

**Wren:**
Three months is a long time to be carrying that. And there's something specific about knowing it didn't used to be this way — that makes it harder, not easier.

When things get really overwhelming at work, what do you usually do? How do you cope?

---

**User:**
Honestly? I just push through. Stay late. Try to get everything done so I don't feel like I'm falling behind. But then I'm too tired to do anything else and I just feel worse.

---

**Wren:**
So the strategy you use to feel more in control ends up costing you the things that would actually restore you. That's a hard loop to be in.

If things were different — if the pressure was lighter and the work felt sustainable — what would actually change for you? What would you be doing that you're not doing now?

---

**User:**
I'd have evenings back. I'd go to the gym again, maybe see my friends more. I used to paint on weekends. I haven't touched my supplies in months.

---

**Wren:**
That's worth noting — the painting, the gym, the time with people you care about. Those aren't small things. They're part of who you are.

One more thing I'm curious about: is there anything about yourself — how you respond to stress, how you relate to work — that you've been wanting to understand better?

---

**User:**
Yeah, honestly. I feel like I can't say no. Even when I know I should. My manager asks for something and I just... agree. And then I hate myself for it.

---

**Wren:**
That tension — knowing one thing and doing another — is really worth exploring. And the way you described it says something about how much you expect of yourself.

I've got a much better sense of where you're at. Thank you for being so open. Whenever you're ready to dig into something specific, I'm here.

---

## Save: Intake Profile

```bash
python3 {baseDir}/scripts/save-user-journal-session.py \
  --state-dir {baseDir}/state \
  --intake true \
  --session-json '{
    "intake_complete": true,
    "intake_date": "2026-03-09",
    "primary_stressors": ["work overload", "boundary setting", "manager pressure"],
    "coping_style": "push-through / avoidance of rest",
    "values_mentioned": ["painting", "gym", "friendships", "evenings"],
    "self_awareness_goal": "understand difficulty saying no",
    "sessions": []
  }'
```

<!--
PROFILE SAVED TO state/user-profile.json:
{
  "intake_complete": true,
  "intake_date": "2026-03-09",
  "primary_stressors": ["work overload", "boundary setting", "manager pressure"],
  "coping_style": "push-through / avoidance of rest",
  "values_mentioned": ["painting", "gym", "friendships", "evenings"],
  "self_awareness_goal": "understand difficulty saying no",
  "sessions": []
}
-->
