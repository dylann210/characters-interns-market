# Example: YouTube Summary — Tech Talk for Blog Writeup

## User Prompt

> "Summarize this video for me: https://youtube.com/watch?v=EXAMPLE — I need the key takeaways for a blog post."

---

## Agent Response

## Video Summary: "The Real Cost of Running LLMs in Production" — MLOps Community Talk

### Key Points
- **[00:02:14]** — The speaker argues that 80% of LLM production costs come from inference latency optimization failures, not token pricing. Most teams over-optimize for prompt cost and under-optimize for batch scheduling and caching.
- **[00:08:45]** — Semantic caching (reusing embeddings for near-duplicate queries) can cut inference costs by 35-60% for FAQ-style workloads. The speaker demos a Redis-based implementation that adds under 5ms latency overhead.
- **[00:17:30]** — Model routing — sending simple queries to a cheap 7B model and complex ones to GPT-4o — is presented as the highest-ROI optimization available today. A 70/30 routing split can reduce costs by ~50% with minimal quality loss.
- **[00:26:00]** — The talk calls out a common anti-pattern: teams that fine-tune large models for tasks that prompt engineering on smaller models handles equally well, burning GPU budget unnecessarily.
- **[00:34:55]** — Closing argument: the companies winning on LLM economics in 2025 are not the ones with the best models — they are the ones with the best request pipelines. Infrastructure discipline beats model selection.

### Notable Quotes
> "You're not paying for intelligence. You're paying for your lack of a caching layer." — Speaker (ML Infrastructure Lead, unnamed company)

> "The model is the easy part. The queue is where your money goes." — Speaker

### Worth Your Time?
This is essential viewing for engineers and PMs responsible for LLM infrastructure budgets. If you're already running semantic caching and model routing, the first 20 minutes will be review — skip to 00:26 for the fine-tuning anti-patterns section. Reading this summary is sufficient for a high-level blog post; watch the full video if you need the implementation details.

### What to do with this
- **For the blog post**: lead with the model routing stat (50% cost reduction with 70/30 split) — it's the most concrete, surprising finding and will anchor reader attention. Structure the post around the "infrastructure discipline > model selection" thesis.
- **Suggested angles for Sarah's post**: "Why Your LLM Bill Is a Caching Problem, Not a Model Problem" — positions against the common instinct to chase cheaper models rather than fix the pipeline.
