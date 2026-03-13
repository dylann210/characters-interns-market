#!/usr/bin/env python3
"""HTML template for snipe potential report. Dark theme, sortable table."""
from datetime import datetime, timezone
from html import escape


def build_row(i, token, scoring):
    """Build single HTML table row."""
    bd = scoring["breakdown"]
    mint = token.get("mint", "")
    mint_short = mint[:6] + "..." + mint[-4:] if len(mint) > 12 else mint
    sym = escape(token.get("symbol", "?"))
    name = escape(token.get("name", "Unknown"))
    c = scoring["color"]
    return (
        f"<tr><td>{i}</td>"
        f"<td><strong>{sym}</strong><br><small>{name}</small></td>"
        f'<td><a href="https://pump.fun/coin/{escape(mint)}" target="_blank">{mint_short}</a></td>'
        f'<td style="color:{c};font-weight:bold">{scoring["score"]}</td>'
        f'<td style="color:{c}">{scoring["rating"]}</td>'
        f"<td>{token.get('bonding_curve_progress', 0):.1f}%</td>"
        f"<td>${token.get('market_cap', 0):,.0f}</td>"
        f"<td>{bd['creator']}/25</td>"
        f"<td><small>BC:{bd['bonding_curve']} CR:{bd['creator']} "
        f"HD:{bd['holders']} MO:{bd['momentum']}</small></td></tr>"
    )


def generate_html(scored_tokens, meta):
    """Generate self-contained dark theme HTML report."""
    dt = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    rows = "\n".join(
        build_row(i, item["token"], item["scoring"])
        for i, item in enumerate(scored_tokens, 1)
    )
    if not scored_tokens:
        rows = ('<tr><td colspan="9" style="text-align:center;padding:2em;'
                'color:#888">No tokens found.</td></tr>')

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Pump.fun Snipe Report — {dt}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;background:#0a0a0a;color:#e0e0e0;padding:1.5em}}
h1{{color:#00ff88;margin-bottom:.2em;font-size:1.5em}}
.m{{color:#888;margin-bottom:1.5em;font-size:.85em}}
.lg{{display:flex;gap:1.5em;margin-bottom:1em;font-size:.8em}}
table{{width:100%;border-collapse:collapse}}
th{{background:#111;color:#00ff88;padding:.6em;text-align:left;border-bottom:2px solid #333;font-size:.8em;cursor:pointer}}
th:hover{{background:#1a1a1a}}
td{{padding:.5em;border-bottom:1px solid #1a1a1a;font-size:.82em;vertical-align:top}}
tr:hover{{background:#0d0d0d}}
a{{color:#5dade2;text-decoration:none}}a:hover{{text-decoration:underline}}
small{{color:#777}}
.ft{{color:#555;font-size:.75em;border-top:1px solid #222;padding-top:.8em;margin-top:1.5em}}
</style>
<script>
function st(n){{const t=document.querySelector("table"),r=Array.from(t.querySelectorAll("tbody tr")),d=t.dataset.sd==="asc"?"desc":"asc";t.dataset.sd=d;r.sort((a,b)=>{{let av=parseFloat(a.cells[n].textContent.replace(/[^0-9.-]/g,""))||0,bv=parseFloat(b.cells[n].textContent.replace(/[^0-9.-]/g,""))||0;return d==="asc"?av-bv:bv-av}});const tb=t.querySelector("tbody");r.forEach(x=>tb.appendChild(x))}}
</script></head><body>
<h1>Pump.fun Snipe Potential Report</h1>
<p class="m">Generated {dt} | Tokens: {meta['total']} | Window: {meta['hours']}h</p>
<div class="lg"><span style="color:#e74c3c">HIGH (75+)</span><span style="color:#f39c12">MEDIUM (50-74)</span><span style="color:#95a5a6">LOW (25-49)</span><span style="color:#555">AVOID (&lt;25)</span></div>
<table data-sd="desc"><thead><tr>
<th onclick="st(0)">#</th><th>Token</th><th>Mint</th><th onclick="st(3)">Score</th><th>Rating</th><th onclick="st(5)">Bonding %</th><th onclick="st(6)">Market Cap</th><th onclick="st(7)">Creator</th><th>Breakdown</th>
</tr></thead><tbody>
{rows}
</tbody></table>
<div class="ft">Scoring: BC(25)+CR(25)+HD(25)+MO(25)=100. Red flag penalties applied. Click headers to sort.</div>
</body></html>"""
