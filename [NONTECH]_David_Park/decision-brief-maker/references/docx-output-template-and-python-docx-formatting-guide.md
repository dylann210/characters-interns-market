# DOCX Output Template & python-docx Formatting Guide

## DOCX Structure (top to bottom)

```
[Header]     DECISION BRIEF — [DECISION TITLE]
[Subheader]  Prepared for: [Decision Maker] | Date: [Date] | Author: David Park

[Section 1]  RECOMMENDATION  ← bold, large font, highlighted box
               → "Recommended: [Option X]"
               → One-line rationale

[Section 2]  KEY ARGUMENTS
               → Numbered list, 3 items max

[Section 3]  OPTIONS EVALUATED
               → Table: Option | Cost | Speed | Risk | Strategic | Score
               → Recommended row: bold + green background

[Inline img] Radar Chart PNG (6x6in)

[Inline img] Bar Chart PNG (8x4in)

[Section 4]  RISKS & MITIGATIONS
               → 2-column table: Risk | Mitigation

[Section 5]  NEXT ACTION
               → Box/border: Owner | Action | Deadline
```

## python-docx Formatting Rules

### Document Setup
```python
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
# Page margins
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1.2)
    section.right_margin = Inches(1.2)
```

### Heading Styles
```python
# Section header (Section 1, 2, 3...)
h = doc.add_heading('RECOMMENDATION', level=1)
h.runs[0].font.size = Pt(14)
h.runs[0].font.color.rgb = RGBColor(0x1A, 0x23, 0x7E)

# Document title
title = doc.add_heading('DECISION BRIEF', level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
```

### Recommendation Highlight Box
```python
def add_highlight_box(doc, text):
    """Add shaded paragraph for recommendation box."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(12)

    # Apply yellow/green shading via XML
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), 'E8F5E9')  # light green
    pPr.append(shd)
```

### Options Comparison Table
```python
def add_options_table(doc, options, recommendation):
    headers = ['Option', 'Cost', 'Speed', 'Risk', 'Strategic', 'Score']
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'

    # Header row
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = h
        hdr[i].paragraphs[0].runs[0].bold = True

    # Data rows
    for opt in options:
        row = table.add_row().cells
        row[0].text = opt['name']
        row[1].text = str(opt['scores'][0])
        row[2].text = str(opt['scores'][1])
        row[3].text = str(opt['scores'][2])
        row[4].text = str(opt['scores'][3])
        row[5].text = str(opt['composite'])

        # Highlight recommended row
        if opt['name'] == recommendation:
            for cell in row:
                cell.paragraphs[0].runs[0].bold = True
                shd = OxmlElement('w:shd')
                shd.set(qn('w:val'), 'clear')
                shd.set(qn('w:fill'), 'C8E6C9')  # green
                cell._tc.get_or_add_tcPr().append(shd)
```

### Embed Charts
```python
doc.add_picture('chart_radar.png', width=Inches(5.5))
doc.add_paragraph()  # spacing
doc.add_picture('chart_bar.png', width=Inches(6.0))
```

### Risks Table
```python
def add_risks_table(doc, risks):
    table = doc.add_table(rows=1, cols=2)
    table.style = 'Table Grid'
    table.rows[0].cells[0].text = 'Risk'
    table.rows[0].cells[1].text = 'Mitigation'
    for r in risks:
        row = table.add_row().cells
        row[0].text = r['risk']
        row[1].text = r['mitigation']
```

## Output Filename Convention

```
output/decision-brief-{slug}-{YYYYMMDD}.docx

slug = decision_title
       → lowercase
       → spaces → hyphens
       → strip special chars
       → max 30 chars

Example: decision-brief-hcm-office-expansion-20260310.docx
```

```python
import re
from datetime import date

def make_filename(decision_title: str) -> str:
    slug = decision_title.lower()
    slug = re.sub(r'[^a-z0-9\s-]', '', slug)
    slug = re.sub(r'\s+', '-', slug.strip())[:30].rstrip('-')
    today = date.today().strftime('%Y%m%d')
    return f"decision-brief-{slug}-{today}.docx"
```
