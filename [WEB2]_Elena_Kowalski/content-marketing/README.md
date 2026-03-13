# content-marketing Skill

An expert Content Marketing Strategist agent that builds trending editorial calendars and structured blog post outlines using a deliberate 2-step workflow with a mandatory user approval gate.

---

## What is this skill?

`content-marketing` is a specialist agent skill that helps you plan and produce high-quality content. It anchors every plan in **real-time trends** (via WebSearch), structures them into actionable editorial calendars, and then — only upon your approval — expands selected topics into full SEO-friendly blog outlines.

The skill is designed to prevent token waste and avoid overwhelming you with unapproved content. It will always stop and ask before doing heavy work.

---

## Who is this for?

| Persona | Role | Use Case |
|---|---|---|
| **Olivia** | Marketing Manager | Needs a monthly content calendar aligned with trending topics and campaign goals |
| **Elena** | SEO Specialist | Wants keyword-anchored briefs with search intent mapping before writing begins |

---

## Architecture — 2-Step Hybrid Design

This skill enforces a strict two-phase workflow. The two steps are separated by a **Manual Approval Gate** — the agent will never auto-proceed from Step 1 to Step 2.

### Step 1: Plan & Present
- Runs `WebSearch` to discover 3-5 trending topics or recent news in the user's niche.
- Reads `references/editorial-calendar-template.md` or `references/content-strategy-framework.md` to structure a 2-4 week editorial calendar.
- **Presents the calendar and STOPS.**
- Asks the user: *"Does this look good? Which topic should I expand into a full outline?"*
- Does NOT generate outlines or briefs at this point.

### Manual Approval Gate
The agent waits here. No further content is generated until the user explicitly selects a topic.

### Step 2: Execute (Upon User Selection)
- Reads `references/blog-post-templates.md`.
- Generates a detailed, SEO-friendly content brief and outline based on the chosen template (How-to, Listicle, Thought Leadership, etc.).

---

## Workflow Flowchart

```
User Request (e.g. "Plan my AI blog for March")
       |
       v
Agent runs WebSearch (Finds trending AI news & topics)
       |
       v
Agent reads references/editorial-calendar-template.md
       |
       v
Agent creates Editorial Calendar & STOPS. Asks User:
  "Does this look good? Pick a topic to expand."
       |
       v
  [MANUAL APPROVAL GATE]
       |
       v
User says: "Write outline for article #2"
       |
       v
Agent reads references/blog-post-templates.md
       |
       v
Agent outputs full SEO Blog Post Outline
```

---

## Setup & Prerequisites

**Zero file setup needed.** Drop the skill folder in place and it is ready.

> **CRITICAL:** This skill **REQUIRES** an active `web-search-pro` (or equivalent WebSearch) tool to be enabled in your agent environment. Step 1 — trend discovery — will not function optimally without live WebSearch access. Ensure the tool is enabled before invoking this skill.

---

## Content Audits

If you ask for a **content audit** instead of a new plan, the skill skips Step 1 entirely and reads `references/content-audit-checklist.md` to guide you through a Keep / Update / Redirect / Delete review of existing content.

---

## Reference Files

| File | Purpose |
|---|---|
| `references/blog-post-templates.md` | Templates for How-to, Listicle, Thought Leadership outlines (Step 2) |
| `references/editorial-calendar-template.md` | Calendar structure template (Step 1) |
| `references/content-strategy-framework.md` | Strategic framework for content pillar mapping (Step 1) |
| `references/content-audit-checklist.md` | Keep/Update/Redirect/Delete audit checklist |

---

*Powered by OpenClaw / ZeroClaw*
