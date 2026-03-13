# Review Gap Analyzer

Mines competitor 1-2 star reviews to extract strategic product gaps and positioning opportunities. Conversational interface — just describe your research need, no URLs required (skill discovers competitors automatically).

---

## Supported Platforms

| Platform | Cost | Setup |
|---|---|---|
| App Store (iOS) | Free | None |
| Google Play (Android) | Free | `pip install google-play-scraper` |
| Shopee (SEA) | Free | None |
| Amazon (global) | ~$0.001/req | Rainforest API key (see below) |
| Web Search | Free | None — fallback always available |

---

## Amazon API Setup

Amazon analysis requires Rainforest API (~$0.20 per 200-review analysis).
Free tier: 100 requests/month.

```
Setup:
  1. Sign up at rainforestapi.com
  2. Copy API key from dashboard
  3. export RAINFOREST_API_KEY=your_key
     (add to ~/.zshrc to persist)
```

If key is not set, the skill will show this guide automatically and fall back to Web Search mode.

---

## How to Use

Just talk to it — no commands, no URLs needed:

```
"Find product gaps in the wireless earbuds market on Amazon"
"Analyze competitor reviews for Headspace on App Store"
"What are customers complaining about for [Shopee product URL]?"
"Compare my last two analyses for the earbuds category"
```

---

## Modes

| Mode | Description |
|---|---|
| **ANALYZE** | Mine reviews for a product/category and extract gaps |
| **COMPARE** | Compare current analysis vs a previous run |
| **REPORT** | Generate a formatted gap report for a saved category |
| **LIST** | Show all saved analyses by category |

---

## Dev Setup

```bash
pip install google-play-scraper   # for Google Play support
export RAINFOREST_API_KEY=xxx     # for Amazon support (optional)
```

---

## Output Example

```
Gap #1: Battery life misrepresented — Score: 8.4/10
Frequency: 47/200 reviews (24%) across Amazon + App Store
Product Opportunity: Advertise verified battery benchmarks

Gap #2: Poor mic quality during calls — Score: 7.1/10
Frequency: 38/200 reviews (19%) on Amazon
Product Opportunity: Include third-party mic test results in listing
```

---

## Limitations

- Amazon requires paid API key (free tier: 100 req/month available)
- Shopee endpoints may change — tested on shopee.vn, shopee.sg
- Web Search mode is qualitative only (no review counts)
- One-off research tool — not a real-time monitor
