#!/usr/bin/env python3
"""Convert Markdown viral content analysis to a formatted DOCX report.

Input:  --markdown-file <path> or --markdown-text <string>
Output: --output <path.docx> (defaults to viral-report-YYYYMMDD.docx)

Supports sections: Hook Analysis, Emotional Arc, Content Structure,
Hook Templates, Adaptation Playbook, Pattern Formula, etc.
Dependencies: python-docx
"""
from __future__ import annotations
import argparse, re, sys
from datetime import date
from pathlib import Path

_IMG_MD_RE = re.compile(r"!\[.*?\]\(.*?\)", re.DOTALL)
_IMG_HTML_RE = re.compile(r"<img\b[^>]*>", re.IGNORECASE | re.DOTALL)
_INLINE_RE = re.compile(r"(\*\*.*?\*\*|\*.*?\*|`.*?`)")


def _get_docx():
    try:
        from docx import Document
        from docx.shared import Pt
        return Document, Pt
    except ImportError:
        print("Error: python-docx not installed. Run: pip install python-docx", file=sys.stderr)
        sys.exit(1)


def _apply_inline(paragraph, text: str) -> None:
    """Parse **bold**, *italic*, `code` inline markers and add styled runs."""
    for part in _INLINE_RE.split(text):
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            paragraph.add_run(part[2:-2]).bold = True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            paragraph.add_run(part[1:-1]).italic = True
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            run = paragraph.add_run(part[1:-1])
            run.font.name = "Courier New"
        else:
            paragraph.add_run(part)


def _is_table_row(line: str) -> bool:
    return line.startswith("|") and line.endswith("|")


def _is_table_sep(line: str) -> bool:
    return _is_table_row(line) and re.fullmatch(r"[\|\s\-:]+", line) is not None


def _parse_cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip("|").split("|")]


def convert_markdown_to_docx(markdown_text: str, output_path: Path) -> None:
    Document, Pt = _get_docx()
    md = _IMG_HTML_RE.sub("", _IMG_MD_RE.sub("", markdown_text))
    lines = md.splitlines()
    doc = Document()

    i = 0
    while i < len(lines):
        s = lines[i].strip()

        # Headings
        for lvl, prefix in [(1, "# "), (2, "## "), (3, "### "), (4, "#### ")]:
            if s.startswith(prefix):
                doc.add_heading(s[len(prefix):].strip(), level=lvl)
                break
        else:
            # Horizontal rule
            if re.fullmatch(r"-{3,}|_{3,}|\*{3,}", s):
                doc.add_paragraph("─" * 40)

            # Tables
            elif _is_table_row(s):
                tbl_lines = []
                while i < len(lines) and _is_table_row(lines[i].strip()):
                    tbl_lines.append(lines[i].strip())
                    i += 1
                rows = [r for r in tbl_lines if not _is_table_sep(r)]
                if rows:
                    ncols = max(len(_parse_cells(r)) for r in rows)
                    table = doc.add_table(rows=len(rows), cols=ncols)
                    table.style = "Table Grid"
                    for ri, rt in enumerate(rows):
                        cells = _parse_cells(rt)
                        for ci in range(ncols):
                            cell = table.cell(ri, ci)
                            cell.text = ""
                            _apply_inline(cell.paragraphs[0], cells[ci] if ci < len(cells) else "")
                            if ri == 0:
                                for run in cell.paragraphs[0].runs:
                                    run.bold = True
                i -= 1  # compensate for outer i += 1

            # Unordered list
            elif re.match(r"^[-*+] ", s):
                _apply_inline(doc.add_paragraph(style="List Bullet"), s[2:])

            # Ordered list
            elif re.match(r"^\d+\. ", s):
                _apply_inline(doc.add_paragraph(style="List Number"), re.sub(r"^\d+\. ", "", s))

            # Blockquote
            elif s.startswith("> "):
                para = doc.add_paragraph()
                para.paragraph_format.left_indent = Pt(24)
                _apply_inline(para, s[2:])

            # Normal paragraph (skip blanks)
            elif s:
                _apply_inline(doc.add_paragraph(), s)

        i += 1

    doc.save(str(output_path))


def main() -> int:
    try:
        parser = argparse.ArgumentParser(description="Convert Markdown viral analysis to DOCX.")
        inp = parser.add_mutually_exclusive_group(required=True)
        inp.add_argument("--markdown-file", help="Path to .md input file.")
        inp.add_argument("--markdown-text", help="Markdown string passed directly.")
        parser.add_argument("--output", default="", help="Output .docx path.")
        args = parser.parse_args()

        if args.markdown_file:
            md_path = Path(args.markdown_file).expanduser().resolve()
            if not md_path.is_file():
                print(f"Error: file not found: {md_path}", file=sys.stderr)
                return 2
            markdown_text = md_path.read_text(encoding="utf-8")
        else:
            markdown_text = args.markdown_text

        if args.output:
            output_path = Path(args.output).expanduser().resolve()
            if output_path.suffix.lower() != ".docx":
                print("Error: --output must be a .docx file.", file=sys.stderr)
                return 2
        else:
            output_path = Path.cwd() / f"viral-report-{date.today().isoformat()}.docx"

        output_path.parent.mkdir(parents=True, exist_ok=True)
        convert_markdown_to_docx(markdown_text, output_path)
        print(f"Wrote DOCX: {output_path}")
        return 0
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    except Exception:
        import traceback; traceback.print_exc(); return 1


if __name__ == "__main__":
    raise SystemExit(main())
