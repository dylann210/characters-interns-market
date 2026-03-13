# 📡 Trend Radar — Real-Time Google Trends Intelligence

## What

Trend Radar analyzes Google Trends data in real-time to uncover what's trending, why it matters, and how to capitalize on it. It transforms raw search interest data into actionable business intelligence, content strategies, and comparative insights across three powerful modes: Scan, Deep Dive, and Compare.

## Who

**Content creators** looking for trending topics to fuel content calendars
**Small business owners** exploring emerging market opportunities
**Marketing teams** tracking competitive keywords and campaign timing
**Product managers** validating market demand before launch

---

## Features

### 🔍 Mode 1: SCAN — "What's Hot Right Now?"

Get trending searches for any region in real-time. Perfect for daily trend scouting and discovering emerging topics.

- Fetch top 20 trending searches globally or by region (US, UK, JP, SG, BR, etc.)
- LLM analysis categorizes trends (Tech, Entertainment, Sports, Business, Health, Culture, Politics)
- Top 5 actionable trends with lifecycle stage and content ideas
- Quick markdown output for chat — no file downloads needed

### 📊 Mode 2: DEEP DIVE — "Analyze This Keyword"

Full forensic analysis of a single keyword over time. Uncover WHY it's trending, WHO searches it, and WHAT opportunities exist.

- Multi-timeframe analysis (1 month → 5 years)
- Lifecycle stage assessment (Emerging, Peak, Declining, Seasonal)
- Related queries + rising topics to catch the wave early
- 5-7 content opportunity hooks with format (video/blog/thread) and difficulty level
- Business opportunity scoring (Market Size, Timing, Competition, Entry Barrier)
- Interactive HTML dashboard with Chart.js visualizations saved locally
- Markdown analysis report for reference

### ⚖️ Mode 3: COMPARE — "X vs Y"

Head-to-head trend battle. Compare 2–5 keywords and discover which has momentum, reaches, and strategic potential.

- Side-by-side interest metrics (average, peak, current momentum)
- Lifecycle stage comparison
- Key insights highlighting the winner and use cases
- Strategic recommendation for content, product, or market timing
- Comparative HTML dashboard + markdown report

---

## Dev Setup

### Requirements

- **Python:** 3.7 or higher
- **Package Manager:** pip or pip3

### Installation

1. **Install Python dependencies:**
   ```bash
   pip install pytrends
   ```

   If you have multiple Python versions:
   ```bash
   pip3 install pytrends
   ```

2. **Verify installation:**
   ```bash
   python3 -c "import pytrends; print('✓ pytrends installed')"
   ```

3. **Test fetch script (optional):**
   ```bash
   python3 skill_new/trend-radar/scripts/fetch-google-trends-data.py scan --region US --limit 5
   ```

   Expected output (JSON):
   ```json
   {
     "status": "success",
     "region": "US",
     "trending": [
       {"query": "iPhone 16 Pro Max", "interest": 95},
       {"query": "AI news", "interest": 87}
     ]
   }
   ```

---

## User Setup

### Activation Keywords

OpenClaw recognizes these keywords to trigger Trend Radar:

- `"trending"` — e.g., "What's trending right now?"
- `"what's hot"` — e.g., "What's hot in tech today?"
- `"scan trends"` — e.g., "Scan trends in Japan"
- `"analyze [keyword]"` — e.g., "Analyze the keyword 'protein coffee'"
- `"compare [keyword1] vs [keyword2]"` — e.g., "Compare React vs Vue"
- `"deep dive"` — e.g., "Deep dive into AI chatbots"

### How to Use

1. **Open OpenClaw** and select the **Trend Radar** skill from the character menu
2. **Specify your region** (optional; defaults to US)
   - Examples: `US`, `GB`, `JP`, `SG`, `BR`, `DE`, `FR`, `AU`, `IN`, `KR`
3. **Make your request** using one of the activation keywords
4. **Receive analysis** in chat + download HTML dashboard if applicable

---

## Usage Examples

See the [`examples/`](examples/) folder for real-world demonstrations:

- **[SCAN Mode](examples/example-scan-us-trending-now.md)** — Daily trend scout for the US market
- **[DEEP DIVE Mode](examples/example-deepdive-sustainable-fashion-sg-12m.md)** — 12-month analysis of "sustainable fashion" in Singapore
- **[COMPARE Mode](examples/example-compare-matcha-latte-vs-oat-milk-uk-12-months.md)** — "Matcha Latte vs Oat Milk" for UK café strategy

Each example includes script command, raw JSON output, LLM analysis, and final chat output.

---

## Output

### What You Get

#### Mode 1: SCAN
- 📝 **Markdown report** in chat (no downloads)
- Top 5 trends with explanations, lifecycle stage, and content ideas

#### Mode 2: DEEP DIVE
- 📝 **Markdown analysis** in chat (50–100 lines of strategic insights)
- 📊 **HTML dashboard** saved locally at `output/dashboard-{keyword}.html`
  - Interactive Chart.js line graph showing trend interest over time
  - Regional interest map (if applicable)
  - Related queries table
  - Fully responsive, works on desktop + mobile
- 💾 **Raw JSON data** saved at `output/trend-data-{keyword}.json` (for archival/further analysis)

#### Mode 3: COMPARE
- 📝 **Comparative markdown report** in chat
- 📊 **HTML comparison dashboard** at `output/dashboard-compare-{slug}.html`
  - Multi-line chart comparing all keywords
  - Head-to-head metrics table
  - Geographic interest breakdown
- 💾 **Raw comparison JSON** at `output/compare-data-{slug}.json`

### Opening the HTML Dashboard

Simply open the `.html` file in any web browser:
- **Chrome, Firefox, Safari, Edge** all supported
- **No internet connection needed** — fully offline after generation
- **Share-friendly** — send the HTML file via Slack, email, or Discord

---

## Limitations

### What Trend Radar Can Do
✅ Google Trends search interest data (what people are searching)
✅ Regional trends (99+ countries)
✅ Historical analysis (up to 5 years)
✅ Related queries and rising topics
✅ Comparison between keywords

### What Trend Radar Cannot Do
❌ **Social media metrics** — TikTok, Twitter/X, Instagram follower counts are NOT included
❌ **Real-time stock prices or crypto tokens** — Use specialized financial APIs instead
❌ **YouTube view counts or channel analytics** — Use YouTube Analytics API
❌ **News sentiment analysis** — Trends show volume, not sentiment
❌ **Predictive forecasting** — We show historical + current data, not future predictions

### Technical Limitations

#### 1. **pytrends is Unofficial**
- Google Trends has no official API; `pytrends` is a community-built scraper
- Occasionally, Google may change the underlying page structure, causing errors
- **Workaround:** If you hit errors, wait 1–2 hours and retry. If persistent, check the [pytrends GitHub issues](https://github.com/GeneralMills/pytrends/issues)

#### 2. **Rate Limiting**
- Google Trends may rate-limit after 5–10 rapid requests
- **Error:** `TooManyRequestsError` or HTTP 429
- **Workaround:** Wait 2–3 minutes between requests. Use different regions to load-balance

#### 3. **Data Availability**
- Niche or very new keywords may return zero data
- Small regions (population < 1M) may have limited data
- Seasonal keywords show data spikes only during relevant season

#### 4. **Timeframe Constraints**
- Google Trends shows data differently for different timeframes:
  - Last 1 month: Daily granularity
  - Last 3–12 months: Weekly granularity
  - Last 5 years: Monthly granularity
- Cannot request data older than 5 years

#### 5. **Comparison Limit**
- Can compare maximum 5 keywords at once
- Comparing 6+ keywords requires multiple requests

#### 6. **No Real-Time Data**
- Data lags by 24–48 hours
- "Real-time" trending list (SCAN mode) is updated every 24 hours by Google

---

## Troubleshooting

### Common Issues & Fixes

#### "No module named 'pytrends'"
```
❌ Error: ModuleNotFoundError: No module named 'pytrends'
```
**Fix:** Install the package
```bash
pip install pytrends
# or if you have both Python 2 and 3:
pip3 install pytrends
```

#### "TooManyRequestsError (HTTP 429)"
```
❌ Error: The request failed: Google returned a response with code 429
```
**Fix:** Rate limit hit. Wait 2–3 minutes before retrying.
```bash
# Retry after waiting
python3 scripts/fetch-google-trends-data.py analyze --keyword "your-keyword" --region US
```

#### "No data returned / Empty results"
```
❌ Results: {"status": "success", "trending": []}
```
**Fix:** Try one of:
- Use a broader keyword spelling (e.g., "AI" instead of "AGI")
- Switch to a larger region (e.g., `US` instead of `SG`)
- Extend timeframe (e.g., `12m` instead of `1m`)

#### "Invalid region code 'XX'"
```
❌ Error: Unknown region code 'XX'
```
**Fix:** Use valid ISO 3166-1 alpha-2 country codes. Common codes:
```
US (United States)    | JP (Japan)       | AU (Australia)
GB (United Kingdom)   | SG (Singapore)   | IN (India)
BR (Brazil)          | DE (Germany)     | FR (France)
KR (South Korea)     | CA (Canada)      | MX (Mexico)
```

#### "ConnectionError / Network timeout"
```
❌ Error: ConnectionError: Network is unreachable
```
**Fix:** Check your internet connection. Retry once. If persistent, Google Trends may be temporarily unavailable; try again in 5 minutes.

#### "HTML dashboard fails to generate"
```
❌ Script error: generate-trend-dashboard-html.py returned non-zero exit code
```
**Fix:**
1. Verify the JSON data file exists: `output/trend-data-{keyword}.json`
2. Check JSON is valid: `python3 -m json.tool output/trend-data-{keyword}.json`
3. Ensure `output/` directory exists; if not, create it manually
4. Re-run the fetch script to generate fresh data, then retry dashboard generation

---

## Support & Feedback

**Found a bug?** Check the `### Troubleshooting` section in `SKILL.md` for error handling scripts.

**Want to contribute?** Trend Radar is powered by the OpenClaw ecosystem. Feedback on accuracy, usability, or new features is welcome.

---

**Last updated:** March 2026
**Status:** Production-ready
**Version:** 1.0
