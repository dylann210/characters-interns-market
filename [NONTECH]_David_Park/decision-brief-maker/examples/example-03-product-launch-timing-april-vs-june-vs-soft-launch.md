# Example 03: Product Launch Timing Decision (April vs June vs Soft Launch)

## User Input

```
Product ready. Cân nhắc thời điểm launch:
A - Launch tháng 4: trước đối thủ, nhưng marketing chưa sẵn sàng
B - Launch tháng 6: marketing đủ budget, team đầy đủ, nhưng đối thủ có thể ra trước
C - Soft launch tháng 4, full launch tháng 6: phức tạp hơn, chia nhỏ effort
CEO quyết định. Đang cân nhắc market timing vs execution quality.
```

## Skill Output (Chat preview)

### Decision Brief: Product Launch Timing

**Recommended:** Option C — Soft Launch April, Full Launch June
**Rationale:** Secures market presence before competitor while giving marketing team 6 weeks to prepare a full campaign — avoids the false binary between speed and quality.

---

**Key Arguments:**

1. **Breaks the false binary:** Options A and B force a trade-off between timing and readiness. Option C decouples them — soft launch in April plants the flag, full launch in June fires the full marketing engine.
2. **Competitive cover at low cost:** A soft launch (limited users, no paid ads) establishes a live product URL, PR-able milestone, and early user data — enough to neutralize competitor's first-mover advantage.
3. **Early signal de-risks June:** 6 weeks of real user behavior before full launch = better messaging, sharper positioning, and known bugs fixed before mass audience arrives.
4. **Option A downside is asymmetric:** Launching with unprepared marketing wastes the launch moment — a product launch is a one-time event; a botched first impression compounds negatively.

---

**Options Comparison:**

| Option | Market Timing | Marketing Readiness | Execution Risk | Early Signals | Score |
|--------|--------------|--------------------|--------------:|--------------|-------|
| A — Full Launch April | First ✅ | Low ⚠️ | High | None | 5.3/10 |
| B — Full Launch June | Late ⚠️ | High ✅ | Low | None | 6.1/10 |
| **C — Soft Apr / Full Jun** | **First ✅** | **High ✅** | **Medium** | **Yes ✅** | **8.6/10** |

*Scoring criteria: Market timing (25%), Execution quality (30%), Risk profile (25%), Learning opportunity (20%)*

---

**Risk Assessment:**

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Soft launch leaks to press before full campaign | Medium | Medium | No-index page, invite-only access, NDA for beta users |
| Competitor launches full product in May, steals narrative | Medium | High | Pre-draft press release; have CEO available for reactive media in May |
| Team stretched managing two launch events | Medium | Medium | Assign separate DRI for soft vs. full launch; share assets where possible |
| Soft launch bugs damage brand before full launch | Low | High | Beta cohort = 20–50 trusted users only; no public signup form |

---

**Next Action:** CEO — Confirm Option C, assign Soft Launch DRI, and set April soft-launch scope (user cap, features included) by **end of week**.

---
*DOCX generated: `output/decision-brief-product-launch-timing-20260310.docx`*

## Notes

- **Interesting:** This example shows the skill's ability to reframe the decision — the user presented 3 options as if they were mutually exclusive trade-offs, but Option C reveals they aren't. Good briefs don't just score options, they clarify the decision space.
- **Asymmetric risk framing:** Argument #4 uses asymmetric reasoning ("launch moment is one-time") — this is a pyramid principle move: one strong qualitative argument can outweigh quantitative scoring in certain decisions.
- **CEO audience:** Brief is tight and action-oriented. No footnotes, no methodology deep-dives — CEO wants a recommendation with enough evidence to defend to the board, not a consulting slide deck.
- **Mixed-language input handled:** User input is Vietnamese-English hybrid (common in Vietnamese startup context); output is clean formal English suitable for investor/board-level sharing.
