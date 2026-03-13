# Example 2: DEEP DIVE Mode — "Protein Coffee" Analysis (Global, 6 months)

## User Input
```
"Analyze the trend for 'protein coffee' over the last 6 months globally. Should I start a brand?"
```

---

## Step 1: Script Execution
```bash
python3 skill_new/trend-radar/scripts/fetch-google-trends-data.py analyze \
  --keyword "protein coffee" --region GLOBAL --timeframe 6m
```

---

## Step 2: Raw Script Output (JSON)
```json
{
  "status": "success",
  "keyword": "protein coffee",
  "region": "GLOBAL",
  "timeframe": "6m",
  "interest_over_time": [
    {"date": "2025-09-07", "value": 32},
    {"date": "2025-09-14", "value": 35},
    {"date": "2025-09-21", "value": 38},
    {"date": "2025-09-28", "value": 42},
    {"date": "2025-10-05", "value": 48},
    {"date": "2025-10-12", "value": 52},
    {"date": "2025-10-19", "value": 61},
    {"date": "2025-10-26", "value": 68},
    {"date": "2025-11-02", "value": 75},
    {"date": "2025-11-09", "value": 79},
    {"date": "2025-11-16", "value": 85},
    {"date": "2025-11-23", "value": 88},
    {"date": "2025-11-30", "value": 91},
    {"date": "2025-12-07", "value": 89},
    {"date": "2025-12-14", "value": 87},
    {"date": "2025-12-21", "value": 78},
    {"date": "2025-12-28", "value": 72},
    {"date": "2026-01-04", "value": 82},
    {"date": "2026-01-11", "value": 85},
    {"date": "2026-01-18", "value": 88},
    {"date": "2026-01-25", "value": 92},
    {"date": "2026-02-01", "value": 95},
    {"date": "2026-02-08", "value": 98},
    {"date": "2026-02-15", "value": 101},
    {"date": "2026-02-22", "value": 103},
    {"date": "2026-03-01", "value": 105}
  ],
  "related_queries": {
    "top": [
      {"query": "protein coffee benefits", "value": 100},
      {"query": "best protein coffee brand", "value": 92},
      {"query": "protein coffee recipe", "value": 88},
      {"query": "homemade protein coffee", "value": 75},
      {"query": "protein coffee side effects", "value": 68},
      {"query": "muscle milk coffee", "value": 62},
      {"query": "fairlife protein coffee", "value": 58},
      {"query": "protein coffee for weight loss", "value": 55},
      {"query": "starbucks protein coffee", "value": 50},
      {"query": "organic protein coffee", "value": 45}
    ],
    "rising": [
      {"query": "vegan protein coffee", "value": 94},
      {"query": "protein coffee collagen", "value": 87},
      {"query": "protein coffee for muscle gain", "value": 81},
      {"query": "keto protein coffee", "value": 78},
      {"query": "protein coffee walmart", "value": 74},
      {"query": "cheaper protein coffee", "value": 68},
      {"query": "unflavored protein coffee", "value": 62},
      {"query": "protein coffee creamer", "value": 58},
      {"query": "diy protein coffee", "value": 55},
      {"query": "protein cold brew coffee", "value": 52}
    ]
  },
  "related_topics": {
    "top": [
      {"topic_title": "Protein powder", "topic_type": "/m/02kzdq3", "value": 100},
      {"topic_title": "Coffee", "topic_type": "/m/02p0mk1", "value": 88},
      {"topic_title": "Dietary supplement", "topic_type": "/m/02gy9l", "value": 76},
      {"topic_title": "Health shake", "topic_type": "/m/0dqyg", "value": 65},
      {"topic_title": "Fitness", "topic_type": "/m/02jjt", "value": 58}
    ],
    "rising": [
      {"topic_title": "Plant-based diet", "topic_type": "/m/0pl3bz", "value": 89},
      {"topic_title": "Weight loss", "topic_type": "/m/081lq", "value": 84},
      {"topic_title": "Healthy eating", "topic_type": "/m/098wr", "value": 76},
      {"topic_title": "Functional food", "topic_type": "/m/0gxzh", "value": 72},
      {"topic_title": "Energy drink", "topic_type": "/m/027x7n", "value": 65}
    ]
  },
  "interest_by_region": [
    {"region": "United States", "value": 100},
    {"region": "Australia", "value": 84},
    {"region": "Canada", "value": 76},
    {"region": "United Kingdom", "value": 68},
    {"region": "New Zealand", "value": 62},
    {"region": "Germany", "value": 54},
    {"region": "Netherlands", "value": 48},
    {"region": "Brazil", "value": 42},
    {"region": "Sweden", "value": 38},
    {"region": "Singapore", "value": 34}
  ]
}
```

---

## Step 3: Save Raw Data
File saved: `skill_new/trend-radar/output/trend-data-protein-coffee.json`

---

## Step 4: LLM Analysis

### Lifecycle Stage
**Early Adoption → Peak (transitioning)**
- Sept–Nov 2025: Steady exponential growth (+175% over 12 weeks)
- Dec 2025: Holiday dip (seasonal), but Feb–Mar 2026: Recovered + accelerating
- Current trajectory: Still climbing with no plateau in sight
- **Interpretation:** Not peak yet; trending faster than seasonal fluctuations suggest

### Why Is This Trending?

1. **Health/Fitness Culture Normalization:** Protein coffee merges two daily rituals (morning coffee + protein intake) into one convenience product. Perfect for busy professionals & gym-goers.
2. **New Product Launches:** Major brands entering market (Fairlife, Muscle Milk, Starbucks all released protein coffee RTD drinks in late 2025).
3. **Social Proof:** Influencers (fitness, biohacking) amplifying the trend; weight loss + muscle gain angle resonating.
4. **Search Behavior Shift:** Rising queries for "cheaper protein coffee" + "DIY protein coffee" = cost sensitivity + DIY interest = market is developing = opportunity signal.

### Geographic Insights

**Hottest Markets:**
- **USA (100):** Largest market; fitness culture most developed
- **Australia (84):** Strong biohacking + health community
- **Canada (76):** Cold climate = indoor fitness popularity

**Emerging Markets:**
- **Singapore (34):** Smallest in top 10, but growing (rising interest in plant-based options)

**Opportunity:** Southeast Asia (SG, etc.) = early-mover advantage. US = crowded but largest TAM.

### Related Queries (Rising)

**Top Rising Searches:**
1. "Vegan protein coffee" (+94) — Plant-based wave accelerating
2. "Protein coffee collagen" (+87) — Functional ingredient combo trend
3. "Protein coffee for muscle gain" (+81) — Fitness niche maturing
4. "Keto protein coffee" (+78) — Low-carb subtrend
5. "Cheaper protein coffee" (+68) — Price sensitivity = market shift from premium to mass-market

**Signal:** Market is maturing from "what is this?" → "which version is best for me?" (personalization phase)

### Content Opportunities (5-7 Ideas)

1. **"I tested 7 protein coffee brands (blind taste test)"** — Format: YouTube video (8-12 min) — Difficulty: Easy — Why: Top query "best protein coffee brand" (92 interest)

2. **"Protein coffee for weight loss: does it actually work? (science-backed)"** — Format: Blog post + explainer video — Difficulty: Medium — Why: Common concern; opportunity to provide authority

3. **"DIY vegan protein coffee (3 easy recipes)"** — Format: TikTok/Reels series + blog — Difficulty: Easy — Why: Rising query "vegan protein coffee" + "DIY protein coffee" signals demand for accessible content

4. **"Muscle milk vs fairlife protein coffee: the real difference"** — Format: Comparison thread + short video — Difficulty: Hard — Why: Brand awareness phase; specificity = high engagement

5. **"Keto protein coffee: recipe + best brands for low-carb diets"** — Format: Blog + Pinterest pins — Difficulty: Medium — Why: "Keto protein coffee" rising rapidly; niche but growing fast

6. **"Protein coffee side effects: what you NEED to know"** — Format: Explainer video — Difficulty: Medium — Why: Safety concerns ("protein coffee side effects" = 68 interest) = trust-building content

7. **"Protein cold brew recipe (make it at home for $0.50/cup)"** — Format: TikTok/Shorts + blog — Difficulty: Easy — Why: "Protein cold brew" + "cheaper protein coffee" = cost angle, high shareability

### Business Opportunity Score

Based on `references/business-opportunity-scoring-matrix-market-size-timing-competition-entry-barrier-profit.md`:

| Metric | Rating | Evidence |
|--------|--------|----------|
| **Market Size** | **LARGE** | US beverage market = $400B+; fitness/health = fastest-growing segment |
| **Timing** | **PEAK (Early)** | Growth phase, not yet saturated; major brands just entering = validation but not yet crowded |
| **Competition** | **MEDIUM-HIGH** | Fairlife, Muscle Milk, Starbucks, local brands emerging; consolidation happening |
| **Entry Barrier** | **LOW-MEDIUM** | Can launch DTC (direct-to-consumer) brand; supply chain exists; or be B2B supplier |
| **Profit Margin** | **MEDIUM** | Beverage margins typically 40-60%, but distribution costs high |

**Verdict:** ✅ **GO** — But with caveats (see risk factors)

**Why GO:**
- Market validating faster than hype (real product sales, not just buzz)
- Early-stage: brands still defining category
- Rising queries for "cheaper" + "DIY" = underserved price tiers
- Geographic expansion opportunity (SG, EU still niche)

---

### Risk Factors

1. **Consolidation Risk:** Large beverage companies (PepsiCo, Nestlé) can copy + dominate overnight. Window for indie brands is ~12-18 months before major brands saturate.
2. **Taste Fatigue:** If launched too many brands too fast, trend collapses (happened with collagen coffee in 2022).
3. **Supply Chain:** Cold chain + shelf life = logistics complexity. DTC easier than retail.
4. **Category Confusion:** Customer confusion about protein type (whey vs plant) could slow adoption.

---

## Step 5: Generate HTML Dashboard

```bash
python3 skill_new/trend-radar/scripts/generate-trend-dashboard-html.py \
  --data-json "skill_new/trend-radar/output/trend-data-protein-coffee.json" \
  --analysis-text "skill_new/trend-radar/output/analysis-protein-coffee.md" \
  --output "skill_new/trend-radar/output/dashboard-protein-coffee.html"
```

Dashboard saved ✅

---

## Step 6: Chat Output (What User Sees)

> ## 🔬 Deep Dive: Protein Coffee
> **Region:** Global | **Timeframe:** 6 months (Sep 2025 – Mar 2026)
>
> ### Summary
> **Status:** ✅ **Trending + Accelerating**
> - Interest grew 228% over 6 months (32 → 105)
> - Still climbing in March 2026 (no plateau yet)
> - Major brands validating market (Fairlife, Muscle Milk, Starbucks)
>
> ---
>
> ### 📈 Lifecycle Stage: **Early Adoption → Peak (Transitioning)**
> The trend is NOT yet at true "peak" — it's climbing faster now (Feb-Mar) than it was in Sept-Oct. Holiday dip in Dec is normal seasonal pattern; real momentum returned stronger.
>
> ---
>
> ### 🌍 Geographic Hotspots
> 1. **🇺🇸 USA (100)** — Largest market; strong gym culture; all major brands launching here first
> 2. **🇦🇺 Australia (84)** — Biohacking + health community strong
> 3. **🇨🇦 Canada (76)** — Cold climate = indoor fitness engagement high
> 4. **🇬🇧 UK (68)** — Growing but behind US
> 5. 🇸🇬 **Singapore (34)** — Emerging; early-mover advantage if you target SEA
>
> ---
>
> ### 🔍 Why People Are Searching
> **Top Queries (Ranked by Intent):**
> - "best protein coffee brand" (92) ← buying intent
> - "protein coffee benefits" (100) ← education
> - "protein coffee recipe" (88) ← DIY interest
> - "cheaper protein coffee" (68) ← price sensitivity
> - "vegan protein coffee" (94) ← fastest rising (plant-based wave)
>
> **Key Insight:** Market is moving from "what is it?" → "which one should I buy/make?"
>
> ---
>
> ### 💡 Content Ideas (7 quick wins)
> 1. **Taste Test:** "I tried 7 protein coffee brands (blind)" — YouTube — Easy ⭐
> 2. **Safety:** "Protein coffee side effects: what doctors say" — Blog/Video — Medium ⭐⭐
> 3. **DIY:** "Vegan protein coffee (3 recipes)" — TikTok/Blog — Easy ⭐
> 4. **Comparison:** "Muscle Milk vs Fairlife: which is actually better?" — Thread/Video — Hard ⭐⭐⭐
> 5. **Niche:** "Keto protein coffee guide" — Blog/Pinterest — Medium ⭐⭐
> 6. **Budget:** "Make protein cold brew for $0.50/cup (DIY recipe)" — Shorts/Blog — Easy ⭐
> 7. **Authority:** "The science behind protein coffee (real metabolism effect)" — Long-form blog — Hard ⭐⭐⭐
>
> ---
>
> ### 🚀 Business Opportunity
> **Score:** **GO** ✅
> - Market Size: Large (beverage + fitness category)
> - Timing: Perfect — early adoption phase, major brands validating but not yet crowded
> - Competition: Medium-High (Fairlife, Muscle Milk, Starbucks), but room for niche brands
> - Entry Barrier: Low-Medium (DTC is easiest path)
> - Profit Margin: 40-60% (typical for beverages)
>
> **Action:** If you're thinking DTC brand or influencer collab, now is the time. Market window: 12-18 months before saturation.
>
> ---
>
> ### ⚠️ Risk Factors
> 1. **Big Brand Consolidation** — PepsiCo/Nestlé could copy + dominate. Indies have ~12-18 months.
> 2. **Taste Fatigue** — If too many brands launch at once, category collapses (like collagen coffee 2022).
> 3. **Supply Chain Complexity** — Cold chain + shelf life = hard logistics.
>
> ---
>
> **📊 Full dashboard with charts saved to:** `output/dashboard-protein-coffee.html` (open in browser)

---

## Technical Notes

- Analysis file saved: `skill_new/trend-radar/output/analysis-protein-coffee.md`
- Data file saved: `skill_new/trend-radar/output/trend-data-protein-coffee.json`
- HTML dashboard generated with:
  - Interest over time line chart (Chart.js)
  - Top related queries bar chart
  - Geographic heatmap (if applicable)
  - Key metrics cards (peak interest, growth rate, etc.)
