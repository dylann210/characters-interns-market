# Gap Analysis State JSON Schema & Compare Mode Delta Logic

## State File Location

```
skill_new/review-gap-analyzer/state/gap-analyses.json
```

---

## JSON Schema

```json
{
  "categories": {
    "{category-slug}": {
      "analyses": [
        {
          "id": "analysis-001",
          "date": "YYYY-MM-DD",
          "platform": "amazon | app_store | google_play | shopee | websearch",
          "competitors": ["Brand A", "Brand B"],
          "review_count": 200,
          "confidence": "HIGH | MEDIUM | LOW",
          "gaps": [
            {
              "theme": "Battery life misrepresented",
              "score": 8.4,
              "frequency_count": 47,
              "frequency_pct": 23.5,
              "category": "core_functionality | quality_durability | value_mismatch | ux_usability | missing_features | support_service",
              "evidence": ["quote1", "quote2"],
              "product_opportunity": "Clearly state actual battery life in specs",
              "messaging_angle": "Honest battery claims backed by lab tests"
            }
          ],
          "strategic_summary": {
            "universal_gaps": ["gap theme that all competitors share"],
            "unique_gaps": {
              "Brand A": ["gap only Brand A has"],
              "Brand B": ["gap only Brand B has"]
            },
            "quick_wins": ["high frequency + easy to fix"],
            "messaging_priority": ["top angle 1", "top angle 2"]
          }
        }
      ]
    }
  }
}
```

### Field Notes

| Field | Description |
|-------|-------------|
| `category-slug` | kebab-case product category, e.g. `wireless-earbuds-under-50` |
| `analyses[]` | ordered by date ascending — `[0]` = oldest, `[-1]` = latest |
| `confidence` | derived from review_count (see framework doc) |
| `gaps[].score` | computed via scoring formula: `(freq_pct × 0.6) + (severity_avg × 0.4)` |

---

## COMPARE Mode Logic

Triggered when ≥ 2 analyses exist for the same category-slug.

```
Load analyses[0]  → baseline (earliest)
Load analyses[-1] → latest

For each gap in latest:
  Search for matching theme in baseline (fuzzy match on theme string)

  Match NOT found      → flag as "newly emerged"
  Match found:
    score_delta = latest.score - baseline.score
    score_delta > +1.0  → flag as "worsened"
    score_delta < -1.0  → flag as "improving"
    else                → flag as "stable"

For each gap in baseline NOT in latest:
  → flag as "resolved by market"
```

### Compare Output Format

```markdown
## Gap Trend Report: [Category] — [baseline date] → [latest date]

| Gap Theme | Baseline Score | Latest Score | Delta | Status |
|-----------|---------------|--------------|-------|--------|
| Battery life misrepresented | 7.2 | 8.4 | +1.2 | 🔺 Worsened |
| No carry case included | 5.1 | 5.0 | -0.1 | ➡ Stable |
| Pairing drops on Android | 6.8 | — | — | ✅ Resolved |
| Mic quality poor on calls | — | 4.3 | new | 🆕 Newly emerged |

### Key Takeaways
- **Growing problems:** [list worsened gaps]
- **Market resolved:** [list resolved gaps — competitors may have fixed these]
- **New threats:** [list newly emerged gaps]
- **Opportunity unchanged:** [list stable high-score gaps = persistent market need]
```

---

## State Management Rules

- Append new analysis to `analyses[]` — never overwrite existing entries
- Max stored analyses per category: 10 (drop oldest if exceeded)
- Write state after every successful analysis run
- If state file missing: create fresh `{ "categories": {} }` on first write
