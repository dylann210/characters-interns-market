#!/usr/bin/env python3
"""
Expense Report DOCX Generator
Reads JSON input (stdin or file), outputs a professional DOCX with:
- Header, trip info, category tables with subtotals
- Pie chart (matplotlib) embedded as PNG
- Grand total

Usage:
  echo '{"title":"...","categories":{...}}' | python generate-expense-report-docx.py
  python generate-expense-report-docx.py input.json
"""

import json
import sys
import os
import io
import re
from datetime import datetime

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


# --- Currency symbol mapping (ISO 4217 → display symbol) ---
CURRENCY_SYMBOLS = {
    "USD": "$", "EUR": "€", "GBP": "£", "JPY": "¥", "CNY": "¥",
    "KRW": "₩", "VND": "₫", "INR": "₹", "THB": "฿", "IDR": "Rp",
    "MYR": "RM", "SGD": "S$", "AUD": "A$", "CAD": "C$", "CHF": "CHF",
    "HKD": "HK$", "NZD": "NZ$", "SEK": "kr", "NOK": "kr", "DKK": "kr",
    "TWD": "NT$", "PHP": "₱", "BRL": "R$", "ZAR": "R", "RUB": "₽",
}

# Zero-decimal currencies (no .XX needed)
ZERO_DECIMAL = {"VND", "JPY", "KRW", "IDR", "CLP", "ISK", "UGX", "RWF"}

# Professional color palette for pie chart
PIE_COLORS = [
    "#2C5F8A", "#3A7CA5", "#5DA5C8", "#81BFD8", "#A8D5E2",
    "#4A8C6F", "#6BAF8D", "#8BC9A8", "#7B8794", "#A0AAB4",
    "#D4A84B", "#E8C570",
]


def currency_format(amount, currency_code):
    """Format amount with currency symbol."""
    symbol = CURRENCY_SYMBOLS.get(currency_code, currency_code + " ")
    if currency_code in ZERO_DECIMAL:
        return f"{symbol}{amount:,.0f}"
    return f"{symbol}{amount:,.2f}"


def validate_input(data):
    """Validate required fields in input JSON."""
    required = ["title", "categories"]
    missing = [f for f in required if f not in data]
    if missing:
        raise ValueError(f"Missing required fields: {', '.join(missing)}")
    if not isinstance(data["categories"], dict) or len(data["categories"]) == 0:
        raise ValueError("'categories' must be a non-empty dict")


def slugify(text):
    """Convert text to filename-safe slug."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"[\s_]+", "-", text).strip("-")


def generate_pie_chart(categories, currency_code):
    """Generate pie chart PNG as bytes buffer."""
    labels = []
    sizes = []
    for cat_name, items in categories.items():
        subtotal = sum(item.get("amount", 0) for item in items)
        if subtotal > 0:
            labels.append(cat_name)
            sizes.append(subtotal)

    if not sizes:
        return None

    colors = PIE_COLORS[: len(labels)]
    fig, ax = plt.subplots(figsize=(6, 6), dpi=150)

    def label_fmt(pct, allvals):
        absolute = pct / 100.0 * sum(allvals)
        return f"{pct:.1f}%\n({currency_format(absolute, currency_code)})"

    wedges, texts, autotexts = ax.pie(
        sizes,
        labels=labels,
        colors=colors,
        autopct=lambda pct: label_fmt(pct, sizes),
        startangle=90,
        pctdistance=0.75,
        textprops={"fontsize": 9},
    )
    for t in autotexts:
        t.set_fontsize(8)
        t.set_color("#333333")

    ax.set_title("Spending by Category", fontsize=13, fontweight="bold", pad=15)
    plt.tight_layout()

    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight")
    plt.close(fig)
    buf.seek(0)
    return buf


def set_cell_shading(cell, color_hex):
    """Set background shading on a table cell."""
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), color_hex)
    shading.set(qn("w:val"), "clear")
    cell._tc.get_or_add_tcPr().append(shading)


def build_docx(data):
    """Build and return the DOCX Document object."""
    currency = data.get("default_currency", "USD")
    doc = Document()

    # -- Page margins --
    for section in doc.sections:
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)

    # -- Header --
    h = doc.add_heading("EXPENSE REPORT", level=0)
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in h.runs:
        run.font.color.rgb = RGBColor(0x2C, 0x5F, 0x8A)

    # Title + date
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title_p.add_run(data["title"])
    run.font.size = Pt(14)
    run.bold = True

    report_date = data.get("date", datetime.now().strftime("%Y-%m-%d"))
    date_p = doc.add_paragraph()
    date_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = date_p.add_run(f"Date: {report_date}")
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    doc.add_paragraph("")  # spacer

    # -- Trip info block (if provided) --
    trip = data.get("trip_info")
    if trip:
        doc.add_heading("Trip Information", level=2)
        table = doc.add_table(rows=0, cols=2)
        table.alignment = WD_TABLE_ALIGNMENT.LEFT
        for key, val in trip.items():
            row = table.add_row()
            row.cells[0].text = key.replace("_", " ").title()
            row.cells[1].text = str(val)
            # Bold the label
            for p in row.cells[0].paragraphs:
                for r in p.runs:
                    r.bold = True
        doc.add_paragraph("")

    # -- Category tables --
    doc.add_heading("Expense Details", level=2)
    grand_total = 0.0

    for cat_name, items in data["categories"].items():
        # Category heading
        cat_p = doc.add_paragraph()
        run = cat_p.add_run(cat_name)
        run.bold = True
        run.font.size = Pt(11)
        run.font.color.rgb = RGBColor(0x2C, 0x5F, 0x8A)

        # Table: Item | Currency | Amount
        table = doc.add_table(rows=1, cols=3)
        table.alignment = WD_TABLE_ALIGNMENT.LEFT
        table.style = "Light List Accent 1"

        # Header row
        headers = ["Item", "Currency", "Amount"]
        for i, h_text in enumerate(headers):
            cell = table.rows[0].cells[i]
            cell.text = h_text
            for p in cell.paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT if i == 0 else WD_ALIGN_PARAGRAPH.RIGHT
                for r in p.runs:
                    r.bold = True

        subtotal = 0.0
        for item in items:
            row = table.add_row()
            item_currency = item.get("currency", currency)
            amount = item.get("amount", 0)
            row.cells[0].text = item.get("item", item.get("description", "—"))
            row.cells[1].text = item_currency
            row.cells[2].text = currency_format(amount, item_currency)
            # Right-align amount
            for p in row.cells[2].paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            for p in row.cells[1].paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            subtotal += amount

        # Subtotal row
        sub_row = table.add_row()
        sub_row.cells[0].text = ""
        sub_row.cells[1].text = "Subtotal"
        sub_row.cells[2].text = currency_format(subtotal, currency)
        for p in sub_row.cells[1].paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            for r in p.runs:
                r.bold = True
        for p in sub_row.cells[2].paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            for r in p.runs:
                r.bold = True
        set_cell_shading(sub_row.cells[1], "E8E8E8")
        set_cell_shading(sub_row.cells[2], "E8E8E8")

        grand_total += subtotal
        doc.add_paragraph("")  # spacer after table

    # -- Pie chart --
    chart_buf = generate_pie_chart(data["categories"], currency)
    if chart_buf:
        doc.add_heading("Spending Breakdown", level=2)
        doc.add_picture(chart_buf, width=Inches(4.5))
        last_para = doc.paragraphs[-1]
        last_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_paragraph("")

    # -- Grand total --
    total_val = data.get("total", grand_total)
    total_p = doc.add_paragraph()
    total_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = total_p.add_run(f"GRAND TOTAL: {currency_format(total_val, currency)}")
    run.bold = True
    run.font.size = Pt(14)
    run.font.color.rgb = RGBColor(0x2C, 0x5F, 0x8A)

    return doc


def main():
    # Read JSON from file arg or stdin
    try:
        if len(sys.argv) > 1:
            with open(sys.argv[1], "r", encoding="utf-8") as f:
                data = json.load(f)
        else:
            data = json.load(sys.stdin)
    except json.JSONDecodeError as e:
        print(f"ERROR: Invalid JSON input — {e}", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print(f"ERROR: File not found — {sys.argv[1]}", file=sys.stderr)
        sys.exit(1)

    try:
        validate_input(data)
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    # Build DOCX
    doc = build_docx(data)

    # Determine output path
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(script_dir, "..", "output")
    os.makedirs(output_dir, exist_ok=True)

    report_date = data.get("date", datetime.now().strftime("%Y-%m-%d"))
    slug = slugify(data["title"])
    filename = f"expense-report-{slug}-{report_date}.docx"
    output_path = os.path.join(output_dir, filename)

    try:
        doc.save(output_path)
    except Exception as e:
        print(f"ERROR: Failed to save DOCX — {e}", file=sys.stderr)
        sys.exit(1)

    # Print output path to stdout (for LLM to pick up)
    print(os.path.abspath(output_path))


if __name__ == "__main__":
    main()
