# Example: WebSearch Discovery Mode — Keyword Only, No URL

**Scenario:** User has no URL, only a vague keyword. Skill uses DISCOVERY + WebSearch mode.

---

## Conversation

**User:** Tìm điểm yếu của các app thiền định phổ biến

---

**Character (Intake Q1):**
> Bạn muốn tìm gap trên platform nào?
> - App Store (iOS)
> - Google Play (Android)
> - Tổng hợp web (WebSearch) — không cần URL, miễn phí

**User:** Không biết, cứ tìm web đi

---

**Character (Intake Q2):**
> Bạn có app cụ thể nào muốn phân tích không? (ví dụ: Headspace, Calm, Insight Timer)

**User:** Không, cứ tự tìm

---

**Character:**
> Intake complete. Mode: **DISCOVERY + WebSearch**. Đang tìm top competitors và phân tích reviews...

---

## Execution

```
[WebSearch] "meditation app worst reviews complaints reddit 2025"
[WebSearch] "headspace calm insight timer 1 star reviews common problems"
[WebSearch] "best meditation app alternatives complaints"
```

*No script invoked — pure LLM WebSearch qualitative analysis.*

---

## Output

```markdown
## Gap Analysis: Meditation Apps — WebSearch Discovery
**Date:** 2026-03-10 | **Reviews analyzed:** WebSearch (qualitative) | **Competitors:** Headspace, Calm, Insight Timer

⚠️ Confidence: LOW — Web search mode. Results are qualitative indicators, not statistically significant.
⚠️ Web search mode — qualitative, lower confidence. Verify with direct platform fetch for higher accuracy.

---

### Gap #1: Subscription Cost — Score: 8.1/10
**Frequency:** Very common across all sources
**Category:** value_mismatch
**Evidence quotes:**
- "Headspace costs $70/year for content that doesn't change much" (Reddit r/meditation)
- "Calm keeps raising prices, now $100/year — not worth it for what you get"
- "I cancelled after the free trial, way too expensive for guided breathing"
**Product Opportunity:** Freemium model with meaningful free tier, or one-time purchase option
**Messaging Angle:** "Full library access, no subscription trap"

---

### Gap #2: Content Repetition — Score: 7.4/10
**Frequency:** High — appears in reviews for all 3 top apps
**Category:** missing_features
**Evidence quotes:**
- "I've been using Headspace 2 years and I've basically heard every meditation"
- "Calm doesn't add new content often enough — paying monthly for the same stuff"
- "Insight Timer has tons of content but it's hard to find new stuff"
**Product Opportunity:** Dynamic content refresh, personalized rotation, community-submitted sessions
**Messaging Angle:** "New sessions added weekly — never the same meditation twice"

---

### Gap #3: No Offline Mode — Score: 6.9/10
**Frequency:** Moderate — especially noted by travelers
**Category:** missing_features
**Evidence quotes:**
- "Useless on flights — requires internet to load anything" (App Store, 1-star)
- "Why can't I download sessions? I travel for work"
- "Keeps buffering on slow connections, ruins the experience"
**Product Opportunity:** Full offline download library
**Messaging Angle:** "Works anywhere — plane, subway, mountains. No wifi needed."

---

### Gap #4: Onboarding Too Generic — Score: 6.2/10
**Frequency:** Moderate
**Category:** ux_usability
**Evidence quotes:**
- "Everyone starts with the same 'basics' course regardless of experience level"
- "I've meditated for years — being forced through beginner content is patronizing"
- "No quiz to figure out what I actually need"
**Product Opportunity:** Intake quiz to route users to right content level
**Messaging Angle:** "Personalized from day one — we meet you where you are"

---

### Gap #5: Poor Sleep Content Variety — Score: 5.8/10
**Frequency:** Noticeable in 1-2 star reviews
**Category:** missing_features
**Evidence quotes:**
- "Sleep stories are the same 10 options for months"
- "Headspace sleep sounds loop awkwardly — wakes me up"
- "Need more variety in sleep meditations"
**Product Opportunity:** Curated sleep track library with diverse narrators/styles
**Messaging Angle:** "200+ sleep meditations — find your perfect wind-down"

---

### Strategic Summary
**Universal gaps** (all competitors fail): Subscription cost, content stagnation, no offline mode
**Unique gaps:** Calm (sleep content), Insight Timer (discoverability), Headspace (rigid onboarding)
**Quick wins** (high frequency + easy to fix): Offline download, content refresh schedule
**Messaging priority:**
1. Affordable pricing with real free tier
2. Fresh content weekly (solves repetition)
3. Offline-first design
```

---

## Notes for Character

- To get HIGH confidence results, suggest follow-up with App Store fetch:
  ```
  "Muốn kết quả chính xác hơn? Tôi có thể fetch trực tiếp từ App Store.
  Ví dụ: https://apps.apple.com/us/app/headspace/id493145008"
  ```
- Save to state not recommended for WebSearch mode — results are not reproducible
