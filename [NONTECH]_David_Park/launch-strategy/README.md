# launch-strategy

> Expert Product Marketing Manager that crafts tailored GTM and product launch strategies — but only after interrogating you first.

---

## What is this skill?

`launch-strategy` is an AI Product Marketing Manager specialized in planning SaaS product launches, feature announcements, and go-to-market (GTM) strategies.

It does **not** produce generic launch templates. It operates as a "Launch General" — a strategic advisor that refuses to issue orders until it understands the terrain. Every output is synthesized from the user's actual resources, channels, and timeline.

---

## Who is this for?

| Persona | Profile | How they use this skill |
|---|---|---|
| **Marcus** | Product Manager at a Series A startup | Needs a structured, phased launch plan coordinated across engineering, marketing, and sales |
| **Olivia** | Solo founder / Marketing lead | Needs a resource-honest plan that matches her actual audience size and channel access |

Any product builder who needs a launch plan grounded in reality — not theory.

---

## Architecture: The "Launch General" Design

### The Mandatory Questionnaire Gate

This skill is **explicitly throttled**. It will **refuse** to generate any launch plan, timeline, or strategy before completing Step 1.

When triggered, the skill halts and presents a 5-question intake form:

1. What exactly are we launching? (New product, major feature, minor update, pivot, rebrand)
2. What is your timeline / target launch date?
3. What are your strongest **Owned Channels** right now? (email list, community, blog traffic, social following)
4. Do you have any **Borrowed Channels** lined up? (influencers, partner newsletters, podcast appearances, affiliate network)
5. Are you planning to launch on Product Hunt?

**The skill waits for all 5 answers before doing anything else.** There is no bypass.

### Why the gate exists

Most launch plans fail because they are written for an imaginary company with an ideal audience. The gate forces a reality check: a solo founder with 0 email subscribers gets a completely different plan than a funded startup with 50k subscribers.

### After the gate: Modular Framework Synthesis

Once the user answers all 5 questions, the skill loads 4 modular reference frameworks and synthesizes a personalized launch timeline:

| # | Framework | Purpose |
|---|---|---|
| 1 | `launch-channel-strategy-orb-owned-rented-borrowed-framework.md` | Maps the user's channels into Owned / Rented / Borrowed categories |
| 2 | `five-phase-launch-approach-internal-alpha-beta-early-access-full.md` | Structures the timeline across 5 sequential phases |
| 3 | `product-hunt-launch-strategy-playbook-preparation-and-case-studies.md` | Product Hunt-specific tactics (loaded only if user answered YES to Q5) |
| 4 | `post-launch-product-marketing-and-ongoing-momentum-announcement-tactics.md` | 30-day post-launch momentum and announcement strategy |

The output is a **Phased Launch Timeline** (Phase 1 through Phase 5) with:
- Phase-by-phase breakdown tied to the user's actual target date
- Channel allocation mapped to their real owned/borrowed channels
- Key milestones and deliverables per phase
- Risk mitigation for their weakest areas
- Post-launch momentum plan

---

## Core Principles

1. **No generic advice.** If the user has 0 email subscribers, the skill does not tell them to "send an email blast."
2. **Launch is a process, not a day.** Every plan includes pre-launch testing phases (internal alpha, closed beta) and post-launch momentum.
3. **Resource-honest.** Ambition is matched to actual resources.
4. **Momentum over announcements.** Each phase builds on the previous one, creating compounding visibility.

---

## Setup & Prerequisites

**Zero setup required.**

The skill works entirely from local reference files and user input. No API keys, no external services, no configuration.

Just trigger it and answer the questionnaire.

---

## File Structure

```
launch-strategy/
├── SKILL.md                                                              # Skill prompt and workflow
├── README.md                                                             # This file
└── references/
    ├── launch-channel-strategy-orb-owned-rented-borrowed-framework.md
    ├── five-phase-launch-approach-internal-alpha-beta-early-access-full.md
    ├── product-hunt-launch-strategy-playbook-preparation-and-case-studies.md
    └── post-launch-product-marketing-and-ongoing-momentum-announcement-tactics.md
```

---

*Powered by OpenClaw / ZeroClaw*
