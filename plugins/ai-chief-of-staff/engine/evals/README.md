---
quality: canonical
last_updated: 2026-06-18
---

# Evals — how the kit checks its own work

This folder holds one **binary eval set per core workflow**. Each set is a short list of pass/fail checks grounded in what that workflow actually promises (its `## Rules`, `## Output format`, and `## Steps`), plus frozen regression cases drawn from real failures. Run them after any change that could affect a workflow's output, and whenever you suspect a regression.

> One file per workflow. Open the one you care about (e.g. `calendar_audit.md`) to see its checks. This README explains the philosophy, how to run, and the rules every set follows.

---

## The binary-first philosophy

**Start yes/no, not 1–5.** A 1–5 score feels precise and tells you almost nothing — two graders rarely agree on what a "3" means, and a model judging its own work will happily hand out 4s. A binary check is harder to fudge: either the audit marked the board meeting HIGH-CARE or it didn't.

So every check in every set obeys three rules:

1. **Strictly binary.** It is answerable yes or no. No scales, no "mostly," no partial credit.
2. **Tests exactly one thing.** "Did it tag every decision [BIG]/[MEDIUM]/[SMALL]?" — not "was the debrief good?" One check, one promise.
3. **Grounded in the workflow.** Every check traces to a specific rule or output-format promise in the workflow file it evaluates. If the workflow doesn't promise it, it isn't a check.

A workflow "passes" a run when it passes every applicable check. A single failed check is a failed run — that's the point. You graduate to richer scoring (e.g. graded rubrics) only once the binary suite is boringly green.

---

## How to run

Three ways, matching the `judge` and `scheduling` settings in `brain/config.md`.

### 1. Manual (always works)

Say: **"Run my evals for `<workflow>`"** (e.g. "Run my evals for calendar audit").

Claude will:
1. Open `engine/evals/<workflow>.md`.
2. Produce a fresh output of that workflow (or use the most recent real output, if you point it at one).
3. Run every regression case's input, plus the live output, through the **Judge prompt** in that file.
4. Score each check strictly yes/no and append a row to that file's **Results log**.

### 2. Inside the weekly review

The Friday weekly review (`../workflows/execution/weekly_review.md`, cadence set in `brain/config.md` → `weekly_review_day` / `weekly_review_time`) can run the eval sets for any workflows touched that week as one of its passes. This is the recommended steady-state cadence: evals ride along with the review you're already doing, so regressions surface within a week of landing.

### 3. Advanced — script harness (future / optional)

A headless harness (loop over `engine/evals/*.md`, render each workflow, dispatch to a judge model, write results) is a natural fit for the Advanced tier (`scheduling: cli-cron`, Claude Code only — see `../scripts/README.md`). It is **not shipped** today. The markdown sets above are the source of truth; a script would only automate running them. Until then, manual and weekly-review runs are the supported paths.

---

## The cross-model rule (integrity backbone)

**A judge must never run on the same model that produced the output.** A model grading its own work grades itself generously — the result is theater.

- If `brain/config.md` has `judge: subagent`, the eval spawns a judge subagent on a **different** model and feeds it the frozen Judge prompt at temperature 0. This is the recommended setup.
- If `judge: human-spot-check` (the default), **you** grade a sample yourself during the weekly review — eyeball the output against the checks. No second model needed.
- If `subagent` is configured but only one model is reachable, the run is marked **`unverified`** in the Results log and excluded from any pass/fail claim. Never let one model silently judge itself.

The `judge` line in each eval file's front matter records which path that set expects.

---

## Regression discipline (the suite only grows)

Every real failure becomes a permanent test.

- When a workflow misses in real use, it gets logged to `../learning/CHANGELOG.md` as a `[MISS]`.
- Each `[MISS]` should become a **new regression case** in the relevant `engine/evals/<workflow>.md`, under `## Regression cases`. Freeze the scenario (fictional Lakeside universe — never real data), point it at the check it would have tripped, and state the expected verdict.
- Regression cases are **frozen**: once added, you don't soften or delete them. They are the memory of what already broke.

The error-analysis workflow closes this loop: when it clusters several related misses, it **proposes new eval cases** from those clusters, so the suite grows from patterns, not just one-offs.

---

## Shared frozen judge-prompt template

Every eval file carries its own copy of the judge prompt (so each file is self-contained), but they all instantiate the same template:

```
You are an independent judge. You did NOT produce the output below.
Temperature 0.

CHECK: <the single binary check, verbatim from the eval file>

OUTPUT UNDER TEST:
<the full workflow output, or the regression case's produced output>

Answer in exactly two lines:
VERDICT: YES or NO   (YES = the output satisfies the check; NO = it does not)
REASON: <one sentence, citing the specific part of the output that decided it>

Rules:
- Judge ONLY the check stated. Ignore everything else about quality.
- If the check does not apply to this output (the triggering condition never
  occurred), answer: VERDICT: N/A — REASON: <why it does not apply>.
- Do not be generous. A near-miss is NO.
```

Individual files reference this template and supply the check + output. Do not edit a file's judge prompt casually — a changed prompt invalidates comparison across runs.

---

## What's here

| File | Evaluates |
|------|-----------|
| `calendar_audit.md` | `../workflows/execution/calendar_audit.md` |
| `inbox_triage.md` | `../workflows/execution/inbox_triage.md` |
| `meeting_brief.md` | `../workflows/execution/meeting_brief.md` |
| `meeting_debrief.md` | `../workflows/execution/meeting_debrief.md` |
| `weekly_prep.md` | `../workflows/execution/weekly_prep.md` |
| `voice_match.md` | `../workflows/drafting/voice_match.md` |
| `convene_council.md` | `../workflows/thinking/convene_council.md` |

All scenarios use the fictional **Lakeside** universe: Sam Reeves (GM, Commercial Lines, Lakeside Mutual); colleagues Marcus Webb and Diana Brooks; Dr. Elena Ortiz; Jordan Hayes (CEO). No real companies or people appear anywhere in these sets.
