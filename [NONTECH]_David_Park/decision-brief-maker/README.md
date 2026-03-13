# Decision Brief Maker — Alex

Transform rough decision notes into board-ready 1-page briefs.

> **Target:** COO / Ops Director | **Output:** DOCX | **API required:** None

---

## What It Does

- Converts messy decision notes → structured 1-page Decision Brief using Pyramid Principle (recommendation first, evidence after)
- Scores each option across weighted criteria (cost, risk, time, impact) and explains the top pick
- Auto-generates radar + bar comparison charts embedded directly in the DOCX file

---

## Setup (One-Time)

```bash
pip install python-docx matplotlib numpy
```

No API key. No server. Runs entirely on your machine.

---

## Usage

Paste your decision context and trigger Alex:

```
I need to decide between 3 vendors for our CRM upgrade.
Option A: Salesforce — $120k/yr, 3-month rollout, high integration risk
Option B: HubSpot — $60k/yr, 1-month rollout, medium risk
Option C: Custom build — $200k upfront, 9-month rollout, low vendor lock-in

Team size: 45. Go-live deadline: Q3. Budget cap: $150k.

Generate a Decision Brief.
```

Alex will analyze, score, produce a recommendation, then run the script to export `decision-brief.docx`.

---

## Output Structure

```
┌─────────────────────────────────────────────┐
│  DECISION BRIEF                             │
│  Topic: CRM Vendor Selection                │
│  Date: 2026-03-10  |  Prepared by: Alex     │
├─────────────────────────────────────────────┤
│  RECOMMENDATION                             │
│  ► Option B: HubSpot (Score: 82/100)        │
├─────────────────────────────────────────────┤
│  KEY EVIDENCE                               │
│  • 50% cost saving vs. budget cap           │
│  • Fastest time-to-value (1 month)          │
│  • Acceptable risk for team size            │
├─────────────────────────────────────────────┤
│  OPTION COMPARISON   [Radar Chart]          │
│  [Bar Chart: Weighted Scores]               │
├─────────────────────────────────────────────┤
│  RISKS & MITIGATIONS                        │
│  DECISION CRITERIA (weighted)               │
│  NEXT ACTION                                │
└─────────────────────────────────────────────┘
```

---

## File Structure

```
decision-brief-maker/
├── SKILL.md                          # Skill config + Alex persona
├── README.md                         # This file
├── scripts/
│   └── generate-decision-brief-docx.py
├── references/
│   ├── decision-brief-pyramid-principle-framework.md
│   ├── option-scoring-matrix-and-radar-chart-specs.md
│   ├── docx-output-template-and-python-docx-formatting-guide.md
│   └── intake-flow-and-input-validation-rules.md
├── examples/
└── output/                           # Generated DOCX files saved here
```

---

## Limitations

- Does **not** record or transcribe meetings — paste your notes manually
- Requires **at least 2 options** to generate comparison charts
- Chart quality depends on the data you provide (vague inputs → vague scores)
