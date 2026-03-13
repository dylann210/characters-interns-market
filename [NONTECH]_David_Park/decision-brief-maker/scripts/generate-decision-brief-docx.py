#!/usr/bin/env python3
"""Generate a Decision Brief DOCX with embedded radar + bar charts from JSON input."""

import argparse
import json
import os
import re
import sys
import tempfile
from datetime import date
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Inches, Pt, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
except ImportError:
    print("ERROR: python-docx not installed. Run: pip install python-docx", file=sys.stderr)
    sys.exit(1)

CHARTS_AVAILABLE = True
try:
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    CHARTS_AVAILABLE = False
    print("WARNING: matplotlib/numpy not installed. DOCX will be generated without charts.", file=sys.stderr)

REQUIRED_FIELDS = ["decision_title", "options", "recommendation"]
RADAR_COLORS = ["#2196F3", "#FF5722", "#4CAF50", "#9C27B0", "#FF9800", "#00BCD4"]


# --- Helpers ---

def make_slug(title: str) -> str:
    slug = title.lower()
    slug = re.sub(r"[^a-z0-9\s-]", "", slug)
    slug = re.sub(r"\s+", "-", slug.strip())[:30].rstrip("-")
    return slug


def make_filename(title: str) -> str:
    return f"decision-brief-{make_slug(title)}-{date.today().strftime('%Y%m%d')}.docx"


def validate(data: dict) -> list[str]:
    errors = []
    for f in REQUIRED_FIELDS:
        if f not in data or not data[f]:
            errors.append(f"Missing required field: '{f}'")
    if "options" in data and len(data["options"]) < 2:
        errors.append("At least 2 options required")
    return errors


# --- Chart generators ---

def draw_radar(options, criteria, title, out_path):
    n = len(criteria)
    angles = np.linspace(0, 2 * np.pi, n, endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
    for i, opt in enumerate(options):
        values = opt["scores"] + opt["scores"][:1]
        color = RADAR_COLORS[i % len(RADAR_COLORS)]
        ax.plot(angles, values, color=color, linewidth=2, label=opt["name"])
        ax.fill(angles, values, color=color, alpha=0.1)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(criteria)
    ax.set_ylim(0, 5)
    ax.set_title(title, pad=20)
    ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1))
    plt.tight_layout()
    plt.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close()


def draw_bar(options, recommendation, title, out_path):
    names = [o["name"] for o in options]
    scores = [o["composite"] for o in options]
    colors = ["#4CAF50" if o["name"] == recommendation else "#9E9E9E" for o in options]

    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.barh(names, scores, color=colors)
    ax.set_xlim(0, 5)
    ax.set_xlabel("Composite Score")
    ax.set_title(title)
    for bar, score in zip(bars, scores):
        ax.text(bar.get_width() + 0.05, bar.get_y() + bar.get_height() / 2,
                f"{score:.1f}", va="center")
    plt.tight_layout()
    plt.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close()


# --- DOCX builder helpers ---

def add_shaded_box(doc, text, fill_color="E8F5E9"):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(12)
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill_color)
    pPr.append(shd)


def set_cell_shading(cell, color):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), color)
    cell._tc.get_or_add_tcPr().append(shd)


def add_options_table(doc, options, criteria, recommendation):
    headers = ["Option"] + criteria + ["Score"]
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"

    # Header row
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        cell.paragraphs[0].runs[0].bold = True
        set_cell_shading(cell, "1A237E")
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # Data rows
    for opt in options:
        row = table.add_row().cells
        row[0].text = opt["name"]
        for j, s in enumerate(opt["scores"]):
            row[j + 1].text = str(s)
        row[len(criteria) + 1].text = str(opt["composite"])

        if opt["name"] == recommendation:
            for cell in row:
                cell.paragraphs[0].runs[0].bold = True
                set_cell_shading(cell, "C8E6C9")


def add_risks_table(doc, risks):
    table = doc.add_table(rows=1, cols=2)
    table.style = "Table Grid"
    for i, h in enumerate(["Risk", "Mitigation"]):
        cell = table.rows[0].cells[i]
        cell.text = h
        cell.paragraphs[0].runs[0].bold = True
        set_cell_shading(cell, "1A237E")
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for r in risks:
        row = table.add_row().cells
        row[0].text = r["risk"]
        row[1].text = r["mitigation"]


# --- Main builder ---

def build_docx(data: dict, output_path: str):
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1.2)
        section.right_margin = Inches(1.2)

    criteria = data.get("criteria", ["Cost", "Speed", "Risk", "Strategic fit"])
    options = data["options"]
    recommendation = data["recommendation"]

    # Title
    title = doc.add_heading("DECISION BRIEF", level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    subtitle = doc.add_heading(data["decision_title"], level=1)
    subtitle.runs[0].font.color.rgb = RGBColor(0x1A, 0x23, 0x7E)

    # Meta line
    meta_parts = []
    if data.get("decision_maker"):
        meta_parts.append(f"Prepared for: {data['decision_maker']}")
    if data.get("date"):
        meta_parts.append(f"Date: {data['date']}")
    if data.get("author"):
        meta_parts.append(f"Author: {data['author']}")
    if data.get("deadline"):
        meta_parts.append(f"Deadline: {data['deadline']}")
    if meta_parts:
        meta = doc.add_paragraph(" | ".join(meta_parts))
        meta.runs[0].font.size = Pt(10)
        meta.runs[0].font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    # Section 1: Recommendation
    h = doc.add_heading("RECOMMENDATION", level=1)
    h.runs[0].font.color.rgb = RGBColor(0x1A, 0x23, 0x7E)
    add_shaded_box(doc, f"Recommended: {recommendation}")
    if data.get("recommendation_rationale"):
        doc.add_paragraph(data["recommendation_rationale"])

    # Section 2: Key Arguments
    if data.get("key_arguments"):
        h = doc.add_heading("KEY ARGUMENTS", level=1)
        h.runs[0].font.color.rgb = RGBColor(0x1A, 0x23, 0x7E)
        for i, arg in enumerate(data["key_arguments"], 1):
            doc.add_paragraph(f"{i}. {arg}")

    # Section 3: Options table
    h = doc.add_heading("OPTIONS EVALUATED", level=1)
    h.runs[0].font.color.rgb = RGBColor(0x1A, 0x23, 0x7E)
    add_options_table(doc, options, criteria, recommendation)
    doc.add_paragraph()

    # Charts
    temp_files = []
    if CHARTS_AVAILABLE:
        try:
            radar_fd, radar_path = tempfile.mkstemp(suffix=".png")
            os.close(radar_fd)
            draw_radar(options, criteria, f"Options Comparison — {data['decision_title']}", radar_path)
            doc.add_picture(radar_path, width=Inches(5.5))
            temp_files.append(radar_path)
        except Exception as e:
            print(f"WARNING: Radar chart failed: {e}", file=sys.stderr)

        doc.add_paragraph()

        try:
            bar_fd, bar_path = tempfile.mkstemp(suffix=".png")
            os.close(bar_fd)
            draw_bar(options, recommendation, "Composite Score Comparison", bar_path)
            doc.add_picture(bar_path, width=Inches(6.0))
            temp_files.append(bar_path)
        except Exception as e:
            print(f"WARNING: Bar chart failed: {e}", file=sys.stderr)

        doc.add_paragraph()

    # Section 4: Risks & Mitigations
    if data.get("risks"):
        h = doc.add_heading("RISKS & MITIGATIONS", level=1)
        h.runs[0].font.color.rgb = RGBColor(0x1A, 0x23, 0x7E)
        add_risks_table(doc, data["risks"])
        doc.add_paragraph()

    # Section 5: Next Action
    if data.get("next_action"):
        h = doc.add_heading("NEXT ACTION", level=1)
        h.runs[0].font.color.rgb = RGBColor(0x1A, 0x23, 0x7E)
        na = data["next_action"]
        action_text = f"Owner: {na.get('owner', 'TBD')}  |  Action: {na.get('action', 'TBD')}  |  Deadline: {na.get('deadline', 'TBD')}"
        add_shaded_box(doc, action_text, fill_color="E3F2FD")

    # Save
    doc.save(output_path)

    # Cleanup temp chart files
    for f in temp_files:
        try:
            os.remove(f)
        except OSError:
            pass


def main():
    parser = argparse.ArgumentParser(description="Generate Decision Brief DOCX from JSON")
    parser.add_argument("--input", "-i", help="Path to JSON input file (reads stdin if omitted)")
    parser.add_argument("--output", "-o", help="Output DOCX path (auto-generated if omitted)")
    args = parser.parse_args()

    # Read JSON
    try:
        if args.input:
            with open(args.input, "r", encoding="utf-8") as f:
                data = json.load(f)
        else:
            data = json.load(sys.stdin)
    except json.JSONDecodeError as e:
        print(f"ERROR: Invalid JSON input: {e}", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print(f"ERROR: File not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    # Validate
    errors = validate(data)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        sys.exit(1)

    # Determine output path
    if args.output:
        output_path = args.output
    else:
        script_dir = Path(__file__).resolve().parent
        output_dir = script_dir.parent / "output"
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = str(output_dir / make_filename(data["decision_title"]))

    # Ensure parent directory exists when -o is specified
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    try:
        build_docx(data, output_path)
    except PermissionError:
        print(f"ERROR: Cannot write to {output_path}", file=sys.stderr)
        sys.exit(1)

    print(output_path)


if __name__ == "__main__":
    main()
