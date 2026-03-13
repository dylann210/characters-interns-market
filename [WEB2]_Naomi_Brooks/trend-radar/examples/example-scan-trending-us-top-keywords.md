# Example 1: SCAN Mode — US Trending Keywords (March 11, 2026)

## User Input
```
"What's trending in the US right now?"
```

---

## Step 1: Script Execution
```bash
python3 skill_new/trend-radar/scripts/fetch-google-trends-data.py scan --region US --limit 20
```

---

## Step 2: Raw Script Output (JSON)
```json
{
  "status": "success",
  "region": "US",
  "count": 20,
  "trends": [
    "Taylor Swift Vegas",
    "OpenAI o1",
    "GLP-1 side effects",
    "UFC 311",
    "Nvidia earnings",
    "Best protein coffee",
    "AI agent tools",
    "React 19 released",
    "Oscars 2026",
    "Bitcoin ETF",
    "Menopause supplements",
    "Claude 4.5 release",
    "TikTok ban appeal",
    "Zyn nicotine pouches",
    "Super Tuesday results",
    "Best remote jobs",
    "Web3 regulations",
    "Hyaluronic acid serum",
    "Crypto tax software",
    "Python 3.12 features"
  ]
}
```

---

## Step 3: LLM Analysis & Categorization

From the trending list, I extract and categorize:

| Trend | Category | Why It's Trending | Lifecycle Stage | Content Idea |
|-------|----------|------------------|-----------------|--------------|
| **Taylor Swift Vegas** | Entertainment | New Vegas residency announced / concert dates drop | Early Adoption | "Drake reacts to Taylor's Vegas show" (short-form video) |
| **GLP-1 side effects** | Health/Wellness | Ozempic/Mounjaro backlash + celebrity discourse around weight loss drugs | Peak | "Real side effects of GLP-1 drugs: doctors explain" (educational blog) |
| **Best protein coffee** | Food/Beverage | Fitness culture meets caffeine hacking; protein coffee gaining mainstream traction | Early Adoption | "I tried 7 protein coffee brands" (taste test + ranking video) |
| **AI agent tools** | Technology | Claude 4.5 + OpenAI o1 competing for AI agent market; developers rushing to integrate | Peak | "AI agent tools compared: Claude vs OpenAI vs Anthropic" (thread) |
| **Bitcoin ETF** | Finance/Crypto | Bitcoin ETF approval drives institutional interest; price volatility + positive news | Peak | "Bitcoin ETF explained for beginners" (explainer video) |

---

## Step 4: Full Trending Breakdown

**Tech Trends (5):** OpenAI o1, AI agent tools, Claude 4.5, React 19, Python 3.12
**Entertainment (3):** Taylor Swift Vegas, Oscars 2026, UFC 311
**Health/Wellness (4):** GLP-1 side effects, Menopause supplements, Hyaluronic acid serum, Zyn nicotine
**Finance/Crypto (3):** Bitcoin ETF, Nvidia earnings, Crypto tax software
**Lifestyle/Misc (5):** Best protein coffee, Best remote jobs, TikTok ban, Web3 regulations

---

## Step 5: Chat Output (What User Sees)

> ## 📡 Trend Radar — US | March 11, 2026
>
> ### 🔥 Top 5 Trending Now
>
> **1. Taylor Swift Vegas** — Entertainment
> - **Why:** Vegas residency announcement sparked massive fan hype and ticketing frenzy
> - **Stage:** Early Adoption — peak interest expected in next 2-4 weeks
> - **Content Idea:** "Drake reacts to Taylor's Vegas concert setlist" (TikTok/Shorts) — Easy
>
> **2. GLP-1 Side Effects** — Health & Wellness
> - **Why:** Celebrity discourse around weight loss drugs + health concerns going mainstream
> - **Stage:** Peak — high search volume, conflicting opinions driving engagement
> - **Content Idea:** "Real doctors explain Ozempic side effects (honest breakdown)" (YouTube) — Medium
>
> **3. Best Protein Coffee** — Food & Beverage
> - **Why:** Fitness market expanding; protein coffee brands launching (Bloom, Keurig, starbucks RTD versions)
> - **Stage:** Early Adoption — breaking out of niche fitness community
> - **Content Idea:** "I tested 7 protein coffee brands ($$$) — tier ranking + taste test" (YouTube) — Medium
>
> **4. AI Agent Tools** — Technology
> - **Why:** Claude 4.5 + OpenAI o1 both released; enterprises building AI workflows
> - **Stage:** Peak — developers frantically comparing tools, adoption accelerating
> - **Content Idea:** "Claude vs OpenAI o1 for software engineering: showdown" (GitHub gist + thread) — Hard
>
> **5. Bitcoin ETF** — Finance & Crypto
> - **Why:** Institutional money flowing in; price volatility + positive regulatory signals
> - **Stage:** Peak — cyclical hype tied to price movements
> - **Content Idea:** "Bitcoin ETF in 5 minutes: what changed & why it matters?" (explainer video) — Easy
>
> ---
>
> ### Full Trending List
>
> | # | Trend | Category |
> |-|-|-|
> | 1 | Taylor Swift Vegas | Entertainment |
> | 2 | OpenAI o1 | Technology |
> | 3 | GLP-1 side effects | Health |
> | 4 | UFC 311 | Sports |
> | 5 | Nvidia earnings | Finance |
> | 6 | Best protein coffee | Food |
> | 7 | AI agent tools | Technology |
> | 8 | React 19 released | Technology |
> | 9 | Oscars 2026 | Entertainment |
> | 10 | Bitcoin ETF | Crypto |
> | 11 | Menopause supplements | Health |
> | 12 | Claude 4.5 release | Technology |
> | 13 | TikTok ban appeal | Politics |
> | 14 | Zyn nicotine pouches | Lifestyle |
> | 15 | Super Tuesday results | Politics |
> | 16 | Best remote jobs | Career |
> | 17 | Web3 regulations | Crypto |
> | 18 | Hyaluronic acid serum | Beauty |
> | 19 | Crypto tax software | Finance |
> | 20 | Python 3.12 features | Technology |
>
> ---
>
> **💡 Key Takeaway:** Tech (AI, crypto) and health/wellness trends dominating. Best opportunity: protein coffee content (low competition, high demand) or AI agent comparison threads (high competition, viral potential).

---

## Notes
- **No HTML dashboard** for SCAN mode (chat output only)
- Lifecycle stages based on `references/trend-lifecycle-stages-criteria-and-examples.md`
- Content ideas use hook templates from `references/content-ideation-hook-templates-by-category-tech-food-fashion-entertainment-business.md`
