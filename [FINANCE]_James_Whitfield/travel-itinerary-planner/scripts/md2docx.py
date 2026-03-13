#!/usr/bin/env python3
"""Convert a Markdown travel itinerary to a DOCX file using python-docx.

Input:  Markdown text (via --markdown-file or --markdown-text)
Output: A .docx file (via --output, or auto-named from trip metadata)

Image tags (both Markdown and HTML) are stripped to prevent 404 crashes.
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date, datetime
from pathlib import Path


# ---------------------------------------------------------------------------
# Input sanitization (salvaged from original build_trip_plan.py)
# ---------------------------------------------------------------------------

def sanitize_text(raw: str, field_name: str, max_length: int = 120) -> str:
    cleaned = re.sub(r"[\x00-\x1f\x7f]", " ", raw or "")
    cleaned = " ".join(cleaned.split()).strip()
    if not cleaned:
        raise ValueError(f"--{field_name} cannot be empty.")
    if len(cleaned) > max_length:
        raise ValueError(f"--{field_name} is too long (max {max_length} chars).")
    return cleaned


def parse_date(raw: str) -> date:
    return datetime.strptime(raw, "%Y-%m-%d").date()


def slugify(text: str) -> str:
    normalized = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return normalized or "trip"


# ---------------------------------------------------------------------------
# Markdown pre-processing: strip all image references
# ---------------------------------------------------------------------------

# Matches: ![alt text](url)  and  <img ...>  and  bare http(s)://....(jpg|png|gif|webp|...)
_IMG_MD_RE = re.compile(r"!\[.*?\]\(.*?\)", re.DOTALL)
_IMG_HTML_RE = re.compile(r"<img\b[^>]*>", re.IGNORECASE | re.DOTALL)
_IMG_URL_RE = re.compile(
    r"https?://\S+\.(?:jpg|jpeg|png|gif|webp|svg|bmp|tiff)(?:\?\S*)?",
    re.IGNORECASE,
)


def strip_images(text: str) -> str:
    """Remove all image references from Markdown to prevent 404 crashes."""
    text = _IMG_MD_RE.sub("", text)
    text = _IMG_HTML_RE.sub("", text)
    text = _IMG_URL_RE.sub("", text)
    return text


# ---------------------------------------------------------------------------
# Markdown → DOCX conversion using python-docx
# ---------------------------------------------------------------------------

def _get_docx():
    """Lazy import python-docx so the error message is clear."""
    try:
        from docx import Document
        from docx.shared import Pt
        from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: F401
        return Document, Pt
    except ImportError:
        print(
            "Error: python-docx is not installed. Run: pip install python-docx",
            file=sys.stderr,
        )
        sys.exit(1)


def _apply_inline_formatting(paragraph, text: str) -> None:
    """Parse **bold** and *italic* inline markers and add styled runs."""
    # Split on bold (**text**) and italic (*text*) patterns
    token_re = re.compile(r"(\*\*.*?\*\*|\*.*?\*|`.*?`)")
    parts = token_re.split(text)
    for part in parts:
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            run = paragraph.add_run(part[1:-1])
            run.italic = True
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            run = paragraph.add_run(part[1:-1])
            run.font.name = "Courier New"
        else:
            paragraph.add_run(part)


def _is_table_row(line: str) -> bool:
    return line.startswith("|") and line.endswith("|")


def _is_table_separator(line: str) -> bool:
    return _is_table_row(line) and re.fullmatch(r"[\|\s\-:]+", line)


def _parse_table_cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip("|").split("|")]


def convert_markdown_to_docx(markdown_text: str, output_path: Path) -> None:
    """Convert clean Markdown text to a .docx file."""
    Document, Pt = _get_docx()

    md = strip_images(markdown_text)
    lines = md.splitlines()
    doc = Document()

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # --- Headings ---
        if stripped.startswith("# "):
            doc.add_heading(stripped[2:].strip(), level=1)
        elif stripped.startswith("## "):
            doc.add_heading(stripped[3:].strip(), level=2)
        elif stripped.startswith("### "):
            doc.add_heading(stripped[4:].strip(), level=3)
        elif stripped.startswith("#### "):
            doc.add_heading(stripped[5:].strip(), level=4)

        # --- Horizontal rule ---
        elif re.fullmatch(r"-{3,}|_{3,}|\*{3,}", stripped):
            doc.add_paragraph("─" * 40)

        # --- Tables ---
        elif _is_table_row(stripped):
            # Collect all consecutive table lines
            table_lines = []
            while i < len(lines) and _is_table_row(lines[i].strip()):
                table_lines.append(lines[i].strip())
                i += 1

            # Filter out separator rows
            data_rows = [r for r in table_lines if not _is_table_separator(r)]
            if data_rows:
                num_cols = max(len(_parse_table_cells(r)) for r in data_rows)
                table = doc.add_table(rows=len(data_rows), cols=num_cols)
                table.style = "Table Grid"
                for row_idx, row_text in enumerate(data_rows):
                    cells = _parse_table_cells(row_text)
                    for col_idx in range(num_cols):
                        cell_text = cells[col_idx] if col_idx < len(cells) else ""
                        cell = table.cell(row_idx, col_idx)
                        cell.text = ""
                        _apply_inline_formatting(cell.paragraphs[0], cell_text)
                        if row_idx == 0:
                            for run in cell.paragraphs[0].runs:
                                run.bold = True
            i -= 1  # compensate for i += 1 at bottom of outer loop

        # --- Unordered list ---
        elif re.match(r"^[-*+] ", stripped):
            para = doc.add_paragraph(style="List Bullet")
            _apply_inline_formatting(para, stripped[2:])

        # --- Ordered list ---
        elif re.match(r"^\d+\. ", stripped):
            text_part = re.sub(r"^\d+\. ", "", stripped)
            para = doc.add_paragraph(style="List Number")
            _apply_inline_formatting(para, text_part)

        # --- Blockquote (treat as indented normal paragraph) ---
        elif stripped.startswith("> "):
            para = doc.add_paragraph()
            para.paragraph_format.left_indent = Pt(24)
            _apply_inline_formatting(para, stripped[2:])

        # --- Empty line ---
        elif not stripped:
            pass  # skip blank lines — python-docx spacing handles gaps

        # --- Normal paragraph ---
        else:
            para = doc.add_paragraph()
            _apply_inline_formatting(para, stripped)

        i += 1

    doc.save(str(output_path))


# ---------------------------------------------------------------------------
# Argument parsing (salvaged + extended from original build_trip_plan.py)
# ---------------------------------------------------------------------------

def build_output_path(
    output: str | None,
    destination: str,
    start_date: date | None,
    end_date: date | None,
) -> Path:
    if output:
        resolved = Path(output).expanduser().resolve()
        if resolved.suffix.lower() not in {".docx"}:
            raise ValueError("--output must be a .docx file.")
        return resolved
    date_part = ""
    if start_date and end_date:
        date_part = f"-{start_date.isoformat()}-{end_date.isoformat()}"
    filename = f"trip-plan-{slugify(destination)}{date_part}.docx"
    return Path.cwd() / filename


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert a Markdown travel itinerary to a DOCX file.",
    )

    # --- Trip metadata (optional, used only for auto-naming output) ---
    parser.add_argument("--destination", default="", help="Destination city/region (used in output filename).")
    parser.add_argument("--start-date", default="", help="Trip start date: YYYY-MM-DD (used in output filename).")
    parser.add_argument("--end-date", default="", help="Trip end date: YYYY-MM-DD (used in output filename).")
    parser.add_argument("--origin", default="", help="Origin city (metadata only).")
    parser.add_argument("--travelers", type=int, default=2, help="Number of travelers (metadata only).")
    parser.add_argument(
        "--budget-level",
        choices=["economy", "standard", "premium"],
        default="standard",
        help="Budget level (metadata only).",
    )
    parser.add_argument(
        "--pace",
        choices=["relaxed", "balanced", "intense"],
        default="balanced",
        help="Daily pace (metadata only).",
    )
    parser.add_argument("--interests", default="", help="Comma-separated interests (metadata only).")
    parser.add_argument("--currency", default="USD", help="Currency code (metadata only).")
    parser.add_argument("--title", default="", help="Custom report title (metadata only).")

    # --- Markdown input (one required) ---
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument("--markdown-file", help="Path to a .md input file.")
    input_group.add_argument("--markdown-text", help="Markdown string passed directly.")

    # --- Output ---
    parser.add_argument("--output", default="", help="Output .docx file path.")

    args = parser.parse_args()

    # Validate and sanitize destination if provided
    if args.destination:
        args.destination = sanitize_text(args.destination, "destination")
    else:
        args.destination = "trip"

    # Parse dates if provided
    args.start_date = parse_date(args.start_date) if args.start_date else None
    args.end_date = parse_date(args.end_date) if args.end_date else None
    if args.start_date and args.end_date and args.end_date < args.start_date:
        raise ValueError("--end-date must be on or after --start-date.")

    return args


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> int:
    try:
        args = parse_args()

        # Read markdown input
        if args.markdown_file:
            md_path = Path(args.markdown_file).expanduser().resolve()
            if not md_path.is_file():
                print(f"Error: --markdown-file not found: {md_path}", file=sys.stderr)
                return 2
            markdown_text = md_path.read_text(encoding="utf-8")
        else:
            markdown_text = args.markdown_text

        output_path = build_output_path(
            output=args.output or None,
            destination=args.destination,
            start_date=args.start_date,
            end_date=args.end_date,
        )
        output_path.parent.mkdir(parents=True, exist_ok=True)
        convert_markdown_to_docx(markdown_text, output_path)
        print(f"Wrote DOCX: {output_path}")
        return 0

    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    except Exception:
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    raise SystemExit(main())
