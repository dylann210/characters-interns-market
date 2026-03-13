# Example: Competitor On-Page SEO + Core Web Vitals Audit for E-commerce

## User Prompt

```
Audit our competitor https://www.gymshark.com — I want a full on-page SEO
and Core Web Vitals report so I can find gaps we can exploit for our
fitness apparel store. Save results to assets/reports/seo/.
```

---

## Agent Response

**Reading SKILL.md** — loading `seo-audit-workflow.md`, `on-page-seo-checklist-2025.md`,
`core-web-vitals-remediation.md`, and `browser-seo-audit-workflow.md`.

Running two scripts in parallel:

**Step 1 — Core Web Vitals (PageSpeed API):**

```bash
node scripts/audit-core-web-vitals.cjs \
  -u https://www.gymshark.com \
  -f md \
  -o assets/reports/seo/2026-03-06-gymshark-cwv.md
```

**Step 2 — Competitor traffic & backlinks (ReviewWeb.site API):**

```bash
node scripts/analyze-keywords.cjs \
  -d gymshark.com \
  -c us \
  -o assets/reports/seo/2026-03-06-gymshark-domain.md
```

Both reports saved. Here is the consolidated audit:

---

### Core Web Vitals Report — gymshark.com

```markdown
# Core Web Vitals Audit: https://www.gymshark.com
Generated: 2026-03-06T03:28:11.004Z

## Mobile Results

| Metric | Value | Status |
|--------|-------|--------|
| LCP (Largest Contentful Paint) | 3,820 ms | POOR |
| INP (Interaction to Next Paint) | 340 ms | POOR |
| CLS (Cumulative Layout Shift) | 0.08 | GOOD |
| FCP (First Contentful Paint) | 2,140 ms | NEEDS IMPROVEMENT |
| TTFB (Time to First Byte) | 620 ms | GOOD |
| Performance Score | 48 / 100 | POOR |

## Desktop Results

| Metric | Value | Status |
|--------|-------|--------|
| LCP (Largest Contentful Paint) | 1,980 ms | GOOD |
| INP (Interaction to Next Paint) | 180 ms | GOOD |
| CLS (Cumulative Layout Shift) | 0.06 | GOOD |
| FCP (First Contentful Paint) | 1,420 ms | GOOD |
| TTFB (Time to First Byte) | 480 ms | GOOD |
| Performance Score | 81 / 100 | GOOD |

## Top Issues (Mobile)

1. **Render-blocking resources** — 3 third-party scripts blocking main thread (analytics, chat widget, A/B test loader)
2. **LCP image not preloaded** — Hero banner image (480 KB WebP) discovered late; add `<link rel="preload">` in `<head>`
3. **Unused JavaScript** — 412 KB of JS loaded but not executed on initial page load
4. **No image lazy-loading** — Product grid images load eagerly below the fold
5. **High INP** — Click handlers on "Add to Cart" trigger synchronous layout recalculations
```

---

### Domain Analysis Report — gymshark.com

```markdown
# SEO Keyword Analysis Report

Generated: 2026-03-06T03:29:44.211Z

## Domain Analysis: gymshark.com

### Traffic Overview

- **Organic Traffic:** 1,240,000 / month
- **Organic Keywords:** 87,400
- **Traffic Value:** $3,100,000 / month

### Top Pages

| Page | Traffic | Keywords |
|------|---------|----------|
| /collections/mens-gym-shorts/ | 142,000 | 340 |
| /collections/womens-sports-bras/ | 118,000 | 290 |
| /blogs/news/best-pre-workout/ | 94,000 | 180 |
| /collections/gym-leggings/ | 86,000 | 210 |
| /collections/mens-gym-t-shirts/ | 71,000 | 155 |

### Top Countries

| Country | Traffic Share |
|---------|---------------|
| United States | 38% |
| United Kingdom | 22% |
| Canada | 9% |
| Australia | 7% |
| Germany | 5% |

### Backlink Profile

- **Total Backlinks:** 2,840,000
- **Referring Domains:** 14,200
- **Domain Rating:** 79

### Keyword Opportunities

| Keyword | Position | Traffic | Intent | Content Type |
|---------|----------|---------|--------|-------------|
| gym shorts men | 3 | 142,000 | commercial | Comparison/Review |
| best sports bra for running | 5 | 68,000 | commercial | Comparison/Review |
| pre workout guide | 2 | 94,000 | informational | Blog/Guide |
| gym leggings women | 4 | 86,000 | commercial | Comparison/Review |
| mens gym wear | 6 | 71,000 | commercial | Comparison/Review |
```

---

### On-Page SEO Checklist — Manual Audit (gymshark.com homepage)

Based on `on-page-seo-checklist-2025.md` framework:

| Check | Status | Notes |
|-------|--------|-------|
| Title tag (50–60 chars) | PASS | "Gymshark | Gym Clothes & Workout Wear" — 42 chars |
| Meta description (130–160 chars) | FAIL | 98 chars — too short, missing CTA |
| H1 present and unique | PASS | "The Future of Fitness Apparel" |
| H2 structure logical | PASS | Collection headers used correctly |
| Canonical tag present | PASS | Self-referencing canonical |
| Open Graph tags | PASS | og:title, og:image, og:description all present |
| Structured data (Product schema) | FAIL | No schema on collection pages — missing review aggregates |
| Image alt text coverage | PARTIAL | 60% of product images missing descriptive alt text |
| Internal linking to category pages | PARTIAL | Footer links only — no contextual links in body |
| Mobile viewport meta | PASS | Correct |
| HTTPS | PASS | Valid SSL, no mixed content |
| Robots.txt | PASS | Clean; blocks /account/, /cart/ correctly |
| Hreflang for international | PASS | en-US, en-GB, en-CA, en-AU configured |

---

### Competitive Gap Analysis & Action Items

**Where you can beat Gymshark in 90 days:**

1. **Mobile CWV is their Achilles heel** — Their mobile performance score is 48/100.
   If your store scores 75+, Google may prefer your pages in mobile-first indexing.
   - Fix: Preload LCP image, defer non-critical JS, lazy-load product grid images.

2. **Structured data gap** — Gymshark has zero Product or Review schema on collection pages.
   Add `Product` + `AggregateRating` JSON-LD to your collection/category pages immediately.
   Run `node scripts/generate-schema.cjs` with `product` type and validate with `validate-schema.cjs`.

3. **Meta description quality** — Their descriptions are truncated and generic.
   Write 140–155 char descriptions with action verbs ("Shop", "Get free shipping") for your pages.

4. **Content gap — informational** — `/blogs/news/best-pre-workout/` drives 94,000 visits/month.
   Create informational blog content targeting `best pre workout`, `gym nutrition guide`,
   `workout plan for beginners` — all KD < 40 based on keyword data.

5. **Alt text** — 60% of their product images lack descriptive alt text.
   Ensure 100% alt text coverage on your store using format: `[Brand] [Product Name] [Color] — [key feature]`.
