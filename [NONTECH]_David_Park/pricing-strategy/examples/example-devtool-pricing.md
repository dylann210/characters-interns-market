# Example: Pricing a Developer CI/CD Tool (Free Trial vs Freemium + Tier Structure)

## User Prompt

> I'm launching a new CI/CD deployment tool for frontend developers. Should I use a Free Trial or Freemium model? How should I structure the tiers? Our main competitors are Vercel and Netlify.

---

## Agent Execution Trace

### Step 1 — WebSearch: Live Market Context

The agent identifies that price points and model choice require real competitor data before any framework can be applied.

**Search 1:** `"Vercel pricing tiers 2026"`

**Search result (synthesized):**
- **Hobby (Free):** 1 member, 100 GB bandwidth, 6,000 build minutes/mo. Unlimited personal projects. No custom domains on free for commercial use.
- **Pro ($20/user/mo):** Unlimited bandwidth (then $0.15/GB overage), 24,000 build minutes, team collaboration, password protection, preview deployments.
- **Enterprise (custom):** SAML SSO, audit logs, SLA, dedicated support, advanced security controls.

**Search 2:** `"Netlify pricing tiers 2026"`

**Search result (synthesized):**
- **Starter (Free):** 1 member, 100 GB bandwidth, 300 build minutes/mo. Suitable for personal/hobby.
- **Pro ($19/mo/member):** 1 TB bandwidth, 25,000 build minutes, shared environment variables, password-protected sites.
- **Business ($99/mo/seat):** SAML SSO, audit log, priority support, advanced roles.
- **Enterprise (custom):** Dedicated infrastructure, custom contracts, compliance.

**Agent observation:**
> Both dominant competitors offer a permanent free tier (Freemium), not just a time-limited trial. The free tier is structurally limited by build minutes and team size — not features. This is the market norm. Deviating without a strong reason risks appearing less accessible to indie developers and OSS communities, who are the viral growth engine for devtools.

---

### Step 2 — ReadFile: Load Strategy Frameworks

The agent reads two reference files relevant to the user's questions:

**Read:** `references/freemium-vs-trial.md`

Key framework extracted:
- Freemium works when: product has viral/network effects, free users provide value (referrals, community), low marginal cost to serve free users, clear feature/usage limits for upgrade trigger.
- Free Trial works when: product needs time to demonstrate value, B2B with buying committees, higher price points.

**Read:** `references/tier-structure.md`

Key framework extracted:
- 3-tier (Good-Better-Best) is the industry standard — removes decision paralysis vs. 4+ tiers.
- Differentiate tiers via usage limits (build minutes, seats) rather than feature gating for devtools, since all users want full functionality.
- "Better" tier should be the anchor — visually highlighted as "Recommended."

---

### Step 3 — Synthesized Recommendation

---

## 1. Market Context

Both Vercel and Netlify run **permanent Freemium** models gated on build minutes and team size, not features. The free tier exists as a developer acquisition funnel: solo devs build on it, then pull their team or employer onto paid plans.

Pricing ranges:
| Tier | Vercel | Netlify |
|------|--------|---------|
| Free | $0 (1 seat) | $0 (1 seat) |
| Pro | $20/seat/mo | $19/seat/mo |
| Business/Enterprise | Custom | $99/seat/mo → Custom |

---

## 2. Framework Applied

**Model choice: Freemium (not Free Trial)**

From `freemium-vs-trial.md`:
- Your market is dominated by Freemium. A 14-day trial puts you at a structural disadvantage vs. Vercel/Netlify, which developers can use indefinitely for side projects.
- Devtools have strong viral loops: a solo dev on your free tier deploys a project, shares the preview URL, a colleague asks "what tool is that?" — that's free acquisition.
- Marginal cost to serve a free user on modern cloud infra is near zero at early scale.
- The upgrade trigger is natural: build minutes exhausted, team collaboration needed, or custom domain required commercially.

**Free Trial is not recommended here** unless you are positioning as a premium-only enterprise tool from day one (you're not — you said "frontend developers").

**Tier structure: 3-tier Good-Better-Best**

From `tier-structure.md`:
- Use usage limits (build minutes, seats, bandwidth) as the primary differentiator — mirrors both competitors and aligns with how developers perceive value.
- Feature gate only genuine power-user features: preview password protection, SSO, audit logs.

---

## 3. Recommended Pricing Structure

```
┌─────────────────┬──────────────────────┬──────────────────────┬──────────────────────┐
│                 │ Hobby (Free)         │ Pro ★ Recommended    │ Team                 │
│                 │ $0                   │ $18/seat/mo          │ $45/seat/mo          │
├─────────────────┼──────────────────────┼──────────────────────┼──────────────────────┤
│ Seats           │ 1 (personal)         │ Up to 5              │ Unlimited            │
│ Build minutes   │ 500/mo               │ 30,000/mo            │ 100,000/mo           │
│ Bandwidth       │ 100 GB               │ 1 TB                 │ Unlimited (fair use) │
│ Deployments     │ Unlimited            │ Unlimited            │ Unlimited            │
│ Custom domains  │ 1                    │ Unlimited            │ Unlimited            │
│ Preview deploys │ Public only          │ Password protected   │ Password protected   │
│ Integrations    │ GitHub only          │ GitHub, GitLab, BB   │ GitHub, GitLab, BB   │
│ Analytics       │ Basic                │ Advanced             │ Advanced + Custom    │
│ Support         │ Community            │ Email (48h)          │ Priority (4h)        │
│ SSO / SAML      │ -                    │ -                    │ Yes                  │
│ Audit logs      │ -                    │ -                    │ Yes                  │
└─────────────────┴──────────────────────┴──────────────────────┴──────────────────────┘
```

**Your USP positioning:** If your tool has a differentiating capability (e.g., faster cold starts, edge-native deploys, better monorepo support), surface it as a named feature in Pro — do not bury it. It should be the reason the $18/seat line item gets approved.

**Price rationale:**
- $18/seat/mo slots you just below Vercel ($20) and Netlify ($19) — competitive without a race to zero.
- Team tier at $45/seat/mo follows the standard 2.5x multiplier for enterprise-adjacent features (SSO, audit logs).

---

## 4. Risks and Mitigations

| Risk | Mitigation |
|------|-----------|
| Free users never convert | Set 500 build-minute cap low enough to hit in 1-2 active projects. Monitor upgrade triggers monthly. |
| Race to zero vs Vercel/Netlify | Compete on speed, DX, or niche (e.g., "optimized for React/Next.js monorepos") — not on price alone. |
| Support cost for free tier | Limit free support to community forum. No SLA. |
| Enterprise customers bypassing Team tier | Add Enterprise (custom) tier when you have 3+ inbound enterprise inquiries/month. |

---

## 5. Next Steps

1. **Validate WTP:** Before launch, run 10 developer interviews using the Van Westendorp Price Sensitivity Meter. Ask: "At what price is [tool] so cheap you'd question quality? Too expensive to consider?"
2. **Instrument upgrade triggers:** Track exactly which limit (build minutes, seats, bandwidth) causes free→Pro upgrades. This tells you which limit to adjust.
3. **A/B test Pro price:** Start at $18/mo. After 200 paid conversions, test $22/mo to 50% of new visitors.
4. **Reference:** Run through `references/pricing-checklist.md` before launch to ensure nothing is missed.
