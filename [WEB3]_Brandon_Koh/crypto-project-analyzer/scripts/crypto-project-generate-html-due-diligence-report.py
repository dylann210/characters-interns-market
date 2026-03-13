#!/usr/bin/env python3
"""Generate self-contained HTML Due Diligence Report from fetched JSON data."""
import argparse
import glob
import json
import os
import sys
from datetime import datetime, timezone


# --- Risk Scoring ---

def score_market_health(cg):
    """Score market health dimension (max 25 pts)."""
    if not cg:
        return None, {}
    scores = {}

    # MC Rank
    rank = cg.get("market_cap_rank")
    if rank and rank <= 50:
        scores["mc_rank"] = 10
    elif rank and rank <= 200:
        scores["mc_rank"] = 7
    elif rank and rank <= 500:
        scores["mc_rank"] = 4
    else:
        scores["mc_rank"] = 0

    # Volume/MC ratio
    vol = cg.get("total_volume_usd") or 0
    mc = cg.get("market_cap_usd") or 1
    ratio = vol / mc if mc > 0 else 0
    if ratio > 0.10:
        scores["vol_mc_ratio"] = 8
    elif ratio > 0.05:
        scores["vol_mc_ratio"] = 6
    elif ratio > 0.01:
        scores["vol_mc_ratio"] = 3
    else:
        scores["vol_mc_ratio"] = 0

    # Exchange count
    ex_count = cg.get("exchange_count", 0)
    if ex_count > 20:
        scores["exchange_count"] = 7
    elif ex_count > 10:
        scores["exchange_count"] = 5
    elif ex_count > 3:
        scores["exchange_count"] = 2
    else:
        scores["exchange_count"] = 0

    return sum(scores.values()), scores


def score_onchain_health(eth):
    """Score on-chain health dimension (max 25 pts)."""
    if not eth:
        return None, {}
    scores = {}

    # Contract verified
    scores["contract_verified"] = 8 if eth.get("contract_verified") else 0

    # Holder concentration (simplified — need total supply context)
    # Use top10 token total as proxy; mark as partial if data limited
    scores["holder_concentration"] = 5  # Default mid-score without supply data

    # 30d tx activity
    tx_count = eth.get("tx_count_30d", 0)
    if tx_count > 10000:
        scores["tx_activity"] = 7
    elif tx_count > 1000:
        scores["tx_activity"] = 5
    elif tx_count > 100:
        scores["tx_activity"] = 2
    else:
        scores["tx_activity"] = 0

    return sum(scores.values()), scores


def score_defi_metrics(dl):
    """Score DeFi metrics dimension (max 25 pts)."""
    if not dl:
        return None, {}
    scores = {}

    # TVL size — guard against non-numeric values (e.g. list from bad data)
    tvl = dl.get("tvl") or 0
    if not isinstance(tvl, (int, float)):
        tvl = 0
    if tvl > 100_000_000:
        scores["tvl_size"] = 10
    elif tvl > 10_000_000:
        scores["tvl_size"] = 7
    elif tvl > 1_000_000:
        scores["tvl_size"] = 3
    else:
        scores["tvl_size"] = 0

    # TVL trend 7d
    change_7d = dl.get("change_7d") or 0
    if change_7d > 10:
        scores["tvl_trend"] = 8
    elif change_7d > 0:
        scores["tvl_trend"] = 5
    elif change_7d > -10:
        scores["tvl_trend"] = 2
    else:
        scores["tvl_trend"] = 0

    # Revenue 7d
    rev = dl.get("revenue_7d") or 0
    if rev > 100_000:
        scores["revenue"] = 7
    elif rev > 10_000:
        scores["revenue"] = 5
    elif rev > 0:
        scores["revenue"] = 2
    else:
        scores["revenue"] = 0

    return sum(scores.values()), scores


def score_dev_activity(gh):
    """Score development activity dimension (max 25 pts)."""
    if not gh:
        return None, {}
    scores = {}

    # Commits 30d
    commits = gh.get("commit_count_30d", 0)
    if commits > 50:
        scores["commits"] = 10
    elif commits > 20:
        scores["commits"] = 7
    elif commits > 5:
        scores["commits"] = 3
    else:
        scores["commits"] = 0

    # Contributor count
    contribs = gh.get("contributor_count", 0)
    if contribs > 20:
        scores["contributors"] = 8
    elif contribs > 5:
        scores["contributors"] = 6
    elif contribs > 1:
        scores["contributors"] = 2
    else:
        scores["contributors"] = 0

    # Last commit age
    last_date = gh.get("last_commit_date")
    if last_date:
        try:
            last_dt = datetime.fromisoformat(last_date.replace("Z", "+00:00"))
            now = datetime.now(last_dt.tzinfo)
            days_ago = (now - last_dt).days
            if days_ago < 3:
                scores["last_commit"] = 7
            elif days_ago < 7:
                scores["last_commit"] = 5
            elif days_ago < 30:
                scores["last_commit"] = 2
            else:
                scores["last_commit"] = 0
        except (ValueError, TypeError):
            scores["last_commit"] = 0
    else:
        scores["last_commit"] = 0

    return sum(scores.values()), scores


def calculate_total_score(dim_scores):
    """Calculate total risk score with reweighting for missing dimensions."""
    available = [(raw, 25) for raw in dim_scores if raw is not None]
    if not available:
        return 0

    n = len(available)
    total = 0
    for raw, max_pts in available:
        adjusted = (raw / max_pts) * (100 / n)
        total += adjusted
    return round(total)


def get_risk_band(score):
    """Return risk band label and color."""
    if score >= 70:
        return "LOW RISK", "#00b894"
    elif score >= 40:
        return "MEDIUM RISK", "#fdcb6e"
    else:
        return "HIGH RISK", "#e17055"


def generate_verdict(cg, eth, dl, gh, score, band_label):
    """Generate 2-3 sentence verdict."""
    parts = []
    if cg:
        rank = cg.get("market_cap_rank")
        if rank:
            parts.append(f"Market cap rank #{rank}")
        change_7d = cg.get("price_change_7d_pct")
        if change_7d is not None:
            direction = "up" if change_7d > 0 else "down"
            parts.append(f"price {direction} {abs(change_7d):.1f}% (7d)")

    if dl and isinstance(dl.get("tvl"), (int, float)) and dl["tvl"] > 0:
        tvl_m = dl["tvl"] / 1_000_000
        parts.append(f"TVL ${tvl_m:.1f}M")
        change = dl.get("change_7d")
        if change:
            parts.append(f"TVL {'growing' if change > 0 else 'declining'} {abs(change):.1f}% (7d)")

    if gh:
        commits = gh.get("commit_count_30d", 0)
        contribs = gh.get("contributor_count", 0)
        if commits > 0:
            parts.append(f"{commits} commits from {contribs} contributors (30d)")

    verdict = ". ".join(parts[:4]) + "." if parts else "Insufficient data for detailed analysis."
    verdict += f" Overall risk assessment: {band_label.lower()} (score {score}/100)."
    return verdict


def identify_strengths_and_flags(cg, eth, dl, gh):
    """Identify top strengths and red flags."""
    strengths, flags = [], []

    if cg:
        rank = cg.get("market_cap_rank")
        if rank and rank <= 100:
            strengths.append(f"Strong market position (rank #{rank})")
        elif rank and rank > 500:
            flags.append(f"Low market cap rank (#{rank})")

        ex = cg.get("exchange_count", 0)
        if ex > 10:
            strengths.append(f"Listed on {ex} exchanges")
        elif ex <= 3:
            flags.append(f"Limited exchange listings ({ex})")

    if eth:
        if eth.get("contract_verified"):
            strengths.append("Contract source code verified")
        else:
            flags.append("Contract NOT verified on Etherscan")

    if dl:
        tvl = dl.get("tvl") or 0
        if not isinstance(tvl, (int, float)):
            tvl = 0
        if tvl > 50_000_000:
            strengths.append(f"Strong TVL (${tvl/1e6:.0f}M)")
        change = dl.get("change_7d") or 0
        if change < -15:
            flags.append(f"TVL declining sharply ({change:.1f}% 7d)")

    if gh:
        commits = gh.get("commit_count_30d", 0)
        if commits > 30:
            strengths.append(f"Active development ({commits} commits/30d)")
        elif commits == 0:
            flags.append("No commits in last 30 days")
        contribs = gh.get("contributor_count", 0)
        if contribs <= 1:
            flags.append("Single contributor — bus factor risk")

    return strengths[:3], flags[:3]


# --- Data Loading ---

def load_json_file(pattern, data_dir):
    """Load first matching JSON file from directory."""
    matches = glob.glob(os.path.join(data_dir, pattern))
    if not matches:
        return None
    with open(matches[0]) as f:
        return json.load(f)


# --- HTML Generation ---

def fmt_num(val, prefix="", suffix="", decimals=2):
    """Format number for display."""
    if val is None:
        return '<span class="muted">N/A</span>'
    if isinstance(val, (int, float)):
        if abs(val) >= 1e9:
            return f"{prefix}{val/1e9:.{decimals}f}B{suffix}"
        if abs(val) >= 1e6:
            return f"{prefix}{val/1e6:.{decimals}f}M{suffix}"
        if abs(val) >= 1e3:
            return f"{prefix}{val/1e3:.{decimals}f}K{suffix}"
        return f"{prefix}{val:,.{decimals}f}{suffix}"
    return str(val)


def fmt_pct(val):
    """Format percentage with color class."""
    if val is None:
        return '<span class="muted">N/A</span>'
    cls = "bullish" if val > 0 else "bearish" if val < 0 else "neutral"
    sign = "+" if val > 0 else ""
    return f'<span class="{cls}">{sign}{val:.2f}%</span>'


def metric_row(label, value):
    """Generate a metric row HTML."""
    return f'<div class="metric-row"><span class="metric-label">{label}</span><span class="metric-value">{value}</span></div>'


def bar_html(pct, color_cls="neutral"):
    """Generate CSS bar chart HTML."""
    pct = max(0, min(100, pct))
    return f'<div class="bar-track"><div class="bar-fill bar-{color_cls}" style="width:{pct}%"></div></div>'


def generate_html(cg, eth, dl, gh, total_score, band_label, band_color,
                   verdict, strengths, flags, dim_scores):
    """Generate full self-contained HTML report."""
    name = (cg or {}).get("name", "Unknown Token")
    symbol = (cg or {}).get("symbol", "???")
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    # Section: Market Overview
    market_section = '<p class="muted">Data unavailable</p>'
    market_pts = ""
    if cg:
        mkt_score = dim_scores[0]
        market_pts = f'<span class="dim-score">{mkt_score}/25 pts</span>' if mkt_score is not None else ""
        market_section = "".join([
            metric_row("Price", fmt_num(cg.get("current_price_usd"), "$")),
            metric_row("Market Cap", fmt_num(cg.get("market_cap_usd"), "$")),
            metric_row("24h Volume", fmt_num(cg.get("total_volume_usd"), "$")),
            metric_row("MC Rank", f'#{cg.get("market_cap_rank", "N/A")}'),
            metric_row("ATH", fmt_num(cg.get("ath_usd"), "$")),
            metric_row("ATL", fmt_num(cg.get("atl_usd"), "$")),
            metric_row("24h Change", fmt_pct(cg.get("price_change_24h_pct"))),
            metric_row("7d Change", fmt_pct(cg.get("price_change_7d_pct"))),
            metric_row("30d Change", fmt_pct(cg.get("price_change_30d_pct"))),
            metric_row("Exchanges", str(cg.get("exchange_count", 0))),
        ])

    # Section: On-chain Health
    onchain_section = '<p class="muted">Data unavailable</p>'
    onchain_pts = ""
    if eth:
        oc_score = dim_scores[1]
        onchain_pts = f'<span class="dim-score">{oc_score}/25 pts</span>' if oc_score is not None else ""
        verified_badge = '<span class="bullish">Verified</span>' if eth.get("contract_verified") else '<span class="bearish">NOT Verified</span>'
        onchain_section = "".join([
            metric_row("Contract", verified_badge),
            metric_row("30d Transfers", f'{eth.get("tx_count_30d", 0):,}'),
            metric_row("Top 10 Holders", f'{len(eth.get("top_holders", []))} addresses'),
        ])

    # Section: DeFi Metrics
    defi_section = '<p class="muted">Data unavailable</p>'
    defi_pts = ""
    if dl:
        df_score = dim_scores[2]
        defi_pts = f'<span class="dim-score">{df_score}/25 pts</span>' if df_score is not None else ""
        tvl_val = dl.get("tvl") or 0
        if not isinstance(tvl_val, (int, float)):
            tvl_val = 0
        tvl_pct = min(100, (tvl_val / 1e9) * 100)
        tvl_cls = "bullish" if tvl_pct > 10 else "neutral" if tvl_pct > 1 else "bearish"
        defi_section = "".join([
            metric_row("TVL", fmt_num(dl.get("tvl"), "$")),
            bar_html(tvl_pct, tvl_cls),
            metric_row("TVL 7d Change", fmt_pct(dl.get("change_7d"))),
            metric_row("TVL 30d Change", fmt_pct(dl.get("change_30d"))),
            metric_row("Category", dl.get("category") or "N/A"),
            metric_row("Chains", ", ".join(dl.get("chains", [])[:5]) or "N/A"),
            metric_row("Fees (24h)", fmt_num(dl.get("fees_24h"), "$")),
            metric_row("Revenue (7d)", fmt_num(dl.get("revenue_7d"), "$")),
        ])

    # Section: Dev Activity
    dev_section = '<p class="muted">Data unavailable</p>'
    dev_pts = ""
    if gh:
        dv_score = dim_scores[3]
        dev_pts = f'<span class="dim-score">{dv_score}/25 pts</span>' if dv_score is not None else ""
        commit_pct = min(100, (gh.get("commit_count_30d", 0) / 100) * 100)
        commit_cls = "bullish" if commit_pct > 50 else "neutral" if commit_pct > 20 else "bearish"
        dev_section = "".join([
            metric_row("Stars", f'{gh.get("stars", 0):,}'),
            metric_row("Forks", f'{gh.get("forks", 0):,}'),
            metric_row("Open Issues", f'{gh.get("open_issues", 0):,}'),
            metric_row("Commits (30d)", str(gh.get("commit_count_30d", 0))),
            bar_html(commit_pct, commit_cls),
            metric_row("Contributors", str(gh.get("contributor_count", 0))),
            metric_row("Last Commit", gh.get("last_commit_date", "N/A")[:10] if gh.get("last_commit_date") else "N/A"),
            metric_row("Language", gh.get("language") or "N/A"),
        ])

    # Strengths & Red Flags
    strength_items = "".join(f'<li><span class="bullet bullish">●</span> {s}</li>' for s in strengths)
    flag_items = "".join(f'<li><span class="bullet bearish">●</span> {f}</li>' for f in flags)
    if not strength_items:
        strength_items = '<li class="muted">No notable strengths identified</li>'
    if not flag_items:
        flag_items = '<li class="muted">No major red flags identified</li>'

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{name} ({symbol}) - Due Diligence Report</title>
<style>
:root {{
  --bg-primary: #1a1a2e;
  --bg-card: #16213e;
  --bg-elevated: #0f3460;
  --accent: #e94560;
  --text-primary: #eaeaea;
  --text-muted: #8892a4;
  --bullish: #00b894;
  --bearish: #e17055;
  --neutral: #fdcb6e;
}}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{
  font-family: system-ui, -apple-system, sans-serif;
  background: var(--bg-primary);
  color: var(--text-primary);
  line-height: 1.6;
  padding: 24px;
  max-width: 900px;
  margin: 0 auto;
}}
.header {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 2px solid var(--accent);
  padding-bottom: 16px;
  margin-bottom: 24px;
}}
.header h1 {{ font-size: 28px; }}
.header .symbol {{
  background: var(--accent);
  color: #fff;
  padding: 2px 10px;
  border-radius: 4px;
  font-size: 14px;
  margin-left: 8px;
}}
.header .date {{ color: var(--text-muted); font-size: 13px; }}
.risk-hero {{
  text-align: center;
  padding: 32px 0;
  margin-bottom: 24px;
}}
.score-badge {{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 100px;
  height: 100px;
  border-radius: 50%;
  font-size: 42px;
  font-weight: 700;
  border: 4px solid;
}}
.band-label {{
  text-transform: uppercase;
  font-size: 14px;
  font-weight: 600;
  letter-spacing: 2px;
  margin-top: 12px;
}}
.verdict {{
  font-size: 15px;
  max-width: 600px;
  margin: 16px auto 0;
  color: var(--text-muted);
}}
.card-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  margin-bottom: 24px;
}}
@media (max-width: 767px) {{
  .card-grid {{ display: block; }}
  .card {{ margin-bottom: 12px; }}
}}
.card {{
  background: var(--bg-card);
  border-radius: 8px;
  padding: 20px;
  position: relative;
}}
.card h2 {{
  font-size: 14px;
  text-transform: uppercase;
  color: var(--accent);
  letter-spacing: 1px;
  margin-bottom: 16px;
}}
.dim-score {{
  position: absolute;
  top: 16px;
  right: 16px;
  font-size: 12px;
  color: var(--text-muted);
  background: var(--bg-elevated);
  padding: 2px 8px;
  border-radius: 4px;
}}
.metric-row {{
  display: flex;
  justify-content: space-between;
  padding: 6px 0;
  border-bottom: 1px solid rgba(255,255,255,0.05);
  font-size: 14px;
}}
.metric-label {{ color: var(--text-muted); }}
.metric-value {{ font-weight: 500; }}
.bar-track {{
  background: var(--bg-elevated);
  border-radius: 4px;
  height: 8px;
  width: 100%;
  margin: 4px 0 8px;
}}
.bar-fill {{
  height: 8px;
  border-radius: 4px;
  transition: width 0.3s ease;
}}
.bar-bullish {{ background: var(--bullish); }}
.bar-bearish {{ background: var(--bearish); }}
.bar-neutral {{ background: var(--neutral); }}
.bullish {{ color: var(--bullish); }}
.bearish {{ color: var(--bearish); }}
.neutral {{ color: var(--neutral); }}
.muted {{ color: var(--text-muted); }}
.sf-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  margin-bottom: 24px;
}}
@media (max-width: 767px) {{
  .sf-grid {{ grid-template-columns: 1fr; }}
}}
.sf-card {{
  background: var(--bg-card);
  border-radius: 8px;
  padding: 20px;
}}
.sf-card h3 {{
  font-size: 14px;
  text-transform: uppercase;
  letter-spacing: 1px;
  margin-bottom: 12px;
}}
.sf-card ul {{
  list-style: none;
  padding: 0;
}}
.sf-card li {{
  padding: 6px 0;
  font-size: 14px;
}}
.bullet {{ margin-right: 8px; }}
footer {{
  text-align: center;
  padding: 24px 0;
  color: var(--text-muted);
  font-size: 12px;
  border-top: 1px solid rgba(255,255,255,0.05);
}}
</style>
</head>
<body>

<div class="header">
  <div>
    <h1>{name} <span class="symbol">{symbol}</span></h1>
  </div>
  <div class="date">{now}</div>
</div>

<div class="risk-hero">
  <div class="score-badge" style="border-color: {band_color}; color: {band_color};">{total_score}</div>
  <div class="band-label" style="color: {band_color};">{band_label}</div>
  <p class="verdict">{verdict}</p>
</div>

<div class="card-grid">
  <div class="card">
    <h2>Market Overview</h2>
    {market_pts}
    {market_section}
  </div>
  <div class="card">
    <h2>On-chain Health</h2>
    {onchain_pts}
    {onchain_section}
  </div>
  <div class="card">
    <h2>DeFi Metrics</h2>
    {defi_pts}
    {defi_section}
  </div>
  <div class="card">
    <h2>Development Activity</h2>
    {dev_pts}
    {dev_section}
  </div>
</div>

<div class="sf-grid">
  <div class="sf-card">
    <h3 class="bullish">Strengths</h3>
    <ul>{strength_items}</ul>
  </div>
  <div class="sf-card">
    <h3 class="bearish">Red Flags</h3>
    <ul>{flag_items}</ul>
  </div>
</div>

<footer>
  Generated by crypto-project-analyzer | Sources: CoinGecko, DeFi Llama, Etherscan, GitHub | {now}
</footer>

</body>
</html>'''


# --- Main ---

def main():
    parser = argparse.ArgumentParser(
        description="Generate HTML Due Diligence Report from fetched JSON data."
    )
    parser.add_argument(
        "data_dir", help="Path to directory containing JSON data files"
    )
    parser.add_argument(
        "--output", default=None,
        help="Output directory (default: same as data_dir)"
    )
    args = parser.parse_args()

    if not os.path.isdir(args.data_dir):
        print(f"Error: '{args.data_dir}' is not a directory", file=sys.stderr)
        sys.exit(1)

    output_dir = args.output or args.data_dir

    try:
        # Load data files (graceful: None if missing)
        cg = load_json_file("coingecko_*.json", args.data_dir)
        eth = load_json_file("etherscan_*.json", args.data_dir)
        dl = load_json_file("defillama_*.json", args.data_dir)
        gh = load_json_file("github_*.json", args.data_dir)

        loaded = sum(1 for d in [cg, eth, dl, gh] if d)
        if loaded == 0:
            print("Error: No JSON data files found in directory", file=sys.stderr)
            sys.exit(1)
        print(f"Loaded {loaded}/4 data sources")

        # Score each dimension
        market_raw, _ = score_market_health(cg)
        onchain_raw, _ = score_onchain_health(eth)
        defi_raw, _ = score_defi_metrics(dl)
        dev_raw, _ = score_dev_activity(gh)

        dim_scores = [market_raw, onchain_raw, defi_raw, dev_raw]
        total_score = calculate_total_score(dim_scores)
        band_label, band_color = get_risk_band(total_score)

        print(f"Risk Score: {total_score}/100 ({band_label})")

        # Generate verdict and analysis
        verdict = generate_verdict(cg, eth, dl, gh, total_score, band_label)
        strengths, flags = identify_strengths_and_flags(cg, eth, dl, gh)

        # Generate HTML
        html = generate_html(
            cg, eth, dl, gh, total_score, band_label, band_color,
            verdict, strengths, flags, dim_scores
        )

        # Determine filename
        name = (cg or {}).get("name", "unknown").lower().replace(" ", "-")
        symbol = (cg or {}).get("symbol", "unknown").lower()
        date_str = datetime.now(timezone.utc).strftime("%Y%m%d")
        filename = f"{symbol}-analysis-{date_str}.html"

        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, filename)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"Saved: {output_path}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
