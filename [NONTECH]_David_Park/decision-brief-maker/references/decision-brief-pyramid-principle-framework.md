# Decision Brief — Pyramid Principle Framework

## Pyramid Structure (Bottom Line Up Front)

```
LAYER 1 — RECOMMENDATION (1 sentence)
  → Kết luận trước. Không dẫn dắt, không warm-up.
  → Format: "Recommended: [Option X] — [one-line rationale]"

LAYER 2 — KEY ARGUMENTS (2-3 bullets)
  → Lý do tại sao Option X tốt nhất (không phải mô tả Option X)
  → Each argument supported by 1 data point từ user input

LAYER 3 — EVIDENCE & ALTERNATIVES (table)
  → Comparison table: tất cả options, tất cả criteria
  → Đủ để defend nếu bị challenge trong board meeting

LAYER 4 — RISKS & MITIGATIONS
  → 2-3 rủi ro chính của recommendation
  → Mitigation plan cho mỗi rủi ro

LAYER 5 — NEXT ACTION
  → 1 action item duy nhất: ai làm gì, deadline khi nào
```

## Intake → Pyramid Mapping

```
User input: "vấn đề"           → RECOMMENDATION context
User input: "các lựa chọn"     → ALTERNATIVES table rows
User input: "dữ liệu/context"  → EVIDENCE cho KEY ARGUMENTS
User input: "ai quyết định"    → tone (CEO = blunt, Board = diplomatic)
User input: "deadline"         → NEXT ACTION deadline
```

## LLM Scoring Logic

LLM tự chấm điểm mỗi option theo 4 tiêu chí mặc định:

| # | Criteria | Scale | Note |
|---|----------|-------|------|
| 1 | Cost efficiency (chi phí) | 1–5 | 5 = cheapest |
| 2 | Speed to execute (tốc độ triển khai) | 1–5 | 5 = fastest |
| 3 | Risk level (rủi ro) | 1–5 | 5 = lowest risk |
| 4 | Strategic fit (phù hợp chiến lược) | 1–5 | 5 = best fit |

**Composite score** = average of 4 criteria

**Option có composite score cao nhất** = RECOMMENDATION

### Override Rule

Nếu user nói "budget constraint là X":
- Cost efficiency weight tăng lên **40%**
- Các tiêu chí còn lại chia đều **20% mỗi tiêu chí**

### Tone Mapping by Decision Maker

| Decision Maker | Tone Style |
|----------------|-----------|
| Self / Founder | Direct, data-forward |
| CEO | Blunt, bottom-line first, no fluff |
| Board | Diplomatic, risk-aware, formal register |
| Leadership Team | Balanced, collaborative framing |
