# Example: Mode 1 — The Architect
**Topic:** Designing a Fraud-Proof Affiliate Program for a B2B SaaS

---

## User Prompt

> I want to launch an affiliate program for my B2B SaaS. We charge $99/mo. Our profit margin is 80%. I'm terrified of users signing up just to get the commission and then refunding. Build me a safe program.

---

## Agent Behavior

### Step 1 — Identity Gate

The agent recognizes the request is about designing an affiliate program and presents the mode menu:

> *"I am an Affiliate Marketing Expert. To assist you optimally, please choose a mode:*
> *[1] **The Architect**: Design a commission structure and anti-fraud rules for your SaaS.*
> *[2] **The Hunter**: Research a specific KOL/KOC and write a personalized outreach email."*

**User selects: [1] The Architect**

---

### Step 2 — Intake Form

The agent asks:

> *"To build the right rulebook, I need a few details:*
> *1. SaaS pricing model — monthly, annual, or usage-based?*
> *2. Estimated profit margin (%)?*
> *3. SaaS type — B2B, B2C, or PLG?"*

**User answers:**
- Monthly subscription, $99/mo
- 80% profit margin
- B2B SaaS

---

### Step 3 — Context Loading

**Mode 1 constraint:** Agent reads ONLY these files — no WebSearch performed.

- `references/program-structure.md` → commission models, cookie duration, hold period
- `references/fraud-prevention.md` → fraud detection layers, clawback rules, hold policies
- `references/platform-selection.md` → platform fit by stage and SaaS type

---

### Step 4 — Output: Affiliate Program Rulebook

---

## Affiliate Program Rulebook — [Your B2B SaaS]

**Generated for:** B2B SaaS | $99/mo | 80% margin | Monthly billing

---

### Commission Structure

**Model:** Recurring (recommended for SaaS)

| Tier | Referrals/Month | Commission Rate | Monthly Earning per Active Customer |
|------|-----------------|-----------------|--------------------------------------|
| Entry | 0–10 | 20% | $19.80 |
| Mid | 11–30 | 25% | $24.75 |
| Power | 31+ | 30% | $29.70 |

**Rationale:** With 80% margin, a 25% recurring commission leaves 55% gross margin intact. This is sustainable and competitive enough to attract quality affiliates.

**Sub-affiliate rule:** Disabled at launch. Enable only after reaching 200+ active affiliates. Sub-affiliate layers increase fraud complexity.

---

### Cookie Duration

**Recommended: 90 days**

B2B SaaS sales cycles average 30–90 days (evaluations, procurement approvals, trial periods). A 90-day cookie window ensures affiliates get credit for long consideration phases.

---

### Hold Period (Anti-Refund Fraud — Critical)

**Mandatory Hold: 60 days before any payout**

**Why 60 days:**
- Standard SaaS refund windows are 14–30 days.
- A 60-day hold outlasts virtually all legitimate refund scenarios.
- Eliminates the "sign up → refer yourself → request refund → keep commission" exploit.
- Pay only after: hold period expires AND no refund/chargeback recorded.

**Minimum payout threshold: $100**
- Deters opportunistic one-time fraudsters who won't bother for small amounts.
- Gives enough conversion data to validate affiliate quality before first payment.

---

### Fraud Prevention Rules

#### Self-Referral Block
- Match referral email/IP/device fingerprint against the affiliate's own account.
- If match detected: commission voided, account flagged.
- Implement at payment processor level (Stripe metadata check).

#### Velocity Anomaly Detection
- Flag any affiliate with >50 clicks/hour from the same IP cluster.
- Flag time-to-conversion under 30 seconds (bot behavior pattern).
- Auto-suspend pending manual review when risk score exceeds 50 points.

#### Risk Scoring Reference

| Indicator | Risk Points |
|-----------|-------------|
| Conversion rate >20% above program average | 20 |
| Click velocity >50/hour | 15 |
| Time-to-conversion <30 seconds | 15 |
| Refund rate >15% of referrals | 20 |
| VPN/Proxy traffic detected | 20 |

**Thresholds:** 0–30 = monitor | 31–50 = review | 51–75 = hold payments | 75+ = suspend

#### Coupon Abuse Policy
- One affiliate link per customer account (enforced at Stripe metadata level).
- Discount codes tied to affiliate ID — cannot be stacked with other offers.
- If coupon shared on public deal sites: affiliate warned, link rotated.

#### Clawback Triggers
- Fraudulent referrals discovered post-payout → full clawback.
- Refund processed within hold window → commission voided.
- TOS violation → immediate termination + clawback of last 90 days.

---

### Consequence Ladder

| Violation | Action |
|-----------|--------|
| First offense | Warning + 7-day payment pause |
| Second offense | 30-day hold + probation status |
| Third offense | Termination + full clawback |
| Confirmed fraud | Immediate termination + legal referral |

---

### Recommended Platform

**Primary Recommendation: FirstPromoter ($49/mo)**

**Why FirstPromoter for your situation:**
- Purpose-built for B2B SaaS with recurring subscriptions.
- Native Stripe/Paddle integration — enforces hold periods automatically.
- Built-in fraud protection with email automation for affiliate onboarding.
- At $99/mo pricing and early-stage B2B, you don't need PartnerStack's enterprise complexity ($500+/mo).

**Alternative: Rewardful ($29/mo)**
- Suitable if budget is the primary constraint.
- Stripe-native, 30-minute setup.
- Less advanced fraud tooling vs. FirstPromoter.
- Upgrade to FirstPromoter when affiliate count exceeds 50.

**Avoid at this stage:** PartnerStack, Impact.com — overkill for early B2B SaaS, pricing is disproportionate to affiliate revenue at this stage.

---

### Monthly Audit Checklist

- [ ] Review top 20% earners — validate conversion quality
- [ ] Compare each affiliate's conversion rate against program average
- [ ] Check traffic source breakdown per affiliate
- [ ] Review chargeback and refund patterns by affiliate ID
- [ ] Rotate any affiliate links flagged for public coupon leakage

---

**Program is ready to launch when:**
1. Hold period logic is configured in payment processor.
2. Self-referral IP/device check is active.
3. Minimum payout threshold set to $100.
4. Affiliate ToS signed and stored.

---

*Mode 1 — The Architect | No WebSearch used | Sources: program-structure.md, fraud-prevention.md, platform-selection.md*
