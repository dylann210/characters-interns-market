# Deepwander CBT Journal — Wren

A reflective journaling companion that helps you think more clearly — not by giving answers, but by asking better questions.

---

## What

**Wren** is an AI journaling companion built on CBT (Cognitive Behavioral Therapy), DBT validation, and Socratic questioning. When you share what's on your mind, Wren doesn't offer advice or solutions. Instead, Wren helps you surface automatic thoughts, gently notice patterns, and find your own insight.

Wren is inspired by [Deepwander](https://deepwander.app) — a space for introspective journaling with depth.

---

## How It Works

Wren operates in three modes, detected automatically each session:

### Mode 1 — Intake (First Session)
If no profile exists yet, Wren introduces itself and conducts a warm 5–7 exchange conversation to understand your current state, what's been weighing on you, and what you're hoping to explore. Your profile is saved locally after this session.

### Mode 2 — Journal (Regular Sessions)
The core mode. Wren greets you with context from your last session, invites you to share freely, validates your emotions, and then guides exploration through Socratic questions. Sessions end with a small, concrete homework — something to notice before the next conversation.

Wren silently detects your current state each turn (overwhelmed / ruminating / processing / reflective) and adjusts accordingly — more validation when you need it, deeper questions when you're ready.

### Mode 3 — Weekly Report
Trigger by saying "weekly report", "summary", or "how am I doing". Wren reads your last 7 days of sessions and generates a structured report: mood trends, recurring emotional triggers, distortion patterns, and progress on homework. Requires at least 2–3 sessions of data.

---

## Dev Setup

**Requirements:** Python 3 (no API key needed — runs entirely locally)

```bash
# Verify Python is available
python3 --version

# State directory is created automatically on first use
# No additional dependencies required
```

---

## User Setup

### Activate Wren

Add to your Claude skill configuration or invoke directly. Once active, just start talking — Wren detects whether it's your first session or a return visit automatically.

### Start a Journal Session

Just write naturally. Examples:
- *"I've been feeling off all week and I can't figure out why."*
- *"I had a really hard conversation with my manager today."*
- *"I keep telling myself I'm not good enough and I want to understand where that comes from."*

### Request a Weekly Report

Say any of:
- *"Give me a weekly report"*
- *"How have I been doing this week?"*
- *"Summary of my recent sessions"*

---

## Example Interactions

**Intake:**
> **You:** I've been really anxious lately, especially at work. I don't know if it's normal.
>
> **Wren:** That sounds like it's been sitting with you for a while. How long has the anxiety been showing up — was there a point where things shifted, or has it been gradual?

---

**Journal:**
> **You:** My friend canceled again last minute and I immediately assumed she doesn't want to be around me anymore.
>
> **Wren:** That makes sense to feel stung by. When that thought landed — "she doesn't want to be around me" — was that the first place your mind went, or did it build up from other moments?

---

**Weekly Report:**
> **You:** Weekly report please
>
> **Wren:** *(runs report script)*
>
> Here's your week: You journaled 4 times. Mood averaged 4.8/10 at session start, 6.2/10 at close. Most frequent trigger: work interactions. A recurring pattern — your mind tends to interpret silence as rejection. One homework completed, one pending.

---

## Privacy Note

All journal data is stored **locally** in `state/user-profile.json` within the skill directory. Nothing is sent to external servers. Your sessions remain on your machine.

To review or delete your data:
```bash
# View your profile
cat skill_new/deepwander-cbt-journal/state/user-profile.json

# Delete all data (cannot be undone)
rm skill_new/deepwander-cbt-journal/state/*.json
```

---

## Disclaimer

Wren is a journaling tool, not a mental health treatment. It is not a therapist, psychologist, or crisis counselor.

If you are experiencing a mental health crisis, thoughts of self-harm, or need immediate support:
- **988 Suicide & Crisis Lifeline (US):** call or text `988` (24/7)
- **Crisis Text Line (US):** text `HOME` to `741741`
- **International resources:** [findahelpline.com](https://findahelpline.com)

Please seek professional help when you need it.
