# Example: Generating a Full Blog Post Outline After Calendar Approval (Step 2)

This example demonstrates **Step 2** of the content-marketing agentic flow:
User selects a topic from the approved calendar → Agent loads blog post template → Agent outputs a full SEO Content Brief & Outline.

This example picks up directly after `example-step1-editorial-calendar-websearch-trends-approval-gate-ai-writing-tool.md`.

---

## User Prompt (Approval + Selection)

```
The calendar looks great. Let's start with Week 2: "How AI is Changing Technical SEO in 2026".
Write the full blog post outline for this.
```

---

## Agent Thought Process

```
[STEP 2 DETECTED] User has approved the calendar and selected a specific article.
Topic: "How AI is Changing Technical SEO in 2026"

No WebSearch needed — topic is already validated from Step 1 trend research.

Actions to take:
  1. ReadFile: references/blog-post-templates.md — load outline structure.
  2. Apply "Ultimate Guide" template (best fit for an authoritative SEO topic).
  3. Output full SEO Content Brief + structured H2/H3 outline with CTA.
```

### Agent reads reference file

```
Tool: ReadFile
Path: references/blog-post-templates.md
```

Template loaded. Selecting **Ultimate Guide** format — best suited for a comprehensive, high-authority SEO topic targeting decision-makers.

---

## Agent Output

### SEO Content Brief

| Field | Value |
|-------|-------|
| **Working Title** | How AI is Changing Technical SEO in 2026 |
| **Target Keyword** | AI technical SEO 2026 |
| **Secondary Keywords** | AI content detection SEO, AI SEO tools 2026, Google helpful content AI |
| **Search Intent** | Informational / Decision-stage (SEO managers evaluating AI tools) |
| **Target Audience** | Content managers, SEO leads, digital marketing directors |
| **Target Word Count** | 2,200 – 2,800 words |
| **Content Type** | Ultimate Guide |
| **CTA Goal** | Free trial signup — AI Writing tool |
| **Publish Date** | Mon Apr 14, 2026 |
| **Author/Owner** | TBD |
| **Status** | Draft |

---

### Full Blog Post Outline

---

**Title:** How AI is Changing Technical SEO in 2026 (And What It Means for Your Content Strategy)

**Meta Description (draft):** Google's 2026 updates are rewriting the rules of technical SEO. Here's how AI is reshaping crawlability, content signals, and ranking — and how to stay ahead.

---

#### Introduction (~200 words)
- Hook: "In March 2026, Google's Helpful Content update quietly penalized thousands of AI-heavy sites. Here's what changed — and what smart teams are doing differently."
- State the problem: AI content is everywhere, but not all of it ranks.
- Preview: 5 ways AI is reshaping technical SEO + actionable steps for each.

---

#### H2: What Google's 2026 Helpful Content Update Actually Changed
- H3: The shift from "AI-generated" to "AI-assisted" content signals
- H3: How Google detects thin AI copy vs. high-value AI-enhanced content
- H3: What the March 2026 rollout penalized (and what it rewarded)

---

#### H2: 5 Ways AI is Reshaping Technical SEO Right Now

##### H3: 1. Content Freshness and Real-Time Indexing
- AI tools that auto-update evergreen posts are gaining crawl priority
- Practical tip: use AI to trigger freshness signals without full rewrites

##### H3: 2. Structured Data and Schema Automation
- AI is generating schema markup at scale — reducing manual errors
- Practical tip: validate AI-generated schema with Google's Rich Results Test

##### H3: 3. Internal Linking Intelligence
- AI tools now map semantic relationships between posts automatically
- Practical tip: audit internal links quarterly using AI-suggested anchor text

##### H3: 4. Core Web Vitals and AI-Generated Code
- AI-written page components can introduce LCP/CLS regressions if unreviewed
- Practical tip: run Lighthouse audits on every AI-generated landing page

##### H3: 5. AI Content Detection and E-E-A-T Signals
- Google's quality raters flag pages lacking first-hand expertise signals
- Practical tip: add expert quotes, original data, and author bios to AI drafts

---

#### H2: What This Means for Your Content Team
- The new workflow: AI drafts → human expert review → SEO polish
- Teams using AI Writing tools that preserve E-E-A-T signals are outperforming pure-AI and pure-human competitors
- Brief case study placeholder: "[Company] increased organic traffic 38% in Q1 2026 by…"

---

#### H2: How to Audit Your Current Content for 2026 SEO Readiness
- Step 1: Identify pages with thin AI signals (low E-E-A-T, no original data)
- Step 2: Prioritize by traffic loss since March 2026 update
- Step 3: Use an AI writing tool to enhance — not replace — human expertise

---

#### H2: FAQ
- Does using AI writing tools hurt SEO?
- How does Google detect AI-generated content in 2026?
- What's the difference between AI-assisted and AI-generated content for SEO?

---

#### Conclusion (~150 words)
- Recap: AI is not the enemy of SEO — unreviewed, low-E-E-A-T AI content is.
- Teams that use AI as a force multiplier for human expertise will win.
- CTA: "See how [AI Writing Tool] helps you create content that ranks — start your free trial."

---

#### CTA Block
> **Ready to create SEO-optimized content that Google rewards?**
> [Start Free Trial] — No credit card required.

---

*[Agent has completed Step 2. Outline is ready for writer handoff or further development into a full draft.]*
