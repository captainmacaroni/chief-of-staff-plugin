---
skill_type: knowledge
loaded_by: engine/skills/council/knowledge_load.md, engine/workflows/execution/dreaming.md
trigger: Workflow needs to pull relevant brain context before acting — substantive research, drafting, or decision support
summary: Semantic search across knowledge files with quality-tier weighting and recency decay. Authoritative source for tier half-lives. Falls back to grep when index is unavailable.
context_cost: medium
---

# Knowledge Base Search

> Semantic retrieval over the brain's knowledge files — surfaces the right context for any task before you act on it. Quality-weighted and recency-adjusted so canonical and current notes win over speculative or stale ones. Falls back to lexical (grep) search if no index or embedding backend is available.

## Principles

- **Load context before acting.** Before any substantive deliverable, run a search against the KB and load the top 2–3 results you'd otherwise have missed. An agent is only as good as the context it walks in with.
- **Degrade gracefully.** Semantic search is additive — it never becomes a single point of failure. If `engine/scripts/kb_index_query.py` is unavailable or returns no index, fall back to grep across the relevant knowledge subfolders. The task continues either way.
- **Quality beats quantity.** A short list of high-quality, relevant notes is better than a long list of marginally-related ones. Read the top results, not the full list.
- **Freshness matters.** Older notes lose weight over time (recency decay by tier). If a more recent note on the same topic exists, it surfaces above the older one — even if the older one uses more similar words.

---

## Scoring formula

```
final_score = cosine_similarity × quality_weight × recency_factor
```

`cosine_similarity` — semantic closeness between your query and the note chunk.
`quality_weight` — set by the note's `quality:` frontmatter field (see tiers below).
`recency_factor` — decays by age at a rate determined by quality tier.

---

## Quality tiers

Every knowledge file carries a `quality:` frontmatter field. Set it honestly; promote or demote as evidence accumulates.

| Tier | Frontmatter | Weight | Half-life | Meaning |
|---|---|---|---|---|
| Canonical | `quality: canonical` | 4.0× | No decay | Locked, authoritative. Re-validate rather than letting it age. |
| Proven | `quality: proven` | 2.0× | ~180 days | Validated and repeatedly useful. |
| Candidate | `quality: candidate` | 1.0× | ~90 days | Default for new notes. Promote when it earns it. |
| Unproven | `quality: unproven` | 0.5× | Short | Scratch or speculative. Promote or let it fade. |

---

## How to run a search

**Semantic (preferred):**
```bash
python3 engine/scripts/kb_index_query.py "<task description>" --top 10
```
Returns the top N notes ranked by the scoring formula above. Exits cleanly with a message if no index is present — the caller then falls back to grep.

**Lexical fallback (always available):**
```bash
grep -r "<keyword>" brain/knowledge/ engine/skills/ --include="*.md" -l
```
Less precise but zero dependencies. Use when the semantic index is unavailable or for exact-phrase lookup.

---

## When to load this skill

Load `engine/skills/knowledge/search.md` in any workflow that needs to pull relevant brain context before acting. Current consumers:

- `engine/skills/council/knowledge_load.md` — loads this for the repo search step of domain briefing generation
- `engine/workflows/execution/dreaming.md` — loads this to find cross-context connections during overnight synthesis
- Any workflow doing substantive research, drafting, or decision support

---

## Index maintenance

The semantic index is built by `engine/scripts/kb_index_build.py`. Run it:

```bash
python3 engine/scripts/kb_index_build.py --full        # full rebuild from scratch
python3 engine/scripts/kb_index_build.py               # incremental (default — only changed files)
python3 engine/scripts/kb_index_build.py --status      # show index stats
```

**Recommended schedule:** nightly at ~4:30am (before the dreaming workflow runs at ~5:00am, so dreaming reads a fresh index). Schedule via cron (`0 4 * * *`) or macOS launchd.

**Index location:** `engine/scripts/kb_semantic_index.db` — exclude from git (regenerates nightly). The index covers everything under `brain/knowledge/`, `engine/skills/`, and `engine/workflows/`.

**Embedding backend (pick one):**

| Backend | How to activate | Cost | Privacy |
|---|---|---|---|
| Local (`sentence-transformers`) | Install `sentence-transformers` | Free | Private — nothing leaves the machine |
| OpenAI | Set `OPENAI_API_KEY` | ~$0 per rebuild | Data sent to OpenAI |
| Voyage | Set `VOYAGE_API_KEY` | Low | Data sent to Voyage |

Local is recommended for a private KB. Quality difference vs. cloud is small for retrieval over your own writing.

---

## Anti-patterns

- **Don't run semantic search and ignore the results.** If you load context, load the top results into your reasoning before drafting.
- **Don't treat the index as a single point of failure.** Always have a grep fallback wired in.
- **Don't skip tier curation.** The scoring only helps if notes are honestly tagged. A canonical note that's actually stale will win every search — and be wrong. Promote notes when they earn it; demote or archive when they don't.
- **Coverage dominates.** Anything not filed (see Gate D in `engine/skills/operating/capture_gates.md`) is invisible to search. Capture quality is the upstream input; search quality is the lever on top.

---

## Loaded by
- `engine/skills/council/knowledge_load.md`
- `engine/workflows/execution/dreaming.md`
