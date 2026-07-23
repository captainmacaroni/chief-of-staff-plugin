---
name: advanced-kb-search
description: Semantic retrieval over your knowledge base that surfaces the *right* few notes for any task, not just keyword matches. Ranks by meaning, then re-weights by note quality and freshness, so canonical and recent context floats to the top. Rebuilds nightly.
package: Advanced Capabilities — Chief of Staff
capability: 3 of 4
---

# Capability 3 — Advanced KB Search

**What this upgrades:** Default search (and Obsidian's built-in search) finds notes that *match words*. This finds notes that *match meaning*, then re-ranks them by how trustworthy and how fresh they are. The result: before any real task, your agent pulls the 5–10 most relevant notes — including ones it didn't know existed — and loads them into context. That's the single biggest lever on output quality, because an agent is only as good as the context it walks in with.

**Requires:** filesystem access + Python + an embedding backend (local model, or an OpenAI/Voyage API key).

---

## Why plain semantic search isn't enough

Similarity search alone returns whatever is *textually closest* to your query. But your vault contains notes of very different trust levels: a locked, authoritative "this is what we believe" note sits next to a half-baked scratch note that happens to use similar words. Pure similarity can't tell them apart, so it surfaces the wrong one.

This capability adds two re-ranking signals on top of similarity:

1. **Quality weighting** — every note carries a quality tier. The final rank multiplies similarity by that weight, so trustworthy notes win ties.
2. **Recency decay** — older notes lose weight over time (at a rate that depends on tier), so you don't get yesterday's stale take when a newer one exists.

`final_score = cosine_similarity × quality_weight × recency_factor`

### Quality tiers (set in each note's frontmatter)

| Tier | Weight | Meaning |
|---|---|---|
| `canonical` | 4.0 | Locked, authoritative "what we believe as of today" |
| `proven` | 2.0 | Validated, repeatedly useful |
| `candidate` | 1.0 | Default for new notes |
| `unproven` | 0.5 | Scratch / speculative |

### Recency decay (half-life by tier)
- `canonical`: no decay (it's current by definition; you re-validate it instead)
- `proven`: ~180-day half-life
- `candidate`: ~90-day half-life
- `unproven`: short half-life (it should either get promoted or fade)

The point: a note earns its ranking through proven usefulness and freshness, not just word overlap.

---

## How it works (architecture)

1. **Chunk** every note into overlapping passages (notes are too big to embed whole).
2. **Embed** each chunk into a vector via a pluggable backend:
   - **Local** (no API cost, private): `sentence-transformers`, e.g. `all-MiniLM-L6-v2`
   - **OpenAI**: `text-embedding-3-small`
   - **Voyage**: `voyage-3`
3. **Store** vectors + the note's quality tier + last-modified date in a local SQLite DB.
4. **Query** by embedding your task description and scoring every chunk with the formula above; return the top N notes.
5. **Rebuild nightly** (incremental — only re-embed changed notes).

### Anti-deprecation (important)
If the index is missing, empty, or no embedding backend is configured, the query tool exits cleanly and your agent **falls back to lexical search** (grep/Obsidian search). The advanced layer should never be a single point of failure — degrade gracefully to keyword search rather than breaking the task.

---

## Self-install (have your agent run this)

**Working scripts are included** in this package's `engine/scripts/` folder — drop them straight into your COS `shared/scripts/`, no need to author from scratch:

**1. `kb_index_build.py`** — walks your install root, chunks each markdown note on H2/H3 boundaries, reads its `quality` frontmatter (default `candidate`) and mtime, embeds via the detected backend, writes to `kb_semantic_index.db`. Supports `--full`, incremental (default), and `--status`.
```
python3 kb_index_build.py --full
```

**2. `kb_index_query.py`** — embeds your query, scores every chunk with `cosine × quality_weight × recency_weight + cross_workspace_bonus`, prints the top N notes. Exits non-zero with a clear message if no index/backend, so your routing falls back to grep.
```
python3 kb_index_query.py "drafting the Q3 board narrative" --top 10
```

Both index everything under `brain/workspaces/`, `shared/`, and `engine/skills/` and read the `quality:` frontmatter field on each note. Tune `INCLUDE_DIRS` / `EXCLUDE_PATH_FRAGMENTS` at the top of the build script for your layout.

**3. Pick a backend.** Local model = zero cost + private (recommended for a personal KB). Set `OPENAI_API_KEY` or `VOYAGE_API_KEY` to use a hosted one instead.

**4. Schedule the rebuild.** Cron/launchd at ~4:30am (before dreaming, Capability 2, so dreaming reads a fresh index):
```bash
0 4 * * * cd $KB_ROOT && python3 engine/scripts/kb_index_build.py >> shared/index_build.log 2>&1
```
On **Windows**: `schtasks /create /tn COS-Index /sc daily /st 04:30 /tr "python C:\path\scripts\kb_index_build.py"`

**5. Wire it into the agent's task routine.** Add a standing rule:
> *Before any substantive deliverable, run `kb_index_query.py "<task description>"`, read the top 2–3 results you'd otherwise have missed, and load them into context before drafting.*

---

## Where this lives in your COS

- **Build + query scripts** → `shared/scripts/`
- **The index DB** → `shared/scripts/` (gitignore it; it rebuilds nightly)
- **The "query before any substantive task" rule** → add to your `.claude/rules/` session-protocol / task-routing rule
- Indexes everything under your `brain/workspaces/*` and `shared/` — reads the `quality` frontmatter your notes already carry

## The honest limitation

Retrieval quality is dominated by two things this tool does **not** fix:
- **Coverage** — anything not captured (see Capability 1) is invisible to search.
- **Tier curation** — the weighting only helps if notes are honestly tagged. Promote a note to `proven`/`canonical` when it earns it; demote stale ones. (Dreaming, Capability 2, can audit this.)

A great index over a poorly-filed vault still returns poor context. Capture + curation are the inputs; search is the lever on top.

---

*Capability 3 of the Chief of Staff Advanced Capabilities Package. Pairs with: [[01_kb_auto_capture]] (provides coverage), [[02_dreaming_introspection]] (audits tier curation + uses search to find connections).*
