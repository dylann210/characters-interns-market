# Example: Raising Prices for a Real Estate CRM After Adding AI Feature

## User Prompt

> We have a CRM for real estate agents. We currently charge $29/mo flat, but we just added a huge AI email drafting feature and want to raise prices. How should we do this without losing our 500 existing customers?

---

## Agent Execution Trace

### Step 1 — WebSearch: Live Market Context

The agent identifies this as a price increase decision requiring competitive market context before any strategy is recommended.

**Search:** `"Real estate CRM pricing features 2026"`

**Search result (synthesized):**
- **Follow Up Boss:** Starts at $69/mo (solo), $99/mo (small team). No native AI email drafting — relies on Zapier/integrations.
- **LionDesk:** $39/mo (basic), $139/mo (team). Added basic AI texting in 2025 but limited email drafting.
- **Wise Agent:** $49/mo flat (unlimited users on team plan). AI assistant in beta, not a primary selling point.
- **kvCORE / BoomTown:** $500–$1,500/mo for team-level. Enterprise-focused, not comparable.
- **Sierra Interactive:** $499/mo for full platform. Different segment.

**Agent observation:**
> At $29/mo, you are priced significantly below your direct comparable competitors (Follow Up Boss $69, LionDesk $39, Wise Agent $49). You have room to raise prices. More importantly, none of the mid-market competitors have a polished AI email drafting feature as a core value proposition. This is a genuine differentiator worth monetizing. The risk is not "can we raise prices" — it's "how do we raise prices without churning the 500 customers who signed up expecting $29 forever."

---

### Step 2 — ReadFile: Load Strategy Framework

The agent reads the directly relevant reference file:

**Read:** `references/price-increases.md`

Key frameworks extracted:

**Option A — Grandfather existing customers:**
- New price for new customers only. Existing 500 customers stay at $29/mo.
- Pro: Zero churn risk. Con: Leaves revenue on table, creates two-class customer base.

**Option B — Delayed increase for existing:**
- Announce increase 3–6 months out. Give existing customers a window to lock in old price (annual). Drives annual conversions.

**Option C — Increase tied to value (plan restructure):**
- Raise price but simultaneously add visible features. Frame as "new Pro tier with AI email drafting."
- Most justified optically — customers see what they're paying for.

Communication template from reference:
```
Subject: Updates to [Product] pricing
Hi [Name],
I'm writing to let you know about upcoming changes to [Product] pricing.
[Context: what you've added, why change is happening]
Starting [date], our pricing will change from [old] to [new].
As a valued customer, [what this means for them].
```

---

### Step 3 — Synthesized Recommendation

---

## 1. Market Context

Your competitors charge $39–$69/mo for a basic real estate CRM without meaningful AI features. You are charging $29/mo with a new AI email drafting feature that none of them have as a core offering.

| Competitor | Price | AI Email Drafting |
|-----------|-------|-------------------|
| Follow Up Boss | $69/seat/mo | No |
| LionDesk | $39/mo | Limited (beta) |
| Wise Agent | $49/mo | No |
| **Your CRM** | **$29/mo** | **Yes (new)** |

You have significant pricing power. The question is execution, not whether to raise prices.

---

## 2. Framework Applied

**Recommended strategy: Option C — Plan Restructure tied to value**

From `price-increases.md`:
> "Increase tied to value: Raise price but add features. 'New Pro tier with X, Y, Z.' Pro: Justified increase."

This is the strongest approach because:
1. The AI feature is real, substantial new value — not a cosmetic change.
2. A new "Pro" tier lets you keep a lower entry point for cost-sensitive agents while capturing more revenue from those who want AI.
3. Existing customers can be offered a grace period to upgrade or stay on a grandfathered legacy plan.

**Secondary element: Grandfather + deadline**

For your 500 existing customers, combine grandfathering with a deadline to minimize churn while creating urgency to move to annual billing.

---

## 3. Recommended Pricing Structure

**New plan structure:**

```
┌──────────────────┬────────────────────────────┬────────────────────────────┐
│                  │ Core (Legacy/New)           │ Pro ★ Recommended          │
│                  │ $29/mo → $39/mo             │ $49/mo (new)               │
├──────────────────┼────────────────────────────┼────────────────────────────┤
│ Contact mgmt     │ Yes                         │ Yes                        │
│ Pipeline view    │ Yes                         │ Yes                        │
│ Email sequences  │ Basic (manual)              │ Advanced + AI drafting     │
│ AI email drafting│ No                          │ Yes                        │
│ SMS follow-ups   │ 100/mo                      │ Unlimited                  │
│ Integrations     │ Standard (MLS, Zillow)      │ Standard + Zapier + API    │
│ Reports          │ Basic                       │ Advanced analytics         │
│ Support          │ Email                       │ Priority + onboarding call │
└──────────────────┴────────────────────────────┴────────────────────────────┘

Annual pricing: 20% discount (Core $374/yr, Pro $470/yr)
```

**For your 500 existing customers:**
- They are currently on an implied "Core" plan.
- Offer them **6 months to lock in $29/mo** on an annual plan ($348/yr, billed now).
- After the 6-month window: Core rises to $39/mo for all customers (existing and new).
- Pro tier at $49/mo is available immediately for those who want the AI feature.

**Revenue impact (conservative):**
- 500 customers × 20% upgrade to Pro = 100 × $49 = $4,900/mo
- 500 customers × 60% stay on Core at $39 = 300 × $39 = $11,700/mo
- 500 customers × 20% churn (worst case) = 100 lost × $29 = -$2,900/mo
- **Net monthly revenue: +$4,700/mo vs. current $14,500/mo** (even with churn)

---

## 4. Email Template for Existing Customers

```
Subject: Important: Changes to your [CRM Name] plan

Hi [First Name],

I want to personally let you know about some upcoming changes to [CRM Name] — and what they mean for you.

Over the past several months, we've been building something significant: an AI email drafting assistant built specifically for real estate agents. It writes follow-up emails, listing announcements, and nurture sequences in your voice — saving agents an average of 3 hours per week in early testing.

To support this and continue building the best CRM for real estate professionals, we're updating our pricing.

**What's changing:**
Effective [Date — 6 months from now], our Core plan price will increase from $29/mo to $39/mo.

**What this means for you:**
As a founding customer, you have two options:

1. **Lock in $29/mo for a full year** — upgrade to annual billing before [Date] and pay $348 (saving $120 vs. the new monthly rate). No other changes.

2. **Upgrade to Pro at $49/mo** — get the new AI email drafting feature plus unlimited SMS, advanced reporting, and priority support.

3. **Stay monthly** — your plan will update to $39/mo on [Date]. No action needed.

You've been with us since the beginning, and we don't take that lightly. Whatever you choose, we're grateful for your support.

[Link: Lock in annual plan] [Link: Upgrade to Pro] [Link: See what's changing]

— [Founder Name]
[CRM Name]

P.S. Have questions? Reply directly to this email. I read every response.
```

---

## 5. Risks and Mitigations

| Risk | Mitigation |
|------|-----------|
| High churn from existing customers | 6-month notice + annual lock-in incentive reduces this. Monitor weekly after announcement. |
| Customers feel "bait and switch" | Frame as value addition, not a pure price grab. The AI feature is real. Use founder voice in email. |
| Confusion between Core and Pro | Keep the plan table simple — two tiers only. Don't add a third tier yet. |
| New customers avoid $39 Core | $39 is still 44% cheaper than Follow Up Boss. Competitive. |

---

## 6. Next Steps

1. **Segment your 500 customers** by engagement (logins/mo, contacts added). High-engagement users are most likely to upgrade to Pro — target them with a direct outreach call before the email blast.
2. **Send the email in 3 waves:** Top 20% most engaged (personalized outreach) → next 60% (email blast) → bottom 20% at-risk (offer 1 free month of Pro to retain).
3. **Update your pricing page** on the same day you send the email — no lag between communication and reality.
4. **Track weekly:** Conversion to annual, upgrade to Pro, churn rate. Adjust messaging if churn exceeds 15% in week 1.
5. **Reference:** Check `references/pricing-page-best-practices.md` to update your pricing page to reflect the new tier structure effectively.
