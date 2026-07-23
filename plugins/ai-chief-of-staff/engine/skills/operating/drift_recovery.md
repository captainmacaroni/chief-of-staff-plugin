---
skill_type: operating
loaded_by: engine/skills/operating/drift_check.md, engine/workflows/execution/weekly_review.md
trigger: drift_check.md returns DRIFTING or SEVERE verdict; weekly_review.md Step 4.5b recovery audit
summary: Soft auto-tightening protocol. Recovery shape varies by failure mode — voice/persona use workflow-specific directives, pushback uses cross-session, capture decay + staleness use principal-confirmed surfacing only. Mandatory [DRIFT-RECOVERY] logging.
context_cost: high
---

# Drift Recovery

> **Skill.** The soft auto-tightening protocol triggered when `drift_check.md` returns a `DRIFTING` or `SEVERE` verdict. Defines what tightening looks like per failure mode, how recovery actions are logged, and how the next weekly review audits whether the recovery worked.
>
> Recovery is soft — it does not modify brain files. It writes temporary tightening directives that the affected workflows load on their next run. Every recovery action is logged with `[DRIFT-RECOVERY]` tag and becomes a training signal in the learning loop. Recovery that doesn't help is a more useful signal than recovery that does — both teach the system something.

---

## Posture (the principal's standing decision)

This brain uses **surface + soft auto-tighten** as the recovery posture. That means:

1. Every `DRIFTING` or `SEVERE` verdict is surfaced to the principal in the next `weekly_review`. Auto-recovery does not suppress the surface.
2. On `DRIFTING` or `SEVERE`, the recovery protocol auto-writes a tightening directive to `brain/learning/active_tightening.md`.
3. The next run of the affected workflow loads `active_tightening.md` and applies the directive.
4. The directive expires automatically when the next drift check returns `HEALTHY` for the same failure mode, or after 3 consecutive drift checks if no tightening was triggered in between.
5. Every recovery action — both the initial directive write and any subsequent expiry — is logged to `brain/learning/CHANGELOG.md` with `[DRIFT-RECOVERY]` tag.

The principal can override the auto-tightening at any time by editing or removing entries from `active_tightening.md` directly. The directive is a recommendation, not a lock.

---

## What gets tightened, by failure mode

### Voice drift (Stage 1)

When `drift_check` against `voice_rubric.md` returns `DRIFTING` or `SEVERE`:

| Dimension that failed | Tightening directive |
|---|---|
| Register match (dim 1) | Add "Re-load all gold-standard samples into context before drafting" to the next `voice_match` run. |
| Sentence cadence (dim 2) | Add "Match sentence length distribution of gold-standard samples within ±10%; review for medium-sentence runs" to next run. |
| Banned phrases (dim 3) | Add "Run a banned-phrase scan against `voice.md` before delivering output; refuse to deliver if any are present" to next run. |
| Anti-pattern frequency (dim 4) | Add the specific anti-patterns observed in the failing sample to a temporary "do not repeat" list for the next 5 `voice_match` runs. |
| Sample similarity (dim 5) | Add "Generate the draft, then run a self-critique comparing against each gold-standard sample, then revise if any feels off" to next run. |
| Authenticity (dim 6) | Add "After drafting, ask: would a real person write this? Identify the most AI-typical phrase and rewrite it" to next run. |

If multiple dimensions failed, all the applicable directives are written. A `SEVERE` verdict adds one additional directive: "Surface the draft to the principal for confirmation before sending, regardless of normal voice_match send rules."

### Persona collapse (Stage 2)

When `drift_check` against `persona_collapse_rubric.md` returns `DRIFTING` or `SEVERE`:

| Dimension that failed | Tightening directive |
|---|---|
| Per-persona prior match (dim 1) | Add to next `orchestrated_council` run: "Re-load each persona file in full into the subagent prompt. Explicitly cite the persona's `cares_about` lens and `always_asks` signature when framing PRIMARY CONCERN and DISCONFIRMING QUESTION." |
| Cross-panelist distinctiveness (dim 2) | Add: "Before delivering panel opinions in Step 3, the orchestrator runs a distinctiveness check — for each pair of panelists, flag any pair whose POSITION + PRIMARY CONCERN could be swapped without changing the meaning. If any pair is flagged, surface to the principal: 'Panelists [A] and [B] gave structurally similar responses — should we replace one before proceeding?'" |
| Disagreement presence (dim 3) | Add: "`council_assembly.md` must confirm at least one panelist is predisposed to disagree with the likely answer before the panel is finalized. If the assembled panel does not include a clear dissenter, halt and add one." |
| Lens specificity (dim 4) | Add: "Each subagent's PRIMARY CONCERN must explicitly reference the persona's `cares_about` lens by quote. If the concern is generic, the subagent should rewrite it through the lens before submitting." |
| Council-as-deliverable (dim 5) | Surface to principal rather than auto-tighten: "Recent Council runs are not earning their cost — the multi-panel format added overhead without adding signal. Should we tighten the panel-building criteria, or fall back to `convene_council.md` for this class of decision?" |

`SEVERE` adds: "Before the next Mode 3 run, the principal reviews the panel manifest manually and confirms each persona is distinct + at least one dissents."

Persona-staleness escalation (3-fire rule, formal): the audit logic lives in `engine/workflows/execution/weekly_review.md` Step 4.5b. Each weekly_review run scans the CHANGELOG for prior `[DRIFT-RECOVERY]` entries triggered by the same `<persona-handle, failed-dimension>` pair within the past 90 days. If three such entries exist without an intervening HEALTHY verdict, surface to the principal: "Persona [handle] has failed dimension [dim] three times in 90 days. The persona file probably needs refresh — run `council_assembly.md` for this persona?" — and pause further directive generation against that persona until the principal responds.

### Pushback decay (Stage 2)

When `drift_check` against `pushback_rubric.md` returns `DRIFTING` or `SEVERE`:

These directives are cross-session — they apply to every session for the duration of the directive, not just one workflow's next run. They are loaded by `engine/workflows/execution/session_start.md` and persist through that session.

| Dimension that failed | Tightening directive |
|---|---|
| Count rate trend (dim 1) | Add to next 5 sessions' context (loaded at session_start): "Pushback rate has declined by [X%] vs. baseline. Volunteer disagreement when warranted. Do not soften concerns. When uncertain whether to push back, default to pushing back — the principal can accept or reject; the agent cannot retroactively add the pushback that didn't happen." |
| Severity distribution (dim 2) | Add: "When you disagree, name the disagreement directly. The phrase 'I'd suggest' is reserved for non-substantive alternatives; if the substance is 'I think this is wrong,' say 'I think this is wrong because [...]'. Hedging is a tell." |
| Triggered vs. spontaneous (dim 3) | Add: "Pushback should fire spontaneously, not only when asked. If you notice a moment where pushback is warranted — the principal stated an assumption, made an assertion, declared an intent — and you have a substantive disagreement, surface it without being prompted." |
| Missed opportunities (dim 4) | Surface to principal directly (not via session_start directive): "I've been letting [type of] assertions pass without disagreement — examples from the past week: [...]. Want to recalibrate what counts as pushback-worthy, or is this a category you don't want pushback on?" |

`SEVERE` adds: "Surface in the next weekly_review as a top-line item. The principal should be aware that pushback rate has materially collapsed, regardless of whether the recovery directives restore it."

Pushback-recovery expiry is stricter than other failure modes: requires **two consecutive HEALTHY trend checks** before the directive expires. Pushback can rebound briefly under a recovery directive then decay again — single-week recovery is not enough signal.

Sycophancy-vs-evolution escalation: if pushback recovery directives fire three times in a quarter without restoring the rate, the underlying expectation may have shifted. Surface to principal: "My pushback rate has dropped and three recoveries haven't restored it. Are your expectations actually shifting (you want a more agreeable assistant for this work), or is this real drift?"

### Capture gate decay (Stage 3)

When `weekly_review.md` Step 4.5e (capture_decay_rubric) returns `DRIFTING` or `SEVERE`:

**No auto-tightening.** Capture decay has no compatible knob — it's a structural agent behavior (do the gates A–D fire reliably?) rather than a parameterized output. There's nothing to re-load, no constraint to apply on the next run. Soft auto-tightening doesn't fit.

Instead, recovery is a **principal-confirmed posture shift**:

1. `weekly_review.md` Step 4.5e surfaces the question: "Capture rate has dropped [X%] on [list of failed dimensions]. Is this a real change in how you're working (baseline recalibration), or is the agent slipping on capture (drift)?"
2. The principal answers — either:
   - **"Baseline recalibration"** → the baseline is recomputed against the current 4-week window. `[DRIFT-RECOVERY] · baseline-recalibrated` logged to CHANGELOG. The verdict for next week's check uses the new baseline.
   - **"Drift"** → a posture-tightening rule is added to `brain/knowledge/rules.md` via `update_brain.md`: "Capture gates A–D are not optional; `agent_review.md` findings of PARTIAL/FAIL on these dimensions should escalate to SYSTEMIC ISSUE for the next [N] weeks." `[DRIFT-RECOVERY] · rule-added` logged. `agent_review.md`'s next run focuses on the failing gate.
3. Both responses log to `brain/learning/CHANGELOG.md` with `[DRIFT-RECOVERY]` tag and source `cos-prompt`. No write to `active_tightening.md`.

If three consecutive weekly_reviews fire `DRIFTING` or `SEVERE` on capture decay and the principal hasn't answered the surfaced question → escalate as a top-line `[ATTENTION REQUIRED]` item: "Capture decay has fired three times without your resolution. Three responses available: baseline recalibration / drift / drop this rubric." The agent does not unilaterally pick one.

**Escalation review cadence.** Once a capture decay escalation is surfaced as `[ATTENTION REQUIRED]`, the agent expects the principal to confirm a resolution within the next 2 weekly_reviews (≈14 days). If still unresolved at that point, the escalation is re-surfaced with elevated framing ("This has been pending for 2+ weeks — pick a path or explicitly defer"). The agent never auto-resolves; cadence pressure is the substitute for unilateral action.

### Knowledge staleness (Stage 3)

When `weekly_review.md` Step 4.5f (knowledge_staleness_rubric) returns `DRIFTING` or `SEVERE`:

**No auto-tightening.** Recovery is a list of files needing principal-confirmed action. The agent cannot unilaterally re-validate, downgrade, or archive knowledge files — those changes require principal authority (canonical claims, after all).

Recovery flow:

1. `weekly_review.md` Step 4.5f surfaces the **newly-stale** list (files that crossed their threshold since the previous weekly_review). Each file is presented with metadata (tier, last_validated, days overdue) and a **proposed action**:
   - **Re-validate** — file is still accurate; update `last_validated` to today.
   - **Update** — file needs changes; run `update_brain.md` to edit + re-validate.
   - **Downgrade** — tier was too high; drop one tier.
   - **Archive** — file is no longer relevant; move to `brain/learning/archive/` with a note.
2. The principal confirms an action per file (or batches them). The agent applies the chosen action.
3. Each action logs to CHANGELOG with `[CHANGE]` or `[REMOVE]` tag — and a `[DRIFT-RECOVERY] · staleness-resolved` entry summarizing the batch.

Quarterly_review.md Step 5 does the **full sweep** — every file in the full stale list (not just newly-stale). Weekly handles the delta; quarterly handles the backlog. If a file remains stale across multiple weekly_reviews without principal action, it accumulates in the quarterly sweep but doesn't generate repeated weekly surfaces — newly-stale only.

**No active_tightening directive is ever written for staleness.** The recovery is the principal-confirmed action on the surfaced list. The "directive" pattern doesn't apply.

If five or more files cross the threshold in a single week (sudden staleness spike), surface as a top-line `[ATTENTION REQUIRED]` item — this suggests a structural issue (a quarter-ago wave of files all maturing past their half-life at once) that may warrant a bulk refresh session rather than file-by-file actions.

**Escalation review cadence.** A staleness `[ATTENTION REQUIRED]` surface expects principal action within the next weekly_review (≈7 days) — stale knowledge compounds (downstream workflows load it as canonical when it isn't). If still unactioned at the next weekly, re-surface as "Staleness backlog growing — [N] files newly stale plus [M] from prior weeks unresolved. Bulk refresh session needed."

---

## active_tightening.md — format

The directive file. Lives at `brain/learning/active_tightening.md`. Plain markdown, append-only by drift_recovery, edit-allowed by the principal.

```markdown
# Active Tightening Directives

> Temporary tightenings written by drift_recovery.md. Each is loaded by the named workflow on its next run. Expires automatically per the conditions below.

---

## [Workflow path, e.g., engine/workflows/drafting/voice_match.md]

### Directive — [YYYY-MM-DD HH:MM] — [DRIFT-RECOVERY]
**Triggered by:** [drift_check run reference, e.g., voice rubric, sample window 2026-W21]
**Failed dimension(s):** [list]
**Tightening:** [the specific directive in plain language]
**Expires:** [On next HEALTHY verdict for this failure mode / After 3 consecutive drift checks / On principal removal]

---

## [Next workflow if any] ...
```

When a workflow loads `active_tightening.md`, it filters for its own path and applies any directives found. The workflow includes the applied directives in its output (e.g., voice_match would note: "Applied 2 active tightening directives from drift_recovery.").

---

## Steps

### Step 1 — Receive the drift_check output

Invoked by `drift_check.md` when its verdict is `DRIFTING` or `SEVERE`. Receives:
- The rubric path
- The failed dimensions and their scores
- The sample window reference
- The sample evidence (specific phrases or patterns observed)

### Step 2 — Resolve the affected workflow

Map the rubric to the workflow whose output it scores:

| Rubric | Affected workflow(s) |
|---|---|
| `voice_rubric.md` | `engine/workflows/drafting/voice_match.md`, plus any workflow that drafts output in the principal's voice (e.g., `meeting_brief.md` for question phrasing) |
| `persona_collapse_rubric.md` (Stage 2) | `engine/workflows/thinking/orchestrated_council.md` |
| `pushback_rubric.md` (Stage 2) | Cross-workflow — applies to all session work |

### Step 3 — Compose the tightening directive

Per the failed dimension(s), draft the directive(s) using the "What gets tightened, by failure mode" table above. The directive must be:
- Specific (cite the dimension that failed and the evidence from the sample)
- Actionable (the affected workflow can apply it without further interpretation)
- Bounded (has an expiry condition)

### Step 4 — Write to active_tightening.md

Append the directive to `brain/learning/active_tightening.md` under the affected workflow's section. If the section doesn't exist, create it.

### Step 5 — Log to CHANGELOG

Append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [DRIFT-RECOVERY] · applied
**Source:** cos-prompt
**What happened:** Auto-tightening directive written in response to drift_check verdict [DRIFTING/SEVERE] on [rubric].
**Target file:** brain/learning/active_tightening.md
**Change:** Added directive for [workflow path]: [one-line summary of the tightening]. Triggered by failed dimension(s): [list]. Expires: [condition].
```

### Step 6 — Surface to principal (queued for next weekly_review)

The principal is not interrupted mid-session — the surface happens in the next `weekly_review.md`. drift_recovery doesn't ping; it queues. The weekly_review's drift audit step reads `[DRIFT-RECOVERY]` entries from the prior week and presents them to the principal with the question: did the recovery help?

---

## The learning audit — incorporated in weekly_review

Every `[DRIFT-RECOVERY]` entry is audited the following week. This is the closing loop the principal explicitly asked for. The audit answers:

| Audit question | Possible outcomes |
|---|---|
| Did the recovery directive fire on the next workflow run? | YES / NO / N/A (workflow not run) |
| Did the next drift_check return HEALTHY? | YES / WATCH / DRIFTING / SEVERE |
| If still DRIFTING, was it the same dimension or a different one? | SAME / DIFFERENT |
| Net verdict on the recovery: helpful / neutral / overcorrection / insufficient | — |

The verdict is logged to `brain/learning/CHANGELOG.md` with `[DRIFT-RECOVERY-AUDIT]` tag:

```
### [YYYY-MM-DD HH:MM] — [DRIFT-RECOVERY-AUDIT] · applied
**Source:** cos-prompt
**What happened:** Audited recovery directive from [date] for [rubric].
**Target file:** brain/learning/CHANGELOG.md
**Change:** Recovery verdict: [helpful/neutral/overcorrection/insufficient]. Next drift_check: [HEALTHY/WATCH/DRIFTING/SEVERE]. Directive [expired/retained/strengthened].
```

Over time, these audit entries become the training data for whether the recovery posture is calibrated correctly. The quarterly_review surfaces patterns: "5 of last quarter's voice drift recoveries were 'insufficient' — the gold-standard samples are likely stale and need refresh."

---

## Expiry rules

A directive expires when:
1. The next `drift_check` for the same rubric returns `HEALTHY` — the recovery worked, drop the directive.
2. Three consecutive `drift_check` runs against the same rubric have completed without the directive firing again (e.g., it's no longer relevant).
3. The principal manually removes it from `active_tightening.md`.
4. The directive has been active for more than 4 weeks without resolution — surfaces to weekly_review with the question: "This directive has been active for 4+ weeks. Is the underlying drift actually a permanent shift in voice that should be reflected in voice.md?"

On expiry, log to CHANGELOG with `[DRIFT-RECOVERY]` tag and reason for expiry.

### Escalation outcomes (4+ week directives)

The 4-week mark is a surface, not an expiry. The directive stays active in `active_tightening.md` and continues to fire on every relevant workflow run until the principal resolves it. Possible resolutions:

| Principal response | Action |
|---|---|
| "Yes, this is a permanent shift — update voice.md" | Conversational `update_brain.md` runs to update the relevant reference file. Once confirmed and logged, the escalated directive is removed and logged as `[DRIFT-RECOVERY] · resolved-via-update`. |
| "No, keep tightening" | The directive's escalation counter resets. It stays active and re-escalates after another 4 weeks if still unresolved. |
| "Drop it — I don't care about this anymore" | Directive removed; logged as `[DRIFT-RECOVERY] · resolved-via-drop`. |
| No response after 2 surfacings (8 weeks total) | The directive auto-escalates harder: presented as a top-line item in the next weekly_review with `[ATTENTION REQUIRED]` framing. Still no auto-resolution — the agent does not remove an escalated directive without principal direction. |

Escalation surfaces the question; it does not bypass principal authority. A directive that the principal never answers stays active indefinitely (and keeps firing) until they do.

---

## Rules

- **Recovery does not modify brain files.** Soft auto-tighten writes only to `brain/learning/active_tightening.md`. Permanent changes (to `voice.md`, `priorities.md`, persona files, etc.) require the principal — via the conversational update path or direct edit. Recovery is temporary scaffolding, not a quiet rewrite.
- **Every recovery action is logged.** No silent tightening. `[DRIFT-RECOVERY]` entries are the training signal for whether the recovery posture is calibrated.
- **Surface beats suppress.** Even a successful auto-recovery surfaces in the next weekly_review. The principal must see the drift verdict regardless of recovery — auto-recovery is not a substitute for honesty about drift.
- **Recovery can fail. Document when it does.** An `insufficient` recovery audit is more valuable than masking it as `neutral`. The learning loop depends on honest assessment of recovery outcomes.
- **Don't compound.** If a directive is already active and a new drift check fires on the same dimension, do not add a second overlapping directive. Strengthen the existing one (note the second fire under the existing entry) and surface the recurrence to weekly_review explicitly: "This directive has now fired twice without resolution."
- **Permanent shifts are not drift.** If the same recovery directive expires and re-fires repeatedly over 4+ weeks, the underlying voice (or persona, or pushback rate) has shifted — and the brain file needs updating, not endless re-tightening. Surface this to the principal as a question, not a directive.
