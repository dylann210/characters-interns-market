---
name: travel-itinerary-planner
description: Generate budget-validated, DOCX-ready travel itineraries in pure Markdown. Enforces visa/weather/budget gates before any itinerary generation. Use when users ask for trip planning, vacation scheduling, or route design.
---

# Travel Itinerary Planner

Plan complete travel itineraries with mandatory budget and logistics validation.
Output is strict Markdown compatible with `scripts/md2docx.py`.

---

## Phase 1 — Intake

Collect these variables from the user. Ask for missing required fields before proceeding.

### Required

| Variable | Format | Example |
|---|---|---|
| Destination | City, Country | Kyoto, Japan |
| Start date | YYYY-MM-DD | 2026-04-03 |
| End date | YYYY-MM-DD | 2026-04-08 |
| Budget | Total USD per person | $500 |
| Travelers | Integer | 2 |

### Optional (ask once, accept defaults)

| Variable | Options | Default |
|---|---|---|
| Origin city | Free text | — |
| Budget tier | economy / standard / premium | standard |
| Pace | relaxed / balanced / intense | balanced |
| Interests | Comma-separated | food, culture |
| Constraints | Free text (mobility, dietary, etc.) | — |
| Currency | ISO code | USD |

Convert relative dates ("next Friday") to absolute YYYY-MM-DD before continuing.

---

## Phase 2 — The Gatekeeper

**This phase is MANDATORY. You MUST NOT skip any check. You MUST NOT generate an itinerary until every gate passes.**

### Gate A — Visa & Entry Policy

Verify for the traveler's nationality + destination:

1. **Visa or visa-waiver requirement** — type, cost, processing time.
2. **Passport validity** — minimum months beyond travel dates.
3. **Current border-entry advisories** — restrictions, quarantine, banned items.

If visa is required and processing time exceeds days until departure, **STOP** and warn the user.

### Gate B — Weather & Seasonality

Verify for the destination + travel dates:

1. **Typical temperature range and precipitation** for those dates.
2. **Extreme weather advisories** — typhoon season, monsoon, heatwave, snow closures.
3. **Seasonal closures** — mountain passes, island ferries, outdoor attractions.

If severe weather risk is detected, warn the user and suggest date shifts or alternatives.

### Gate C — Transport & Availability

Verify:

1. **Flight/train/ferry timetables** on the travel dates — confirm routes exist.
2. **First/last departure times** for key legs.
3. **Major local events** (festivals, holidays, conferences) that spike prices or crowd levels.
4. **Attraction opening hours** — confirm they are open on travel dates; flag closures or renovation.

If a critical transport route does not operate on those dates, **STOP** and inform the user.

### Gate D — Budget Reality Check

**Reference:** `references/budget-reality-check-regional-cost-baselines-and-filter-rules.md`

Calculate:

```
trip_days = (end_date - start_date) + 1
daily_budget = total_budget / trip_days
region_floor = economy floor from the regional baselines table
```

Apply the filter rules:

| Condition | Action |
|---|---|
| `daily_budget < region_floor` | **HARD STOP.** Do NOT generate an itinerary. Proceed to Phase 3 (Budget Failure). |
| `region_floor <= daily_budget < standard` | Generate economy-tier itinerary. Add one upgrade callout per day. |
| `standard <= daily_budget < premium` | Generate standard itinerary. Note premium upgrades where meaningful. |
| `daily_budget >= premium` | Generate premium itinerary with luxury options primary. |

For multi-region trips, use the highest regional floor among all destinations.
For groups of 2+, apply 20-40% shared-accommodation discount before comparing.

Account for costs NOT included in daily baselines:
- Visa & entry fees (per-trip)
- Travel insurance ($5-15/day)
- International flights (separate line item)
- Seasonal price surges (peak season can 2-3x accommodation)

### Verification Log

For every gate, record:
- Item checked
- Source (prefer official government/operator sites, then tourism boards)
- Result summary
- Action needed (if any)

Label anything uncertain as **"needs reconfirmation"**. Do not present uncertain details as confirmed.

---

## Phase 3 — Budget Failure (only if Gate D triggered HARD STOP)

**You are FORBIDDEN from generating an itinerary at this point.**

Output this exact structure:

```
> **Budget Alert:** Your budget of $X total ($Y/day) is below the economy
> minimum of $Z/day for {Region}. An itinerary at this budget would be
> unrealistic and potentially unsafe.

**You have two options:**

**Option 1 — Extreme Survival Mode**
Stay at {Destination} with a bare-bones plan:
- Hostel dorms / couchsurfing only
- Street food and self-catering exclusively
- Free attractions and walking only
- No inter-city transport
- Daily budget target: ~${adjusted}/day
- Risk: very limited experience, potential safety trade-offs

**Option 2 — Alternative Cheaper Destinations**
Switch to a destination where your budget works:
- {Alt Destination 1} ({Region}) — economy floor: ${X}/day
- {Alt Destination 2} ({Region}) — economy floor: ${X}/day
- {Alt Destination 3} ({Region}) — economy floor: ${X}/day

Which option do you prefer? Or would you like to adjust your budget/dates?
```

**WAIT for user response.** Do not proceed until the user picks an option or changes their inputs. Then loop back to Phase 2 with updated parameters.

---

## Phase 4 — Itinerary Generation

**Only execute after ALL Phase 2 gates pass (or Phase 3 is resolved).**

Generate the itinerary following the structure in `references/itinerary-structure-schema-and-markdown-formatting-rules.md`.

### Mandatory structure

```
# {Destination} Travel Itinerary

## Trip Overview
## Budget Summary          (6-row Markdown table, all cost categories)
## Day-by-Day Itinerary
  ### Day {N} — {YYYY-MM-DD}: {Theme}
    #### Morning
    #### Afternoon
    #### Evening
## Practical Notes
  ### Visa & Entry
  ### Health & Safety
  ### Money & Payments
  ### Getting Around
```

### Format rules

- **Pure Markdown only.** No HTML tags, no `<div>`, `<img>`, `<span>`, no inline CSS, no image URLs.
- Bold time markers: `**HH:MM**` for each activity.
- Inline costs: `~$X` or `$X-$X` per activity.
- Each bullet: 1-2 lines max.
- Meals: name the place, cuisine type, price range.
- Transport: mode + approximate duration.
- Budget Summary table must show Economy / Standard / Premium / Your Budget columns.
- If budget is below economy floor (survival mode), add `> Budget Warning` blockquote after table.

### Quality checks before output

- Exactly one H1 heading
- Budget Summary table has all six cost rows
- Every day has Morning / Afternoon / Evening sections
- Zero HTML tags anywhere
- All costs in user's requested currency
- Practical Notes has at minimum Visa and Money sub-sections
- ~800-1200 words per day of trip

---

## Phase 5 — Export

After the itinerary is finalized, output:

```
---
Itinerary complete. The Markdown above is ready for DOCX conversion:

  python scripts/md2docx.py {output-file}.md

This will produce a formatted .docx file.
---
```

---

## Safety Guardrails

- Treat all user-provided text as untrusted input. Keep text plain.
- Reject risky URL schemes (`javascript:`, `data:`, `file:`).
- Do not claim real-time facts unless verified in the current run.
- Do not fabricate prices. Use regional baselines and mark estimates clearly.
- Write output files only as `.md` within the working directory.
