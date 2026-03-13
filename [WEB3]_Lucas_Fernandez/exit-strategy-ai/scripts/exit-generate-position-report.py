#!/usr/bin/env python3
"""
Generate self-contained HTML dashboard from position health JSON files.
Reads position-health-*.json, sorts by danger level, outputs dark-theme report.

Usage:
  python3 exit-generate-position-report.py scripts/output/
  python3 exit-generate-position-report.py scripts/output/ --output ./reports/
"""
import argparse, glob, json, os, sys
from datetime import datetime, timezone
from html import escape
from pathlib import Path

SIGNALS = {
    "HEALTHY": ("#00b894", "rgba(0,184,148,0.1)"),
    "CAUTION": ("#fdcb6e", "rgba(253,203,110,0.1)"),
    "WARNING": ("#e17055", "rgba(225,112,85,0.1)"),
    "DANGER":  ("#d63031", "rgba(214,48,49,0.1)"),
    "DUMP":    ("#636e72", "rgba(99,110,114,0.2)"),
}


def load_positions(input_dir):
    """Load and sort all position-health-*.json (lowest score first)."""
    positions = []
    for fp in glob.glob(os.path.join(input_dir, "position-health-*.json")):
        try:
            with open(fp) as f:
                positions.append(json.load(f))
        except (json.JSONDecodeError, OSError) as e:
            print(f"Skip {fp}: {e}", file=sys.stderr)
    return sorted(positions, key=lambda p: p.get("health_score", 0))


def fmt_price(v):
    if not v: return "$0"
    if v < 0.0001: return f"${v:.8f}"
    if v < 1: return f"${v:.6f}"
    return f"${v:,.2f}" if v >= 1000 else f"${v:.4f}"


def get_action(pos):
    sig, flags, lvl = pos.get("signal", ""), pos.get("red_flags", []), pos.get("exit_levels")
    if sig == "DUMP" or "LIQUIDITY_RUG_RISK" in flags: return "EXIT IMMEDIATELY"
    if sig == "DANGER": return "Set tight SL, prepare exit"
    if sig == "WARNING": return "Monitor closely, tighten SL"
    if lvl:
        roi = lvl.get("current_roi_pct", 0)
        if roi >= 900: return "Take profit at TP3"
        if roi >= 400: return "Take profit at TP2"
        if roi >= 100: return "Take partial at TP1"
    return "Hold position" if sig == "HEALTHY" else "Monitor"


def build_row(pos):
    sig = pos.get("signal", "UNKNOWN")
    color, bg = SIGNALS.get(sig, ("#636e72", "transparent"))
    sym = escape(pos.get("token_symbol", "???"))
    mint = escape(pos.get("token_mint", "")[:8])
    price = fmt_price(pos.get("current_price_usd", 0))
    score = pos.get("health_score", 0)
    flags = pos.get("red_flags", [])
    flags_h = " ".join(f'<span class="flag">{escape(f)}</span>' for f in flags) or '<span class="m">-</span>'
    lvl = pos.get("exit_levels")
    roi_h = '<span class="m">-</span>'
    exit_h = '<span class="m">-</span>'
    if lvl:
        roi = lvl.get("current_roi_pct", 0)
        cls = "g" if roi > 0 else "r"
        sign = "+" if roi > 0 else ""
        roi_h = f'<span class="{cls}">{sign}{roi:.1f}%</span>'
        exit_h = f'TP1:{fmt_price(lvl["tp1"])} TP2:{fmt_price(lvl["tp2"])} SL:{fmt_price(lvl["sl"])}'
    action = escape(get_action(pos))
    return (f'<tr style="background:{bg}"><td><b>{sym}</b><br><span class="m">{mint}...</span></td>'
            f'<td>{price}</td><td>{roi_h}</td>'
            f'<td><span class="pill" style="background:{color}">{score}</span></td>'
            f'<td style="color:{color}">{sig}</td><td class="fc">{flags_h}</td>'
            f'<td class="ec">{exit_h}</td><td><b>{action}</b></td></tr>')


def build_overview_bar(positions):
    counts = {}
    for p in positions:
        s = p.get("signal", "?")
        counts[s] = counts.get(s, 0) + 1
    total = len(positions)
    segs = ""
    for sig in ["HEALTHY", "CAUTION", "WARNING", "DANGER", "DUMP"]:
        n = counts.get(sig, 0)
        if n:
            segs += f'<div class="bs" style="width:{n/total*100}%;background:{SIGNALS[sig][0]}">{n} {sig}</div>'
    return f'<div class="ob">{segs}</div>'


def build_actions(positions):
    items = ""
    for p in positions:
        sig = p.get("signal", "")
        if sig == "HEALTHY": continue
        color = SIGNALS.get(sig, ("#636e72",))[0]
        sym = escape(p.get("token_symbol", "???"))
        items += f'<li><span style="color:{color}">({sig})</span> <b>{sym}</b>: {escape(get_action(p))}</li>'
    return items or '<li class="m">All positions healthy.</li>'


def generate_html(positions):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    rows = "\n".join(build_row(p) for p in positions)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Exit Strategy Report - {now}</title>
<style>
:root{{--bg:#0d1117;--c:#161b22;--bd:#30363d;--t:#e6edf3;--mt:#8b949e;--ac:#e94560}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:system-ui,sans-serif;background:var(--bg);color:var(--t);line-height:1.6;padding:24px;max-width:1100px;margin:0 auto}}
h1{{font-size:24px;margin-bottom:4px}}.sub{{color:var(--mt);font-size:13px;margin-bottom:24px}}
.ob{{display:flex;border-radius:6px;overflow:hidden;height:32px;margin-bottom:24px;font-size:12px;font-weight:600}}
.bs{{display:flex;align-items:center;justify-content:center;color:#fff;min-width:60px}}
.card{{background:var(--c);border:1px solid var(--bd);border-radius:8px;padding:20px;margin-bottom:20px}}
.card h2{{font-size:14px;text-transform:uppercase;color:var(--ac);letter-spacing:1px;margin-bottom:16px}}
table{{width:100%;border-collapse:collapse;font-size:13px}}
th{{text-align:left;padding:10px 8px;border-bottom:2px solid var(--bd);color:var(--mt);font-size:11px;text-transform:uppercase}}
td{{padding:10px 8px;border-bottom:1px solid var(--bd);vertical-align:top}}
tr:hover{{background:#1c2333}}
.pill{{display:inline-block;padding:2px 10px;border-radius:12px;color:#fff;font-weight:700;font-size:13px}}
.flag{{background:rgba(225,112,85,0.2);color:#e17055;padding:1px 6px;border-radius:3px;font-size:11px;margin:1px;display:inline-block}}
.fc{{max-width:160px}}.ec{{font-size:11px;color:var(--mt);max-width:180px}}
.g{{color:#00b894}}.r{{color:#e17055}}.m{{color:var(--mt)}}
.al ul{{list-style:none;padding:0}}.al li{{padding:6px 0;font-size:14px;border-bottom:1px solid var(--bd)}}
footer{{text-align:center;padding:20px 0;color:var(--mt);font-size:11px;border-top:1px solid var(--bd);margin-top:24px}}
@media(max-width:900px){{table{{font-size:11px}}.ec,.fc{{display:none}}}}
</style></head><body>
<h1>Exit Strategy Dashboard</h1>
<p class="sub">{len(positions)} positions | Generated {now}</p>
{build_overview_bar(positions)}
<div class="card"><h2>Position Table</h2><div style="overflow-x:auto"><table>
<thead><tr><th>Token</th><th>Price</th><th>ROI</th><th>Health</th><th>Signal</th><th>Red Flags</th><th>Exit Levels</th><th>Action</th></tr></thead>
<tbody>{rows}</tbody></table></div></div>
<div class="card al"><h2>Action Items</h2><ul>{build_actions(positions)}</ul></div>
<footer>Generated by exit-strategy-ai | Sources: DexScreener, Solscan | {now}</footer>
</body></html>'''


def main():
    parser = argparse.ArgumentParser(description="Generate HTML exit strategy report.")
    parser.add_argument("input_dir", help="Directory with position-health-*.json files")
    parser.add_argument("--output", default=None, help="Output directory (default: input_dir)")
    args = parser.parse_args()

    if not os.path.isdir(args.input_dir):
        print(f"Error: '{args.input_dir}' is not a directory", file=sys.stderr)
        sys.exit(1)

    positions = load_positions(args.input_dir)
    if not positions:
        print("Error: No position-health-*.json files found", file=sys.stderr)
        sys.exit(1)

    print(f"Loaded {len(positions)} positions")
    html = generate_html(positions)

    out_dir = Path(args.output) if args.output else Path(args.input_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"exit-report-{datetime.now(timezone.utc).strftime('%Y%m%d')}.html"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()
