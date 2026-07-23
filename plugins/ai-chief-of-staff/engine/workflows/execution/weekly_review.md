---
workflow_type: execution
trigger: "Weekly review" / "Run my weekly review" / scheduled Friday EOD or Monday morning
owner: agent
last_calibrated: 2026-05-26
task_type: review + planning
estimated_context_cost: medium-high
---

# Weekly Review

> **Workflow.** A structured GTD-style weekly review adapted for an AI-assisted knowledge worker. Closes the week's open loops, audits the agent's own performance, updates priorities, and surfaces what matters going into the next week. Takes 15–20 minutes end-to-end.
>
> This is the primary mechanism for keeping the brain honest. Without it, knowledge files drift, commitments go untracked, and the agent accumulates blind spots.

---

## Loads skills

- `engine/skills/operating/agent_review.md` — agent self-audit (process hygiene); runs as a mandatory step
- `engine/skills/operating/drift_check.md` — output-quality drift judging engine; runs voice + persona + pushback drift detection
- `engine/skills/operating/voice_rubric.md` — voice-specific rubric (voice drift)
- `engine/skills/operating/persona_collapse_rubric.md` — Council persona-drift rubric
- `engine/skills/operating/pushback_rubric.md` — pushback-decay rubric
- `engine/skills/operating/capture_decay_rubric.md` — capture-gate decay rubric (counts-based, no LLM judge)
- `engine/skills/operating/knowledge_staleness_rubric.md` — knowledge-staleness rubric (date-math-based, no LLM judge)
- `engine/skills/operating/drift_recovery.md` — soft auto-tightening protocol; loaded to audit prior week's recovery actions
- `engine/skills/operating/confidentiality.md` — some review content should not be filed as-is

## Loads brain context

- `brain/knowledge/priorities.md` — what matters this quarter (does the week's work reflect it?)
- `brain/workspaces/*/STATUS.md` — active objectives (Step 5 workspace sweep: stale STATUS, archive candidates)
- `brain/config.md` — permission matrix (Step 6.5: any rows earned loosening this week?)
- `brain/knowledge/commitments.md` — open loops table (surfaces overdue and unowned items)
- `brain/knowledge/decisions/raw_log.md` — recent decisions (anything that needs outcome follow-up?)
- `brain/knowledge/rules.md` — standing rules (any that need updating based on the week?)
- `brain/identity/voice.md` — reference set for voice drift detection (gold-standard samples + anti-pattern catalog)
- `brain/identity/relationship_with_claude.md` — doctrinal reference for pushback decay detection
- `brain/knowledge/personas/*.md` — reference set for persona collapse detection (loaded per Council run that ran in the window)
- `brain/knowledge/people.md` — interaction-log entries counted for capture decay (Gate C dimension)
- All `brain/knowledge/**.md`, `brain/identity/*.md`, `engine/skills/**.md`, `engine/workflows/**.md` — frontmatter scanned for knowledge staleness (Step 4.5f)
- `brain/learning/CHANGELOG.md` — full session log (source of truth for agent audit + recovery audit + capture decay counts)
- `brain/learning/Observation_Directives.md` — active directives from dreaming (still relevant?)
- `brain/learning/output_log.md` — agent outputs from the past 7 days (input to voice + persona drift checks)
- `brain/learning/pushback_log.md` — per-session pushback counts from the past 4 weeks (input to pushback trend check)
- `brain/learning/active_tightening.md` — currently active drift-recovery directives (audited for resolution)

## Writes to

- `brain/knowledge/commitments.md` — archive completed, surface overdue
- `brain/knowledge/priorities.md` — update if priorities shifted
- `brain/workspaces/<slug>/STATUS.md` — refresh stale statuses; move finished objectives to `brain/workspaces/archive/` (on confirmation)
- `brain/config.md` — permission matrix rows loosened on principal approval (Step 6.5), logged to CHANGELOG
- `brain/knowledge/rules.md` — update if a standing rule needs revision
- `brain/learning/active_tightening.md` — expire resolved directives; flag stale (4+ week) directives
- `brain/learning/brain_fuel_LOG.md` — append `surfaced` entries when escalations fire (4+ week directives, persona staleness 3-fire, capture decay unresolved >3 weeks, staleness 5+ files in a week, baseline recalibration questions). The principal sees these at next session_start. **Format rule for escalation entries:** always `Category: surfaced`, `Status: open`, `Priority: blocking` (for ATTENTION REQUIRED escalations) or `soon` (for routine escalations), `Deadline: before next weekly_review` (default — or a more specific condition if applicable), `Instructions:` must be concrete and copy-paste-actionable (name the directive id, file path, or specific files involved).
- `brain/learning/CHANGELOG.md` — run log + [DRIFT-CHECK] entries + [DRIFT-RECOVERY-AUDIT] entries

---

## Trigger

- **"Weekly review"**
- **"Run my weekly review"**
- **"What do I need to close out before the week ends?"**
- Scheduled Friday EOD or Monday morning (pair with `session_start.md`)

---

## Steps

### Step 1 — Capture sweep

Before reviewing anything, do a quick scan: is there anything in recent session history that hasn't been filed to a knowledge file yet?

- Any decisions made that aren't in `brain/knowledge/decisions/raw_log.md`?
- Any commitments taken that aren't in `brain/knowledge/commitments.md`?
- Any intel on people that hasn't been filed to `brain/knowledge/people.md`?
- Any research done that belongs in a knowledge file but is still floating in chat?

File anything missed now, before proceeding. Apply Gate A and Gate D as a catch-up pass.

---

### Step 2 — Commitment review

Read `brain/knowledge/commitments.md`. For each open item:

| Question | Action |
|---|---|
| Is it past due? | Flag explicitly — "Overdue: [Commitment] — due [date], owner [owner]" |
| Is it still relevant? | If the situation has changed, note it |
| Is it waiting on someone else? | Update status to `waiting on [person]` if needed |
| Is it done and not yet archived? | Move to Archive section |

Surface a clean overdue list for the principal's attention. Do not make decisions about what to drop — surface them, let the principal decide.

---

### Step 3 — Decision follow-up

Scan `brain/knowledge/decisions/raw_log.md` for entries where **Outcome:** is still "Pending."

- If a decision is >30 days old and outcome is still pending: flag it — either it's too early to know, or it's been forgotten
- If there's an observable outcome now (something happened that tests the decision), note it

Surface: "These [N] decisions have outcomes you can now observe. Worth updating the log?"

---

### Step 4 — Agent performance audit (process hygiene)

Load and run `engine/skills/operating/agent_review.md` in full. This audits **process hygiene** — capture gates, CHANGELOG discipline, claim integrity, quality tiers, commitments, decisions.

Present the structured output:
```
─── AGENT PERFORMANCE REVIEW — [Date] ───
[Full output per skill format]
```

If overall is SYSTEMIC ISSUE: pause and address root causes before continuing. Surface to the principal explicitly — do not bury this in the review.

---

### Step 4.5 — Output drift detection (output quality)

Process hygiene (Step 4) and output quality (this step) are distinct audits. Step 4 catches whether the agent filed things correctly; this step catches whether the agent's drafts still sound like the principal, panelists still disagree, and pushback rate has held.

Run six sub-passes — (a)–(d) use the LLM-judge engine (`drift_check.md`); (e) and (f) are deterministic counts and date math (no LLM-judge, no cross-model directive):

**(a) Voice drift check.** Load `engine/skills/operating/drift_check.md` with reference = `brain/identity/voice.md` and rubric = `engine/skills/operating/voice_rubric.md`. Filter `brain/learning/output_log.md` for entries from the past 7 days where the workflow is `voice_match.md` (or any other workflow that drafts voiced content). Run as a weekly batch.

If no `voice_match` outputs exist in the window, log "no voice samples to check this week" and skip — do not score against an empty batch.

**(b) Drift-recovery audit.** For each `[DRIFT-RECOVERY]` entry from the prior week's CHANGELOG, run the audit per `engine/skills/operating/drift_recovery.md` — did the directive fire? Did the next drift_check come back HEALTHY? Net verdict: helpful / neutral / overcorrection / insufficient. Log each audit to CHANGELOG with `[DRIFT-RECOVERY-AUDIT]` tag.

For each active directive in `brain/learning/active_tightening.md`:
- Read the directive's `Healthy checks toward expiry` field (format: `N / threshold`, where threshold is 1 for voice + persona, 2 for pushback).
- If the latest drift_check for the matching rubric returned HEALTHY:
  - Increment the counter: `N → N+1 / threshold`.
  - If `N+1` reaches the threshold → expire the directive (remove from file, log expiry to CHANGELOG with `[DRIFT-RECOVERY] · expired-via-healthy`).
- If the latest drift_check returned anything other than HEALTHY (WATCH / DRIFTING / SEVERE):
  - Reset the counter: `N → 0 / threshold`.
  - Retain the directive.
- If no drift_check ran for this rubric this week (no samples in the window) → leave the counter unchanged; retain.
- If the directive has been active for 4+ weeks without resolution → surface to principal: "Directive [id] has been active for 4 weeks. Is this a permanent voice shift to reflect in voice.md, or should we strengthen the directive?" AND append a `surfaced` entry to `brain/learning/brain_fuel_LOG.md`:

```
### [id: YYYYMMDD-HHMM-escalated-directive-<directive-id>] — Resolve 4+ week tightening directive
**Category:** surfaced
**Created:** YYYY-MM-DD by engine/workflows/execution/weekly_review.md
**Why it matters:** Tightening directive [directive_id] has been active for 4+ weeks without expiring. Continued tightening without resolution suggests the underlying drift is permanent — the reference file (voice.md / persona / etc.) may need an update rather than ongoing constraint.
**Deadline:** before next weekly_review
**Priority:** soon
**Instructions:** [Concrete: open brain/learning/active_tightening.md, find directive id [X], decide between (1) updating the reference file via update_brain.md, (2) strengthening the directive, (3) removing the directive entirely.]
**Status:** open
```

**Persona staleness escalation (3-fire rule).** For persona-collapse directives, also scan the CHANGELOG for prior `[DRIFT-RECOVERY]` entries triggered by the same persona file on the same failed dimension. If the same `<persona-handle, dimension>` pair has triggered three directives in the past 90 days without an intervening HEALTHY → escalate as a persona-file refresh question, not as another directive. Surface to principal: "Persona [handle] has failed dimension [dim] three times in 90 days. The persona file probably needs refresh — run `council_assembly.md` for this persona?" AND append a `surfaced` entry to `brain/learning/brain_fuel_LOG.md` with category `surfaced`, priority `soon`, deadline `before next Mode 3 Council run`, and instructions to run `council_assembly.md` for that persona OR archive it.

**(c) Persona collapse check.** Filter `brain/learning/output_log.md` for entries from the past 7 days where the workflow is `orchestrated_council.md`. Group entries by sample_id prefix (`YYYYMMDD-HHMM-council-*`) — each group is one Council run with N panelist outputs.

For each run group:
- Load the persona files referenced by the panelist labels (from `brain/knowledge/personas/`).
- Invoke `engine/skills/operating/drift_check.md` with reference = the persona files, rubric = `engine/skills/operating/persona_collapse_rubric.md`, samples = the N panelist outputs.
- Each run produces one verdict.

If no Mode 3 Council runs occurred this week → log "no council runs to check this week" and skip. If multiple runs occurred, score each independently. If any single run fires `SEVERE`, surface at Step 8's top line.

**(d) Pushback trend check.** Filter `brain/learning/pushback_log.md` for entries from the past 4 weeks. Exclude any with `Counter model: unknown · count_unverified`.

Explicit baseline-vs-post-baseline check (anchored to the rubric's `deployed:` frontmatter field):

```
deployed = read engine/skills/operating/pushback_rubric.md frontmatter field `deployed:`
baseline_days = read engine/skills/operating/pushback_rubric.md frontmatter field `baseline_days:` (default 28)

if deployed == placeholder (e.g., "[YYYY-MM-DD — set on first activation]"):
    halt and surface to principal:
      "Pushback rubric `deployed:` field is unset. Drift detection requires
       an activation date to anchor the baseline period. Set it to today's
       date in engine/skills/operating/pushback_rubric.md frontmatter, then re-run."

age_days = (today − deployed)

if age_days < baseline_days:
    # Baseline period — no drift verdict
    report:
      "Pushback: baseline-building (day [age_days] of [baseline_days])
       · median count [N] · median missed opp [M]
       · verdict: baseline-building (no drift detection until day [baseline_days + 1])"
    skip drift_check invocation
else:
    # Post-baseline — full trend check
    invoke engine/skills/operating/drift_check.md with:
      reference = brain/identity/relationship_with_claude.md + computed baseline rate
      rubric = engine/skills/operating/pushback_rubric.md
      samples = past-4-week verified entries
    verdict is on the trend, not a single session
```

The baseline rate is the median pushback count and median missed-opportunities count across the first 4 weeks of verified pushback_log entries. Recompute the baseline during `quarterly_review.md` against the most recent quarter's data — expectations evolve.

Surface unverified counts as a data gap: "[N] sessions this week had unverified pushback counts. Cross-model counting was unavailable. Re-count?" These do not contribute to the trend.

**(e) Capture gate decay check.** Load `engine/skills/operating/capture_decay_rubric.md`. Compute four per-session rates over the past 4 weeks:

1. Session count = number of `session_start.md` CHANGELOG entries in the window.
2. CHANGELOG entries per session = total `### [YYYY-MM-DD HH:MM] — [TAG]` entries in window ÷ session count.
3. Commitments captured per session = rows in `brain/knowledge/commitments.md` where `Date logged` falls in window ÷ session count.
4. Decisions logged per session = `### [YYYY-MM-DD] [SIZE]` entries in `brain/knowledge/decisions/raw_log.md` with date in window ÷ session count.
5. People interactions per session = interaction-log lines in `brain/knowledge/people.md` with date in window ÷ session count.

Compare each rate against its baseline (the median of the first 4 weeks of post-deployment data — recomputed quarterly).

Volume guard: if session count < 8 over the window, extend to past 8 weeks. If still < 8, report "insufficient session volume" and skip the verdict. Rationale: with fewer than 8 sessions, single-session variance dominates the trend signal — a quiet week or vacation can mimic decay, which would generate false positives. Skipping is more honest than firing on noise.

Score per the rubric's dimensions 1–4. Aggregate by mean. **Any dimension scoring 1 → automatic SEVERE.**

Baseline-period check (same pattern as Step 4.5d, anchored to `capture_decay_rubric.md` frontmatter):

```
deployed = read engine/skills/operating/capture_decay_rubric.md frontmatter field `deployed:`
baseline_days = read engine/skills/operating/capture_decay_rubric.md frontmatter field `baseline_days:` (default 28)

if deployed == placeholder:
    halt and surface to principal: "Capture decay rubric `deployed:` field is unset. Set it to today's date in engine/skills/operating/capture_decay_rubric.md frontmatter, then re-run."

age_days = (today − deployed)

if age_days < baseline_days:
    # Baseline period — no verdict, raw rates only
    report: "Capture decay: baseline-building (day [age_days] of [baseline_days])"
    skip scoring
else:
    score per dimensions 1–4; produce verdict
```

If `DRIFTING` or `SEVERE`: surface the question to the principal (per `capture_decay_rubric.md`'s "How capture decay recovers" — there is no auto-tightening for this rubric). Capture decay recovery is a principal-confirmed posture shift, not a directive.

If `DRIFTING` or `SEVERE` AND this is the third consecutive weekly_review firing on capture decay → append a `surfaced` entry to `brain/learning/brain_fuel_LOG.md` with priority `blocking`, deadline `before next weekly_review`, and instructions naming the three responses (baseline recalibration / drift / drop the rubric). This is the ATTENTION REQUIRED escalation from `drift_recovery.md`.

**(f) Knowledge staleness check.** Load `engine/skills/operating/knowledge_staleness_rubric.md`. Walk `brain/knowledge/**.md`, `brain/identity/*.md`, `engine/skills/**.md`, `engine/workflows/**.md` and read each file's frontmatter.

For each file with `quality:` and `last_validated:` set:
- Compute `days_since_validation = today − last_validated`
- Compare to the half-life threshold for the file's tier (canonical 365 / proven 180 / candidate 90 / unproven 30 — authoritative source: `engine/skills/knowledge/search.md`)
- If exceeded → add to stale list under that tier

For each file missing `quality:` or `last_validated:` → add to missing-frontmatter list.

Compute the newly-stale delta: files that crossed their threshold since the previous weekly_review. Cache the prior week's stale list by reading the most recent `[KNOWLEDGE-STALENESS]` entry in CHANGELOG.

Score per rubric dimensions 1–5; aggregate verdict = **worst dimension verdict** (not mean — canonical staleness shouldn't be averaged away).

If `DRIFTING` or `SEVERE`: surface the newly-stale list to the principal with proposed actions per file (re-validate / update / downgrade / archive). The full stale list is reference for `quarterly_review.md` Step 5's bulk refresh.

If 5+ files crossed the staleness threshold this week (sudden staleness spike) → append a `surfaced` entry to `brain/learning/brain_fuel_LOG.md` with priority `soon`, deadline `before next weekly_review`, and instructions to either schedule a bulk refresh session or downgrade the affected tier en masse. This is the ATTENTION REQUIRED escalation from `drift_recovery.md` for staleness.

Log to CHANGELOG with `[KNOWLEDGE-STALENESS]` tag (full stale list as the change body — used as the cache for next week's delta computation).

Present the drift detection results:
```
─── OUTPUT DRIFT DETECTION — [Date] ───

VOICE DRIFT:
  Samples in window: [N voice_match outputs]
  Judge model: [model]
  Aggregate: [score]/5.0
  Verdict: [HEALTHY / WATCH / DRIFTING / SEVERE]
  Failed dimensions: [list, or "none"]

PERSONA COLLAPSE:
  Council runs this week: [N]
  Worst verdict across runs: [HEALTHY / WATCH / DRIFTING / SEVERE]
  Per-run summaries: [for each run: sample_id prefix · verdict · failed dims]

PUSHBACK TREND:
  Sessions logged (4-wk window): [N · verified]
  Sessions unverified: [N · flag as data gap]
  Median pushback count: [N] (baseline: [N] · delta: [+/- X%])
  Median missed opportunities: [M] (baseline: [M] · delta: [+/- X])
  Verdict: [baseline-building (week N of 4) / HEALTHY / WATCH / DRIFTING / SEVERE]
  Failed dimensions: [list, or "none"]

CAPTURE GATE DECAY:
  Sessions in window: [N over past 4 (or 8) weeks]
  Baseline set: [date or "still baseline-building (wk N of 4)"]
  Rates (current vs. baseline):
    CHANGELOG entries/session: [current] vs. [baseline] · delta [+/- X%]
    Commitments captured/session: [current] vs. [baseline] · delta [+/- X%]
    Decisions logged/session: [current] vs. [baseline] · delta [+/- X%]
    People interactions/session: [current] vs. [baseline] · delta [+/- X%]
  Aggregate: [score]/5.0
  Verdict: [baseline-building / HEALTHY / WATCH / DRIFTING / SEVERE / insufficient-volume]

KNOWLEDGE STALENESS:
  Files scanned: [N]
  Stale by tier (current week):
    Canonical (365+ days): [N] · [verdict]
    Proven (180+ days): [N] · [verdict]
    Candidate (90+ days): [N] · [verdict]
    Unproven (30+ days): [N] · [verdict]
    Missing frontmatter: [N] · [verdict]
  Newly stale this week: [N files crossed threshold since last weekly_review]
  Aggregate verdict: [worst of the above] · driven by [tier]
  Top newly-stale (full list deferred to quarterly):
    - [path] · tier [X] · last_validated [date] · proposed action [re-validate/update/downgrade/archive]

RECOVERY AUDIT (prior week's [DRIFT-RECOVERY] entries):
  [Directive id]: [helpful / neutral / overcorrection / insufficient]
  [...]

ACTIVE DIRECTIVES STATUS:
  Expired: [count + ids]
  Retained: [count + ids]
  Escalated (4+ weeks): [list, or "none"]
```

If any verdict is SEVERE, or any directive has been escalated for 4+ weeks → surface explicitly to the principal as a top-line item in Step 8's brief. Do not bury.

---

### Step 5 — Priorities check

Read `brain/knowledge/priorities.md`. Ask:

- Did this week's actual work reflect stated priorities? If not, why not?
- Have any priorities shifted based on what happened this week?
- Is anything on the priority list that no longer belongs there?
- Is anything not on the list that should be?

Surface observations. Do not rewrite `priorities.md` without the principal's confirmation — but draft the proposed changes and present them.

**Workspace sweep (same step):** for each folder in `brain/workspaces/` (excluding archive):

- **Stale:** STATUS.md untouched >7 days while its priority is listed as active → flag with a one-line "what's the actual state?" question.
- **Orphaned:** workspace exists but no priority references it → propose linking or archiving.
- **Missing:** a priority marked "On track/At risk" with active work but no workspace → propose creating one.
- **Done:** all next steps complete, no blockers → propose moving to `brain/workspaces/archive/`.

Apply moves only on confirmation.

---

### Step 6 — Rules check

Read `brain/knowledge/rules.md`. Ask:

- Were any rules violated this week? (Intentionally or not?)
- Are any rules no longer accurate — outdated defaults, changed circumstances?
- Did anything happen this week that suggests a new standing rule is needed?

Surface any proposed changes for the principal's review.

---

### Step 6.5 — Permission review (earned autonomy)

Read the permission matrix in `brain/config.md`. For each row still set to `ask-first`, query `brain/learning/CHANGELOG.md` for the past 4 weeks:

- **≥5 approved executions of that action, zero `[MISS]` entries referencing it, zero principal reversals** → propose loosening that one row to `autonomous`, citing the evidence: "You've approved every calendar-event draft for 4 weeks (7/7, no corrections) — want me to stop asking?"
- Any `[MISS]` or reversal on an `autonomous` row → propose tightening it back to `ask-first`.

Rules: propose at most **one loosening per week** (trust grows slowly, deliberately). Rows marked `never` are never proposed. Apply only on explicit confirmation; log the change to CHANGELOG with tag `[CHANGE]` and target `brain/config.md`.

---

### Step 7 — Observation Directives review

Read `brain/learning/Observation_Directives.md`. For each active directive:

- Is it still relevant?
- Has there been any signal this week that confirms or disconfirms it?
- Should it be graduated to a rule in `brain/knowledge/rules.md`?

---

### Step 8 — Deliver the weekly brief

**Lead with the learning digest.** Run `engine/workflows/execution/learning_digest.md` and deliver its output FIRST — the digest is the principal-facing proof the loop worked this week; everything below it is the engine room. Then continue with the operational brief:

```
─── WEEKLY REVIEW — [Date range] ───

OPEN LOOPS:
  Overdue commitments ([N]):
  - [Commitment] — due [date], owner [owner]

  Decisions needing outcome update ([N]):
  - [Decision] — logged [date], outcome pending

AGENT AUDIT (process hygiene):
  Overall: [PASS / NEEDS ATTENTION / SYSTEMIC ISSUE]
  [Key findings — one line each]

OUTPUT DRIFT (output quality + brain health):
  Voice drift: [verdict]  · [aggregate]/5.0  · [N samples]
  Persona collapse: [worst verdict across N runs]  · [N council runs this week]
  Pushback trend: [verdict]  · median count [N] · delta [+/-X%]
  Capture decay: [verdict]  · aggregate [score]/5.0  · driven by [worst dim]
  Knowledge staleness: [worst verdict by tier]  · [N newly stale this week]
  Failed dimensions across passes: [list or "none"]
  Recovery audit: [N directives audited — verdict mix]
  Active directives: [N retained · N expired · N escalated]

PRIORITIES CHECK:
  Proposed changes: [list or "none"]
  Actual vs. stated focus: [1–2 sentences]

BRAIN HEALTH:
  Rules needing update: [list or "none"]
  Observation directives expiring: [list or "none"]

LOOKING AHEAD:
  What matters most next week: [3 bullets max — drawn from priorities + open commitments]
```

---

### Step 9 — Execute confirmed changes

After the principal reviews the brief and confirms:

- Archive any completed commitments in `brain/knowledge/commitments.md`
- Apply any approved priority updates to `brain/knowledge/priorities.md`
- Apply any approved rule changes to `brain/knowledge/rules.md`
- Note any resolved decision outcomes in `brain/knowledge/decisions/raw_log.md`

---

### Step 10 — Log to CHANGELOG

Append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [REVIEW] · applied
**Source:** cos-prompt
**What happened:** Weekly review run.
**Target file:** brain/knowledge/commitments.md, brain/knowledge/priorities.md, brain/learning/active_tightening.md
**Change:** [N] commitments archived. [N] overdue items surfaced. Agent audit: [PASS/NEEDS ATTENTION/SYSTEMIC ISSUE]. Voice drift: [verdict + aggregate]. Persona collapse: [worst verdict across N runs]. Pushback trend: [verdict + delta]. Capture decay: [verdict + aggregate]. Knowledge staleness: [worst tier verdict + N newly stale]. Recovery audit: [N directives, verdict mix]. [N] directives expired, [N] retained, [N] escalated. [N] priority changes applied. [N] rules updated.
```

Note: Step 4.5's drift_check and drift-recovery audit each produce their own `[DRIFT-CHECK]` and `[DRIFT-RECOVERY-AUDIT]` entries during their respective sub-passes — those are logged at the time they run, not deferred to this summary entry. This `[REVIEW]` entry summarizes; it does not replace.

---

## Output format

The weekly brief (Step 8). Followed by confirmation of what was filed (Step 9).

---

## Rules

- **Agent audit is not optional.** Step 4 runs every week, no exceptions. If the result is SYSTEMIC ISSUE, the weekly review is incomplete until root causes are addressed.
- **Output drift detection is not optional either.** Step 4.5 runs every week, no exceptions. A SEVERE drift verdict (or an escalated 4+ week directive) is the same severity as a SYSTEMIC ISSUE — surface to the principal as a top-line item, not buried.
- **Don't make decisions for the principal.** Surface overdue commitments, outdated priorities, stale rules, and drift findings — but don't drop, defer, or update them without confirmation. (Exception: directive expiry on a HEALTHY drift verdict is automatic per `drift_recovery.md`'s expiry rules — that is the recovery loop closing, not an unsupervised decision.)
- **Capture sweep comes first.** Nothing else runs until Step 1 is complete. A review built on a leaky brain is worthless.
- **Specificity over summary.** "3 commitments overdue" is less useful than naming the 3 commitments. "Voice drift HEALTHY" is less useful than "Voice drift 4.2/5.0, register match dipped from 5 to 4 mid-week." Be specific throughout.
- **This is not a project planning session.** Weekly review closes and surfaces — it doesn't plan next week's work. The principal takes the brief and plans from there.

---

## Relationship to other workflows

| Workflow | Relationship |
|---|---|
| `session_start.md` | Weekly review often pairs with Monday session start — brief first, then review |
| `session_close.md` | Closes sessions throughout the week; review closes the week |
| `quarterly_review.md` | Deep-dive version; weekly feeds into quarterly. Quarterly does the same drift detection at depth, plus refreshes voice samples. |
| `dreaming.md` | Dreaming uses Observation Directives reviewed here |
| `engine/skills/operating/agent_review.md` | Loaded in Step 4 — the process-hygiene audit backbone |
| `engine/skills/operating/drift_check.md` | Loaded in Step 4.5 — the output-quality drift judging engine (used for voice + persona + pushback) |
| `engine/skills/operating/voice_rubric.md` | Loaded by drift_check in Step 4.5a — voice-specific scoring sheet |
| `engine/skills/operating/persona_collapse_rubric.md` | Loaded by drift_check in Step 4.5c — Council distinctiveness scoring sheet |
| `engine/skills/operating/pushback_rubric.md` | Loaded by drift_check in Step 4.5d — pushback trend scoring sheet |
| `engine/skills/operating/capture_decay_rubric.md` | Loaded directly in Step 4.5e — counts-based, no LLM-judge |
| `engine/skills/operating/knowledge_staleness_rubric.md` | Loaded directly in Step 4.5f — date-math, no LLM-judge |
| `engine/skills/operating/drift_recovery.md` | Loaded in Step 4.5 — recovery audit (did last week's tightening directives work?) |
| `engine/workflows/execution/session_close.md` | Writes to `brain/learning/pushback_log.md` per session — input to Step 4.5d trend check |
| `engine/workflows/thinking/orchestrated_council.md` | Writes panelist outputs to `brain/learning/output_log.md` — input to Step 4.5c persona collapse check |
