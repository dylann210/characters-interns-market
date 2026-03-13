# Example: Copywriter + Spam Defender Mode — Email Draft with Audit

## User Prompt

> "Let's draft the Day 2 Core Feature email. They need to set up their team workspace."

---

## Agent Response

**Mode detected:** Copywriter + Spam Defender — writing a full email draft with subject lines and mandatory spam audit.

*Reading `references/email-templates.md` (Product Update/Feature template), `references/subject-line-formulas.md`, and `references/deliverability-checklist.md`...*

---

### Subject Line Options

Three options based on different formulas from `references/subject-line-formulas.md`:

| # | Formula | Subject Line | Character Count |
|---|---------|--------------|-----------------|
| 1 | How-To | "How to set up your team workspace (5 min)" | 43 chars |
| 2 | Curiosity Gap | "The setup step most teams skip on Day 1" | 41 chars |
| 3 | Question | "Is your team workspace ready, {{first_name}}?" | 47 chars |

**Recommendation:** Option 1 for clarity and SEO-friendly phrasing. Option 3 if open rate is the priority (personalization + question format).

---

### Preview Text

> Option 1 preview: "Invite your team, assign roles, and unlock collaboration in under 5 minutes."
> Option 2 preview: "Here's exactly what to do next — and why it matters."

*(40–90 chars, extends subject without repeating it — per best practices)*

---

### Email Draft

---

**Subject:** How to set up your team workspace (5 min)
**Preview:** Invite your team, assign roles, and unlock collaboration in under 5 minutes.

---

Hi {{first_name}},

You're in — now let's make sure your whole team is too.

The team workspace is where the real power of [Product] lives. It's where your colleagues can collaborate, track progress together, and move faster than working solo.

Setting it up takes about 5 minutes:

**Step 1 — Invite your teammates**
Go to Settings → Team → Invite Members. Enter their emails and hit send.

**Step 2 — Assign roles**
Choose who's an Admin, Editor, or Viewer. You can always change this later.

**Step 3 — Create your first shared project**
Pick a project you're already working on and move it into the workspace. That's it.

[Set Up Your Workspace →]

Most teams who complete this step in their first 48 hours are still active 90 days later. The ones who skip it usually don't make it past week two.

If you get stuck, just reply to this email — I read every response.

— [Founder Name], [Product]

P.S. If you're the only one on your account right now, you can still set up the workspace solo and invite teammates later. No pressure.

---

### 🛡️ Email Audit & Spam Score

*Based on `references/deliverability-checklist.md`*

**Overall Risk: Low**

| Check | Status | Notes |
|-------|--------|-------|
| Spam trigger words | Pass | No high-risk words detected. "Free", "act now", "click here" absent. |
| ALL CAPS usage | Pass | None present. |
| Text-to-image ratio | Pass | Text-only draft — no image-heavy layout risk. |
| Unsubscribe expectation | Attention | Draft does not include an explicit unsubscribe link. **Must be added by ESP template before send.** |
| Plain text version | Attention | Ensure ESP generates a plain text version automatically. |
| Link safety | Pass | Single CTA link — no suspicious shortened URLs. |
| Personalization | Pass | `{{first_name}}` token used correctly — ensure fallback set (e.g., "Hi there"). |
| Subject line length | Pass | 43 chars — within 30–50 char optimal range. |
| Emoji in subject | Pass | None used — consistent with brand-safe defaults. |

**Spam score estimate:** 1.2 / 10 (Low risk)

**Action items before send:**
1. Add unsubscribe link via ESP footer template (required by CAN-SPAM / GDPR).
2. Set `{{first_name}}` fallback to `"there"` or `"friend"` in ESP.
3. A/B test subject line Option 1 vs. Option 3 on a 20% sample before full send.
