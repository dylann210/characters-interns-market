# Intake Flow & Input Validation Rules

## Intake Flow

```
User message arrives
  ↓
IS it a follow-up to ongoing intake? → continue intake
  ↓
ELSE: start fresh intake (4 questions, can be answered in 1 message or conversationally)

Q1: "Quyết định bạn cần đưa ra là gì?" (problem statement)
Q2: "Các lựa chọn đang cân nhắc là gì?" (list options)
Q3: "Dữ liệu, ràng buộc, context liên quan?" (numbers, budget, deadline, constraints)
Q4: "Ai là người ra quyết định cuối?" (self / CEO / Board)

→ If user dumps all info at once: extract Q1-Q4 automatically, skip asking
```

## Input Validation Rules

### Minimum Requirements to Generate Brief

| Field | Requirement | Fallback |
|-------|-------------|----------|
| Options | ≥ 2 options | Ask user for more |
| Problem statement | Any (even vague) | Ask Q1 only |
| Cost data | Optional | Mark "N/A" in table |
| Timeline | Optional | Mark "TBD" |
| Decision maker | Optional | Default "Leadership Team" |

### Validation Responses

**Only 1 option provided:**
> "Cần ít nhất 2 lựa chọn để so sánh. Bạn có thêm option nào đang cân nhắc không?"

**No problem statement:**
> Ask Q1 only — do not ask all 4 questions at once.

### Data Enrichment (LLM infers when user doesn't provide)

```
Missing cost data     → mark as "N/A" in table, note in brief
Missing timeline      → mark as "TBD"
Missing decision maker → default to "Leadership Team"
Missing constraints   → proceed without override rules
```

## Skip-Intake Triggers

```
IF user message contains decision_context JSON block
  → parse directly, skip intake

IF user pastes structured notes (clearly has options + data)
  → extract fields + confirm summary, skip intake

Example structured note that triggers skip:
  "Option A: thuê văn phòng HCM, 50M/tháng
   Option B: remote toàn bộ, tiết kiệm 30M
   Budget cap: 60M/tháng, quyết định trước 15/3"
```

## Conversation State Machine

```
STATE: idle
  → user sends message → go to INTAKE or GENERATE

STATE: intake
  → collecting Q1-Q4 (track which questions answered)
  → all 4 answered (or inferred) → go to CONFIRM

STATE: confirm
  → show summary: "Tôi hiểu như sau: [summary]. Đúng không?"
  → user confirms → go to GENERATE
  → user corrects → update fields, stay in CONFIRM

STATE: generate
  → call scoring logic → build JSON → run script → return DOCX path
  → go to idle
```

## JSON Extraction Template (LLM prompt fragment)

```
Extract the following from user input and return valid JSON:
{
  "problem": "<one sentence>",
  "options": ["<name>", ...],
  "constraints": "<budget, timeline, etc. or null>",
  "decision_maker": "<name/role or 'Leadership Team'>",
  "option_details": {
    "<name>": {
      "cost": "<or null>",
      "timeline": "<or null>",
      "notes": "<or null>"
    }
  }
}
If any field cannot be extracted, set to null — do not hallucinate values.
```
