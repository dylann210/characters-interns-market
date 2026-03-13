# Web Search Pro

A systematic deep research and intelligence-gathering skill for OpenClaw / ZeroClaw agents. Turns vague research questions into structured, source-verified reports with actionable recommendations.

---

## What is this skill?

**Web Search Pro** is a 4-phase research methodology that equips your agent with:

- **Scope Definition** — clarify research boundaries, key terms, recency requirements, and evaluation criteria before searching
- **Multi-source Search** — parallel web searches with precise keyword strategy, prioritizing official docs, authoritative blogs, and GitHub repos
- **Cross-reference Analysis** — verify findings across independent sources, identify consensus vs. debate, assess technology maturity and security implications
- **Structured Reporting** — generate comprehensive markdown reports with executive summary, comparative analysis, implementation recommendations, and full source attribution

The skill enforces a maximum of 5 search queries per research task, forcing the agent to think carefully about search strategy rather than brute-forcing with dozens of shallow queries.

---

## Who is this for?

| Role | Primary Use |
|------|-------------|
| **Researchers** | Deep-dive into technical topics with verified, cross-referenced findings |
| **Developers** | Evaluate tech stacks, libraries, and architectural patterns before committing |
| **Marketers** | Analyze competitor strategies, market trends, and audience insights |
| **SEO Specialists** | Research keyword landscapes, content gaps, and ranking opportunities |
| **Analysts** | Gather intelligence on market conditions, pricing, and industry shifts |

---

## How it works — 4 Phases

### Phase 1: Scope

The agent defines the research boundaries before any search begins:

- Identifies key terms and concepts to investigate
- Determines how current the information must be
- Establishes source evaluation criteria
- Sets depth boundaries to prevent scope creep

### Phase 2: Search

Systematic multi-source information gathering:

- Crafts precise search queries with relevant keywords (e.g., "best practices", "2024", "security")
- Searches official documentation, GitHub repositories, authoritative blogs
- Analyzes README files, changelogs, and release notes
- Prioritizes recognized authorities (official docs, major tech companies, respected developers)

### Phase 3: Analyze

Cross-reference validation and synthesis:

- Verifies information across multiple independent sources
- Checks publication dates to ensure currency
- Identifies common patterns, best practices, pros/cons
- Assesses maturity, stability, security implications, and performance characteristics

### Phase 4: Report

Generates a structured markdown report:

- Executive Summary
- Research Methodology (sources consulted, date range, search terms)
- Key Findings (technology overview, current state, best practices, security, performance)
- Comparative Analysis
- Implementation Recommendations (quick start, code examples, common pitfalls)
- Resources & References (official docs, tutorials, community resources)

---

## Quick Examples

### Research a tech stack

```
Research the best authentication library for a Next.js 15 app.
Compare Better Auth, NextAuth v5, and Clerk.
Focus on: developer experience, pricing, self-hosting options, and security track record.
```

### Analyze competitors

```
Research the top 5 competitors to Notion in the project management space.
Compare their pricing models, key differentiators, and recent feature launches.
Include community sentiment from Reddit and Hacker News.
```

### Evaluate library security

```
Research the security track record of the `jsonwebtoken` npm package.
Check for recent CVEs, known vulnerabilities, and recommended alternatives.
Include migration paths if alternatives are safer.
```

---

## Output Format

Every research task produces a markdown report with this structure:

```
Research Report: [Topic]
├── Executive Summary
├── Research Methodology
├── Key Findings
│   ├── Technology Overview
│   ├── Current State & Trends
│   ├── Best Practices
│   ├── Security Considerations
│   └── Performance Insights
├── Comparative Analysis
├── Implementation Recommendations
│   ├── Quick Start Guide
│   ├── Code Examples
│   └── Common Pitfalls
├── Resources & References
└── Unresolved Questions (if any)
```

Reports prioritize **accuracy** (cross-verified), **currency** (last 12 months), **actionability** (practical recommendations), and **attribution** (all sources cited with links).

---

## Quality Standards

- Information verified across multiple independent sources
- Prioritizes materials from the last 12 months
- Covers all aspects requested — no partial answers
- Provides practical, implementable recommendations
- Defines technical terms and provides examples
- Always cites sources with links for verification

---

## Tips

- **Be specific about recency** — add "2024" or "latest" to get current results instead of outdated guides.
- **Set evaluation criteria upfront** — tell the agent what matters most (security? performance? DX?) so it weighs findings accordingly.
- **Request comparative analysis** — the skill shines when comparing 2-4 options side by side.
- **Ask for code examples** — the report can include working snippets for quick start.
- For security-sensitive research, ask the agent to check for recent CVEs and security advisories explicitly.

---

Powered by **OpenClaw / ZeroClaw**.
