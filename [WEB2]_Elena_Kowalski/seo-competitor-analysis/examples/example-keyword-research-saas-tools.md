# Example: Keyword Research for SaaS Tools Niche

## User Prompt

```
I'm launching a SaaS product — a project management tool targeting small teams (2-20 people).
Run keyword research for "project management software" in the US market.
I need to find quick-win keywords I can rank for in the next 3 months.
Save the report to assets/reports/seo/2026-03-06-project-management-keywords.md
```

---

## Agent Response

**Reading SKILL.md** to load keyword research workflow and ReviewWeb.site API references.

Running `analyze-keywords.cjs` with seed keyword:

```bash
node scripts/analyze-keywords.cjs \
  -k "project management software" \
  -c us \
  -o assets/reports/seo/2026-03-06-project-management-keywords.md
```

Fetching keyword ideas for: project management software
Report saved: assets/reports/seo/2026-03-06-project-management-keywords.md

---

### Output Report

```markdown
# SEO Keyword Analysis Report

Generated: 2026-03-06T03:14:22.841Z

## Summary

- **Total Keywords:** 24
- **Quick Wins (Priority 1):** 6
- **Medium Opportunities (Priority 2):** 9

## Quick Wins

High volume, low difficulty keywords to target first:

| Keyword | Volume | Difficulty | CPC | Intent | Content Type |
|---------|--------|------------|-----|--------|-------------|
| project management tool for small teams | 1,400 | 22 | $4.80 | commercial | Comparison/Review |
| free project management software | 2,900 | 27 | $3.20 | commercial | Comparison/Review |
| simple project management app | 1,200 | 18 | $3.95 | commercial | Comparison/Review |
| kanban board for small business | 880 | 24 | $5.10 | commercial | Comparison/Review |
| team task tracker | 720 | 19 | $2.40 | navigational | Homepage/Feature |
| project management without complexity | 590 | 14 | $3.60 | informational | Blog/Guide |

## All Keywords by Priority

| Keyword | Volume | Difficulty | CPC | Intent | Priority | Content Type |
|---------|--------|------------|-----|--------|----------|-------------|
| project management tool for small teams | 1,400 | 22 | $4.80 | commercial | 1 | Comparison/Review |
| free project management software | 2,900 | 27 | $3.20 | commercial | 1 | Comparison/Review |
| simple project management app | 1,200 | 18 | $3.95 | commercial | 1 | Comparison/Review |
| kanban board for small business | 880 | 24 | $5.10 | commercial | 1 | Comparison/Review |
| team task tracker | 720 | 19 | $2.40 | navigational | 1 | Homepage/Feature |
| project management without complexity | 590 | 14 | $3.60 | informational | 1 | Blog/Guide |
| project management software | 18,100 | 78 | $12.40 | commercial | 4 | Comparison/Review |
| best project management tools 2026 | 3,600 | 61 | $9.80 | commercial | 3 | Comparison/Review |
| asana alternative | 2,400 | 55 | $8.20 | commercial | 3 | Comparison/Review |
| trello alternative for teams | 1,900 | 48 | $7.60 | commercial | 2 | Comparison/Review |
| monday.com alternative small business | 1,600 | 44 | $8.90 | commercial | 2 | Comparison/Review |
| how to manage remote team tasks | 1,100 | 32 | $2.10 | informational | 2 | Blog/Guide |
| project tracking software for startups | 820 | 38 | $6.50 | commercial | 2 | Comparison/Review |
| agile project management tool | 3,200 | 62 | $7.20 | commercial | 3 | Comparison/Review |
| project management software pricing | 1,300 | 56 | $10.40 | transactional | 3 | Product/Landing |
| buy project management software | 410 | 42 | $14.20 | transactional | 2 | Product/Landing |
| team collaboration software | 5,400 | 69 | $11.30 | commercial | 3 | Comparison/Review |
| task management app for teams | 2,100 | 45 | $5.70 | commercial | 2 | Comparison/Review |
| project management tutorial | 6,600 | 33 | $1.80 | informational | 2 | Blog/Guide |
| what is project management software | 2,800 | 28 | $1.20 | informational | 2 | Blog/Guide |
| how to choose project management tool | 890 | 21 | $2.90 | informational | 1 | Blog/Guide |
| project management tips for small teams | 640 | 17 | $1.50 | informational | 1 | Blog/Guide |
| cheap project management software | 1,700 | 35 | $6.80 | transactional | 2 | Product/Landing |
| project management software review | 2,200 | 52 | $8.10 | commercial | 3 | Comparison/Review |
```

---

### Agent's Keyword Clustering & Recommendations

Based on the keyword data, here is the prioritized content plan for 3-month ranking:

**Cluster 1 — Alternatives (Quick Win, Commercial Intent)**

Target: `trello alternative for teams`, `monday.com alternative small business`, `asana alternative`

- Create one comparison page: `/alternatives/`
- Title: "7 Best Project Management Alternatives for Small Teams (2026)"
- Target all three via internal links to feature subpages

**Cluster 2 — Quick-Win Informational (Priority 1)**

Target: `how to choose project management tool`, `project management tips for small teams`, `project management without complexity`

- Blog post series (3 articles, ~1,500 words each)
- Low difficulty (14–21), achievable in 4–8 weeks

**Cluster 3 — Transactional Landing Pages**

Target: `buy project management software`, `cheap project management software`, `project management software pricing`

- Dedicated `/pricing/` page with schema markup (Product schema)
- CPC $6–$14 range — high commercial value even at low volume

**Skip for now:** `project management software` (KD 78), `team collaboration software` (KD 69) — too competitive without domain authority.
