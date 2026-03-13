# competitor-alternatives

A framework for generating deeply researched, SEO-optimized comparison and alternative pages — "You vs Competitor", "Best Alternatives", and "Product A vs Product B" formats.

---

## What is this skill?

`competitor-alternatives` turns a simple user request ("write a Notion vs Coda comparison") into a 1000+ word, conversion-optimized page backed by live competitor data. The Agent fetches real pricing tiers and review sentiment via WebSearch before writing, so the output reflects current market reality — not stale training data.

Supported page types:
- Singular Alternative — "[Competitor] Alternative"
- Plural Alternatives — "Best [Competitor] Alternatives"
- You vs Competitor — "[Your Product] vs [Competitor]"
- Competitor A vs Competitor B — "[Product A] vs [Product B]"

---

## Who is this for?

| Persona | Use Case |
|---|---|
| **Elena** — SEO Manager | Ranking comparison pages that capture high-intent "alternative" search traffic |
| **Marcus** — PM / E-commerce | Educating prospects on product differentiation at the bottom of the funnel |
| **Olivia** — Marketing Manager | Building trust-first comparison content that acknowledges competitor strengths |

---

## Architecture — Why it's split

The skill uses a **hybrid modular design** (Option B/C mix) to keep the Agent's context window lean:

```
competitor-alternatives/
├── SKILL.md                          # Core instructions + mandatory execution protocol
└── references/
    ├── page-formats.md               # 4 page format blueprints
    ├── section-templates.md          # TL;DR, Pricing Tables, Migration, Social Proof
    ├── content-architecture.md       # SEO structure, headers, word count targets
    └── index-pages.md                # Hub/index page patterns for multi-competitor sites
```

**Why not one big file?**

- `SKILL.md` stays under ~60 lines — only the protocol and core principles load on every invocation.
- `references/` guides are loaded **on demand** in Step 2 of the execution protocol. The Agent reads only the files relevant to the chosen page format.
- This prevents token bloat when the user only needs a simple "vs" page and doesn't require migration sections or index page logic.

---

## Workflow

```
User Request
     |
     v
[STEP 1] Agent runs WebSearch
         - Competitor current pricing tiers
         - G2 / Capterra / TrustRadius review sentiment
         - Reddit / forum complaints ("missing features")
     |
     v
[STEP 2] Agent reads references/page-formats.md
         - Identifies which of 4 formats applies
     |
     v
[STEP 2] Agent reads references/section-templates.md
         - Loads TL;DR box, Pricing Table, Migration section, Social Proof blocks
     |
     v
[STEP 3] Agent drafts the 1000+ word comparison page
         - Applies core principles: Honesty, Depth, Help-them-decide
         - Outputs structured markdown ready for CMS
```

---

## Setup & Prerequisites

### WebSearch — REQUIRED

> **CRITICAL:** This skill **requires** the `web-search-pro` (or equivalent WebSearch) tool to be enabled for the Agent.

The mandatory execution protocol starts with live WebSearch to fetch real competitor pricing and review data. Without it:
- The Agent cannot complete Step 1 of the protocol.
- Output will be based on potentially outdated training data.
- The skill's accuracy guarantees do not apply.

**To enable:** Attach the `web-search-pro` skill (or any WebSearch tool) to your Agent before invoking `competitor-alternatives`.

### Everything else — zero setup needed

No API keys. No config files. No environment variables. No external services beyond WebSearch.

Once WebSearch is attached, the skill works out of the box.

Optional: populate `competitor_data/` with YAML files containing pre-researched competitor facts to skip Step 1 for known competitors.

---

## Reference Files

| File | Purpose |
|---|---|
| `references/page-formats.md` | Detailed blueprints for all 4 page types |
| `references/section-templates.md` | Reusable section blocks (TL;DR, pricing tables, migration, social proof) |
| `references/content-architecture.md` | SEO heading structure, word count targets, internal linking patterns |
| `references/index-pages.md` | Hub page patterns when building a full competitor comparison site |

---

## Triggers

The skill activates on:
- "alternative page", "vs page", "competitor comparison"
- "[Product] vs [Product]", "[Product] alternative"
- Vietnamese: "trang so sanh", "doi thu canh tranh", "tinh nang khac biet", "giai phap thay the"

---

*Powered by OpenClaw / ZeroClaw*
