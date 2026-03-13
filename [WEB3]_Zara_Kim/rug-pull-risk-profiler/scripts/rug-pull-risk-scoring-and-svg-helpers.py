"""Risk scoring engine and SVG chart generators for rug pull reports."""

import math

# --- Scoring weights ---
HONEYPOT_FLAGS = {
    "is_honeypot": -25, "cannot_sell_all": -10, "transfer_pausable": -5,
}
OWNER_FLAGS = {
    "can_take_back_ownership": -10, "owner_change_balance": -10, "hidden_owner": -5,
}
SUPPLY_FLAGS = {
    "is_mintable": -8, "external_call": -6, "selfdestruct": -6,
}
TIER_LABELS = [
    (80, "SAFE", "#22c55e"), (60, "LOW", "#84cc16"),
    (40, "MEDIUM", "#eab308"), (20, "HIGH", "#f97316"),
    (0, "CRITICAL", "#ef4444"),
]
ALL_FLAG_GROUPS = [
    (HONEYPOT_FLAGS, "Honeypot"),
    (OWNER_FLAGS, "Owner Control"),
    (SUPPLY_FLAGS, "Supply Risk"),
]


def flag_is_true(data, key):
    """Check if a GoPlus flag is truthy (they return '1' strings)."""
    return str(data.get(key, "0")) == "1"


def compute_score(goplus):
    """Compute risk score 0-100 and collect red/green flags."""
    score = 100
    red_flags, green_flags = [], []

    def check_negative(key, weight, category):
        nonlocal score
        desc_bad = key.replace("_", " ").title()
        desc_good = f"No {key.replace('_', ' ')}"
        if flag_is_true(goplus, key):
            score += weight  # weight is negative
            red_flags.append((category, key, desc_bad, weight))
        else:
            green_flags.append((category, key, desc_good))

    # Negative flag groups (honeypot, owner, supply)
    for flags, category in ALL_FLAG_GROUPS:
        for k, w in flags.items():
            check_negative(k, w, category)

    # Transparency (positive flags — penalty if MISSING)
    if flag_is_true(goplus, "is_open_source"):
        green_flags.append(("Transparency", "is_open_source", "Open source verified"))
    else:
        score -= 8
        red_flags.append(("Transparency", "is_open_source", "Not open source", -8))

    if flag_is_true(goplus, "is_proxy"):
        score -= 4
        red_flags.append(("Transparency", "is_proxy", "Proxy contract detected", -4))
    else:
        green_flags.append(("Transparency", "is_proxy", "Not a proxy contract"))

    # Taxes
    buy_tax = float(goplus.get("buy_tax", 0) or 0) * 100
    sell_tax = float(goplus.get("sell_tax", 0) or 0) * 100
    if buy_tax > 10:
        score -= 5
        red_flags.append(("Tax", "buy_tax", f"Buy tax {buy_tax:.1f}%", -5))
    if sell_tax > 10:
        score -= 5
        red_flags.append(("Tax", "sell_tax", f"Sell tax {sell_tax:.1f}%", -5))

    return max(0, min(100, score)), red_flags, green_flags, buy_tax, sell_tax


def apply_holder_penalties(score, red_flags, holders_data):
    """Apply holder concentration penalties."""
    conc = holders_data.get("concentration", {})
    top1 = conc.get("top1_pct", 0)
    top5 = conc.get("top5_pct", 0)
    if top1 > 50:
        score -= 10
        red_flags.append(("Holders", "top1", f"Top holder owns {top1}%", -10))
    if top5 > 80:
        score -= 5
        red_flags.append(("Holders", "top5", f"Top 5 holders own {top5}%", -5))
    return max(0, min(100, score))


def get_tier(score):
    """Return (label, color) for a given score."""
    for threshold, label, color in TIER_LABELS:
        if score >= threshold:
            return label, color
    return "CRITICAL", "#ef4444"


def svg_gauge(score, color):
    """Generate SVG gauge arc for risk score."""
    angle = score / 100 * 180
    rad = math.radians(180 - angle)
    x = 100 + 80 * math.cos(rad)
    y = 100 - 80 * math.sin(rad)
    large = 1 if angle > 180 else 0
    return f'''<svg viewBox="0 0 200 120" width="280">
  <path d="M 20 100 A 80 80 0 0 1 180 100" fill="none" stroke="#e5e7eb" stroke-width="14" stroke-linecap="round"/>
  <path d="M 20 100 A 80 80 0 {large} 1 {x:.1f} {y:.1f}" fill="none" stroke="{color}" stroke-width="14" stroke-linecap="round"/>
  <text x="100" y="90" text-anchor="middle" font-size="32" font-weight="bold" fill="{color}">{score}</text>
  <text x="100" y="112" text-anchor="middle" font-size="12" fill="#6b7280">/100</text>
</svg>'''


def svg_pie(holders):
    """Generate SVG pie chart for holder distribution."""
    if not holders:
        return "<p>No holder data</p>"
    slices = holders[:10]
    rest_pct = max(0, 100 - sum(h.get("percentage", 0) for h in slices))
    if rest_pct > 0:
        slices = slices + [{"address": "Others", "percentage": rest_pct}]

    colors = ["#3b82f6", "#ef4444", "#22c55e", "#f59e0b", "#8b5cf6",
              "#ec4899", "#14b8a6", "#f97316", "#6366f1", "#84cc16", "#94a3b8"]
    svg_parts = ['<svg viewBox="-1 -1 2 2" width="260" style="transform:rotate(-90deg)">']
    offset = 0
    legend = []
    for i, s in enumerate(slices):
        pct = s.get("percentage", 0)
        if pct <= 0:
            continue
        frac = pct / 100
        x1 = math.cos(2 * math.pi * offset)
        y1 = math.sin(2 * math.pi * offset)
        offset += frac
        x2 = math.cos(2 * math.pi * offset)
        y2 = math.sin(2 * math.pi * offset)
        large = 1 if frac > 0.5 else 0
        c = colors[i % len(colors)]
        svg_parts.append(
            f'  <path d="M 0 0 L {x1:.4f} {y1:.4f} A 1 1 0 {large} 1 {x2:.4f} {y2:.4f} Z" fill="{c}"/>')
        addr = s.get("address", "?")
        label = addr if addr == "Others" else f"{addr[:6]}...{addr[-4:]}"
        legend.append(f'<span style="color:{c}">&#9632;</span> {label}: {pct:.2f}%')
    svg_parts.append("</svg>")
    legend_html = "<br>".join(legend)
    return "\n".join(svg_parts) + f'<div style="font-size:12px;margin-top:8px">{legend_html}</div>'
