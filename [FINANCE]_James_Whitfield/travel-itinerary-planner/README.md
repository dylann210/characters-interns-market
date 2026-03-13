# Travel Itinerary Planner — Skill Documentation

Generate budget-validated, DOCX-ready travel itineraries in pure Markdown. Enforces visa, weather, and budget gates before any itinerary is produced.

---

## Architecture Overview

```
travel-itinerary-planner/
├── SKILL.md                       # Core skill prompt (5-phase workflow)
├── README.md                      # This file
├── references/
│   ├── budget-reality-check-regional-cost-baselines-and-filter-rules.md
│   └── itinerary-structure-schema-and-markdown-formatting-rules.md
└── scripts/
    └── md2docx.py                 # Markdown → DOCX export script
```

### Component Roles

| Component | Role |
|---|---|
| `SKILL.md` | Agent prompt — drives all 5 phases |
| `references/budget-reality-check-…` | Regional cost baselines + filter logic |
| `references/itinerary-structure-…` | Required Markdown schema for output |
| `scripts/md2docx.py` | Converts finalized Markdown to `.docx` |

---

## 5-Phase Workflow

```
Phase 1 → Intake          collect trip variables
Phase 2 → Gatekeeper      validate via/weather/transport/budget (all MANDATORY)
Phase 3 → Budget Failure  if Gate D hard-stops; offer alternatives
Phase 4 → Generation      produce Markdown itinerary
Phase 5 → Export          instruct user to run md2docx.py
```

---

## Hybrid Budget Reality Check (Option C)

The budget gate is the most opinionated part of the skill. It blends hard enforcement with user-friendly recovery options.

### How it works

1. **Calculate daily budget**

   ```
   trip_days    = (end_date - start_date) + 1
   daily_budget = total_budget / trip_days
   ```

2. **Look up the regional floor** from `references/budget-reality-check-…` (economy column).

3. **Apply the filter rule**

   | Condition | Action |
   |---|---|
   | `daily_budget < region_floor` | **HARD STOP** — jump to Phase 3 |
   | `region_floor ≤ daily_budget < standard` | Economy itinerary + one upgrade callout/day |
   | `standard ≤ daily_budget < premium` | Standard itinerary + premium upgrade notes |
   | `daily_budget ≥ premium` | Premium itinerary; luxury options primary |

4. **Adjustments applied before comparison**

   - **Group travel (2+)**: reduce per-person accommodation cost by 20–40% (shared rooms).
   - **Multi-region trips**: use the highest regional floor across all destinations.
   - **Extra costs not in baselines**: visa fees, travel insurance ($5–15/day), international flights, and seasonal surges are listed separately and never folded into the daily rate.

### Phase 3 — Budget Failure Recovery (the "hybrid" part)

When a HARD STOP fires, the agent does NOT generate an itinerary. Instead it offers two recovery paths:

- **Option 1 — Extreme Survival Mode**: stay at the same destination with hostel dorms, street food, free attractions only. Budget target is shown.
- **Option 2 — Alternative Cheaper Destinations**: up to three destinations where the budget works, with their economy floors.

The agent then **waits for the user to choose** before looping back to Phase 2 with updated parameters. This is why it is called "hybrid" — it enforces a hard gate but does not dead-end the conversation.

---

## DOCX Export — `scripts/md2docx.py`

### Dependencies

```bash
pip install python-docx
```

Python 3.8+ is required. No other third-party packages are needed.

### Basic usage

```bash
# From a .md file
python scripts/md2docx.py --markdown-file kyoto-itinerary.md

# Output defaults to: trip-plan-kyoto-2026-04-03-2026-04-08.docx
```

### Full option reference

```
--markdown-file FILE     Path to a .md input file (mutually exclusive with --markdown-text)
--markdown-text TEXT     Markdown string passed directly on the CLI
--output FILE            Explicit .docx output path (must end in .docx)
--destination TEXT       Destination name — used only in auto-generated filename
--start-date YYYY-MM-DD  Trip start — used only in auto-generated filename
--end-date   YYYY-MM-DD  Trip end   — used only in auto-generated filename
--travelers INT          Number of travelers (metadata only, default: 2)
--budget-level           economy | standard | premium (metadata only)
--pace                   relaxed | balanced | intense (metadata only)
--interests TEXT         Comma-separated interests (metadata only)
--currency CODE          ISO currency code (metadata only, default: USD)
--title TEXT             Custom report title (metadata only)
```

### Auto-named output

When `--output` is omitted, the filename is built from `--destination` and the travel dates:

```
trip-plan-{slugified-destination}-{start}-{end}.docx
```

Example: `--destination "Kyoto, Japan" --start-date 2026-04-03 --end-date 2026-04-08`
→ `trip-plan-kyoto-japan-2026-04-03-2026-04-08.docx`

### What gets converted

| Markdown element | DOCX output |
|---|---|
| `# H1` … `#### H4` | Word heading styles 1–4 |
| `**bold**`, `*italic*`, `` `code` `` | Bold, italic, Courier New runs |
| `- bullet` / `1. numbered` | List Bullet / List Number styles |
| `\|table\|` | Table Grid style; first row auto-bolded |
| `> blockquote` | Indented normal paragraph |
| `---` horizontal rule | Line of `─` characters |

### Image rendering — not supported

All image references are **stripped before conversion** to prevent crashes from missing URLs. This includes:

- Markdown images: `![alt](url)`
- HTML images: `<img ...>`
- Bare image URLs (`.jpg`, `.png`, `.gif`, `.webp`, `.svg`, `.bmp`, `.tiff`)

The skill's output format rules forbid image tags in generated Markdown, so this should not affect normal itinerary output. If you need images in the final document, insert them manually in Word after conversion.

---

## Safety Guardrails

- All user text is treated as untrusted input and sanitized before use.
- Risky URL schemes (`javascript:`, `data:`, `file:`) are rejected.
- Prices are never fabricated; regional baselines are used and clearly marked as estimates.
- Output files are written only as `.md` within the working directory (agent phase); `.docx` output is local to wherever the script is run.
- The agent does not claim real-time facts unless verified in the current session.
