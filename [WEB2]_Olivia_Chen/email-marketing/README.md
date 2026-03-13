# Email Marketing Skill

## What is this skill?

An expert email marketing strategist, automation architect, and deliverability auditor. It helps you design multi-step automation flows, write high-converting email copy, and audit drafts for spam risk — all without writing a single line of integration code.

---

## IMPORTANT DISCLAIMER

> **This skill does NOT integrate with any email sending APIs (SendGrid, Mailchimp, ActiveCampaign, HubSpot, etc.) and CANNOT send emails.**
>
> It operates purely as a consultant, flow architect, copywriter, and deliverability auditor. All output is advisory copy and strategic guidance — execution happens in your own email platform.

---

## Who is this for?

| Persona | Use case |
|---------|----------|
| **Olivia** (Marketing Manager) | Build onboarding flows, newsletters, re-engagement campaigns |
| **Alex** (Sales) | Design cold outreach sequences, follow-up drips, proposal follow-ups |
| **Marcus** (Product Manager) | Draft feature announcement emails, in-app upgrade nudges, release notes |

---

## Architecture — Dual-Mode Design

This skill operates in two distinct modes depending on what you need.

### Mode A — Flow Builder (Automation Architect)

**Trigger:** User asks to build a sequence, drip, onboarding flow, or multi-step automation.

**How it works:**

1. Reads `references/automation-flows.md` to apply best-practice sequence patterns.
2. Maps out the full logic: triggers, delays, conditions, branching, and email order.
3. **Manual Approval Gate:** Presents the complete flow diagram to you as a numbered sequence *before writing any copy*.
4. Asks: *"Does this timing and logic look correct? Which email would you like drafted first?"*
5. Only proceeds to Mode B after you explicitly approve.

**Why the gate?** Drafting copy for a wrongly-structured flow wastes tokens and effort. Approving the architecture first ensures every drafted email is purposeful.

---

### Mode B — Spam Defender (Copywriter & Auditor)

**Trigger:** User asks to write a single email, review a draft, or approves a flow from Mode A.

**How it works:**

1. Reads `references/email-templates.md` and `references/subject-line-formulas.md`.
2. Writes the full email including:
   - 3 A/B subject line variants (Curiosity / Benefit / Urgency)
   - Pre-header text
   - Full body copy with a single primary CTA
3. **Mandatory Spam Audit:** Every response ends with a `Shield Email Audit & Spam Score` section that cross-references `references/deliverability-checklist.md`, reporting:
   - Spam trigger words found
   - Missing structural elements (unsubscribe link, physical address, etc.)
   - Image-to-text ratio and link density concerns
   - Overall risk rating: **Low / Medium / High**
   - Actionable recommendations to improve inbox placement

---

## Reference Files

| File | Purpose |
|------|---------|
| `references/automation-flows.md` | Sequence templates and timing patterns (Mode A) |
| `references/email-templates.md` | Email structure and copy frameworks (Mode B) |
| `references/subject-line-formulas.md` | Proven subject line formulas and examples (Mode B) |
| `references/deliverability-checklist.md` | Spam and deliverability audit checklist (Mode B) |

---

## Setup & Prerequisites

**Zero setup required.** This skill works entirely standalone using the local reference files listed above. No API keys, no external service connections, no configuration needed.

---

*Powered by OpenClaw / ZeroClaw*
