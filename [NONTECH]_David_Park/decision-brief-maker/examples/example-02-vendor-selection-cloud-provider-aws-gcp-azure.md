# Example 02: Cloud Provider Vendor Selection (AWS vs GCP vs Azure)

## User Input

```
Need to pick cloud provider for new product.
Options: AWS, GCP, Azure
AWS: team familiar, more services, expensive (~$8k/month est)
GCP: cheaper (~$5k), strong ML tools, less team experience
Azure: enterprise contracts, compliance-ready, ~$7k/month
Decision for CTO + me. Need to finalize before dev sprint starts April 1.
```

## Skill Output (Chat preview)

### Decision Brief: Cloud Provider Selection for New Product

**Recommended:** Option A — AWS
**Rationale:** Team familiarity eliminates ramp-up cost; velocity gain outweighs $3k/month premium over GCP at this stage.

---

**Key Arguments:**

1. **Zero ramp-up cost:** Team already knows AWS — no training, no unfamiliar debugging, no sprint delays. Switching to GCP saves $3k/month but risks losing 2–4 weeks of sprint velocity during onboarding.
2. **Broadest service coverage:** AWS has 200+ services vs GCP's ~150. For a new product, unknowns will arise — AWS is more likely to have a native solution without custom builds.
3. **Azure eliminated early:** Enterprise compliance features are valuable only if you have enterprise customers now. At new product stage, Azure's premium is paying for features you don't use yet.
4. **GCP revisit trigger:** If product adds heavy ML/AI workloads (Vertex AI, BigQuery ML), GCP becomes worth the team upskill. Flag for Q4 review.

---

**Options Comparison:**

| Option | Monthly Cost | Team Readiness | Service Breadth | ML Strength | Score |
|--------|-------------|---------------|----------------|-------------|-------|
| **A — AWS** | **$8,000** | **High ✅** | **Excellent** | Good | **8.4/10** |
| B — GCP | $5,000 | Low ⚠️ | Good | Excellent ✅ | 6.7/10 |
| C — Azure | $7,000 | Medium | Good | Good | 5.9/10 |

*Scoring criteria: Team readiness (35%), Cost (25%), Service coverage (25%), ML capability (15%)*

---

**Risk Assessment:**

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| AWS costs exceed $8k/month as product scales | High | Medium | Set billing alerts at $9k; architect with cost-aware patterns from day 1 |
| GCP ML advantage becomes critical mid-product | Medium | Medium | Use AWS Bedrock/SageMaker as bridge; re-evaluate at 6-month mark |
| Team vendor lock-in makes future migration costly | Low | High | Abstract infra with Terraform from sprint 1 — avoid hard-coded AWS SDK calls |

---

**Next Action:** CTO — Confirm AWS account setup and cost alert configuration by **April 1** before sprint kick-off.

---
*DOCX generated: `output/decision-brief-cloud-provider-vendor-selection-20260310.docx`*

## Notes

- **Interesting:** Two plausible "winners" (AWS vs GCP) — the skill resolves the tie by weighting team readiness heavily, which is the correct call at sprint-start. A different context (e.g., ML-heavy product) would flip the recommendation.
- **Scoring transparency:** Showing criteria weights (35/25/25/15) lets the CTO challenge the model if they disagree — e.g., "I'd weight cost higher" → easy to re-run with new weights.
- **GCP revisit trigger:** The brief doesn't just say "no to GCP" — it sets a concrete condition for reconsideration. This is the pyramid principle: answer now, but preserve intellectual honesty about future pivots.
- **English input, English output:** Demonstrates skill handles full-English inputs cleanly alongside the Vietnamese examples.
