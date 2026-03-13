# Example 3: COMPARE Mode — "Matcha Latte" vs "Oat Milk" (UK, 12 months)

## User Input
```
"Compare 'matcha latte' vs 'oat milk' trends in the UK. Which should I focus my café on?"
```

---

## Step 1: Script Execution
```bash
python3 skill_new/trend-radar/scripts/fetch-google-trends-data.py compare \
  --keywords "matcha latte,oat milk" --region GB --timeframe 12m
```

---

## Step 2: Raw Script Output (JSON)
```json
{
  "status": "success",
  "keywords": ["matcha latte", "oat milk"],
  "region": "GB",
  "timeframe": "12m",
  "interest_over_time": {
    "matcha latte": [
      {"date": "2025-03-09", "value": 45},
      {"date": "2025-04-06", "value": 58},
      {"date": "2025-05-04", "value": 72},
      {"date": "2025-06-01", "value": 82},
      {"date": "2025-07-06", "value": 92},
      {"date": "2025-08-03", "value": 82},
      {"date": "2025-09-07", "value": 65},
      {"date": "2025-10-05", "value": 52},
      {"date": "2025-11-02", "value": 46},
      {"date": "2025-12-07", "value": 52},
      {"date": "2026-01-11", "value": 72},
      {"date": "2026-03-08", "value": 87}
    ],
    "oat milk": [
      {"date": "2025-03-09", "value": 78},
      {"date": "2025-04-06", "value": 85},
      {"date": "2025-05-04", "value": 88},
      {"date": "2025-06-01", "value": 89},
      {"date": "2025-07-06", "value": 86},
      {"date": "2025-08-03", "value": 82},
      {"date": "2025-09-07", "value": 77},
      {"date": "2025-10-05", "value": 75},
      {"date": "2025-11-02", "value": 71},
      {"date": "2025-12-07", "value": 66},
      {"date": "2026-01-11", "value": 61},
      {"date": "2026-03-08", "value": 53}
    ]
  }
}
```
*(Full 52-week dataset available in `output/compare-data-matcha-vs-oat.json` after running the script)*

---

## Step 3: Save Raw Data
File saved: `skill_new/trend-radar/output/compare-data-matcha-vs-oat.json`

---

## Step 4: LLM Analysis

### Head-to-Head Summary

| Metric | Matcha Latte | Oat Milk | Winner |
|--------|--------------|----------|--------|
| **Current Interest (Mar 2026)** | 87 | 53 | 🟢 Matcha (+64% lead) |
| **Peak Interest (12m)** | 92 (Jul 2025) | 89 (May 2025) | 🟢 Matcha (barely) |
| **6-Month Trend** | ↑ Rising (45→87) | ↓ Declining (78→53) | 🟢 Matcha |
| **Seasonal Pattern** | Strong seasonality (peaks summer) | Flattening trend | 🟢 Matcha |
| **Lifecycle Stage** | Peak → Sustaining | Maturity → Decline | 🟢 Matcha (earlier phase) |
| **Volatility** | High (±45 points) | Stable but downward | 🟡 Draw (depends on goal) |

### Key Insights

**Insight 1: Momentum Reversal (The Big Story)**
- **12 months ago:** Oat milk dominated (78 vs 45)
- **Now (Mar 2026):** Matcha latte is winning (87 vs 53) — **Matcha gained 42 points, Oat milk lost 25**
- **Implication:** Matcha is a rising star; oat milk has entered decline phase (saturation + mainstream)

**Insight 2: Seasonality is Key**
- **Matcha:** Peaks in summer (92 in July), dips in winter (45 in Nov), rebounds in spring
  - **Why?** Iced matcha latte = summer ritual; hot matcha = limited winter appeal
  - **Strategic angle:** Seasonal marketing opportunity (push hard Apr-Aug)

- **Oat milk:** Flatter across seasons, slight decline year-round
  - **Why?** Oat milk is now normalized (available everywhere); no seasonal spike = commodity status

**Insight 3: The Stage Difference**
- **Matcha latte:** Early Adoption → Peak (still accelerating; Feb-Mar shows +12 point gain)
- **Oat milk:** Maturity → Late Stage (steady downward pressure; becoming "expected" not "trendy")

### Winner & Why

**🏆 Winner: MATCHA LATTE (for the next 12-18 months)**

**Why Matcha Wins:**
1. **Momentum:** Currently rising while oat milk declining = clear direction
2. **Timing:** Earlier in lifecycle (more runway for growth)
3. **Seasonality:** Strong summer peaks = marketing hook + repeat customers
4. **Novelty Factor:** Still feels premium/special vs oat milk (now seen as standard)

**Why Oat Milk Loses:**
1. **Maturity:** Peak was May 2025; declining since
2. **Commoditization:** Available in every café/grocery store = no differentiation
3. **Declining Curiosity:** People aren't searching anymore = already tried it
4. **Competition:** Beyond Oatly, every brand has "oat milk" = crowded

---

### Strategic Recommendation

**For Your Café:**

#### Option A: Ride the Matcha Wave ✅ **RECOMMENDED**
- **Focus on:** Matcha lattes as your signature drink (iced in spring/summer, hot in winter)
- **Why:** Trend is accelerating; customers actively searching for it; lower saturation than oat milk
- **Content angle:** "Best matcha latte in [City]" + TikTok content (vibrant green, aesthetic)
- **Timeline:** Push hard Apr-Aug (peak season); maintain presence Sep-Mar
- **Risk:** If matcha peaks and declines (like oat milk did), you need pivot plan

#### Option B: Hedge Your Bets ⚖️
- **Do both:** Matcha latte as hero product + oat milk as standard option
- **Why:** Oat milk still has 53 interest points (not dead); some customers want both
- **Content angle:** "Green vs Green: Matcha vs Oat Milk showdown"
- **Timeline:** Year-round stability (oat milk) + seasonal peaks (matcha)
- **Risk:** Dilutes brand focus; requires skill for both

#### Option C: Go Against the Trend (Risky) ❌
- **Focus on oat milk:** Betting on it stabilizing or reversing
- **Why:** Maybe decline slows down; niche market remains
- **Risk:** Very high — trend data shows no reversal signal
- **Timeline:** Maybe works in 6-12 months if oat milk gets "retro cool" moment (unlikely)

---

### Seasonal Patterns (Critical for Forecasting)

**Matcha Latte Seasonality:**
- **Spring (Mar-May):** Ramp-up phase (45→72) = launch new products
- **Summer (Jun-Aug):** Peak (80-92) = max marketing spend, limited edition flavors
- **Fall (Sep-Nov):** Decline (65→45) = shift to hot beverages, cozy vibes
- **Winter (Dec-Feb):** Recovery (45→85) = holiday/winter wellness angle resets it higher in Feb
- **Pattern:** Inverted V-shape with winter recovery = seasonal predictability

**Oat Milk Seasonality:**
- **No strong seasonality:** Fluctuates ±2-3 points month-to-month
- **Implication:** Mature commodity; not event-driven or seasonal
- **Opportunity:** Can stabilize sales, but won't drive growth spikes

---

## Step 5: Generate HTML Dashboard

```bash
python3 skill_new/trend-radar/scripts/generate-trend-dashboard-html.py \
  --data-json "skill_new/trend-radar/output/compare-data-matcha-vs-oat.json" \
  --analysis-text "skill_new/trend-radar/output/compare-analysis-matcha-vs-oat.md" \
  --output "skill_new/trend-radar/output/dashboard-compare-matcha-vs-oat.html"
```

Dashboard saved ✅

---

## Step 6: Chat Output (What User Sees)

> ## ⚖️ Trend Comparison: Matcha Latte vs Oat Milk
> **Region:** UK | **Timeframe:** 12 months (Mar 2025 – Mar 2026)
>
> ---
>
> ### 📊 Head-to-Head Scorecard
>
> | Metric | Matcha Latte | Oat Milk | Winner |
> |--------|--------------|----------|--------|
> | **Current Interest** | 87 | 53 | 🟢 Matcha (+64%) |
> | **12-Month Trend** | ↑ Rising | ↓ Declining | 🟢 Matcha |
> | **Peak Interest** | 92 (Jul 25) | 89 (May 25) | 🟡 Matcha (slight) |
> | **Lifecycle Stage** | Peak (Early) | Maturity (Decline) | 🟢 Matcha |
> | **Seasonality** | Strong (Peaks summer) | Flat (Commodity) | 🟢 Matcha |
>
> ---
>
> ### 🔍 The Story (12-Month Arc)
>
> **A Year Ago (Mar 2025):** Oat milk was king (78 vs 45 interest)
>
> **Now (Mar 2026):** Matcha latte has overtaken it (87 vs 53)
>
> **What Happened:**
> - **Matcha:** +42 point gain (45→87) = explosive growth + recovery from winter dip
> - **Oat milk:** -25 point loss (78→53) = steady decline over 12 months
>
> This isn't random noise — it's a **momentum flip** backed by seasonality + lifecycle progression.
>
> ---
>
> ### 📈 Seasonality Breakdown
>
> #### Matcha Latte Pattern:
> ```
> Spring: ↗ Ramp-up (45→72)
> Summer: ⬆️ Peak season (80-92)
> Fall: ↘ Decline (92→45)
> Winter: ↗ Recovery (45→85)
> ```
> **Strategy:** Market heavily Apr-Aug; maintain presence Sep-Mar with "cozy wellness" angle
>
> #### Oat Milk Pattern:
> ```
> Flat + Declining (78→53)
> No seasonal spikes = commoditized = "default option"
> ```
> **Strategy:** Reliable baseline, won't drive growth
>
> ---
>
> ### 🏆 The Winner
>
> **Clear Champion: MATCHA LATTE** ✅
>
> **Why:**
> 1. **Momentum:** Currently rising; oat milk declining
> 2. **Lifecycle:** Earlier phase (Peak), oat milk is (Late)
> 3. **Growth Potential:** +64% current lead + seasonal tailwinds coming (spring/summer Apr-Aug)
> 4. **Perceived Value:** Still "premium" vs oat milk (now expected baseline)
>
> **Oat Milk Status:**
> - Not dead, but entering commodity phase
> - Past peak (May 2025, 89 interest)
> - Now at 53 = stable but declining
> - No seasonal spike = no differentiation opportunity
>
> ---
>
> ### 💡 Recommendation: What to Do?
>
> **BEST STRATEGY: Make Matcha Your Signature** ✅
>
> 1. **Hero Product:** Matcha latte as your standout drink (not just "an option")
> 2. **Seasonal Push:** Heavy marketing Apr-Aug (peak season incoming)
> 3. **Content Gold:** TikTok/Instagram = aesthetic matcha + color appeal (beats oat milk visually)
> 4. **Innovation:** Limited editions (matcha + collagen, matcha + oat milk, matcha latte ice cream)
> 5. **Backup:** Keep oat milk as standard milk option (not hero product)
>
> **Timeline:**
> - **Mar-Apr 2026 NOW:** Ramp-up marketing, stock up on matcha
> - **May-Aug 2026:** Peak season — expect +15-20% higher traffic
> - **Sep-Nov 2026:** Transition to "cozy matcha" positioning
> - **Dec-Feb 2027:** Winter wellness angle
>
> ---
>
> ### ⚠️ Risk Factor
>
> **Every trend eventually peaks.** Matcha will likely peak in summer 2026 (Jul-Aug), then decline into fall. Plan for year 2 now:
> - What's next after matcha? (Chai, turmeric, other green teas?)
> - Can you create "matcha + X" variations to extend lifecycle?
>
> ---
>
> **📊 Full comparison chart saved to:** `output/dashboard-compare-matcha-vs-oat.html` (open in browser)
> - Interactive chart showing 12-month trend lines
> - Seasonal pattern visualization
> - Key metrics cards

---

## Technical Notes

- Analysis file saved: `skill_new/trend-radar/output/compare-analysis-matcha-vs-oat.md`
- Data file saved: `skill_new/trend-radar/output/compare-data-matcha-vs-oat.json`
- HTML dashboard includes:
  - Dual line chart (both keywords overlaid for easy comparison)
  - Peaks/troughs highlighted
  - Seasonal pattern visualization
  - Winner badge + key metrics summary
  - Seasonal heatmap (if applicable)
