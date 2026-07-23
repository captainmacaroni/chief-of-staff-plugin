---
workflow_type: execution
trigger: "Run error analysis" / "Analyze my misses" / scheduled (weekly or monthly)
owner: agent
last_calibrated: YYYY-MM-DD
task_type: review + proposal
estimated_context_cost: medium
---

# Error Analysis

> **Workflow.** The front-end of the learning loop. Reads the misses the brain has accumulated, clusters them into recurring failure modes, and proposes fixes — new eval cases, watch-directives, or rule changes. It is how you decide *what to evaluate and what to correct*, instead of guessing. It **proposes only**; nothing is applied without you.

This is distinct from `dreaming.md`. Dreaming free-associates across *everything* to surface patterns and opportunities. Error analysis is narrow and disciplined: it looks only at where the brain got things **wrong**, and turns those into permanent tests and concrete fixes.

---

## Loads skills

- `brain/knowledge/judgment_debiasing/confirmation_bias.md` — to attack each proposed pattern before trusting it
- `engine/skills/operating/agent_review.md` — the process-hygiene lens (was this a capture failure, a knowledge gap, or a judgment miss?)

## Loads brain context

- `brain/learning/CHANGELOG.md` — the `[MISS]` entries (primary input)
- `brain/learning/output_log.md` — the outputs those misses came from, for context
- `engine/evals/` — existing eval sets, so new cases aren't duplicates
- `brain/learning/Observation_Directives.md` — open hypotheses a cluster might confirm

## Trigger

- **Manual (default):** "Run error analysis" / "Analyze my misses".
- **Scheduled (recommended once misses accumulate):** weekly or monthly — set in `brain/config.md`. Run it *after* the weekly review so it sees the freshest misses.
- Skip a run if there are fewer than ~5 new misses since last time — there's nothing to cluster yet.

---

## Steps

### 1. Gather the corpus
Collect every `[MISS]` entry in `brain/learning/CHANGELOG.md` since the last error-analysis run (check the last `[ERROR-ANALYSIS]` entry for the date). Pull the related output from `brain/learning/output_log.md` where available. If there are fewer than ~5, stop and say so — too little signal.

### 2. Open-code (no premade categories)
For each miss, write a short, plain-language descriptor of *what actually went wrong* — e.g. "ignored a stated focus block," "used a banned opener," "defaulted an unowned commitment to the principal." Do not force misses into existing buckets; let the descriptors be specific. Cite the source changelog entry for each.

### 3. Cluster (axial)
Group the descriptors into recurring failure modes. Count how many misses fall in each cluster. A cluster is anything that appears **2 or more times**; one-offs stay listed but uncategorized.

### 4. Attack each cluster (adversarial)
For every cluster with 2+ misses, load `confirmation_bias.md` and ask:
- Is this a real recurring failure, or coincidence / a few bad days?
- Could this be the principal's taste *evolving* rather than the brain degrading? (If so, the fix is updating a reference, not adding a rule.)
- Is the root cause a **capture** gap, a **knowledge** gap, or a **judgment** miss? (Use `agent_review.md`.) The fix differs by cause.

### 5. Propose (never apply)
For each cluster that survives step 4 with **3+ confirming misses**, propose the smallest effective fix — one or more of:

- **A new eval/regression case** in the relevant `engine/evals/<workflow>.md` — so this failure is caught automatically from now on. This is the preferred output: it makes the fix permanent and testable.
- **An Observation Directive** in `brain/learning/Observation_Directives.md` — if you're not yet sure it's a rule, just something to watch.
- **A `[pending]` CHANGELOG entry** proposing a rule or instruction change — for clear, recurring failures with an obvious fix. Tag it and name the target file; it goes through the normal human-gated review.

Clusters with fewer than 3 confirming misses are **surfaced but not proposed** — listed as "watching."

### 6. Write the report
Deliver the report (format below). Do not edit any brain file except to append the proposals named above (which are themselves human-gated).

### 7. Log to CHANGELOG
Append to `brain/learning/CHANGELOG.md`:
```
### [YYYY-MM-DD HH:MM] — [ERROR-ANALYSIS] · applied
**Source:** cos-prompt
**What happened:** Analyzed [N] misses → [M] clusters.
**Target file:** (report only; each proposal is logged as its own [pending] entry)
**Change:** Proposed [K] eval cases, [L] directives, [P] rule changes.
```

---

## Output format

```
ERROR ANALYSIS — [date range] · [N] misses reviewed

═══ FAILURE MODES (clustered) ═══

[Cluster name] · [count] misses · cause: [capture / knowledge / judgment]
  · misses: [changelog refs]
  · adversarial check: [real recurring failure / taste shift / coincidence]
  → PROPOSAL: [new eval case in engine/evals/X.md | observation directive | pending rule change]
     (or: WATCHING — only [n] occurrences, not yet enough to act)

[repeat per cluster]

═══ ONE-OFFS (not clustered) ═══
[short list — logged for next time]

═══ SUMMARY ═══
[The single most common failure mode this period, and the one fix that
would prevent the most future misses. If nothing recurs enough to act
on, say so plainly.]
```

---

## Rules

- **Propose only.** This workflow never applies a change to a core file. Everything routes through the human-gated changelog or shows up as a proposal.
- **No hallucinated patterns.** Every cluster and count must trace to real `[MISS]` entries. If you can't cite them, don't claim the pattern — mark it `[VERIFY]`.
- **Prefer eval cases over rules.** Turning a miss into a regression test is more durable than adding another instruction. Reach for a rule change only when the fix is unambiguous and recurring.
- **Respect taste drift.** If a "failure" is really the principal's standards changing, propose updating the reference (e.g. voice samples), not adding a corrective rule.
- **Smallest effective fix.** One sentence, one case. Don't propose sweeping rewrites off a handful of misses.

---

## Cadence

Run weekly or monthly depending on volume (`brain/config.md`). The first useful run is usually a few weeks in, once real misses have accumulated. Feeds: the eval cases it proposes are run by the eval suite; the directives it writes are reviewed in `weekly_review.md`; the rule changes it proposes are applied (or declined) by `scheduled_review.md`.

## Relationship to other workflows

| Workflow | Relationship |
|---|---|
| `engine/evals/` | Error analysis is the main source of *new* regression cases. Misses in → eval cases out. |
| `dreaming.md` | Dreaming finds opportunity patterns across everything; error analysis finds failure patterns in misses. Complementary, not overlapping. |
| `weekly_review.md` | Reviews the Observation Directives this workflow writes. Run error analysis just after the weekly review. |
| `scheduled_review.md` | Applies (human-gated) any `[pending]` rule changes this workflow proposes. |
