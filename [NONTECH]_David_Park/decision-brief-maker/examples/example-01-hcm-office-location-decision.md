# Example 01: HCM Office Location Decision

## User Input

```
Cần quyết định mở văn phòng HCM. Đang xem 3 options:
A - Văn phòng vật lý riêng: ~800tr/tháng, mất 3 tháng setup
B - Co-working WeWork: 450tr/tháng, 2 tuần là vào ngay
C - Remote team hoàn toàn: 120tr/tháng (tools + allowance)
Budget Q3: 2 tỷ. Deadline ra quyết định: 15/04. Gửi cho Board duyệt.
```

## Skill Output (Chat preview)

### Decision Brief: HCM Office Location

**Recommended:** Option B — Co-working WeWork
**Rationale:** Lowest burn within Q3 budget, operational in 2 weeks, preserves capital for headcount growth.

---

**Key Arguments:**

1. **Speed-to-operate:** WeWork is live in 2 weeks vs. 3-month setup for private office — avoids missing Q3 hiring window.
2. **Budget headroom:** At 450tr/month, Q3 spend = ~1.35 tỷ, leaving 650tr buffer vs. 2 tỷ ceiling. Private office burns 2.4 tỷ — exceeds budget outright.
3. **Reversibility:** Co-working contracts are typically monthly; exit cost is near-zero if HCM strategy pivots. Private office locks 12–24 months.
4. **Remote option risk:** 120tr/month is cheapest but sacrifices team cohesion during a critical growth phase — not recommended for this stage.

---

**Options Comparison:**

| Option | Monthly Cost | Setup Time | Q3 Total | Exit Flexibility | Score |
|--------|-------------|------------|----------|-----------------|-------|
| A — Private Office | 800tr | 3 months | 2.4 tỷ ❌ | Low (locked) | 4.2/10 |
| **B — WeWork** | **450tr** | **2 weeks** | **1.35 tỷ** | **High (monthly)** | **8.1/10** |
| C — Remote | 120tr | Immediate | 360tr | Very High | 5.8/10 |

*Scoring criteria: Cost fit (30%), Speed (25%), Flexibility (25%), Team impact (20%)*

---

**Risk Assessment:**

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| WeWork capacity unavailable in target district | Medium | Medium | Check 3 locations: Vinhomes, Bitexco, E.Town |
| Remote team underperforms vs co-located | Low | High | Hybrid policy: 3 days/week in-office minimum |
| Over-budget if team grows beyond desk count | Low | Medium | Upgrade plan mid-quarter if headcount +5 |

---

**Next Action:** CEO / Board — Approve Option B and direct Ops team to book WeWork walk-through by **15/04**.

---
*DOCX generated: `output/decision-brief-hcm-office-location-20260310.docx`*

## Notes

- **Interesting:** Budget constraint eliminates Option A automatically — a good example of hard constraints doing half the decision work. The skill surfaces this immediately rather than burying it.
- **Scoring nuance:** Remote (Option C) scores mid-range despite lowest cost because team-impact criterion penalizes it — demonstrates that cheapest ≠ best.
- **Vietnamese business context:** This example mixes VND amounts and bilingual notes naturally, matching how real founders/managers actually write decision inputs.
- **Board-ready output:** Audience is "Board duyệt" — brief is structured to answer Board questions (budget fit, risk, reversibility) without requiring presenter to explain context.
