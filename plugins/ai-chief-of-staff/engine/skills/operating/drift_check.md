---
skill_type: operating
loaded_by: engine/workflows/execution/weekly_review.md, engine/workflows/execution/quarterly_review.md
loads_at_runtime: a rubric file passed as parameter (e.g., voice_rubric.md, persona_collapse_rubric.md, pushback_rubric.md)
trigger: weekly_review.md Step 4.5a (voice) / 4.5c (persona) / 4.5d (pushback) — output-quality drift detection
summary: Generic LLM-judge engine. Takes reference + sample + rubric, returns per-dimension scores + verdict (HEALTHY/WATCH/DRIFTING/SEVERE). Hard cross-model directive — judge must be different model than worker.
context_cost: high
---

# Drift Check

> **Skill.** A generic LLM-judge sub-skill that scores a sample against a reference using a named rubric. The mechanism behind output-quality drift detection in this brain. Voice drift, persona collapse, and pushback decay all use this same judging engine — only the reference and rubric differ.
>
> The judge must not be the same model as the worker that produced the sample. Without cross-model judging, drift detection is theater — both models drift together and the judge confirms what the worker produces.

---

## What this skill does

Takes three inputs:

1. **Reference** — the "good" specification. The locked, documented description of what right looks like. For voice drift this is `brain/identity/voice.md` plus the gold-standard samples. For persona collapse it is the panelist's persona file. For pushback decay it is the relationship_with_claude doctrine plus baseline pushback rates.
2. **Sample** — the recent output being scored. Typically pulled from `brain/learning/output_log.md`.
3. **Rubric** — the specific scoring sheet. A separate file per failure mode (e.g., `engine/skills/operating/voice_rubric.md`). The rubric defines the dimensions, the 1–5 anchor descriptions per dimension, and any failure-mode-specific scoring rules.

Returns:

- **Per-dimension score** (1–5, integer) — one per rubric dimension
- **Per-dimension narrative** (1–2 sentences) — what specifically earned that score
- **Aggregate score** (1.0–5.0, mean of dimensions) — for trend tracking
- **Drift verdict** — `HEALTHY` / `WATCH` / `DRIFTING` / `SEVERE` (thresholds in §Detection)

---

## Cross-model directive (hard rule)

The judge must run on a different model than the worker that produced the sample.

- If the worker is Claude Opus, the judge runs on Claude Sonnet.
- If the worker is Claude Sonnet, the judge runs on Claude Opus.
- If the worker model is unknown (e.g., logged sample from an older session), default to whichever model is **not** currently active in the session.

The worker model for any logged output should be recorded in `brain/learning/output_log.md` so the judge can pick the right counterpart. If the worker model is missing from the log, the judge must surface the gap before scoring — do not silently use the same model.

Rationale: a judge that drifts in correlation with the worker cannot detect drift in the worker. Cross-model judging breaks the correlation. This is the integrity backbone of the whole drift detection loop.

---

## Inputs (full spec)

```yaml
reference:
  path: <path to reference file, e.g. brain/identity/voice.md>
  sections: [<optional: specific sections to load if reference is large>]
  samples: [<optional: paths to gold-standard exemplars from the reference>]
rubric:
  path: <path to rubric file, e.g. engine/skills/operating/voice_rubric.md>
sample:
  source: <output_log entry id, or path to single file>
  worker_model: <claude-opus-4-x / claude-sonnet-4-x / unknown>
  workflow: <which workflow produced this, e.g. voice_match>
  timestamp: <when the sample was produced>
  text: <the actual output content>
window:
  type: <single / batch>
  size: <if batch: number of samples to score together>
```

---

## Steps

### Step 1 — Resolve the judge model

Check `sample.worker_model`:
- If known, set judge to the cross-model counterpart.
- If `unknown`, **the drift check is incomplete**. Do not score with the same model. Do not score with a guessed counterpart. Instead:
  - Mark this drift_check run as `INCOMPLETE — worker model unknown`.
  - Log `[DRIFT-CHECK] · incomplete` to CHANGELOG with the affected sample_id.
  - When invoked from `weekly_review.md` Step 4.5, surface the gap in the output as: `Drift check blocked: worker model unknown on [sample_id]. Resolve in output_log and re-run.` This is a top-line surface to the principal, not a silent skip.
  - The principal can resolve by editing `brain/learning/output_log.md` to add the correct worker_model and re-running the check.

### Step 2 — Load reference + rubric

Read the reference file (and any named sections / samples).
Read the rubric file in full. Confirm the rubric's dimensions are well-defined (each has 1–5 anchor descriptions). If the rubric is malformed, refuse to score and surface the issue.

### Step 3 — Score each dimension

For each dimension in the rubric:

1. Read the dimension's definition and 1–5 anchor descriptions.
2. Compare the sample against the reference along that dimension.
3. Assign an integer 1–5.
4. Write a 1–2 sentence narrative explaining the score. Cite specific evidence from the sample (a phrase, a structural choice, a sample-vs-reference contrast).

### Step 4 — Compute aggregate + verdict

- **Aggregate:** mean of dimension scores, to 1 decimal place.
- **Verdict** (default thresholds; can be overridden by rubric):

| Aggregate | Any single dim ≤ 2 | Verdict |
|---|---|---|
| ≥ 4.0 | No | HEALTHY |
| 3.0–3.9 | No | WATCH |
| 3.0–3.9 | Yes | DRIFTING |
| < 3.0 | — | DRIFTING |
| < 2.0 | — | SEVERE |

A single dimension scoring 1 is automatic SEVERE regardless of aggregate. Drift is rarely uniform — it tends to show up on one specific dimension first. Aggregate scores can mask that.

### Step 5 — Return structured output

```
─── DRIFT CHECK — [reference] vs. [sample.source] ───

JUDGE MODEL: [model used for scoring]
WORKER MODEL: [model that produced the sample]
RUBRIC: [rubric path]
SAMPLE WINDOW: [timestamp range or single sample id]

SCORES:
  [Dimension 1]: [score]/5 — [narrative]
  [Dimension 2]: [score]/5 — [narrative]
  ...

AGGREGATE: [score]/5.0
VERDICT: [HEALTHY / WATCH / DRIFTING / SEVERE]

EVIDENCE:
[2–4 sentence summary of the strongest evidence for or against drift. Cite specific phrases from the sample.]

RECOMMENDED ACTION:
[Per the verdict: surface only / trigger drift_recovery / hard surface to principal.]
```

### Step 6 — Log the check

Append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [DRIFT-CHECK] · applied
**Source:** cos-prompt
**What happened:** Drift check run: [rubric path] vs. [sample window].
**Target file:** brain/learning/output_log.md (read-only), brain/learning/CHANGELOG.md
**Change:** Aggregate [score]/5.0. Verdict [HEALTHY/WATCH/DRIFTING/SEVERE]. Judge model [model]. [Optional: triggered drift_recovery? Y/N]
```

If the verdict is `DRIFTING` or `SEVERE`, also invoke `engine/skills/operating/drift_recovery.md` per the recovery posture (see Rules below).

---

## How rubrics extend this skill

Each failure mode has its own rubric file in `engine/skills/operating/`:

| Failure mode | Rubric file |
|---|---|
| Voice drift | `engine/skills/operating/voice_rubric.md` |
| Persona collapse | (Stage 2 — `engine/skills/operating/persona_collapse_rubric.md`) |
| Pushback decay | (Stage 2 — `engine/skills/operating/pushback_rubric.md`) |
| Capture gate decay | (Stage 3 — counts-based, no rubric needed) |
| Knowledge staleness | (Stage 3 — date-math-based, no rubric needed) |

A rubric file declares:
- Dimensions (5–7 per rubric is the working range)
- 1–5 anchor descriptions per dimension
- Any dimension-specific severity rules (e.g., "banned phrase used = automatic 1 on that dimension")
- Optional verdict threshold overrides (default thresholds in Step 4)

The same drift_check skill scores against any compliant rubric. To add a new failure mode, write a new rubric — the judging engine stays the same.

---

## Rules

- **Cross-model is non-negotiable.** If the judge runs on the same model as the worker, the drift check is invalid. Surface and refuse rather than running same-model.
- **Cite evidence.** Every dimension score requires a 1–2 sentence narrative with specific reference to the sample. "It feels off" is not a valid narrative. "Used 'circle back' on line 4, which is in the banned phrases list" is.
- **Be honest, not generous.** A judge that grades charitably to avoid triggering recovery defeats the purpose. The same honesty rule as `agent_review.md` applies here — soft scoring is the dominant failure mode for self-audit, and drift detection is self-audit.
- **One sample is signal; one batch is data.** Single-sample drift checks can fire `WATCH` but should rarely fire `DRIFTING` or `SEVERE`. A `DRIFTING` verdict on a single sample warrants pulling 2–3 more samples from the same workflow before declaring real drift. The rubric file may override this for high-confidence failure patterns (e.g., "any draft using a banned phrase is immediate SEVERE — no batch needed").
- **Log every run, including HEALTHY.** The trend matters as much as any single verdict. Skipping HEALTHY logs makes it impossible to spot gradual decay.
- **Surface to principal on any DRIFTING or SEVERE.** Recovery may auto-fire (per drift_recovery.md), but the principal must see the verdict in weekly_review regardless. Auto-recovery is not a substitute for surfacing.

---

## Why this is its own skill

This judging engine is reusable. Voice drift, persona collapse, and pushback decay all use the same `reference + rubric + sample → score + verdict` pipeline. Making the judging engine its own skill (rather than copy-pasting the same scoring logic into three rubrics) means:

- A change to scoring discipline (e.g., new severity rule, different verdict thresholds) applies to all failure modes at once.
- New failure modes only require writing a rubric, not rebuilding the scoring infrastructure.
- The cross-model directive is enforced in one place.

This matches the brain's broader `skills load by workflows` composition pattern — drift_check is loaded by weekly_review, but every rubric file is loaded by drift_check at the moment it runs.
