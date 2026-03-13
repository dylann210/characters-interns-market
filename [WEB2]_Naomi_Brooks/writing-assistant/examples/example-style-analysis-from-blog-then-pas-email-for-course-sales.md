# Example: Style Analysis + PAS Email for Course Sales

This example demonstrates the `writing-assistant` skill analyzing a user's blog writing style and applying it to a sales email using the **PAS (Problem → Agitate → Solution)** formula.

---

## Input Prompt

> Below is a blog post I wrote. Please analyze my writing style, then use that style to write a sales email for my online course using the PAS formula. My course teaches freelancers how to land their first $3,000/month client.

**Sample Blog Post (provided by user):**

---

*I used to think being busy meant being successful.*

*Every week I was posting on LinkedIn, replying to DMs, sending proposals, jumping on calls. I was doing all the "right" things. And yet, at the end of the month, my bank account looked the same. Maybe even worse.*

*Here's what nobody told me when I started freelancing: activity is not revenue.*

*The day everything changed was a random Tuesday in November. I had just lost a client — my biggest one — and I had zero leads in the pipeline. Panic kicked in. Instead of doom-scrolling job boards, I forced myself to sit down and answer one question: "Who is the one type of client that would pay me without hesitation?"*

*Two hours later I had a name. A real person. I sent one cold email.*

*Three days later I had a $3,000 contract.*

*Not because I got lucky. Because I finally stopped marketing to everyone and started talking to someone.*

---

### Input Prompt (exact message sent to agent):

```
Here's a blog post I wrote regularly. Analyze my writing style, then use that exact style to write a sales email for my course "Land Your First $3K/Month Freelance Client" using the PAS formula. Target audience: freelancers with 0-2 years experience who are stuck under $1,500/month.
```

---

## Expected Output

### Part 1 — Writing Style Profile

**Formula applied:** Style Analysis (ref: `references/writing-styles.md`)

---

**Style Profile: [User's Writing Voice]**

| Dimension | Score | Evidence from Sample |
|-----------|-------|----------------------|
| Tone | Casual-Honest | "I used to think being busy meant being successful" — no posturing |
| Pace | Fast with punchy pauses | Short declarative sentences; one-line paragraphs for emphasis |
| Vocabulary | Simple, direct | No jargon; uses "bank account", "panic", "doom-scrolling" |
| Emotion | Moderately expressive | Shares vulnerability without overdoing it ("Panic kicked in") |
| Humor | Serious with dry wit | Understated irony: "Maybe even worse" |
| Perspective | First-person storytelling | Narrative arc: personal struggle → turning point → outcome |
| Authority | Peer-to-expert | Writes as someone who figured it out, not a guru lecturing |

**Key stylistic markers to replicate:**
- Opens with a bold, counterintuitive statement
- Uses short sentences for impact, then elaborates
- Anchors lessons in specific moments (date, event, emotion)
- Ends sections with a single punchy takeaway line
- Avoids fluff — no "In today's fast-paced world..."

---

### Part 2 — Sales Email (PAS Formula, User's Style Applied)

**Formula:** PAS — Problem → Agitate → Solution
**Workflow:** Fast (ref: `references/workflow-fast.md`)

---

**Subject line options** (ranked by impact):

1. `You're not broke. You're just talking to the wrong people.` *(Curiosity gap + reframe)*
2. `Why busy freelancers stay stuck at $1,200/month` *(Benefit-driven + specificity)*
3. `I lost my biggest client and made $3K in 3 days. Here's how.` *(Proof + curiosity)*

**Top pick:** Option 1 — challenges a belief the reader already holds, creates cognitive dissonance that forces the open.

---

**Email Body:**

---

Subject: You're not broke. You're just talking to the wrong people.

I spent my first year freelancing convinced that more effort = more money.

More proposals. More posts. More coffee calls with potential clients who always said "let's circle back."

My effort was real. The revenue wasn't.

Here's what was actually happening: I was marketing to everyone, which means I was resonating with no one. My emails sounded like every other freelancer's email. My offers were vague. My prices were negotiable because I wasn't sure I deserved more.

That's the trap. And once you're in it, "just post more content" won't get you out.

Most freelancers stuck under $1,500/month aren't working too little. They're targeting too broadly. Every week without a clear client profile is a week of energy poured into a funnel with no bottom. You write the proposal. You get ghosted. You lower your price. You get ghosted again.

Meanwhile, someone with less experience lands a $3K client because they said the exact right thing to the exact right person.

The difference isn't talent. It's targeting.

I built **Land Your First $3K/Month Freelance Client** for the freelancer who is doing everything right and still wondering why the numbers don't move.

Inside, you'll learn:
- How to identify the one client profile that will pay without negotiating you down
- The cold email structure that got me a $3,000 contract from a single send
- How to price with confidence so clients stop treating you like a commodity

No templates that sound like templates. No "add value first" advice that means nothing in practice.

Just the exact process that took me from panic-applying to job boards to a full pipeline — in 90 days.

[Yes, I want to land my first $3K client →]

---

*P.S. The freelancers who struggle longest are usually the ones who keep trying the same broad approach and hoping for different results. This course is for the ones ready to try something specific.*

---

**Notes:**
- Style preserved: short punchy sentences, personal story anchor, peer-level authority, no jargon
- PAS structure: Problem (lines 1-8) → Agitate (lines 9-16) → Solution (lines 17-end)
- Single CTA used: "Yes, I want to land my first $3K client" (pattern: "Yes, I want [benefit]")
- Power words used: "trap", "panic", "confidence", "exact" — kept under 5 per paragraph
