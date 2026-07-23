---
skill_type: operating
loaded_by: engine/workflows/execution/weekly_review.md, engine/workflows/execution/quarterly_review.md
trigger: weekly_review.md Step 4.5f (newly-stale delta); quarterly_review.md Step 5 (full sweep)
summary: 5-dimension rubric. Date-math knowledge staleness check across all brain/knowledge/identity/skills/workflows files. Half-lives sourced from engine/skills/knowledge/search.md. Aggregate verdict = worst dimension.
context_cost: medium
---

# Knowledge Staleness Rubric

> **Skill.** The check sheet for knowledge file staleness detection. Used in `weekly_review.md` Step 4.5f (weekly newly-stale flagging) and `quarterly_review.md` Step 5 (full audit + refresh planning). Defines per-tier half-life thresholds, the scanning protocol, and surfacing format.
>
> Knowledge files carry `quality:` and `last_validated:` frontmatter. Over time, files cross their tier's half-life and become candidates for re-validation, downgrade, or archive. This rubric surfaces those candidates — it does not auto-modify the files.
>
> **No LLM-judge required.** Date math + frontmatter scan. Runs directly from weekly_review without `drift_check.md`.

---

## Reference set

Knowledge staleness is scored against:

- **`engine/skills/knowledge/search.md`** — the canonical half-life specification. This file is the operational source of truth for half-lives. Where this rubric and any other file disagree, search.md wins.
- **Each knowledge file's frontmatter** — `quality:` (tier) and `last_validated:` (date). Files without these fields are flagged as missing-frontmatter rather than stale.

---

## Half-life thresholds (authoritative)

These come from `engine/skills/knowledge/search.md` and the brain's standing quality-tier convention in `engine/ARCHITECTURE.md`:

| Tier | Frontmatter | Half-life | Staleness threshold |
|---|---|---|---|
| Canonical | `quality: canonical` | No decay | Flag if `last_validated` is 365+ days old as a sanity check; surface as "canonical file not re-validated in 1+ year — still locked-canonical?" |
| Proven | `quality: proven` | ~180 days | Flag if `last_validated` is 180+ days old |
| Candidate | `quality: candidate` | ~90 days | Flag if `last_validated` is 90+ days old |
| Unproven | `quality: unproven` | ~30 days ("short") | Flag if `last_validated` is 30+ days old |

Missing frontmatter is a separate signal — those files have unknown tier and unknown last_validated. Flagged as `missing-frontmatter`, not stale.

---

## Scope of scan

The rubric walks the following paths for `.md` files with frontmatter:

- `brain/knowledge/**.md` — all operational + domain knowledge
- `brain/identity/*.md` — voice, about_me, relationship_with_claude (these should re-validate as the principal evolves)
- `engine/skills/**.md` and `engine/workflows/**.md` — calibration-dated; included if they carry `last_calibrated:` frontmatter

Excluded:
- `brain/learning/CHANGELOG.md` and other brain/learning/ logs — these are append-only and don't carry validation dates
- `brain/connectors/*.md` — config files, not knowledge
- Files explicitly tagged `quality: ephemeral` (a future tier — surface but do not score)

---

## Dimensions

Unlike voice/persona/capture rubrics, knowledge staleness doesn't produce a single 1–5 score per dimension. The output is a structured list of stale files, grouped by tier. But the verdict for `weekly_review` is computed from the list size by tier:

### 1. Stale canonical files (sanity check)

| Count | Verdict for this dimension |
|---|---|
| 0 | HEALTHY |
| 1–2 | WATCH (surface for principal review) |
| 3–5 | DRIFTING (multiple canonical files unvalidated in 1+ year) |
| 6+ | SEVERE (canonical tier is no longer honest) |

### 2. Stale proven files

| Count | Verdict |
|---|---|
| 0 | HEALTHY |
| 1–5 | WATCH |
| 6–15 | DRIFTING |
| 16+ | SEVERE |

### 3. Stale candidate files

| Count | Verdict |
|---|---|
| 0–5 | HEALTHY |
| 6–15 | WATCH |
| 16–30 | DRIFTING |
| 31+ | SEVERE |

### 4. Stale unproven files

Unproven files are expected to either be promoted or fade. A large stale-unproven count is not drift — it's a curation backlog.

| Count | Verdict |
|---|---|
| 0–10 | HEALTHY |
| 11–25 | WATCH (curation backlog) |
| 26+ | DRIFTING (significant scratch accumulation) |

### 5. Missing-frontmatter files

| Count | Verdict |
|---|---|
| 0 | HEALTHY |
| 1–3 | WATCH (file the frontmatter) |
| 4–10 | DRIFTING (frontmatter discipline slipping) |
| 11+ | SEVERE (frontmatter is no longer reliable) |

The 11+ threshold reflects a structural concern: a double-digit count usually means either a batch process skipped frontmatter generation, or someone manually added many files without the convention. Either way, the brain's quality-tier scoring and staleness detection both depend on frontmatter — once it's unreliable at this scale, multiple downstream systems degrade. The threshold is firm rather than charitable.

---

## Aggregate verdict (across dimensions)

Use the **worst** dimension verdict as the aggregate verdict. Knowledge staleness in canonical is more severe than knowledge staleness in unproven — averaging would mask that. The aggregate surfaces the worst case so the principal sees the actual signal.

---

## Output format

Knowledge staleness surfaces in `weekly_review.md` Step 4.5f:

```
KNOWLEDGE STALENESS:
  Files scanned: [N total across brain/knowledge/, brain/identity/, engine/skills/, engine/workflows/]
  Half-life thresholds: canonical 365d · proven 180d · candidate 90d · unproven 30d

  Stale by tier:
    Canonical (365+ days): [N] · verdict [HEALTHY/WATCH/DRIFTING/SEVERE]
      - [path] · last_validated [date] · [N days ago]
    Proven (180+ days): [N]
      - [path] · last_validated [date]
    Candidate (90+ days): [N]
      - [path] · last_validated [date] (truncate list to 10; "+[K] more" if longer)
    Unproven (30+ days): [N]
      - [list, truncated]
    Missing frontmatter: [N]
      - [path]

  Aggregate verdict: [worst of the above] (driven by [tier])
  Newly stale this week: [N files crossed their threshold since last weekly_review]
```

Newly-stale this week is a sub-metric — comparing the current stale list to last week's stale list (the prior weekly_review's output) yields the delta. This is what `weekly_review.md` surfaces most prominently; the full stale list is reference.

---

## Alignment with quarterly_review.md Step 5

`engine/workflows/execution/quarterly_review.md` Step 5 uses the same half-life thresholds as this rubric and `engine/skills/knowledge/search.md`:

| Tier | All three files agree |
|---|---|
| Canonical | 365 days (re-validate; "no decay" otherwise) |
| Proven | 180 days |
| Candidate | 90 days |
| Unproven | 30 days ("short") |

`engine/skills/knowledge/search.md` is the source of truth. If any file ever drifts from these numbers, update it to match search.md.

---

## Rules

- **Surface, don't auto-modify.** This rubric does not change any knowledge file's tier, `last_validated`, or `quality` field. It surfaces a list. The principal (via conversational `update_brain.md` or direct edit) is the only authority for re-validation or downgrade.
- **Newly-stale is the weekly signal.** The full stale list grows over a quarter; what `weekly_review.md` cares about is the delta — what just crossed the threshold. The full list is for `quarterly_review.md`'s sweep.
- **Half-lives evolve.** The thresholds in this rubric come from `search.md`. If the principal believes the thresholds are wrong (e.g., 90 days is too aggressive for their candidate notes), update `search.md` first and let this rubric inherit. Don't fork the numbers across files.
- **Missing frontmatter is its own problem.** A file without `quality:` or `last_validated:` isn't stale — it's untracked. Flag separately. The fix is to add frontmatter (via `update_brain.md`), not to re-validate.
- **Canonical is special.** Canonical's "no decay" means it should be re-validated periodically as a sanity check, not that it never ages. The 365-day flag is conservative — it asks "is this still canonical?" without auto-downgrading.

---

## How knowledge staleness "recovers"

Like capture decay, knowledge staleness recovery is not auto-tightened — there's no parameter to adjust at the workflow level. Instead:

1. On `DRIFTING` or `SEVERE` verdict for any dimension, `weekly_review.md` Step 4.5f surfaces the affected file list to the principal with proposed actions:
   - **Re-validate** — confirm the file is still accurate; update `last_validated` to today.
   - **Update** — file needs changes; run `update_brain.md` to edit + re-validate.
   - **Downgrade** — tier was too high; drop one tier (canonical → proven → candidate → unproven).
   - **Archive** — file is no longer relevant; move to `brain/learning/archive/` with a note.
2. The principal makes the call per file. The agent applies the chosen action.
3. Each action logs to CHANGELOG with `[CHANGE]` or `[REMOVE]` tag and source `cos-prompt`.

The quarterly_review's full sweep handles bulk refresh; weekly_review's newly-stale surface keeps the backlog from growing unmanageable between quarters.
