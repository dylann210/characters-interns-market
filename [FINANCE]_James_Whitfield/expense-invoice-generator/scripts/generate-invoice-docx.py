#!/usr/bin/env python3
"""
Invoice DOCX Generator
Reads JSON input (stdin or file), outputs a professional DOCX with:
- Header with invoice number and date
- From/To contact blocks
- Line items table with professional formatting
- Subtotal / Tax / Total section
- Payment terms, bank info, notes

Usage:
  echo '{"invoice_number":"...","items":[...]}' | python generate-invoice-docx.py
  python generate-invoice-docx.py input.json
"""

import json
import sys
import os
from datetime import datetime

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT


# --- Currency symbol mapping (ISO 4217 → display symbol) ---
CURRENCY_SYMBOLS = {
    "USD": "$", "EUR": "€", "GBP": "£", "JPY": "¥", "CNY": "¥",
    "KRW": "₩", "VND": "₫", "INR": "₹", "THB": "฿", "IDR": "Rp",
    "MYR": "RM", "SGD": "S$", "AUD": "A$", "CAD": "C$", "CHF": "CHF",
    "HKD": "HK$", "NZD": "NZ$", "SEK": "kr", "NOK": "kr", "DKK": "kr",
    "TWD": "NT$", "PHP": "₱", "BRL": "R$", "ZAR": "R", "RUB": "₽",
}

ZERO_DECIMAL = {"VND", "JPY", "KRW", "IDR", "CLP", "ISK", "UGX", "RWF"}


def currency_format(amount, currency_code):
    """Format amount with currency symbol."""
    symbol = CURRENCY_SYMBOLS.get(currency_code, currency_code + " ")
    if currency_code in ZERO_DECIMAL:
        return f"{symbol}{amount:,.0f}"
    return f"{symbol}{amount:,.2f}"


def validate_input(data):
    """Validate required fields in input JSON."""
    required = ["invoice_number", "from", "to", "items"]
    missing = [f for f in required if f not in data]
    if missing:
        raise ValueError(f"Missing required fields: {', '.join(missing)}")
    if not isinstance(data["items"], list) or len(data["items"]) == 0:
        raise ValueError("'items' must be a non-empty list")


def set_cell_shading(cell, color_hex):
    """Set background shading on a table cell."""
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), color_hex)
    shading.set(qn("w:val"), "clear")
    cell._tc.get_or_add_tcPr().append(shading)


def add_contact_block(doc, label, info):
    """Add a From/To contact block."""
    p = doc.add_paragraph()
    run = p.add_run(label)
    run.bold = True
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0x2C, 0x5F, 0x8A)

    for key in ["name", "address", "email", "phone"]:
        val = info.get(key)
        if val:
            line = doc.add_paragraph()
            line.paragraph_format.space_before = Pt(0)
            line.paragraph_format.space_after = Pt(1)
            if key == "name":
                run = line.add_run(val)
                run.bold = True
                run.font.size = Pt(11)
            else:
                run = line.add_run(val)
                run.font.size = Pt(10)
                run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)


def build_docx(data):
    """Build and return the Invoice DOCX Document object."""
    currency = data.get("default_currency", "USD")
    doc = Document()

    # -- Page margins --
    for section in doc.sections:
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)

    # -- Header --
    h = doc.add_heading("INVOICE", level=0)
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in h.runs:
        run.font.color.rgb = RGBColor(0x2C, 0x5F, 0x8A)

    # Invoice number + date
    inv_date = data.get("date", datetime.now().strftime("%Y-%m-%d"))
    meta_p = doc.add_paragraph()
    meta_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = meta_p.add_run(f"{data['invoice_number']}  |  {inv_date}")
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    doc.add_paragraph("")  # spacer

    # -- From / To blocks side by side using a 2-col table (invisible borders) --
    contact_table = doc.add_table(rows=1, cols=2)
    contact_table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # From cell
    from_cell = contact_table.rows[0].cells[0]
    from_cell.paragraphs[0].clear()
    from_info = data["from"]
    p = from_cell.paragraphs[0]
    run = p.add_run("FROM:")
    run.bold = True
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0x2C, 0x5F, 0x8A)
    for key in ["name", "address", "email", "phone"]:
        val = from_info.get(key)
        if val:
            np = from_cell.add_paragraph()
            np.paragraph_format.space_before = Pt(0)
            np.paragraph_format.space_after = Pt(1)
            r = np.add_run(val)
            r.font.size = Pt(10)
            if key == "name":
                r.bold = True
                r.font.size = Pt(11)

    # To cell
    to_cell = contact_table.rows[0].cells[1]
    to_cell.paragraphs[0].clear()
    to_info = data["to"]
    p = to_cell.paragraphs[0]
    run = p.add_run("TO:")
    run.bold = True
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0x2C, 0x5F, 0x8A)
    for key in ["name", "address", "email", "phone"]:
        val = to_info.get(key)
        if val:
            np = to_cell.add_paragraph()
            np.paragraph_format.space_before = Pt(0)
            np.paragraph_format.space_after = Pt(1)
            r = np.add_run(val)
            r.font.size = Pt(10)
            if key == "name":
                r.bold = True
                r.font.size = Pt(11)

    doc.add_paragraph("")  # spacer

    # -- Line items table --
    doc.add_heading("Line Items", level=2)
    table = doc.add_table(rows=1, cols=4)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.style = "Light List Accent 1"

    headers = ["Description", "Qty", "Unit Price", "Amount"]
    aligns = [
        WD_ALIGN_PARAGRAPH.LEFT,
        WD_ALIGN_PARAGRAPH.CENTER,
        WD_ALIGN_PARAGRAPH.RIGHT,
        WD_ALIGN_PARAGRAPH.RIGHT,
    ]
    for i, h_text in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h_text
        for p in cell.paragraphs:
            p.alignment = aligns[i]
            for r in p.runs:
                r.bold = True

    for item in data["items"]:
        row = table.add_row()
        item_currency = item.get("currency", currency)
        row.cells[0].text = item.get("description", "—")
        row.cells[1].text = str(item.get("qty", 1))
        row.cells[2].text = currency_format(item.get("unit_price", 0), item_currency)
        row.cells[3].text = currency_format(item.get("amount", 0), item_currency)
        for i in range(4):
            for p in row.cells[i].paragraphs:
                p.alignment = aligns[i]

    doc.add_paragraph("")  # spacer

    # -- Totals section --
    computed_subtotal = sum(it.get("amount", 0) for it in data["items"])
    subtotal = data.get("subtotal", computed_subtotal)
    tax_rate = data.get("tax_rate", 0)
    tax_amount = data.get("tax_amount", subtotal * tax_rate / 100 if tax_rate else 0)
    total = data.get("total", subtotal + tax_amount)

    totals_table = doc.add_table(rows=3, cols=2)
    totals_table.alignment = WD_TABLE_ALIGNMENT.RIGHT

    rows_data = [
        ("Subtotal", currency_format(subtotal, currency)),
        (f"Tax ({tax_rate}%)", currency_format(tax_amount, currency)),
        ("TOTAL", currency_format(total, currency)),
    ]
    for i, (label, val) in enumerate(rows_data):
        totals_table.rows[i].cells[0].text = label
        totals_table.rows[i].cells[1].text = val
        for p in totals_table.rows[i].cells[0].paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            for r in p.runs:
                r.bold = True if i == 2 else False
        for p in totals_table.rows[i].cells[1].paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            for r in p.runs:
                r.bold = True if i == 2 else False
                if i == 2:
                    r.font.size = Pt(13)
                    r.font.color.rgb = RGBColor(0x2C, 0x5F, 0x8A)

    # Shade total row
    set_cell_shading(totals_table.rows[2].cells[0], "E8E8E8")
    set_cell_shading(totals_table.rows[2].cells[1], "E8E8E8")

    doc.add_paragraph("")

    # -- Payment terms --
    payment_terms = data.get("payment_terms")
    if payment_terms:
        doc.add_heading("Payment Terms", level=2)
        p = doc.add_paragraph(payment_terms)
        p.runs[0].font.size = Pt(10)

    # -- Bank info --
    bank_info = data.get("bank_info")
    if bank_info:
        doc.add_heading("Bank Information", level=2)
        p = doc.add_paragraph(bank_info)
        p.runs[0].font.size = Pt(10)

    # -- Notes --
    notes = data.get("notes")
    if notes:
        doc.add_heading("Notes", level=2)
        p = doc.add_paragraph(notes)
        p.runs[0].font.size = Pt(10)
        p.runs[0].font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    # -- Footer --
    doc.add_paragraph("")
    footer_p = doc.add_paragraph()
    footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer_p.add_run("Thank you for your business.")
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)
    run.italic = True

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

    inv_number = data["invoice_number"]
    filename = f"invoice-{inv_number}.docx"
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
