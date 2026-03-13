#!/usr/bin/env python3
"""
Prediction Market Due Diligence Report Generator
Formats LLM analysis JSON into a self-contained HTML report.

Usage:
  echo '{"market":"...","bull_case":[...],...}' | python3 generate-dd-report.py
  python3 generate-dd-report.py --input analysis.json --output dd-report.html
"""

import argparse
import html
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
OUTPUT_DIR = SCRIPT_DIR.parent / "output"

REQUIRED_FIELDS = [
    "market", "resolution_date", "resolution_criteria",
    "current_market_price", "bull_case", "bear_case",
    "probability_estimate", "edge", "verdict"
]

STRENGTH_COLORS = {
    "strong": ("#166534", "#dcfce7"),   # green
    "moderate": ("#854d0e", "#fef9c3"), # yellow
    "weak": ("#991b1b", "#fee2e2"),     # red
}


def validate_input(data: dict) -> list[str]:
    """Return list of missing or empty required fields."""
    errors = [f for f in REQUIRED_FIELDS if f not in data]
    for side in ("bull_case", "bear_case"):
        if side in data and isinstance(data[side], list) and len(data[side]) == 0:
            errors.append(f"{side} (empty array — need at least 1 argument)")
    return errors


def load_input(args) -> dict:
    """Load JSON from --input file or stdin."""
    if args.input:
        try:
            with open(args.input) as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Error: File not found: {args.input}", file=sys.stderr)
            sys.exit(1)
        except json.JSONDecodeError as e:
            print(f"Error: Invalid JSON in {args.input}: {e}", file=sys.stderr)
            sys.exit(1)

    # Read from stdin
    if sys.stdin.isatty():
        print("Usage: echo '{...}' | python3 generate-dd-report.py", file=sys.stderr)
        print("       python3 generate-dd-report.py --input analysis.json", file=sys.stderr)
        sys.exit(2)

    raw = sys.stdin.read().strip()
    if not raw:
        print("Error: Empty input from stdin", file=sys.stderr)
        print("Usage: echo '{...}' | python3 generate-dd-report.py", file=sys.stderr)
        print("       python3 generate-dd-report.py --input analysis.json", file=sys.stderr)
        sys.exit(2)

    try:
        return json.loads(raw)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON from stdin: {e}", file=sys.stderr)
        sys.exit(1)


def esc(text) -> str:
    """HTML-escape text."""
    return html.escape(str(text))


BEAR_STRENGTH_COLORS = {
    "strong": ("#991b1b", "#fee2e2"),   # red (strong bear = dangerous)
    "moderate": ("#854d0e", "#fef9c3"), # yellow
    "weak": ("#166534", "#dcfce7"),     # green (weak bear = less threatening)
}


def build_case_rows(cases: list[dict], is_bear: bool = False) -> str:
    """Build HTML table rows for bull/bear case arguments."""
    palette = BEAR_STRENGTH_COLORS if is_bear else STRENGTH_COLORS
    rows = []
    for c in cases:
        strength = c.get("strength", "moderate").lower()
        fg, bg = palette.get(strength, ("#374151", "#f3f4f6"))
        rows.append(
            f'<tr style="background:{bg}">'
            f'<td>{esc(c.get("argument", ""))}</td>'
            f'<td>{esc(c.get("evidence", ""))}</td>'
            f'<td>{esc(c.get("source", "N/A"))}</td>'
            f'<td style="color:{fg};font-weight:700;text-transform:uppercase">'
            f'{esc(strength)}</td></tr>'
        )
    return "\n".join(rows)


def build_html(data: dict) -> str:
    """Assemble the full HTML report from analysis data."""
    market = esc(data["market"])
    res_date = esc(data["resolution_date"])
    res_criteria = esc(data["resolution_criteria"])
    mkt_price = float(data["current_market_price"])
    prob = float(data["probability_estimate"])
    edge_val = float(data["edge"])
    verdict = esc(data["verdict"])
    base_rate = esc(data.get("base_rate", "N/A"))
    uncertainties = data.get("key_uncertainties", [])
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    # Edge color: green if positive, red if negative
    edge_color = "#166534" if edge_val >= 0 else "#991b1b"
    edge_sign = "+" if edge_val >= 0 else ""

    # Verdict box color based on verdict type
    verdict_raw = data["verdict"].upper()
    if verdict_raw.startswith("BET YES"):
        verdict_css = "box-verdict-yes"
    elif verdict_raw.startswith("BET NO"):
        verdict_css = "box-verdict-no"
    else:
        verdict_css = "box-verdict-skip"

    unc_items = "\n".join(f"<li>{esc(u)}</li>" for u in uncertainties)

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>DD Report: {market}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;
  line-height:1.6;max-width:900px;margin:0 auto;padding:2rem;
  color:#1f2937;background:#fafafa}}
h1{{font-size:1.5rem;margin-bottom:.25rem}}
h2{{font-size:1.15rem;margin:1.5rem 0 .75rem;border-bottom:2px solid #e5e7eb;padding-bottom:.25rem}}
.meta{{color:#6b7280;font-size:.9rem;margin-bottom:1.5rem}}
.box{{border:1px solid #d1d5db;border-radius:8px;padding:1rem;margin:.75rem 0}}
.box-highlight{{background:#eff6ff;border-color:#93c5fd}}
.box-verdict-yes{{background:#f0fdf4;border-color:#86efac}}
.box-verdict-no{{background:#fef2f2;border-color:#fca5a5}}
.box-verdict-skip{{background:#f9fafb;border-color:#d1d5db}}
table{{width:100%;border-collapse:collapse;margin:.5rem 0;font-size:.9rem}}
th{{text-align:left;padding:.5rem;background:#f9fafb;border-bottom:2px solid #e5e7eb}}
td{{padding:.5rem;border-bottom:1px solid #e5e7eb}}
ul{{padding-left:1.25rem}}
li{{margin:.25rem 0}}
.edge{{font-size:1.25rem;font-weight:700}}
.grid{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:.75rem;text-align:center}}
.grid div{{background:#fff;border:1px solid #e5e7eb;border-radius:6px;padding:.75rem}}
.grid .label{{font-size:.75rem;color:#6b7280;text-transform:uppercase}}
.grid .value{{font-size:1.25rem;font-weight:700}}
footer{{margin-top:2rem;padding-top:1rem;border-top:1px solid #e5e7eb;
  font-size:.8rem;color:#9ca3af}}
@media(prefers-color-scheme:dark){{
  body{{background:#111827;color:#e5e7eb}}
  .box{{border-color:#374151;background:#1f2937}}
  .box-highlight{{background:#1e3a5f;border-color:#3b82f6}}
  .box-verdict-yes{{background:#14532d;border-color:#22c55e}}
  .box-verdict-no{{background:#450a0a;border-color:#ef4444}}
  .box-verdict-skip{{background:#1f2937;border-color:#4b5563}}
  th{{background:#1f2937;border-color:#374151}}
  td{{border-color:#374151}}
  .grid div{{background:#1f2937;border-color:#374151}}
  footer{{border-color:#374151}}
}}
</style></head><body>
<h1>{market}</h1>
<p class="meta">Resolution: {res_date} &mdash; {res_criteria}</p>

<h2>Base Rate</h2>
<div class="box box-highlight"><strong>{base_rate}</strong></div>

<h2>Bull Case</h2>
<table><tr><th>Argument</th><th>Evidence</th><th>Source</th><th>Strength</th></tr>
{build_case_rows(data.get("bull_case", []))}
</table>

<h2>Bear Case</h2>
<table><tr><th>Argument</th><th>Evidence</th><th>Source</th><th>Strength</th></tr>
{build_case_rows(data.get("bear_case", []), is_bear=True)}
</table>

<h2>Key Uncertainties</h2>
<ul>{unc_items if unc_items else "<li>None specified</li>"}</ul>

<h2>Verdict</h2>
<div class="box {verdict_css}">
<div class="grid">
  <div><div class="label">Probability Est.</div><div class="value">{prob:.0%}</div></div>
  <div><div class="label">Market Price</div><div class="value">{mkt_price:.0%}</div></div>
  <div><div class="label">Edge</div>
    <div class="value edge" style="color:{edge_color}">{edge_sign}{edge_val:.0%}</div></div>
</div>
<p style="margin-top:1rem;font-weight:600;font-size:1.1rem">{verdict}</p>
</div>

<footer>
<p>Generated {now} &bull; Analysis only, not financial advice.</p>
</footer>
</body></html>"""


def main():
    parser = argparse.ArgumentParser(
        description="Generate DD report HTML from LLM analysis JSON"
    )
    parser.add_argument("--input", "-i", help="Path to JSON input file")
    parser.add_argument("--output", "-o", help="Path for HTML output (default: stdout)")
    args = parser.parse_args()

    data = load_input(args)

    missing = validate_input(data)
    if missing:
        print(f"Error: Missing required fields: {', '.join(missing)}", file=sys.stderr)
        sys.exit(2)

    report_html = build_html(data)

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(report_html, encoding="utf-8")
        print(f"Report saved to {out_path}", file=sys.stderr)
    else:
        print(report_html)


if __name__ == "__main__":
    main()
