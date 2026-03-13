#!/usr/bin/env python3
"""Generate self-contained HTML DeFi ecosystem report from analyzed metrics JSON."""

import json
import os
import sys
from datetime import datetime, timezone

# Import section renderers — use importlib because filename contains hyphens
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location(
    "html_report_sections_renderer",
    os.path.join(os.path.dirname(__file__), "html-report-sections-renderer.py"),
)
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
REPORT_CSS = _mod.REPORT_CSS
render_header = _mod.render_header
render_overview_cards = _mod.render_overview_cards
render_protocols_table = _mod.render_protocols_table
render_dex_section = _mod.render_dex_section
render_summary_section = _mod.render_summary_section
render_footer = _mod.render_footer

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "output")


def generate_svg_tvl_chart(chart_points):
    """Build inline SVG line chart from 30-day TVL data points."""
    if len(chart_points) < 2:
        return '<p style="color:var(--muted);text-align:center">Insufficient history data</p>'

    W, H, PAD = 800, 180, 10
    values = [p["tvl"] for p in chart_points]
    min_v, max_v = min(values), max(values)
    if max_v == min_v:
        max_v = min_v * 1.01

    def to_x(i):
        return PAD + (i / (len(values) - 1)) * (W - 2 * PAD)

    def to_y(v):
        return H - PAD - ((v - min_v) / (max_v - min_v)) * (H - 2 * PAD)

    pts = [(to_x(i), to_y(v)) for i, v in enumerate(values)]
    line_d = "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area_d = line_d + f" L {pts[-1][0]:.1f},{H} L {pts[0][0]:.1f},{H} Z"

    def fmt(v):
        if v >= 1e9: return f"${v/1e9:.1f}B"
        if v >= 1e6: return f"${v/1e6:.1f}M"
        return f"${v:.0f}"

    mid_v = (min_v + max_v) / 2
    x0, y0 = pts[0]
    xn, yn = pts[-1]

    # Date labels for first and last point
    def unix_to_date(ts):
        return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%b %d")

    d_start = unix_to_date(chart_points[0]["date"]) if chart_points else ""
    d_end = unix_to_date(chart_points[-1]["date"]) if chart_points else ""

    return f"""<div class="chart-wrap" style="padding-right:56px">
<svg viewBox="0 0 {W} {H}" class="tvl-chart" preserveAspectRatio="none">
  <line x1="{PAD}" y1="{to_y(min_v + (max_v-min_v)*0.75):.1f}" x2="{W-PAD}" y2="{to_y(min_v + (max_v-min_v)*0.75):.1f}" class="grid-line"/>
  <line x1="{PAD}" y1="{to_y(mid_v):.1f}" x2="{W-PAD}" y2="{to_y(mid_v):.1f}" class="grid-line"/>
  <line x1="{PAD}" y1="{to_y(min_v + (max_v-min_v)*0.25):.1f}" x2="{W-PAD}" y2="{to_y(min_v + (max_v-min_v)*0.25):.1f}" class="grid-line"/>
  <path d="{area_d}" class="chart-area"/>
  <path d="{line_d}" class="chart-line"/>
  <circle cx="{x0:.1f}" cy="{y0:.1f}" r="4" class="chart-dot"/>
  <circle cx="{xn:.1f}" cy="{yn:.1f}" r="4" class="chart-dot-end"/>
  <text x="{x0:.1f}" y="{H}" fill="#8888a8" font-size="11" text-anchor="middle">{d_start}</text>
  <text x="{xn:.1f}" y="{H}" fill="#8888a8" font-size="11" text-anchor="middle">{d_end}</text>
</svg>
<div class="y-labels" style="padding-right:4px">
  <span>{fmt(max_v)}</span><span>{fmt(mid_v)}</span><span>{fmt(min_v)}</span>
</div></div>"""


def render_chart_section(d):
    chart_points = d["tvl"].get("chart_points", [])
    svg = generate_svg_tvl_chart(chart_points)
    days = len(chart_points)
    return f'<section><h2>TVL Trend ({days} Days)</h2>{svg}</section>'


def build_html(d):
    chain = d["chain"]
    body = "\n".join([
        render_header(d),
        render_overview_cards(d),
        render_chart_section(d),
        render_protocols_table(d),
        render_dex_section(d),
        render_summary_section(d),
        render_footer(d),
    ])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>DeFi Ecosystem Report — {chain}</title>
  <style>{REPORT_CSS}</style>
</head>
<body><main class="report">{body}</main></body>
</html>"""


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("--help", "-h"):
        print("Usage: python generate-defi-ecosystem-html-report-from-analyzed-json.py <chain_name>")
        print("\nGenerate self-contained HTML DeFi ecosystem report from analyzed metrics JSON.")
        print("Reads: output/analyzed-{chain}.json → Writes: output/defi-report-{chain}-{date}.html")
        sys.exit(0 if "--help" in sys.argv or "-h" in sys.argv else 1)

    chain = sys.argv[1]
    analyzed_path = os.path.join(OUTPUT_DIR, f"analyzed-{chain.lower()}.json")
    if not os.path.exists(analyzed_path):
        print(f"ERROR: Analyzed data not found at {analyzed_path}")
        print(f"Run analyze-defi-ecosystem-metrics-from-raw-json.py {chain} first.")
        sys.exit(1)

    print(f"\nGenerating HTML report for: {chain}")
    print("=" * 50)

    with open(analyzed_path) as f:
        d = json.load(f)

    chain_canonical = d["chain"]
    date_str = datetime.now(timezone.utc).strftime("%Y%m%d")
    out_name = f"defi-report-{chain_canonical.lower()}-{date_str}.html"
    out_path = os.path.join(OUTPUT_DIR, out_name)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    html = build_html(d)
    with open(out_path, "w") as f:
        f.write(html)

    print(f"Saved: {out_path}")
    print(f"\nOpen in browser:")
    print(f"  open '{out_path}'")


if __name__ == "__main__":
    main()
