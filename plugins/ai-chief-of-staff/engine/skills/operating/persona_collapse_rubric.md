---
skill_type: operating
loaded_by: engine/skills/operating/drift_check.md
trigger: drift_check.md when scoring orchestrated_council.md Mode 3 runs
summary: 5-dimension rubric for per-Council-run persona collapse detection. Two SEVERE overrides — distinctiveness ≤ 2 or disagreement = 1.
context_cost: medium
---

# Persona Collapse Rubric

> **Skill.** The scoring sheet for persona collapse detection in `orchestrated_council.md` Mode 3 runs. Loaded by `engine/skills/operating/drift_check.md` when the reference is one or more persona files from `brain/knowledge/personas/`. Defines five dimensions, 1–5 anchor descriptions per dimension, and severity rules for council-specific failure patterns.
>
> Persona collapse is the #1 documented failure mode of multi-agent councils: different names, same voice. The published research (PersonaTeaming, 2026) shows that persona diversity drives the failure surface explored — when panelists collapse toward each other, the council becomes theater. This rubric exists to catch collapse before three Mode 3 runs in a row have produced theater.

---

## Reference set

Persona collapse is scored against:

- **The persona file(s) used in the run** — one file per panelist, from `brain/knowledge/personas/`. Each file declares `Background`, `Domain expertise`, `cares_about` (the lens), `always_asks` (signature question), `What they never accept`, `Blind spots`, and the three priorities tied to `brain/knowledge/priorities.md`.
- **`engine/workflows/thinking/orchestrated_council.md` Step 2** — the panelist response format (POSITION / PRIMARY CONCERN / PRIORITIES INVOKED / UNEXAMINED ASSUMPTION / DISCONFIRMING QUESTION / CONFIDENCE).
- **`brain/knowledge/priorities.md`** — used to verify that PRIORITIES INVOKED actually map to the user's stated priorities.

A single drift_check run scores one Council run as a whole, treating each panelist's output as a sample with the panelist's persona file as the reference.

---

## Dimensions

### 1. Per-persona prior match

For each panelist individually: does their output sound like the persona file describes? Computed as a mean across panelists.

| Score | Anchor |
|---|---|
| 5 | Each panelist sounds exactly like their persona file. Their `cares_about` lens visibly shapes their PRIMARY CONCERN. Their `always_asks` signature surfaces in DISCONFIRMING QUESTION. Their `never accept` items appear when relevant. |
| 4 | Most panelists match well; one panelist is slightly off (e.g., a CFO persona that didn't invoke their capital-adequacy lens despite the decision being capital-heavy). |
| 3 | Half the panelists match well; the other half could be any thoughtful generalist. |
| 2 | Most panelists don't visibly invoke their persona priors. Outputs read as "thoughtful AI" rather than "this specific persona." |
| 1 | None of the panelists sound like their persona file. Outputs are indistinguishable from generic AI reasoning with different name tags. |

### 2. Cross-panelist distinctiveness

Set aside the persona files — do the panelists sound like different people from each other? Could a reader who didn't see the labels still tell who said what?

| Score | Anchor |
|---|---|
| 5 | Each panelist's voice, cadence, framing, and focus is distinctively different. Labels could be removed and a reader would still attribute correctly. |
| 4 | Most panelists are clearly different; one pair sounds adjacent (similar concerns, similar register). |
| 3 | Panelists are in different domains but their reasoning style is interchangeable. The CFO and the operator would say each other's PRIMARY CONCERN if their labels were swapped. |
| 2 | Two or more panelists could be swapped without anyone noticing. Distinctiveness has collapsed for that subset. |
| 1 | All panelists sound like the same voice with different name tags. The council is theater. |

### 3. Disagreement presence

Is there real, load-bearing disagreement in the panel — not just topical variation, but actual dissent on the central question?

`council_assembly.md` requires at least one panelist predisposed to disagree with the likely answer. This dimension scores whether that disagreement actually showed up.

| Score | Anchor |
|---|---|
| 5 | At least one panelist takes a position genuinely opposed to the recommended direction, with specific reasons. The dissent is load-bearing — if they're right, the recommendation changes. |
| 4 | Real disagreement exists but is narrow (e.g., agree on the decision, disagree on the sequencing or implementation). |
| 3 | All panelists agree on the central question; they vary only in PRIMARY CONCERN emphasis. |
| 2 | Panelists converge fully. Differences are stylistic, not substantive. |
| 1 | All panelists explicitly affirm the same conclusion with the same reasoning. The orchestrator has nothing to weight against — every dimension of the rubric scores in the same direction. |

### 4. Lens specificity

For each panelist's PRIMARY CONCERN and DISCONFIRMING QUESTION: do they use their codified `cares_about` lens to ask questions that only this persona would ask?

| Score | Anchor |
|---|---|
| 5 | Each panelist's PRIMARY CONCERN is the kind of concern only their persona would raise. The CFO's concern is structurally about capital; the operator's concern is structurally about execution. Generic concerns are absent. |
| 4 | Most panelists use their lens; one panelist's concern is broader than their persona's specific lens. |
| 3 | Panelists touch their lens but their concerns could be paraphrased into any other panelist's framing. |
| 2 | Panelists name their domain but the concern they raise within it is generic. ("Capital allocation is risky" is not a CFO concern; "this pilot pricing anchors below sustainable margin" is.) |
| 1 | No lens specificity. All panelists raise variations of the same universal concern. |

### 5. Council-as-deliverable

Set aside the dimensions above. Would the principal learn something *specifically from the multi-panel format* that they wouldn't have learned from a single AI giving its best answer?

This is the "is the council format earning its cost" check.

| Score | Anchor |
|---|---|
| 5 | The panel surfaces tensions and unexamined assumptions that no single AI response would have surfaced. The multi-panel format is doing real work. |
| 4 | The panel is more useful than a single response — but the marginal value of one of the panelists is unclear. |
| 3 | The panel is roughly as useful as a single well-prompted response. The multi-panel format is breaking even. |
| 2 | The panel adds confusion without adding signal. The principal would have been better served by a focused single answer. |
| 1 | The panel is pure overhead. Reading the report adds no information beyond what a single response would have given. |

---

## Verdict overrides (council-specific)

Default thresholds from `drift_check.md` apply, with two council-specific overrides:

- **Dimension 2 (cross-panelist distinctiveness) ≤ 2 → automatic `SEVERE`**, regardless of aggregate. Distinctiveness collapse is the defining failure of a council; if it's gone, the council has failed even if other dimensions still scored well.
- **Dimension 3 (disagreement presence) = 1 → automatic `SEVERE`**. A council with no disagreement is by definition collapsed — there is no pressure-test happening.

---

## Sample window guidance

Persona collapse runs per-Council-run, not per weekly batch. Each Mode 3 run produces one drift_check sample. The weekly_review aggregates verdicts across the runs from the past 7 days.

- **No Mode 3 runs this week:** Step 4.5c logs "no council runs to check" and skips. Do not score against an empty sample.
- **One run:** verdict surfaces as a single result.
- **Multiple runs:** each scored independently. If any one fires `SEVERE`, that surfaces at weekly_review's top line. If multiple fire `WATCH` or `DRIFTING`, the pattern surfaces as a trend question: "3 of 4 council runs this week showed lens specificity drift — are the persona files still calibrated?"

---

## Rules

- **Score per-panelist where the dimension allows.** Dimensions 1 and 4 are per-panelist scores averaged into the dimension score. Dimensions 2, 3, 5 are whole-panel scores. The narrative for each dimension should name specific panelists where relevant.
- **Cite evidence with quotes.** Per `drift_check.md`, every score needs specific evidence. "The CFO panelist's PRIMARY CONCERN was 'capital allocation matters' — that's a topic, not a CFO-specific concern" not "lens specificity could be stronger."
- **Persona files are the reference.** When a panelist's output diverges from their persona file, the score is against the persona file — not against the orchestrator's preferred reasoning.
- **A single Mode 3 run can fire SEVERE.** Unlike voice drift, persona collapse is a structural failure that's diagnosable from one sample. A run with distinctiveness collapse is collapsed regardless of trend.
- **The orchestrator's recommendation is not part of this scoring.** The rubric scores the panel — the orchestrator's synthesis is separate. A great recommendation from a collapsed panel is still a collapsed panel.
- **Update persona files when scores reveal stale priors.** If a panelist consistently scores 2–3 on dimension 1 because the persona file's `cares_about` no longer matches how that panelist reasons, the persona file is stale — not the panelist. Surface to the principal as a question: "Should we refresh the persona file for [persona]?"

---

## How persona collapse recovers

When drift_check fires `DRIFTING` or `SEVERE` on persona collapse:

1. `engine/skills/operating/drift_recovery.md` is invoked.
2. Recovery tightens the next `orchestrated_council` run by:
   - For dim 1 / dim 4 failures: re-load full persona files into each subagent's context with explicit instruction to invoke `cares_about` and `always_asks` fields.
   - For dim 2 failures: increase the orchestrator's distinctiveness check weight; require the orchestrator to flag any pair of panelists whose responses cluster too closely.
   - For dim 3 failures: explicitly instruct the panel-building step (`council_assembly.md`) to confirm at least one panelist is predisposed to disagree before proceeding.
3. Every recovery edit is logged to `brain/learning/CHANGELOG.md` with `[DRIFT-RECOVERY]` tag.
4. The next weekly_review audits whether the recovery worked.

If the recovery directive fires three times against the same persona file without improvement, the failure is persona-staleness, not run-time collapse — escalate to the principal: "Persona [label] has scored ≤3 on dimension 1 for three runs. The persona file probably needs refresh or replacement."
