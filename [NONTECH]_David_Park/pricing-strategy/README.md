# pricing-strategy

> Expert SaaS pricing consultant — combines proven theoretical frameworks with live competitor data to deliver concrete, market-aligned recommendations.

---

## What is this skill?

`pricing-strategy` is an AI consultant specialized in SaaS pricing, packaging, and monetization strategy. It does **not** answer from memory alone. Before every recommendation, it:

1. Searches the web for how real competitors currently price their products.
2. Loads the relevant reference guide(s) from `references/` on demand.
3. Synthesizes both inputs into a specific, actionable pricing strategy.

The result is advice that is simultaneously grounded in established frameworks (Van Westendorp, value-metric theory, tier psychology) **and** calibrated to live market realities.

---

## Who is this for?

| Persona | Role | Typical use case |
|---|---|---|
| **Marcus** | Product Manager, E-commerce SaaS | Designing initial pricing tiers before launch |
| **Ethan** | Data Analyst | Running Van Westendorp or willingness-to-pay surveys |
| **Olivia** | Marketing Lead | Optimizing the pricing page for conversion |

More broadly: any founder, PM, or growth operator who needs a defensible pricing decision and doesn't want generic advice.

---

## Architecture

This skill uses **Option B — modular references** design.

```
pricing-strategy/
├── SKILL.md              # Router & mandatory execution protocol
└── references/           # 10 hyper-specific guides, loaded on demand
    ├── pricing-fundamentals.md
    ├── value-metrics.md
    ├── tier-structure.md
    ├── freemium-vs-trial.md
    ├── price-increases.md
    ├── research-methods.md
    ├── pricing-page-best-practices.md
    ├── price-testing.md
    ├── enterprise-pricing.md
    └── pricing-checklist.md
```

### How it works

- **`SKILL.md` is the router.** It defines a mandatory 3-step protocol:
  1. Run WebSearch for live competitor pricing data.
  2. Read only the relevant `references/` file(s) for the user's specific problem.
  3. Synthesize both into a concrete recommendation.

- **`references/` guides are loaded on demand.** Each file covers one narrow topic (e.g., freemium vs trial, Van Westendorp methodology, enterprise deal structuring). Loading only what is needed keeps token context lean — the agent doesn't load all 10 files for every query.

- **WebSearch is non-negotiable.** The skill explicitly prohibits suggesting price points without first verifying current competitor pricing. If live data is unavailable, the agent must flag this limitation.

---

## Workflow

```
User Request
(e.g. "How should I price my dev tool?")
          |
          v
Agent runs WebSearch
(searches Vercel, Netlify, Render, Railway pricing pages)
          |
          v
Agent reads relevant references/
(e.g. references/value-metrics.md + references/tier-structure.md)
          |
          v
Agent drafts concrete, market-aligned pricing strategy
(Market Context → Framework Applied → Recommendation → Risks → Next Steps)
```

---

## Setup & Prerequisites

> [!WARNING]
> **CRITICAL: This skill requires WebSearch to be enabled.**
>
> The mandatory execution protocol in `SKILL.md` forces the agent to search for live competitor pricing before generating recommendations. Without WebSearch (via `web-search-pro` or an equivalent tool), the agent cannot fulfill Step 1 and will lack crucial market context. All price points produced without live data are estimates only.

**Other dependencies: none.** No API keys, no database, no file configuration. Drop the skill folder into your agent setup and enable WebSearch — that is the entire setup.

---

## Reference Guides

| File | When it is loaded |
|---|---|
| `pricing-fundamentals.md` | Core concepts (value-based pricing, cost-plus fallacy) |
| `value-metrics.md` | Selecting what to charge for (seats, usage, outcomes) |
| `tier-structure.md` | Designing Good / Better / Best tiers |
| `freemium-vs-trial.md` | Choosing between freemium and free trial models |
| `price-increases.md` | Safely raising prices on existing customers |
| `research-methods.md` | Van Westendorp, conjoint analysis, WTP interviews |
| `pricing-page-best-practices.md` | Conversion-optimized pricing page design |
| `price-testing.md` | A/B testing price points and packaging |
| `enterprise-pricing.md` | Custom quotes, procurement, volume deals |
| `pricing-checklist.md` | Pre-launch pricing readiness checklist |

---

## Response Format

Every recommendation follows this structure:

1. **Market Context** — What competitors charge and how (sourced from WebSearch).
2. **Framework Applied** — Which reference guide was used and why.
3. **Recommendation** — Specific, actionable pricing advice with rationale.
4. **Risks & Mitigations** — What could go wrong and how to handle it.
5. **Next Steps** — Concrete actions the user should take immediately.

---

*Powered by OpenClaw / ZeroClaw*
