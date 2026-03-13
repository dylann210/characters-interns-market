# affiliate-marketing

> Expert SaaS Affiliate Manager — "Architect & Hunter" 2-Mode Identity Gate

---

## What is this skill?

This skill is an expert **SaaS Affiliate Manager** that operates in two completely distinct modes to eliminate identity confusion and hallucination:

- **The Architect** — Designs fraud-proof commission structures, anti-fraud rulesets, cookie durations, hold periods, and recommends the right affiliate platform for your SaaS.
- **The Hunter** — Researches a specific KOL/Influencer via live web search, then writes a hyper-personalized outreach email grounded in real, current data.

The skill forces a **Choice Menu** at the start of every session. It will not proceed until the user explicitly selects a mode.

---

## Architecture — "Architect & Hunter" Design

### The Identity Gate

The first thing this skill does is present a routing menu:

```
[1] The Architect — Design commission structure and anti-fraud rules.
[2] The Hunter    — Research a KOL and write a personalized outreach email.
```

This is not cosmetic. The gate prevents a single context from mixing rule-design reasoning with influencer-outreach reasoning — two domains with very different logic, vocabulary, and reference material.

### Context Isolation (File Loading)

Each mode loads **only the files it needs**. This is strictly enforced.

| Mode | Files Loaded | Why |
|------|-------------|-----|
| Mode 1 — Architect | `program-structure.md`, `fraud-prevention.md`, `platform-selection.md` | 3 files. Covers commission math, fraud rules, and platform selection. |
| Mode 2 — Hunter | `kol-koc-partnerships.md`, `outreach-templates.md` | 2 files. Covers KOL evaluation criteria and outreach copy frameworks. |

Loading cross-mode files would bloat the context window with irrelevant concepts and cause the model to blend reasoning across unrelated domains — producing lower-quality, hallucination-prone output. File isolation is the primary defense against this.

### WebSearch Dependency (Mode 2 — MANDATORY)

Mode 2 has a hard dependency on live web search. Before writing any outreach email, the skill **must** run a web search to find:

- Recent content topics and posting frequency
- Tone and communication style
- Audience demographics and engagement signals
- Existing affiliate or sponsorship partnerships

The outreach email **must** reference specific findings from this research step. Generic emails that skip research are not produced. If web search is unavailable, Mode 2 cannot function correctly.

---

## Reference Files

7 files are included in the `references/` directory. Each file is mapped to a specific mode or optional use.

| File | Mode | Usage |
|------|------|-------|
| `program-structure.md` | Mode 1 — Architect | Commission tiers, recurring vs one-time, sub-affiliate rules |
| `fraud-prevention.md` | Mode 1 — Architect | Self-referral blocks, coupon abuse policies, traffic quality thresholds |
| `platform-selection.md` | Mode 1 — Architect | Best-fit affiliate software by SaaS type and budget |
| `kol-koc-partnerships.md` | Mode 2 — Hunter | KOL evaluation criteria, partnership terms, negotiation anchors |
| `outreach-templates.md` | Mode 2 — Hunter | Cold email/DM frameworks, CTA patterns, tone matching guides |
| `compliance-legal.md` | Optional | FTC disclosure rules, GDPR affiliate data handling — loaded only if user explicitly asks |
| `case-studies.md` | Optional | Real-world affiliate program examples — loaded only if user explicitly asks |

`compliance-legal.md` and `case-studies.md` are intentionally excluded from the default loading sequence to keep the active context lean. They are available as deep-dive references on explicit user request.

---

## Setup & Prerequisites

### Mode 1 — The Architect

No external dependencies. Runs on local reference files only.

**Required inputs at session start:**
- SaaS pricing model (monthly / annual / usage-based)
- Estimated profit margin (%)
- SaaS type (B2B / B2C / PLG)

### Mode 2 — The Hunter

**Requires an active web search tool.**

- The `web-search-pro` skill (or the model's native web search capability) must be active and accessible.
- Without live search, Mode 2 will produce a generic, non-personalized email — which defeats its purpose entirely.

**Required input at session start:**
- Name or channel URL of the target KOL / Influencer

---

## Usage

Activate the skill and select a mode when prompted:

```
You: I need help with our affiliate program.

Skill: I am an Affiliate Marketing Expert. To assist you optimally, please choose a mode:
[1] The Architect: Design a commission structure and anti-fraud rules for your SaaS.
[2] The Hunter: Research a specific KOL/KOC and write a personalized outreach email.
```

Select `1` or `2`. The skill then asks for the required intake information before proceeding.

---

*Powered by OpenClaw / ZeroClaw*
