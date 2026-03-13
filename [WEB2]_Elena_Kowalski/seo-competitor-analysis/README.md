# SEO Competitor Analysis

A comprehensive SEO intelligence skill for competitor research, keyword discovery, content gap analysis, and technical audits — powered by the ReviewWeb.site API and Google Search Console.

---

## What is this skill?

**SEO Competitor Analysis** equips your agent with a full SEO research and auditing toolkit:

- **Keyword Research** — real traffic volume, keyword difficulty, CPC data via ReviewWeb.site API
- **Competitor Domain Analysis** — top keywords, estimated traffic, backlink profile comparison
- **Content Gap Discovery** — identify topics competitors rank for that you don't
- **Semantic SEO Mapping** — topic cluster coverage and entity-level analysis
- **Technical SEO Audits** — Core Web Vitals, sitemap generation, schema validation
- **Programmatic SEO (pSEO)** — template generation for large-scale page creation
- **Google Search Console Integration** — query performance, URL inspection, sitemap management via OAuth2

This skill does **not** do: social media analysis, paid ads intelligence, or real-time SERP scraping beyond what the ReviewWeb.site API provides.

---

## Who is this for?

| Role | Primary Use |
|------|-------------|
| **SEO Specialist** | Keyword research, competitor audits, ranking opportunity identification |
| **Content Marketer** | Content gap analysis, topic cluster planning, semantic coverage mapping |
| **Developer** | Technical SEO audits, Core Web Vitals measurement, schema generation |
| **Growth Marketer** | Domain comparison, backlink profiling, SERP overlap analysis |
| **Product Manager** | Market positioning research via organic search data |

---

## How it works

### 1. Keyword Research
Query the ReviewWeb.site API for keyword volume, difficulty, CPC, and related ideas. Cluster results by intent and topic relevance.

### 2. Competitor Domain Audit
Pull competitor traffic estimates, top-ranking keywords, and backlink profiles. Identify SERP overlap and ranking gaps between your domain and competitors.

### 3. Content Gap Analysis
Cross-reference competitor keyword sets against your site's coverage. Surfaces high-opportunity topics you're missing using the `content-gap-analysis-framework.md` methodology.

### 4. Core Web Vitals (CWV)
Measure LCP, CLS, FID/INP via PageSpeed Insights API. Supports single-URL or sitemap-batch audits with remediation recommendations.

### 5. Technical SEO
Generate XML sitemaps, validate JSON-LD schemas, check robots.txt, canonical strategy, and mobile SEO compliance against 2025 checklists.

### 6. Programmatic SEO
Generate pSEO page templates at scale using variable substitution and URL structure best practices.

---

## Scripts available

| Script | Purpose | Run |
|--------|---------|-----|
| `gsc-auth.cjs` | OAuth2 authentication for Google Search Console | `node scripts/gsc-auth.cjs --auth` |
| `gsc-auth.cjs` | Verify existing token | `node scripts/gsc-auth.cjs --verify` |
| `gsc-query.cjs` | Query GSC analytics, sitemaps, URL inspection | `node scripts/gsc-query.cjs --top-queries -s URL` |
| `analyze-keywords.cjs` | Keyword research and competitor domain analysis | `node scripts/analyze-keywords.cjs -k "keyword"` |
| `audit-core-web-vitals.cjs` | CWV audit (single URL or sitemap batch) | `node scripts/audit-core-web-vitals.cjs -u URL` |
| `generate-sitemap.cjs` | XML sitemap generation | `node scripts/generate-sitemap.cjs` |
| `generate-schema.cjs` | JSON-LD schema generation | `node scripts/generate-schema.cjs` |
| `validate-schema.cjs` | Validate JSON-LD markup | `node scripts/validate-schema.cjs` |
| `pseo-generator.cjs` | Programmatic SEO page generation | `node scripts/pseo-generator.cjs` |

---

## Setup

### 1. ReviewWeb.site API Key

Create a `.env` file in your project root:

```env
REVIEWWEB_API_KEY=your_api_key_here
```

Required for keyword research and competitor domain analysis scripts.

### 2. Google Search Console (OAuth2)

Place your Google OAuth2 credentials file at one of:
- **Project-level:** `./secrets/google_client_secret.json`
- **Global:** `~/secrets/google_client_secret.json`

Then authenticate:

```bash
node scripts/gsc-auth.cjs --auth
```

Follow the browser prompt to authorize access. The token is stored automatically for subsequent queries.

---

## Quick Examples

### Keyword research with competitor comparison

```
Research keywords for "headless CMS" and compare our domain cms-tool.com against contentful.com and sanity.io.
Show traffic estimates, keyword difficulty, and content gaps.
```

### Core Web Vitals batch audit

```bash
node scripts/audit-core-web-vitals.cjs -s https://example.com/sitemap.xml -f md -o reports/cwv-audit.md
```

### GSC top queries for a site

```bash
node scripts/gsc-query.cjs --top-queries -s https://example.com --limit 50
```

---

## Output Format

Reports are saved as markdown files with this structure:

```
SEO Report: [Domain / Topic]
├── Executive Summary
├── Keyword Analysis
│   ├── Volume & Difficulty Breakdown
│   ├── Intent Classification
│   └── Recommended Targets
├── Competitor Comparison
│   ├── Traffic Estimates
│   ├── Top Ranking Keywords
│   └── SERP Overlap
├── Content Gap Matrix
├── Technical Findings (CWV, schema, sitemap)
├── Implementation Recommendations
└── Unresolved Questions (if any)
```

**Report naming convention:**

| Report Type | Path |
|-------------|------|
| SEO Audits | `assets/reports/seo/{date}-{domain}-audit.md` |
| Keyword Research | `assets/reports/seo/{date}-{topic}-keywords.md` |
| Ranking Reports | `assets/reports/seo/{date}-{domain}-rankings.md` |
| CWV Reports | `assets/reports/seo/{date}-{domain}-cwv.md` |

---

Powered by **OpenClaw / ZeroClaw**.
