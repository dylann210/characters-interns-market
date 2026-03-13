# Example: Flow Builder Mode — SaaS Onboarding Sequence

## User Prompt

> "I need an email sequence for a new SaaS user onboarding. It should guide them through their first week."

---

## Agent Response

**Mode detected:** Flow Builder — designing a multi-step automation sequence.

*Reading `references/automation-flows.md` to apply timing and structural best practices...*

---

### Proposed Onboarding Sequence — First 7 Days

**Trigger:** User completes account signup
**Goal:** Drive team workspace setup and first meaningful action
**Exit condition:** User completes core setup milestone OR unsubscribes

```
┌──────────────────────────────────────────────────────────────────┐
│ DAY 0 — Immediately after signup                                 │
│ ┌──────────────────────────────────────────────────────────────┐ │
│ │ Email: Welcome + Account Confirmation                        │ │
│ │ Content:                                                     │ │
│ │ - Confirm account is live                                    │ │
│ │ - One clear next step (log in and look around)               │ │
│ │ - Set expectation: "We'll guide you through setup this week" │ │
│ │ - Invite to reply with any questions                         │ │
│ │ CTA: Go to your dashboard →                                  │ │
│ └──────────────────────────────────────────────────────────────┘ │
│                              ↓                                   │
│                        Wait 2 days                               │
│                              ↓                                   │
│ DAY 2 — Core Feature Activation                                  │
│ ┌──────────────────────────────────────────────────────────────┐ │
│ │ Email: Set Up Your Team Workspace                            │ │
│ │ Content:                                                     │ │
│ │ - Why team workspace is the core value unlock                │ │
│ │ - Step-by-step: invite teammates, assign roles               │ │
│ │ - "Most users who set this up see results in 48 hours"       │ │
│ │ CTA: Set up your workspace →                                 │ │
│ └──────────────────────────────────────────────────────────────┘ │
│                              ↓                                   │
│           ┌──────────────────┴──────────────────┐               │
│           │     Workspace created? (behavioral)  │               │
│           └──────────────────┬──────────────────┘               │
│               Yes ↓                    ↓ No                     │
│       ┌──────────────┐   ┌─────────────────────────┐            │
│       │ Skip to      │   │ Day 4: Nudge reminder    │            │
│       │ Day 5 email  │   │ "Still getting started?" │            │
│       └──────────────┘   └─────────────────────────┘            │
│                                        ↓                         │
│                                  Wait until Day 5                │
│                                        ↓                         │
│ DAY 5 — Social Proof + Upsell Signal                             │
│ ┌──────────────────────────────────────────────────────────────┐ │
│ │ Email: How [Acme Corp] shipped 3x faster in their first week │ │
│ │ Content:                                                     │ │
│ │ - Short case study: real customer, specific metric           │ │
│ │ - Show what "fully set up" looks like in practice            │ │
│ │ - Soft mention of Pro plan features (not pushy)              │ │
│ │ CTA: See how they did it →                                   │ │
│ └──────────────────────────────────────────────────────────────┘ │
│                              ↓                                   │
│                        Wait 2 days                               │
│                              ↓                                   │
│ DAY 7 — Check-in + Offer                                         │
│ ┌──────────────────────────────────────────────────────────────┐ │
│ │ Email: How's your first week going?                          │ │
│ │ Content:                                                     │ │
│ │ - Genuine check-in, conversational tone                      │ │
│ │ - Quick recap of what they can do next (integrations, etc.)  │ │
│ │ - Optional: upgrade prompt if they hit a usage limit         │ │
│ │ CTA: Reply and tell us how it's going                        │ │
│ └──────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────┘
                              ↓
              Move to regular product newsletter segment
```

---

### Sequence Summary

| # | Day | Email | Goal |
|---|-----|-------|------|
| 1 | Day 0 | Welcome + Confirmation | Orient, set expectations |
| 2 | Day 2 | Core Feature: Team Workspace | Drive primary activation |
| 3 | Day 4 *(conditional)* | Setup Nudge | Re-engage non-activators |
| 4 | Day 5 | Case Study + Soft Upsell | Build confidence, plant upgrade seed |
| 5 | Day 7 | Check-in | Retain, invite dialogue |

**Personalization tokens used:** `{{first_name}}`, `{{company}}`, `{{workspace_status}}`

---

> **STOP — Approval Gate**
>
> Does this timing and structure look good for your onboarding flow?
>
> A few things worth confirming before I start drafting:
> - Is Day 2 the right moment for the workspace setup push, or do you want it sooner (e.g., Day 1)?
> - Should the Day 4 nudge be a separate email, or a follow-up in the same thread as Day 2?
> - Do you want the Day 7 email to include a hard upgrade CTA, or keep it purely conversational?
>
> **Let me know which email you'd like me to draft first** — for example, say *"draft the Day 2 Core Feature email"* and I'll write the full copy with subject lines and spam audit.
