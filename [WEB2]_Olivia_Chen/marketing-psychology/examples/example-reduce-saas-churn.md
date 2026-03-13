# Example: Reducing SaaS Churn in the First 30 Days

## User Prompt

> Our SaaS product has a 12% monthly churn rate. Most users cancel in the first 30 days.
> What psychological levers can I pull to get users to stay past the first month?

---

## Agent Behavior

**Step 1 — Identify keywords from the challenge:**

Keywords extracted: `churn retention cancellation habit onboarding first month`

**Step 2 — Query the mental models database:**

```bash
python scripts/search_models.py --query "churn retention cancellation habit onboarding" --top 4
```

**Step 3 — Script output (verbatim):**

```
=== Mental Models for: "churn retention cancellation habit onboarding" ===

[1] Switching Costs (category: growth)
Psychology: The price (time, money, effort, data) of changing to a competitor. High switching costs create retention.
Marketing Application: Increase switching costs ethically: integrations, data accumulation, workflow customization, team adoption.
Tags: retention, churn, switching-costs, integrations, lock-in, loyalty
---

[2] Endowment Effect (category: buyer)
Psychology: People value things more once they own them.
Marketing Application: Free trials, samples, and freemium models let customers "own" the product, making them reluctant to give it up.
Tags: free-trial, freemium, samples, ownership, retention, churn
---

[3] IKEA Effect (category: buyer)
Psychology: People value things more when they've put effort into creating them.
Marketing Application: Let customers customize, configure, or build something. Their investment increases perceived value and commitment.
Tags: customization, onboarding, engagement, effort, commitment, value
---

[4] Goal-Gradient Effect (category: buyer)
Psychology: People accelerate effort as they approach a goal. Progress visualization motivates action.
Marketing Application: Show progress bars, completion percentages, and "almost there" messaging to drive completion.
Tags: progress, onboarding, completion, motivation, gamification, engagement
---

Found 4 of 72 models.
```

**Step 4 — Agent synthesizes the answer:**

---

## Expert Answer

### Models Retrieved

- **Switching Costs** — Cancellation is painful when the user has data, workflows, and integrations invested
- **Endowment Effect** — Users who feel ownership of their workspace are reluctant to abandon it
- **IKEA Effect** — Effort invested in setup increases perceived value of the product
- **Goal-Gradient Effect** — Users who see themselves close to a goal accelerate toward it rather than quitting

---

### Analysis

A 12% monthly churn rate with most cancellations in the first 30 days is a **value realization problem**, not a pricing problem. Users are canceling before they experience the moment that makes the product feel irreplaceable.

The four models point to the same root cause: users have not invested enough in the product to feel loss at the idea of leaving. The fix is to manufacture investment — through data, through effort, and through visible progress — within the first 7–14 days.

**Switching Costs:** At day 1, a user has zero switching cost. They can leave with one click and lose nothing. Your goal is to increase switching costs ethically and as fast as possible. Every integration connected, every data record imported, every teammate invited is friction against cancellation. Canceling stops feeling like "closing a tab" and starts feeling like "abandoning a project."

**Endowment Effect:** Users who have *named, customized, and populated* a workspace feel ownership. A blank workspace is not theirs — it is a demo. Push users to import data, rename default objects, and set preferences in the first session. Once they see their own content inside your product, it is "their" tool.

**IKEA Effect:** The effort users put into configuration makes the product more valuable in their eyes. Counterintuitively, a product that requires *some* setup retains better than one that is "ready out of the box." Guided onboarding flows that ask users to make choices (not just click Next) build this investment. The act of building increases attachment.

**Goal-Gradient Effect:** Users who can see a progress bar at 60% ("Complete your setup") are more motivated to finish than users who see no indicator. More importantly, users who are close to a milestone (first export, first automation triggered, first report generated) will push through friction rather than quit. Structure your Day 1–7 onboarding around a single, achievable milestone and make progress toward it visible at all times.

---

### 4 Concrete Retention Tactics

**Tactic 1 — Force a meaningful setup action in the first session (IKEA Effect + Endowment Effect)**

Do not let users skip onboarding. During the first session, require at minimum:
- Import or manually create 3–5 real data records (not sample data)
- Name their workspace with their company name
- Set one preference or notification rule

A workspace with their company name and real data feels owned. Sample data feels like a demo. Gate access to the main dashboard behind one meaningful configuration step.

**Tactic 2 — Connect one integration in Day 1–3 (Switching Costs)**

Identify the single most common integration your retained users connect (e.g., Slack, Google Drive, CRM). Trigger an in-app prompt at Day 2 specifically for that integration: "Users who connect [Integration] are 3x more likely to hit their goals in Week 1."

Every integration connected is a thread tying the user to your product. The goal is not 10 integrations — it is one. One is enough to change the psychology of cancellation from "easy" to "effortful."

**Tactic 3 — Show a progress tracker toward a first success milestone (Goal-Gradient Effect)**

Define a single "activation milestone" — the first moment a user gets clear value from the product (e.g., first automated report, first shared document, first task assigned to a teammate). Build a visible 3–5 step progress bar pointing toward that milestone and surface it on every login for the first 14 days.

When a user at Step 3 of 5 gets a cancellation temptation, the in-progress state works against them psychologically. They are invested. They are close. Quitting now means abandoning their own progress.

**Tactic 4 — Personalized "your data" emails at Day 7 and Day 14 (Endowment Effect)**

At Day 7, send an automated email that reflects back the user's own activity: "You've added 12 records, connected 1 integration, and saved 2 hours this week." No generic "here's what's new" — only data about *their* account.

This email does two things: it makes users aware of the value they have already received (countering amnesia about why they signed up), and it reinforces ownership ("this is your account, your data, your progress"). Users who see their own usage data feel the Endowment Effect most strongly because it is literally their work reflected back at them.

---

### What to Do With This

1. **Audit your onboarding flow today.** Count how many steps require the user to make a real decision vs. just click Next. If fewer than 3 steps require input, rebuild them.
2. **Define your single activation milestone.** Ask your best retained users: "What was the moment you knew this was worth keeping?" Build everything in the first 14 days toward reproducing that moment for every new user.
3. **Add one integration prompt at Day 2** (not Day 0 — users are overwhelmed on Day 0). Target the integration your most-retained cohort connects first.
4. **Build a Day 7 usage recap email.** If your analytics platform supports it, personalize it with real account data. If not, even a simple "You've been with us for a week — here's what you've built" with a link back into the product works.
5. **Measure activation rate, not just retention rate.** If fewer than 40% of new users hit your activation milestone within 14 days, the churn problem is upstream of retention — it is an activation problem.

---

*Powered by the Marketing Psychology mental models database — 72 models across 6 categories.*

---

> **Further Exploration**
> - Ask: "How do I use the Zeigarnik Effect to keep users engaged between sessions?"
> - Ask: "What psychological models apply to win-back campaigns for canceled users?"
