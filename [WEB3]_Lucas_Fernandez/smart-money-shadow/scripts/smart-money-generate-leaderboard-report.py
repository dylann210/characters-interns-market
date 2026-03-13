#!/usr/bin/env python3
"""Generate HTML leaderboard from wallet score JSONs + detect consensus buy signals."""
import argparse
import json
import sys
from collections import defaultdict
from datetime import datetime, timezone
from html import escape
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
DEFAULT_OUTPUT = SCRIPT_DIR / "output"

TIER_BADGES = {
    "ELITE": "&#127942;",    # trophy
    "PROVEN": "&#129352;",   # silver medal
    "DECENT": "&#129353;",   # bronze medal
    "UNPROVEN": "&#9899;",   # black circle
}

STRENGTH_BADGES = {
    "STRONG": ("&#128308;", "#e74c3c"),    # red circle
    "MODERATE": ("&#128993;", "#f39c12"),   # yellow circle
    "WEAK": ("&#9898;", "#95a5a6"),         # white circle
}


def load_wallet_scores(input_dir):
    """Load all wallet-score-*.json files from directory."""
    input_path = Path(input_dir)
    if not input_path.exists():
        print(f"Error: Input directory not found: {input_dir}", file=sys.stderr)
        sys.exit(1)

    scores = []
    for f in sorted(input_path.glob("wallet-score-*.json")):
        try:
            data = json.loads(f.read_text())
            scores.append(data)
        except (json.JSONDecodeError, IOError) as e:
            print(f"  Warning: skipping {f.name}: {e}", file=sys.stderr)
    return scores


def detect_consensus_buys(wallets):
    """Find tokens held by >= 2 scored wallets (consensus signal)."""
    token_holders = defaultdict(list)
    for w in wallets:
        if w.get("score", 0) < 40:
            continue
        for trade in w.get("top_trades", []):
            token = trade.get("token", "")
            if token:
                token_holders[token].append({"wallet": w.get("wallet", "")[:8] + "...",
                    "tier": w.get("tier", "UNPROVEN"), "score": w.get("score", 0)})
    signals = []
    for token, holders in token_holders.items():
        if len(holders) < 2:
            continue
        elite_count = sum(1 for h in holders if h["tier"] == "ELITE")
        n = len(holders)
        if n >= 4 or (n >= 3 and elite_count >= 2):
            strength = "STRONG"
        elif n >= 3 or (n >= 2 and elite_count >= 1):
            strength = "MODERATE"
        else:
            strength = "WEAK"
        signals.append({"token": token, "holder_count": n, "elite_count": elite_count,
                        "combined_score": sum(h["score"] for h in holders),
                        "strength": strength, "holders": holders})
    signals.sort(key=lambda s: (s["holder_count"], s["combined_score"]), reverse=True)
    return signals


def generate_html(wallets, signals, date_str):
    """Generate self-contained HTML leaderboard report."""
    leaderboard_rows = ""
    for i, w in enumerate(wallets, 1):
        wd = w.get("wallet", "???")[:8] + "..."
        tier, score = w.get("tier", "UNPROVEN"), w.get("score", 0)
        badge, wr, ar = TIER_BADGES.get(tier, ""), w.get("win_rate", 0), w.get("avg_roi", 0)
        tt = w.get("top_trades", [{}])[0] if w.get("top_trades") else {}
        top_str = f"{tt.get('token','-')} ({tt.get('roi','-')})" if tt else "-"
        sc = "#e74c3c" if score >= 80 else ("#f39c12" if score >= 60 else ("#95a5a6" if score >= 40 else "#555"))
        leaderboard_rows += (f'<tr><td>{i}</td><td><code>{escape(wd)}</code></td>'
            f'<td style="color:{sc};font-weight:bold">{score}</td><td>{badge} {escape(tier)}</td>'
            f'<td>{wr:.0%}</td><td>{ar:.1f}x</td><td>{escape(top_str)}</td></tr>')
    if not wallets:
        leaderboard_rows = '<tr><td colspan="7" style="text-align:center;color:#666;padding:2em">No wallet scores found.</td></tr>'
    signal_rows = ""
    for s in signals:
        bh, color = STRENGTH_BADGES.get(s["strength"], ("", "#555"))
        hl = ", ".join(f"{h['wallet']} ({h['tier']})" for h in s["holders"])
        signal_rows += (f'<tr><td><strong>{escape(s["token"])}</strong></td><td>{s["holder_count"]}</td>'
            f'<td style="color:{color};font-weight:bold">{bh} {escape(s["strength"])}</td>'
            f'<td>{s["combined_score"]}</td><td><small>{escape(hl)}</small></td></tr>')
    if not signals:
        signal_rows = '<tr><td colspan="5" style="text-align:center;color:#666;padding:2em">No consensus signals.</td></tr>'

    css = ("*{margin:0;padding:0;box-sizing:border-box}"
           "body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;background:#0a0a0a;color:#e0e0e0;padding:1.5em;max-width:1200px;margin:0 auto}"
           "h1{color:#FF4D00;margin-bottom:.2em;font-size:1.6em}"
           "h2{color:#FF4D00;margin:1.5em 0 .5em;font-size:1.2em;border-bottom:1px solid #333;padding-bottom:.3em}"
           ".sub{color:#888;margin-bottom:1.5em;font-size:.9em}"
           "table{width:100%;border-collapse:collapse;margin-bottom:1.5em}"
           "th{background:#1a1a1a;color:#FF4D00;padding:.6em;text-align:left;border-bottom:2px solid #333;font-size:.82em;white-space:nowrap}"
           "td{padding:.5em .6em;border-bottom:1px solid #1a1a1a;vertical-align:top;font-size:.85em}"
           "tr:hover{background:#111}code{background:#1a1a2e;padding:2px 5px;border-radius:3px;color:#5dade2;font-size:.9em}"
           "small{color:#777}.m{background:#111;border:1px solid #222;border-radius:6px;padding:1em;margin-top:1em;font-size:.82em;color:#aaa}"
           ".m h3{color:#FF4D00;font-size:.95em;margin-bottom:.5em}.m p{margin-bottom:.4em}"
           ".ft{color:#555;font-size:.78em;border-top:1px solid #222;padding-top:1em;margin-top:2em}")
    d = escape(date_str)
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1.0">'
            f'<title>Smart Money Leaderboard &mdash; {d}</title><style>{css}</style></head><body>'
            f'<h1>Smart Money Leaderboard</h1>'
            f'<p class="sub">Generated {d} UTC &bull; {len(wallets)} wallets &bull; {len(signals)} consensus signals</p>'
            f'<h2>Wallet Rankings</h2><table><thead><tr>'
            f'<th>#</th><th>Wallet</th><th>Score</th><th>Tier</th><th>Win Rate</th><th>Avg ROI</th><th>Top Trade</th>'
            f'</tr></thead><tbody>{leaderboard_rows}</tbody></table>'
            f'<h2>Consensus Buy Signals</h2><table><thead><tr>'
            f'<th>Token</th><th># Wallets</th><th>Strength</th><th>Combined Score</th><th>Wallets</th>'
            f'</tr></thead><tbody>{signal_rows}</tbody></table>'
            f'<div class="m"><h3>Methodology</h3>'
            f'<p><strong>Scoring (100 pts):</strong> Win Rate (30) + Avg ROI (25) + Entry Timing (25) + Consistency (20)</p>'
            f'<p><strong>Tiers:</strong> ELITE (80-100) | PROVEN (60-79) | DECENT (40-59) | UNPROVEN (0-39)</p>'
            f'<p><strong>Consensus:</strong> Token held by &ge;2 wallets score &ge;40. STRONG (&ge;4 or 3+2 ELITE), MODERATE (&ge;3 or 2+ELITE), WEAK.</p>'
            f'<p><strong>Data:</strong> Solscan + DexScreener free APIs.</p></div>'
            f'<div class="ft">Smart Money Shadow &mdash; OpenClaw &bull; Solscan &amp; DexScreener</div>'
            f'</body></html>')


def main():
    parser = argparse.ArgumentParser(
        description="Generate HTML leaderboard from wallet score JSON files."
    )
    parser.add_argument(
        "input_dir", help="Directory containing wallet-score-*.json files"
    )
    parser.add_argument(
        "--output", default=str(DEFAULT_OUTPUT),
        help="Output directory (default: scripts/output/)"
    )
    args = parser.parse_args()

    # Load wallet scores
    print(f"Loading wallet scores from {args.input_dir}...")
    wallets = load_wallet_scores(args.input_dir)
    if not wallets:
        print("Warning: No wallet score files found", file=sys.stderr)

    # Sort by score descending
    wallets.sort(key=lambda w: w.get("score", 0), reverse=True)
    print(f"  Loaded {len(wallets)} wallets")

    # Detect consensus buys
    signals = detect_consensus_buys(wallets)
    print(f"  Detected {len(signals)} consensus buy signals")

    # Generate report
    date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    html = generate_html(wallets, signals, date_str)

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    date_slug = datetime.now().strftime("%Y%m%d")
    out_path = output_dir / f"smart-money-leaderboard-{date_slug}.html"
    out_path.write_text(html, encoding="utf-8")
    print(f"\nReport saved: {out_path}")


if __name__ == "__main__":
    main()
