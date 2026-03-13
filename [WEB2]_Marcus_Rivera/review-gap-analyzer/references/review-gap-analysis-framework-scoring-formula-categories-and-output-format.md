# Review Gap Analysis Framework: Scoring Formula, Categories & Output Format

## Gap Scoring Formula

```
Gap Score = (frequency_pct × 0.6) + (severity_avg × 0.4)

  frequency_pct : % of reviews mentioning this theme (0–100)
  severity_avg  : 1–10 inferred from language intensity
```

### Severity Inference Guide

| Language signals | Severity range |
|-----------------|----------------|
| "annoying", "disappointed" | 3–5 |
| "terrible", "waste of money", "returned it" | 6–8 |
| "dangerous", "broke immediately", "scam" | 9–10 |

---

## Gap Categories

| # | Category | Description |
|---|----------|-------------|
| 1 | `core_functionality` | Product doesn't do what it claims |
| 2 | `quality_durability` | Breaks too soon, poor build |
| 3 | `value_mismatch` | Not worth the price |
| 4 | `ux_usability` | Confusing, hard to set up or use |
| 5 | `missing_features` | Users want X, product doesn't have it |
| 6 | `support_service` | Company doesn't help when things go wrong |

---

## Output Format Per Analysis

```markdown
## Gap Analysis: [Category/Product] on [Platform]
**Date:** YYYY-MM-DD | **Reviews analyzed:** N | **Competitors:** [list]

### Gap #1: [Theme name] — Score: X.X/10
**Frequency:** N reviews (X%)
**Category:** Core functionality / Quality / Value / UX / Missing feature / Support
**Evidence quotes:**
- "[quote from review]"
- "[quote from review]"
**Product Opportunity:** [what to build/improve]
**Messaging Angle:** [how to position against this weakness]

[repeat for top 5–7 gaps, sorted by score descending]

### Strategic Summary
**Universal gaps** (all competitors fail): [list]
**Unique gaps** (only competitor X fails): [list]
**Quick wins** (high frequency + easy to fix): [list]
**Messaging priority:** [top 2–3 angles to use in copy]
```

---

## Minimum Data Thresholds

| Mode | Threshold | Behavior |
|------|-----------|----------|
| WebSearch | No minimum | Qualitative only — note confidence level as LOW |
| Direct fetch | < 20 reviews | Warn user, proceed with LOW-confidence note |
| Direct fetch | 20–99 reviews | MEDIUM confidence |
| Direct fetch | ≥ 100 reviews | HIGH confidence |

Always prepend confidence level to output:
```
⚠️ Confidence: LOW — only 12 reviews found. Results are indicative, not statistically significant.
```

---

## Confidence Level Labels

```
HIGH   ≥ 100 reviews  → statistical patterns reliable
MEDIUM  20–99 reviews → trends visible, some noise
LOW    < 20 reviews   → qualitative only, interpret with caution
```
