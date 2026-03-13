#!/usr/bin/env python3
"""Generate standalone HTML dashboard from Google Trends JSON data.
Dependencies: none (pure Python, Chart.js via CDN). Input: JSON + optional markdown analysis.
"""
import argparse, json, sys
from pathlib import Path


def load_input(value: str) -> str:
    p = Path(value)
    return p.read_text(encoding="utf-8") if p.exists() else value


def escape_html(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build_trend_line_js(data: dict) -> str:
    """Build Chart.js config for interest-over-time line chart."""
    # Single keyword (analyze mode)
    if "interest_over_time" in data and isinstance(data["interest_over_time"], list):
        points = data["interest_over_time"]
        labels = json.dumps([p["date"] for p in points])
        values = json.dumps([p["value"] for p in points])
        keyword = escape_html(data.get("keyword", "Keyword"))
        return f"""
        new Chart(document.getElementById('trendLine'), {{
            type: 'line',
            data: {{
                labels: {labels},
                datasets: [{{ label: '{keyword}', data: {values},
                    borderColor: '#6366f1', backgroundColor: 'rgba(99,102,241,0.1)',
                    fill: true, tension: 0.3 }}]
            }},
            options: {{ responsive: true, plugins: {{ title: {{ display: true, text: 'Interest Over Time' }} }},
                scales: {{ x: {{ display: true, ticks: {{ maxTicksLimit: 12 }} }} }} }}
        }});"""

    # Multi-keyword (compare mode)
    if "interest_over_time" in data and isinstance(data["interest_over_time"], dict):
        colors = ["#6366f1", "#f43f5e", "#10b981", "#f59e0b", "#8b5cf6"]
        datasets = []
        all_dates = []
        for i, (kw, points) in enumerate(data["interest_over_time"].items()):
            if not all_dates and points:
                all_dates = [p["date"] for p in points]
            color = colors[i % len(colors)]
            datasets.append(f"""{{ label: '{escape_html(kw)}', data: {json.dumps([p["value"] for p in points])},
                borderColor: '{color}', backgroundColor: '{color}22', fill: false, tension: 0.3 }}""")
        labels = json.dumps(all_dates)
        ds_str = ",\n".join(datasets)
        return f"""
        new Chart(document.getElementById('trendLine'), {{
            type: 'line',
            data: {{ labels: {labels}, datasets: [{ds_str}] }},
            options: {{ responsive: true, plugins: {{ title: {{ display: true, text: 'Interest Comparison' }} }},
                scales: {{ x: {{ display: true, ticks: {{ maxTicksLimit: 12 }} }} }} }}
        }});"""
    return ""


def build_geo_bar_js(data: dict) -> str:
    """Build Chart.js horizontal bar chart for geo breakdown."""
    geo = data.get("interest_by_region", [])
    if not geo:
        return ""
    labels = json.dumps([g["region"] for g in geo[:10]])
    values = json.dumps([g["value"] for g in geo[:10]])
    return f"""
    new Chart(document.getElementById('geoBar'), {{
        type: 'bar',
        data: {{
            labels: {labels},
            datasets: [{{ label: 'Interest by Region', data: {values},
                backgroundColor: '#6366f180', borderColor: '#6366f1', borderWidth: 1 }}]
        }},
        options: {{ indexAxis: 'y', responsive: true,
            plugins: {{ title: {{ display: true, text: 'Interest by Region' }} }} }}
    }});"""


def build_related_table(data: dict) -> str:
    """Build HTML table for related queries."""
    rq = data.get("related_queries", {})
    top = rq.get("top", [])
    rising = rq.get("rising", [])
    if not top and not rising:
        return ""
    rows = ""
    for item in top[:8]:
        query = escape_html(str(item.get("query", "")))
        val = item.get("value", "")
        rows += f"<tr><td>{query}</td><td>{val}</td><td>Top</td></tr>\n"
    for item in rising[:8]:
        query = escape_html(str(item.get("query", "")))
        val = item.get("value", "")
        rows += f"<tr><td>{query}</td><td>{val}</td><td>Rising</td></tr>\n"
    return f"""<table><thead><tr><th>Query</th><th>Score</th><th>Type</th></tr></thead>
    <tbody>{rows}</tbody></table>"""


def markdown_to_html(text: str) -> str:
    """Minimal markdown to HTML (headings, bold, lists, paragraphs)."""
    lines = text.split("\n")
    html_lines = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("### "):
            html_lines.append(f"<h3>{escape_html(stripped[4:])}</h3>")
        elif stripped.startswith("## "):
            html_lines.append(f"<h2>{escape_html(stripped[3:])}</h2>")
        elif stripped.startswith("# "):
            html_lines.append(f"<h1>{escape_html(stripped[2:])}</h1>")
        elif stripped.startswith("- "):
            content = stripped[2:].replace("**", "<strong>", 1).replace("**", "</strong>", 1)
            html_lines.append(f"<li>{content}</li>")
        elif stripped:
            content = stripped.replace("**", "<strong>", 1).replace("**", "</strong>", 1)
            html_lines.append(f"<p>{content}</p>")
    return "\n".join(html_lines)


def build_html(data: dict, analysis_text: str) -> str:
    """Assemble the full HTML dashboard."""
    keyword = data.get("keyword", "") or ", ".join(data.get("keywords", []))
    title = f"Trend Radar: {escape_html(keyword)}" if keyword else "Trend Radar Dashboard"
    region = data.get("region", "")
    timeframe = data.get("timeframe", "")

    trend_js = build_trend_line_js(data)
    geo_js = build_geo_bar_js(data)
    related_html = build_related_table(data)
    analysis_html = markdown_to_html(analysis_text) if analysis_text else ""

    has_geo = bool(geo_js)
    geo_canvas = '<canvas id="geoBar" height="300"></canvas>' if has_geo else ""
    related_section = f'<div class="section"><h2>Related Queries</h2>{related_html}</div>' if related_html else ""
    analysis_section = f'<div class="section">{analysis_html}</div>' if analysis_html else ""
    meta_line = f"{region} | {timeframe}" if region else ""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4"></script>
<style>
  *{{margin:0;padding:0;box-sizing:border-box}}
  body{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;background:#0f172a;color:#e2e8f0;padding:24px;max-width:960px;margin:0 auto}}
  h1{{font-size:1.8rem;color:#fff;margin-bottom:4px}} h2{{font-size:1.2rem;color:#94a3b8;margin:16px 0 8px}} h3{{color:#a5b4fc;margin:12px 0 6px}}
  .meta{{color:#64748b;font-size:0.85rem;margin-bottom:24px}}
  .section{{background:#1e293b;border-radius:12px;padding:20px;margin-bottom:16px}}
  canvas{{max-height:350px}}
  table{{width:100%;border-collapse:collapse;margin-top:8px}} th,td{{text-align:left;padding:8px 12px;border-bottom:1px solid #334155}}
  th{{color:#94a3b8;font-size:0.8rem;text-transform:uppercase}} td{{color:#cbd5e1}}
  li{{margin-left:20px;margin-bottom:4px}} p{{margin-bottom:8px;line-height:1.6}}
  strong{{color:#a5b4fc}}
</style>
</head>
<body>
<h1>{title}</h1>
<p class="meta">{meta_line}</p>
<div class="section"><canvas id="trendLine" height="300"></canvas></div>
{f'<div class="section">{geo_canvas}</div>' if has_geo else ''}
{related_section}
{analysis_section}
<script>
{trend_js}
{geo_js}
</script>
</body>
</html>"""


def main():
    parser = argparse.ArgumentParser(description="Generate trend dashboard HTML from JSON data")
    parser.add_argument("--data-json", required=True, help="JSON string or path to JSON file")
    parser.add_argument("--analysis-text", default="", help="Markdown analysis string or path to .md file")
    parser.add_argument("--output", required=True, help="Output HTML file path")
    args = parser.parse_args()

    raw_json = load_input(args.data_json)
    try:
        data = json.loads(raw_json)
    except json.JSONDecodeError as e:
        print(f"Error: invalid JSON input — {e}", file=sys.stderr)
        sys.exit(1)

    analysis = load_input(args.analysis_text) if args.analysis_text else ""
    html = build_html(data, analysis)

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")
    print(json.dumps({"status": "success", "output": str(out_path), "size_bytes": len(html.encode())}))


if __name__ == "__main__":
    main()
