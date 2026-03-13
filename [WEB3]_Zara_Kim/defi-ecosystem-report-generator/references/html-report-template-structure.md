# HTML Report Template Structure

Blueprint for `generate-ecosystem-report.py` output. Self-contained single HTML file, no external dependencies.

---

## File Naming

```
output/defi-report-{chain}-{YYYYMMDD}.html
```
Example: `output/defi-report-arbitrum-20260312.html`

---

## Design System

**Colors:**
```css
--bg-primary: #0a0a0f
--bg-card: #12121a
--bg-card-hover: #1a1a26
--border: #1e1e2e
--accent-green: #00d4a0    /* positive change */
--accent-red: #ff4d6d      /* negative change / risk */
--accent-orange: #ff8c42   /* warning / moderate */
--accent-blue: #4d9eff     /* neutral info */
--text-primary: #e8e8f0
--text-secondary: #8888a8
--text-muted: #4444664
```

**Typography:** System font stack — no external fonts:
```css
font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
```

**Layout:** Single column, max-width 900px, centered, responsive.

---

## Section 1: Header + Chain Overview

```html
<header class="report-header">
  <div class="chain-id">
    <span class="chain-badge">{chain}</span>
    <span class="report-label">DeFi Ecosystem Report</span>
  </div>
  <time class="generated-at">Generated: {date} UTC</time>
</header>

<section class="overview-cards">
  <!-- 4 stat cards in a row -->
  <div class="stat-card">
    <div class="stat-label">Total Value Locked</div>
    <div class="stat-value">{tvl.current_formatted}</div>
    <div class="stat-sub">Rank #{tvl.global_rank} globally</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">7-Day Change</div>
    <div class="stat-value {change_color_class}">{tvl.change_7d_pct}%</div>
    <div class="stat-sub trend-badge">{tvl.trend_signal}</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">30-Day Change</div>
    <div class="stat-value {change_color_class}">{tvl.change_30d_pct}%</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">Active Protocols</div>
    <div class="stat-value">{protocols.total_count}</div>
    <div class="stat-sub">{diversification_signal_short}</div>
  </div>
</section>
```

**Color class logic:**
```python
def change_color_class(pct):
    if pct is None: return "neutral"
    if pct > 2: return "positive"
    if pct < -2: return "negative"
    return "neutral"
```

---

## Section 2: TVL Trend Chart

Inline SVG line chart — no JavaScript, no Chart.js. Pure SVG path from 30 daily data points.

```html
<section class="chart-section">
  <h2>TVL Trend (30 Days)</h2>
  <div class="chart-container">
    <svg viewBox="0 0 800 200" class="tvl-chart">
      <!-- Grid lines -->
      <line x1="0" y1="50" x2="800" y2="50" class="grid-line"/>
      <line x1="0" y1="100" x2="800" y2="100" class="grid-line"/>
      <line x1="0" y1="150" x2="800" y2="150" class="grid-line"/>

      <!-- Area fill under line -->
      <path d="{area_path}" class="chart-area"/>

      <!-- Line -->
      <path d="{line_path}" class="chart-line"/>

      <!-- Start + end point markers -->
      <circle cx="{x_start}" cy="{y_start}" r="4" class="chart-dot"/>
      <circle cx="{x_end}" cy="{y_end}" r="4" class="chart-dot-end"/>
    </svg>

    <!-- Y-axis labels (min, mid, max TVL) -->
    <div class="y-labels">
      <span>{max_tvl_formatted}</span>
      <span>{mid_tvl_formatted}</span>
      <span>{min_tvl_formatted}</span>
    </div>
  </div>
</section>
```

**SVG path generation logic:**
```python
def generate_svg_path(tvl_history_30d, width=800, height=200, padding=10):
    values = [h["tvl"] for h in tvl_history_30d]
    min_v, max_v = min(values), max(values)
    if max_v == min_v:
        max_v = min_v * 1.01  # avoid division by zero

    def to_x(i): return padding + (i / (len(values)-1)) * (width - 2*padding)
    def to_y(v): return height - padding - ((v - min_v) / (max_v - min_v)) * (height - 2*padding)

    points = [(to_x(i), to_y(v)) for i, v in enumerate(values)]
    line_d = "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    # Area: close path down to bottom
    area_d = line_d + f" L {points[-1][0]:.1f},{height} L {points[0][0]:.1f},{height} Z"
    return line_d, area_d
```

---

## Section 3: Top Protocols Table

```html
<section class="protocols-section">
  <h2>Top Protocols by TVL</h2>
  <table class="protocols-table">
    <thead>
      <tr>
        <th>#</th>
        <th>Protocol</th>
        <th>TVL</th>
        <th>Chain Share</th>
        <th>Category</th>
      </tr>
    </thead>
    <tbody>
      <!-- Repeat for top 10 protocols -->
      <tr>
        <td class="rank">1</td>
        <td class="protocol-name">{name}</td>
        <td class="tvl-value">{tvl_formatted}</td>
        <td>
          <div class="dominance-bar">
            <div class="bar-fill" style="width: {dominance_pct}%"></div>
            <span>{dominance_pct}%</span>
          </div>
        </td>
        <td><span class="category-badge cat-{category_class}">{category}</span></td>
      </tr>
    </tbody>
  </table>

  <!-- Concentration warning if top protocol > 50% -->
  {concentration_warning_block}
</section>
```

**Category badge colors:**
```
DEX     → blue (#4d9eff)
Lending → purple (#9d4eff)
Bridge  → orange (#ff8c42)
Yield   → green (#00d4a0)
Staking → teal (#00b4d4)
Other   → gray (#555577)
```

---

## Section 4: DEX Activity

```html
<section class="dex-section">
  <h2>DEX Trading Activity</h2>

  <div class="dex-stats">
    <div class="stat-card">
      <div class="stat-label">24h Volume</div>
      <div class="stat-value">{dex.volume_24h_formatted}</div>
    </div>
    <div class="stat-card">
      <div class="stat-label">7d Volume</div>
      <div class="stat-value">{dex.volume_7d_formatted}</div>
    </div>
    <div class="stat-card">
      <div class="stat-label">Volume/TVL Ratio</div>
      <div class="stat-value">{volume_tvl_ratio:.2%}</div>
      <div class="stat-sub">{activity_signal}</div>
    </div>
    <div class="stat-card">
      <div class="stat-label">Active DEXs</div>
      <div class="stat-value">{dex.active_dex_count}</div>
    </div>
  </div>

  <!-- Top 5 DEX breakdown -->
  <table class="dex-table">
    <thead><tr><th>DEX</th><th>24h Volume</th><th>Dominance</th></tr></thead>
    <tbody>
      <tr>
        <td>{dex_name}</td>
        <td>{volume_formatted}</td>
        <td>
          <div class="dominance-bar">
            <div class="bar-fill" style="width: {dominance_pct}%"></div>
            <span>{dominance_pct}%</span>
          </div>
        </td>
      </tr>
    </tbody>
  </table>
</section>
```

---

## Section 5: Summary Narrative + Disclaimer

```html
<section class="summary-section">
  <h2>Ecosystem Summary</h2>
  <div class="narrative-block">
    <p>{llm_generated_summary}</p>

    <!-- Health signals as tags -->
    <div class="signal-tags">
      {#each health_signals}
        <span class="signal-tag">{signal}</span>
      {/each}
    </div>
  </div>
</section>

<footer class="disclaimer">
  <p>
    Data sourced from <a href="https://defillama.com">DeFi Llama</a>.
    Last updated: {generated_at}.
    For informational purposes only. Not financial advice.
    Data may be delayed up to 30 minutes.
  </p>
</footer>
```

---

## Full HTML Shell

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>DeFi Ecosystem Report — {chain}</title>
  <style>
    /* All CSS inline — self-contained report */
    :root { /* design tokens above */ }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { background: var(--bg-primary); color: var(--text-primary); ... }
    /* sections, cards, tables, chart styles */
  </style>
</head>
<body>
  <main class="report-container">
    <!-- Section 1: Header + Overview Cards -->
    <!-- Section 2: TVL Chart -->
    <!-- Section 3: Protocols Table -->
    <!-- Section 4: DEX Activity -->
    <!-- Section 5: Summary + Disclaimer -->
  </main>
</body>
</html>
```

All CSS embedded in `<style>` tag. No external stylesheets, fonts, or scripts. Report is fully portable (single file, email-safe, archiveable).
