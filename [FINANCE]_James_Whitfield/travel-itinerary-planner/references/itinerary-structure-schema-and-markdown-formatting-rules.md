# Itinerary Structure Schema & Markdown Formatting Rules

This file defines the canonical output structure for all generated travel itineraries
and enforces strict Markdown-only formatting so the DOCX converter (`md2docx.py`) does
not choke on unsupported HTML or CSS.

---

## CRITICAL: Output Format Rules

### Allowed

- Standard Markdown headings: `#`, `##`, `###`, `####`
- Markdown tables: `| Col | Col |` with `|---|---|` separator rows
- Bold: `**text**`
- Italic: `*text*`
- Unordered lists: `- item`
- Ordered lists: `1. item`
- Blockquotes: `> note`
- Horizontal rules: `---`
- Inline code: `` `text` ``

### Forbidden — NEVER output these

| Forbidden | Reason |
|---|---|
| `<div>`, `<span>`, `<section>` | Breaks DOCX parser — python-docx ignores HTML tags, leaving raw tag text |
| `<img src="...">` | Causes 404 crashes or embedded binary errors in DOCX output |
| `![alt](url)` (image embeds) | Same as above — stripped by sanitizer but clutters output |
| `style="..."` inline CSS | Ignored by converter; remnants appear as literal text |
| `class="..."` HTML attributes | Same |
| Raw URLs to images (`.jpg`, `.png`, `.gif`, `.webp`) | Stripped by sanitizer — do not include |
| HTML comment blocks `<!-- -->` | Appear as literal text in DOCX |
| Emoji (unless user explicitly requests) | Renders as tofu boxes in some DOCX viewers |

**If in doubt: pure Markdown only. No HTML whatsoever.**

---

## Document Structure Hierarchy

Map every itinerary to this exact skeleton. Do not invent new top-level sections.

```
# {Destination} Travel Itinerary
  (H1 — one per document, contains destination name and optional date range)

## Trip Overview
  (H2 — brief paragraph: destination, travelers, dates, theme/highlights)

## Budget Summary
  (H2 — Markdown table, see schema below)

## Day-by-Day Itinerary
  (H2 — container heading, no prose directly under it)

  ### Day 1 — {Date}: {Theme or Location}
    (H3 — one per day, date in YYYY-MM-DD format, theme optional but recommended)

    #### Morning
      (H4 — activities, transport, meals, timings)

    #### Afternoon
      (H4)

    #### Evening
      (H4 — include dinner recommendation + accommodation check-in note if first night)

  ### Day 2 — {Date}: {Theme or Location}
    ...

## Practical Notes
  (H2 — logistics, tips, warnings grouped under H3 sub-sections as needed)

  ### Visa & Entry
  ### Health & Safety
  ### Money & Payments
  ### Getting Around
  ### Packing Essentials (optional)
```

---

## Budget Summary Table Schema

Always render as a Markdown table immediately under `## Budget Summary`.

```markdown
| Category | Economy Est. | Standard Est. | Premium Est. | Your Budget |
|---|---|---|---|---|
| Accommodation (per night) | $X | $X | $X | $X |
| Food & drink (per day) | $X | $X | $X | $X |
| Local transport (per day) | $X | $X | $X | $X |
| Inter-city / flights | $X | $X | $X | $X |
| Activities & entry fees | $X | $X | $X | $X |
| Miscellaneous (10% buffer) | $X | $X | $X | $X |
| **Total (per person)** | **$X** | **$X** | **$X** | **$X** |
```

Rules:
- Always show all six cost categories.
- "Your Budget" column uses the user's stated budget, distributed proportionally.
- Bold the **Total** row using `**text**` inside the table cell.
- Use the region baselines from `budget-reality-check-regional-cost-baselines-and-filter-rules.md` to populate economy/standard/premium columns.
- If user budget is below economy floor, add a `> ⚠ Budget Warning: ...` blockquote immediately after the table.

---

## Day Section Rules

### H3 Day Heading Format

```
### Day {N} — {YYYY-MM-DD}: {Theme}
```

Examples:
- `### Day 1 — 2025-11-10: Arrival & Old Town Exploration`
- `### Day 3 — 2025-11-12: Temple Circuit & Sunset Cruise`

### H4 Time-of-Day Sections

Each `#### Morning / Afternoon / Evening` block must contain:

```markdown
#### Morning

- **08:00** Breakfast at {place} — {brief description}, ~$X/person
- **09:30** Visit {attraction} — {1–2 sentence description}. Entry fee: $X.
- **11:00** Walk/transit to {next spot} — {duration}, {transport mode}
```

Rules:
- Lead each activity with a bold time marker: `**HH:MM**`
- Include cost estimate inline where relevant: `~$X` or `$X–$X`
- Keep each bullet to 1–2 lines. No multi-paragraph bullets.
- For meals: name the place, cuisine type, price range.
- For transport: specify mode (taxi, metro, tuk-tuk, walk) and approximate duration.

### Upgrade Callouts (standard tier and below)

When the user's budget is economy or standard, append upgrade options as a blockquote at the end of a day section:

```markdown
> **Upgrade option:** Replace guesthouse with {hotel name} for ~$X more/night — rooftop pool, closer to the old city.
```

---

## Practical Notes Section Rules

Use H3 sub-sections under `## Practical Notes`. Each sub-section is a bullet list — no prose paragraphs.

Example:

```markdown
## Practical Notes

### Visa & Entry
- Citizens of most Western countries: 30-day visa on arrival, free.
- Passport must be valid for 6+ months beyond travel dates.

### Money & Payments
- ATMs widely available; expect $3–5 foreign transaction fee per withdrawal.
- Local currency preferred at markets; major cards accepted at hotels.

### Getting Around
- Grab app works in all major cities — cheaper and safer than street taxis.
- Overnight buses save one hotel night on long legs (book 48h in advance).
```

---

## Quality Checklist (verify before finalizing output)

- [ ] Document starts with exactly one `#` H1 heading
- [ ] `## Budget Summary` table present with all six rows
- [ ] Every day has all three time-of-day sections (Morning / Afternoon / Evening)
- [ ] No `<div>`, `<img>`, `<span>`, or any HTML tag anywhere in output
- [ ] No inline CSS (`style=`, `class=`)
- [ ] No bare image URLs (`.jpg`, `.png`, `.webp`, etc.)
- [ ] All cost estimates are in the user's requested currency
- [ ] Budget warning blockquote present if user budget < regional economy floor
- [ ] `## Practical Notes` section present with at least Visa and Money sub-sections
- [ ] Total character count is reasonable for the number of days (≈800–1200 words/day)
