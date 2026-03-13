# Example: BATCH Mode — Compare Top 5 Cooking Niche Videos to Find Viral Pattern

**Mode:** BATCH
**Persona:** Naomi Brooks, GenZ Content Strategist
**Scenario:** User wants to find the dominant viral formula in the YouTube cooking niche by cross-analyzing 5 top-performing videos from different creators (Gordon Ramsay, Joshua Weissman, Ethan Chlebowski, Babish Culinary Universe, Internet Shaquille).

---

## User Input

```
Compare these 5 cooking videos and find the pattern:

1. https://www.youtube.com/watch?v=rAuTx_GfQ6c  (Gordon Ramsay)
2. https://www.youtube.com/watch?v=MsXqHiJjKLM  (Joshua Weissman)
3. https://www.youtube.com/watch?v=b2bVzusE2sk  (Ethan Chlebowski)
4. https://www.youtube.com/watch?v=qEBb-YSGYQE  (Babish Culinary Universe)
5. https://www.youtube.com/watch?v=sH8k2_JEfhY  (Internet Shaquille)
```

*(Illustrative URLs — represent real viral cooking videos from each creator)*

---

## Step 1: Script Execution

```bash
python3 skill_new/viral-content-decoder/scripts/fetch-viral-content-data.py batch \
  --urls "https://www.youtube.com/watch?v=rAuTx_GfQ6c,https://www.youtube.com/watch?v=MsXqHiJjKLM,https://www.youtube.com/watch?v=b2bVzusE2sk,https://www.youtube.com/watch?v=qEBb-YSGYQE,https://www.youtube.com/watch?v=sH8k2_JEfhY"
```

---

## Step 2: Script Output (JSON Array)

```json
[
  {
    "video_id": "rAuTx_GfQ6c",
    "url": "https://www.youtube.com/watch?v=rAuTx_GfQ6c",
    "title": "How To Make The Perfect Scrambled Eggs | Gordon Ramsay",
    "channel": "Gordon Ramsay",
    "publish_date": "2010-10-19T00:00:00Z",
    "views": 51200000,
    "likes": 672000,
    "comments": 48300,
    "duration": "PT3M11S",
    "transcript": "Right, scrambled eggs. The secret — don't overcook them. Butter in the pan, cold. Eggs in, cold. You stir constantly — not whisk, stir. Off the heat, on the heat. That's the secret. Creme fraiche, chives. Served on hot toast. That is perfect scrambled eggs. The mistake everyone makes is too much heat too early. You lose the texture, you lose the flavour. Take your time. It's 3 minutes. Anyone can do this.",
    "fetched_at": "2026-03-12T03:25:45Z"
  },
  {
    "video_id": "MsXqHiJjKLM",
    "url": "https://www.youtube.com/watch?v=MsXqHiJjKLM",
    "title": "Making McDonald's Big Mac At Home, But Better",
    "channel": "Joshua Weissman",
    "publish_date": "2020-06-11T00:00:00Z",
    "views": 12800000,
    "likes": 381000,
    "comments": 14200,
    "duration": "PT8M42S",
    "transcript": "Today I'm making a Big Mac at home — but better, and probably cheaper. Now I know what you're thinking: Josh, why would I make this when I can just buy one? Because yours will be 10x better. Special sauce first. Mayo, pickle relish, yellow mustard, white wine vinegar, garlic powder, onion powder, paprika. That's the sauce. Now the beef — 80/20 ground beef, thin patties, smash them. Two patties per burger. Assemble: bottom bun, sauce, lettuce, cheese, onion, pickles, middle bun, sauce, more lettuce, more cheese, more onion, more pickles, top bun. Compare that to a real Big Mac... yeah, no contest.",
    "fetched_at": "2026-03-12T03:25:46Z"
  },
  {
    "video_id": "b2bVzusE2sk",
    "url": "https://www.youtube.com/watch?v=b2bVzusE2sk",
    "title": "I Tested 5 Viral Food Hacks — Here's What Actually Works",
    "channel": "Ethan Chlebowski",
    "publish_date": "2022-03-15T00:00:00Z",
    "views": 4100000,
    "likes": 156000,
    "comments": 8900,
    "duration": "PT12M08S",
    "transcript": "I spent a week testing 5 viral food hacks you've probably seen on TikTok to figure out which ones are actually worth your time. Spoiler: 2 of them are genuinely great, 2 are useless, and 1 almost ruined my dinner party. Hack 1: Freezing grapes as ice cubes for wine. Result: actually solid. Hack 2: Pasta water in everything. Result: yes, it works, here's why — starch emulsifies the sauce. Hack 3: Viral feta pasta. Result: overrated, but fixable with these tweaks. Hack 4: One-pan salmon. Result: works, but only if you don't skip the skin crisping step. Hack 5: Microwave mug cake. Result: edible, not good. Science: this is what's happening at each step...",
    "fetched_at": "2026-03-12T03:25:47Z"
  },
  {
    "video_id": "qEBb-YSGYQE",
    "url": "https://www.youtube.com/watch?v=qEBb-YSGYQE",
    "title": "Basics with Babish: Beef Wellington",
    "channel": "Babish Culinary Universe",
    "publish_date": "2018-02-19T00:00:00Z",
    "views": 18700000,
    "likes": 439000,
    "comments": 22100,
    "duration": "PT7M55S",
    "transcript": "Welcome to Basics with Babish where every week we have a look at a technique or dish from the world of film and television. This week, we're making Gordon Ramsay's signature dish from Hell's Kitchen — the Beef Wellington. This is one of the most technically demanding dishes in classical cookery. You'll need a beef tenderloin, dijon mustard, mushroom duxelles — that's a fancy French word for very finely chopped mushrooms cooked until all the moisture is gone — prosciutto, and puff pastry. Sear the beef first — high heat, all sides, 2 minutes total. Brush with mustard. Wrap in prosciutto and duxelles. Roll in puff pastry. Bake at 425°F for 25 minutes. Rest 10 minutes. Slice. The cross-section should be blush pink all the way through.",
    "fetched_at": "2026-03-12T03:25:48Z"
  },
  {
    "video_id": "sH8k2_JEfhY",
    "url": "https://www.youtube.com/watch?v=sH8k2_JEfhY",
    "title": "You're Cooking Garlic Wrong (And So Was I)",
    "channel": "Internet Shaquille",
    "publish_date": "2023-09-07T00:00:00Z",
    "views": 6800000,
    "likes": 287000,
    "comments": 19400,
    "duration": "PT6M22S",
    "transcript": "I want to show you something that changed how I cook forever, and I'm a little embarrassed I didn't know it until last year. You're probably adding garlic too early, and you're burning it. Garlic goes from raw to burnt in 30 seconds. Most recipes say 'cook garlic until fragrant' — that's 15-20 seconds, not 2 minutes. Here's what burnt garlic actually tastes like versus properly bloomed garlic. The difference is insane. Rule: garlic goes in AFTER your onions are soft, AFTER your proteins are mostly cooked. Temperature matters more than time. And here's the move that'll level you up: add garlic off the heat, let the residual temperature bloom it. You'll never burn garlic again.",
    "fetched_at": "2026-03-12T03:25:49Z"
  }
]
```

---

## Step 3: LLM Cross-Analysis (Internal — Individual Breakdowns)

| # | Title | Hook Type | Body Pattern | Dominant Emotion | CTA Type | Viral Score |
|---|-------|-----------|-------------|-----------------|----------|-------------|
| 1 | Gordon Ramsay Scrambled Eggs | Authority claim + Contrarian ("secret") | Demo-with-principle | Trust + Desire | Implicit (no CTA) | 8.5/10 |
| 2 | Joshua Weissman Big Mac | Challenge framing ("but better") | Copycat-Improvement | Achievement + Curiosity | End-card + subscribe | 8.0/10 |
| 3 | Ethan Chlebowski Viral Hacks | Suspense + Spoiler hint ("1 almost ruined") | List + Verdict | Curiosity + Trust | None (organic) | 8.5/10 |
| 4 | Babish Beef Wellington | Prestige framing ("most technically demanding") | Tutorial-Story hybrid | Awe + Achievement | Subscribe mid-video | 8.0/10 |
| 5 | Internet Shaquille Garlic | Shame hook ("You're doing X wrong") | Myth-Bust + Rule | Surprise + Relief | Implicit save behavior | 9.0/10 |

---

## Step 4: Final Output (Chat)

```
## 🎬 Niche Pattern Report: YouTube Cooking
**Videos analyzed:** 5 | **Date:** 2026-03-12

### Videos Included
| # | Title | Channel | Views | Duration | Viral Score |
|---|-------|---------|-------|----------|-------------|
| 1 | How To Make The Perfect Scrambled Eggs | Gordon Ramsay | 51.2M | 3:11 | 8.5/10 |
| 2 | Making McDonald's Big Mac At Home, But Better | Joshua Weissman | 12.8M | 8:42 | 8.0/10 |
| 3 | I Tested 5 Viral Food Hacks | Ethan Chlebowski | 4.1M | 12:08 | 8.5/10 |
| 4 | Basics with Babish: Beef Wellington | Babish Culinary Universe | 18.7M | 7:55 | 8.0/10 |
| 5 | You're Cooking Garlic Wrong | Internet Shaquille | 6.8M | 6:22 | 9.0/10 |

---

### Hook Patterns
- **Dominant type:** Contrarian/Myth-Bust (3/5 videos) — "You're doing X wrong", "secret", "but better"
- **Common opener pattern:** Challenge viewer's existing knowledge or behavior in the first sentence
- **Runner-up:** Authority framing (2/5) — credential or prestige claim before demo
- **Outlier:** Joshua Weissman's "but better" is a Challenge hook — works because the implicit comparison triggers competitive curiosity, not just myth-busting

### Structure Patterns
- **Dominant pattern:** Demo-with-Principle (4/5 videos) — show steps, explain the science/reason behind each
- **Avg content blocks:** 4-6 (Intro premise → Why it matters → Step-by-step → Result reveal)
- **Pacing:** Fast cuts for prep steps (2-3s per cut), slower holds for beauty shots and key technique moments
- **Outlier:** Ethan Chlebowski uses a List + Verdict structure (more journalistic than culinary) — works because audience delegates judgment to a trusted tester

### Emotional Patterns
- **Most common triggers (across all 5):** Curiosity, Trust/Authority, Achievement ("I can do this")
- **Dominant arc:** Ignorance → Revelation → Empowerment — viewer feels smarter after watching
- **Secondary arc:** Desire → How-To → Pride (Babish, Joshua)
- **Key insight:** Cooking niche rewards credibility stacking (reasons WHY, not just WHAT) — viewers stay for the principle, not just the recipe

### Length Sweet Spot
- **Range:** 3:11 – 12:08
- **Optimal:** 6-9 minutes (3 of 5 top performers land here)
- **Note:** Short-form (Gordon's 3:11) works ONLY with extreme authority credibility. Without name recognition, aim for 6-9 min to allow principle explanation.

### Engagement Patterns
- **Like-to-view ratio:** 1.3% (Babish) → 4.2% (Internet Shaquille) — myth-bust format over-indexes on likes
- **Comment-to-view ratio:** 0.09% (Gordon) → 0.29% (Internet Shaquille) — debate-triggering hooks ("You're doing X wrong") drive 3x more comments
- **Top engagement driver:** Videos that make viewers feel they were previously wrong generate strongest save + comment behavior

---

### The Cooking Niche Formula

> **Hook:** "You're [doing X] wrong" or "The [common thing] you're doing is ruining your [result]"
> **Body:** Demo-with-Principle — show each step + explain the science in one sentence
> **Emotion:** Ignorance → Revelation → Empowerment (viewer leaves feeling smarter)
> **Length:** 6-9 minutes (enough to explain principles, short enough to maintain pace)
> **CTA:** Implicit save behavior ("you'll want to remember this") > explicit subscribe asks

---

### Steal This Playbook
1. **Lead with a wrong assumption your audience holds.** "You're [X]-ing wrong" is the highest-engagement hook format in cooking — outperforms authority claims and transformation hooks for comment + save rates.
2. **Every step needs a WHY.** "Add garlic after onions" is forgettable. "Garlic burns in 30 seconds; adding it after onions are soft is the only way to control temperature" creates memory + saves.
3. **Aim for 6-9 minutes. Not shorter.** Short-form works for Gordon Ramsay because he IS the authority. You need the extra minutes to build credibility through principles — not just demos.
4. **Skip the hard CTA.** 4/5 videos drive saves/subscribes through content quality alone. The one with an explicit mid-video CTA (Babish) had the lowest like-to-view ratio of the group.
5. **Science = shareability.** Viewers share cooking content when it makes them look knowledgeable to others. Build in 1-2 "did you know" facts per video — these become the social currency people share.
```

---

## Step 5: Files Saved

- Markdown: `output/batch-cooking-niche-top5-pattern-2026-03-12.md`
- DOCX Report: `output/batch-cooking-niche-top5-pattern-2026-03-12.docx`

---

## Script Execution (DOCX Generation)

```bash
python3 skill_new/viral-content-decoder/scripts/generate-viral-report-docx.py \
  --markdown-file "skill_new/viral-content-decoder/output/batch-cooking-niche-top5-pattern-2026-03-12.md" \
  --output "skill_new/viral-content-decoder/output/batch-cooking-niche-top5-pattern-2026-03-12.docx"
```

```
✅ DOCX saved: skill_new/viral-content-decoder/output/batch-cooking-niche-top5-pattern-2026-03-12.docx
```

---

## Key Takeaway for Skill Users

BATCH doesn't just average the videos — it finds the **divergence** that matters. The outlier (Internet Shaquille, 4.2% like ratio vs. 1.3% average) reveals that myth-bust hooks dramatically outperform authority hooks for engagement — even against a creator with 51M views on a single video. Outlier analysis is where the real insight lives.
