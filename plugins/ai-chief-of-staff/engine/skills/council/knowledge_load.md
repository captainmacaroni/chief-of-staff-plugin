---
skill_type: council
loaded_by: engine/workflows/thinking/council_assembly.md, engine/workflows/thinking/orchestrated_council.md
loads_at_runtime: engine/skills/knowledge/search.md (for the repo search step)
trigger: Council assembly or orchestrated_council needs a domain briefing before convening
summary: How to research a decision topic — what to search, which sources to prioritize, how to synthesize — so council personas reason against real domain expertise rather than the model's prior average.
context_cost: medium
---

# Knowledge Load

> **Skill.** Loaded by `council_assembly.md` and `orchestrated_council.md`. Defines how to research a decision topic — what to search, what sources to prioritize, how to synthesize — so that council personas are calibrated against real domain expertise rather than Claude's prior average.
>
> **Also loads:** `engine/skills/knowledge/search.md` — for the repo search step (semantic retrieval over brain knowledge files, with lexical fallback).

---

## What this skill does

Given a topic and decision domain, produces a **domain briefing**: a structured synthesis of what a credible expert in this field would know, care about, dispute, and push back on. The briefing is passed to persona construction (assembly) and to each subagent (orchestrated council).

The briefing is not a summary of search results. It is a synthesized knowledge base — the difference between "here are five articles" and "here is what an expert in this domain actually knows."

---

## Search strategy

Run two searches in parallel.

### Search 1 — Web search (external)

**What to search for:**

1. **Seminal frameworks:** "What are the foundational frameworks, models, or thinkers in [domain]?" Look for work that has shaped how practitioners in the field reason — not just the latest news.

2. **Current best practices:** "What are the current consensus best practices in [domain] for [decision type]?" Look for practitioner-facing content — trade publications, professional associations, industry standards bodies.

3. **Active debates:** "What are the current disagreements or unresolved questions in [domain]?" Where do credible experts disagree? What's being debated at conferences or in the practitioner press?

4. **Failure patterns:** "What are the most common failure modes for [decision type] in [domain]?" Postmortems, case studies, cautionary examples. These calibrate the skeptics on the panel.

**Source priority (highest to lowest):**

| Tier | Source types |
|---|---|
| **1 — Authoritative** | Academic journals, regulatory bodies, industry standards (NAIC, ISO, SOA, CAS, etc. for insurance; relevant equivalents for other domains) |
| **2 — Practitioner** | Trade publications (Insurance Journal, The Insurer, AM Best, Carrier Management for insurance; relevant equivalents for other domains), professional association reports, conference proceedings |
| **3 — Reputable general** | Major newspaper business sections, well-regarded business books, recognized consulting firm research (McKinsey, Bain, Oliver Wyman) |
| **4 — Contextual** | News articles, blog posts, LinkedIn thought leadership — useful for current events and emerging perspectives, low weight for foundational claims |

**Discard:** AI-generated summaries without citation, aggregator review sites, anonymous forum posts.

**Depth target:** 4–6 high-quality sources per search thread. More is not better — synthesize fewer sources deeply rather than cataloguing many sources shallowly.

---

### Search 2 — Repo search (internal brain knowledge)

Loads `engine/skills/knowledge/search.md`. Run semantic search first if the index is available; fall back to lexical grep if not.

**Semantic search (preferred):**
```bash
python3 engine/scripts/kb_index_query.py "<decision domain and key question>" --top 8
```
Read the top results and load files that score above the threshold. If the index is unavailable, proceed to lexical fallback.

**Lexical fallback:**
Scan the brain's own knowledge subfolders directly for files relevant to the decision domain:

- `brain/knowledge/domain/` — load `domain_moc.md` first; it routes to the right files
- `brain/knowledge/strategic_thinking/` — identify which mental models are most relevant to the decision type
- `brain/knowledge/judgment_debiasing/` — identify which biases are most likely to operate in this decision context

**Matching logic (for both search modes):**
- Insurance-domain decisions → load relevant insurance files
- Strategy / competitive / market decisions → load `first_principles.md`, `second_order_thinking.md`, `inversion.md`
- High-confidence decisions, or decisions involving continuation of existing work → always load `confirmation_bias.md`, `sunk_cost_fallacy.md`
- Decisions involving estimates or projections → load `overconfidence.md`, `base_rate_neglect.md`, `probabilistic_thinking.md`

---

## Synthesis output format

Produce the domain briefing in this format:

```
DOMAIN BRIEFING — [Topic]
Generated: [date]
Domain: [primary domain(s)]

─── FOUNDATIONAL FRAMEWORKS ───

[2–4 frameworks, models, or thinkers that shape how experts in this domain reason.
For each: name, one-sentence description, why it's relevant to this decision.]

─── CURRENT CONSENSUS ───

[What credible practitioners in this domain currently agree on.
Bullet list, 3–5 items. Each item is a specific claim, not a vague generality.
Note the confidence level: strong consensus vs. emerging consensus vs. contested.]

─── ACTIVE DEBATES ───

[Where credible experts disagree.
Bullet list, 2–4 items. For each: the question in dispute, the main positions, who holds each position.
These debates are where the best council disagreement will come from.]

─── COMMON FAILURE MODES ───

[The most frequent ways decisions like this go wrong.
Bullet list, 3–5 items. Specific, grounded in evidence — not generic warnings.
Each failure mode should be traceable to a real pattern (case study, postmortems, practitioner literature).]

─── BIASES MOST LIKELY ACTIVE ───

[From the repo search: which cognitive biases are most likely to be operating in this specific decision.
2–3 biases, each with a one-sentence note on how it's likely manifesting here.]

─── SOURCES ───

[List sources used, with tier classification. Omit Tier 4 sources if Tier 1–3 sources were sufficient.]
```

---

## Quality gates before passing the briefing

Before passing the domain briefing to assembly or orchestrated council, verify:

- [ ] At least one Tier 1 or Tier 2 source per search thread
- [ ] Frameworks section contains named models, not just vague descriptions
- [ ] Active debates section contains genuine disagreement, not strawmen
- [ ] Failure modes are specific (named patterns, not "things can go wrong")
- [ ] No briefing content is fabricated — if a source doesn't exist, don't invent it; note the gap instead

---

## When the domain is outside the brain's knowledge files

If the decision domain doesn't overlap with the brain's existing knowledge subfolders (insurance, strategic_thinking, judgment_debiasing), rely entirely on the web search. Note in the briefing that no internal knowledge files were loaded, and flag whether the brain's domain knowledge should be extended for future decisions in this area.

---

## Loaded by

- `engine/workflows/thinking/council_assembly.md` — Step 3 (generate domain briefing for persona construction)
- `engine/workflows/thinking/orchestrated_council.md` — Step 2 (load or refresh briefing before spawning subagents)
