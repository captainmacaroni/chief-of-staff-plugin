---
workflow_type: execution
trigger: "Quarterly review" / "Run my quarterly review" / end of quarter
owner: agent + principal
last_calibrated: 2026-05-26
task_type: review + planning + brain audit
estimated_context_cost: high
---

# Quarterly Review

> **Workflow.** The full brain audit. Where weekly review closes loops, quarterly review asks whether the brain is pointed in the right direction at all. Refreshes priorities, audits the full knowledge base for staleness, reviews the quarter's decisions and outcomes, cleans up commitments, and resets the system for the next quarter.
>
> This is slower and heavier than weekly review. Budget 45–60 minutes. It's worth it: the quarterly is what keeps the brain aligned with reality as the principal's situation evolves.

---

## Loads skills

- `engine/skills/operating/agent_review.md` — full audit across all 6 dimensions for the quarter
- `engine/skills/operating/confidentiality.md` — some quarterly content is sensitive; handle accordingly
- `engine/skills/knowledge/search.md` — for identifying stale or orphaned knowledge files
- `engine/skills/operating/knowledge_staleness_rubric.md` — the authoritative half-life thresholds and full staleness scan protocol (loaded in Step 5)
- `engine/skills/operating/capture_decay_rubric.md` — for recomputing the per-dimension baselines against the quarter (loaded in Step 4)
- `engine/skills/operating/pushback_rubric.md` — for recomputing the pushback baseline against the quarter (loaded in Step 4)
- `engine/skills/operating/voice_rubric.md` — referenced when assessing whether voice samples need refresh (loaded in Step 5b, new)

## Loads brain context

- `brain/knowledge/priorities.md` — current quarter priorities (being replaced)
- `brain/knowledge/commitments.md` — full table, including archive
- `brain/knowledge/decisions/raw_log.md` — all decisions from the quarter
- `brain/knowledge/people.md` — relationship map (who's active? who's drifted?)
- `brain/knowledge/rules.md` — standing rules (complete review)
- `brain/learning/CHANGELOG.md` — full quarter log
- `brain/learning/Observation_Directives.md` — directives from dreaming (audit all)
- All files in `brain/knowledge/` — for the stale knowledge audit (Step 5)

## Writes to

- `brain/knowledge/priorities.md` — full rewrite for new quarter
- `brain/knowledge/commitments.md` — archive completed/dropped; surface active
- `brain/knowledge/decisions/raw_log.md` — fill in pending outcomes
- `brain/knowledge/rules.md` — update, add, retire
- `brain/knowledge/people.md` — relationship map refresh
- `brain/learning/CHANGELOG.md` — run log

---

## Trigger

- **"Quarterly review"**
- **"Run my quarterly review"**
- **"End of quarter review"**
- Scheduled: last week of March, June, September, December

---

## Steps

### Step 1 — Quarter in review

Before touching any files, ask the principal: "Give me a 5-minute debrief on how the quarter went — what worked, what didn't, what surprised you."

Take notes. This shapes the lens for every subsequent step.

```
─── QUARTER [Q# YYYY] DEBRIEF NOTES ───
What worked:
What didn't:
Biggest surprises:
Priorities that proved right:
Priorities that didn't land:
```

---

### Step 2 — Decision audit

Read `brain/knowledge/decisions/raw_log.md`. For every decision tagged this quarter:

- Classify outcome: **Right call** / **Wrong call** / **Too early to tell** / **No longer relevant**
- For wrong calls: what assumption failed?
- For right calls: what made it right — luck, reasoning, information?
- Are there any [BIG] decisions with "Pending" outcomes that should now be resolvable?

Present a decision scorecard. Update the raw_log with confirmed outcomes.

```
─── DECISION AUDIT — [Q# YYYY] ───
[BIG] decisions this quarter: [N]
  Right call: [N]  |  Wrong call: [N]  |  Too early: [N]
[MEDIUM]: [summary]
[SMALL]: [summary]

PATTERN OBSERVATIONS:
[What types of decisions went well? What types went wrong? Any recurring assumption errors?]
```

---

### Step 3 — Commitment audit

Read `brain/knowledge/commitments.md`.

- **Completed and archived?** Archive anything with status `done` or `dropped` if not already moved
- **Carryover items**: any open commitments that dragged through the whole quarter — why? Are they still relevant?
- **Systemic gaps**: anything that was committed to repeatedly and repeatedly not done — this is a signal worth naming

Present:
```
─── COMMITMENT AUDIT — [Q# YYYY] ───
Completed: [N]
Dropped: [N]
Carried over (still open from last quarter): [N items — list them]
Systemic non-completion patterns: [list or "none found"]
```

---

### Step 4 — Agent performance audit (quarterly scope) + baseline recomputation

Load `engine/skills/operating/agent_review.md`. Run it across the full quarter (not just recent sessions).

For each of the 6 dimensions, note the pattern across the quarter — not just the past week.

- Were there periods where performance degraded? What was happening at the time?
- Were issues caught and corrected, or did they persist?

This is a harder audit than the weekly one. The agent must be honest about multi-week failures, not just recent ones.

**Baseline recomputation (quarterly-only).** The capture decay rubric (`capture_decay_rubric.md`) and pushback rubric (`pushback_rubric.md`) each carry baselines that drift detection compares against. Lock these in at quarterly to track the principal's actual evolution rather than treating evolution as decay.

For each rubric:
- Compute the current quarter's median for each dimension (from CHANGELOG / pushback_log).
- Compare to the previously-set baseline.
- If the quarter's median is materially different (±20% on any dimension), surface to the principal: "The capture decay / pushback baseline was set [date]. This quarter's median is [X]. Lock in the new baseline, or keep the original?"
- On principal confirmation, update the baseline reference. Log to CHANGELOG with `[CHANGE] · baseline-recomputed`.

---

### Step 4.5 — Quality tier promotion sweep

`agent_review.md` Dimension 4 detects tier-honesty violations weekly; this step is where the sweep actually *applies* tier changes. The promotion/demotion criteria are documented in `engine/ARCHITECTURE.md` § "Knowledge quality tiers — full promotion/demotion spec" — this step runs those criteria against every knowledge file and produces a batch of proposed tier changes for principal confirmation.

**Scope.** Walk all `.md` files with `quality:` frontmatter under:
- `brain/knowledge/**`
- `brain/identity/*.md` (these are pinned canonical by convention; check only that they're still validated within 365 days)
- `engine/skills/**`
- `engine/workflows/**`

Exclude files marked `quality: ephemeral` (future tier — surface separately if any are encountered).

**Bulk-imported reference files are exempt by design.** Per CLAUDE.md's "Bulk-imported reference files" rule, `brain/knowledge/domain/*`, `brain/knowledge/strategic_thinking/*`, and `brain/knowledge/judgment_debiasing/*` are externally-validated reference material, not principal-authored claims. These files ship as `canonical` and follow the 365-day re-validation rule only — they do not participate in the unproven→candidate→proven promotion path, and they are NOT subject to the workflow-loads-based demotion checks (a low load count on a domain reference doesn't mean it's degraded — it just means the principal hasn't worked in that domain recently).

The sweep's algorithm naturally exempts these files because they're canonical-by-import and the only check that applies to canonical is the 365-day re-validation. But surface them as a separate group in the output for clarity:

```
BULK-IMPORTED REFERENCE FILES (canonical-by-import, 365-day check only):
  Insurance reference: [N files] · [N within 365-day window · 0 stale | OR list stale ones]
  Strategic thinking models: [N files] · [status]
  Judgment debiasing notes: [N files] · [status]
```

This lets the principal see them at a glance without having them mixed into the promotion/demotion proposals. If any cross the 365-day threshold, they appear in the proposed-demotions section like any other file.

**Sweep algorithm (deterministic; no judgment latitude):**

```
for each file:
    current_tier = read frontmatter quality:
    last_validated = read frontmatter last_validated:
    workflow_loads = grep -c "<file_path>" brain/learning/CHANGELOG.md
    distinct_workflows = grep -B 3 "<file_path>" brain/learning/CHANGELOG.md | grep -oE "engine/workflows/[^.]+\.md" | sort -u | wc -l
    miss_count = count of [MISS] entries referencing <file_path> with [FACTUAL] or [CONTRADICTION] sub-tag
    days_since_validation = today − last_validated
    days_since_creation = today − file creation date (CHANGELOG [ADD] entry or file mtime)
    decision_validations = count of [DECISION] entries in raw_log.md that reference <file_path> AND have Outcome: "right call"

    # Demotion checks (any one fires demotion by one full tier):
    if miss_count > 0 with FACTUAL/CONTRADICTION → propose: demote one tier
    elif current_tier == canonical AND days_since_validation > 365 → propose: demote to proven
    elif current_tier == proven AND workflow_loads == 0 over past 180 days → propose: demote to candidate
    elif current_tier == candidate AND workflow_loads == 0 over past 90 days → propose: demote to unproven
    elif current_tier == unproven AND workflow_loads == 0 over past 90 days → propose: surface-for-archive (NOT auto-archive — principal call)
    elif open [QUESTION] entry references <file_path>, unresolved > 30 days, tier unchanged → propose: demote one tier (safety default)

    # Promotion checks (only run if no demotion fired):
    if current_tier == unproven AND workflow_loads >= 1 AND miss_count == 0 AND days_since_creation >= 14:
        → propose: promote to candidate
    if current_tier == candidate AND workflow_loads >= 5 AND miss_count == 0 AND days_since_creation >= 30:
        → propose: promote to proven
    if current_tier == proven AND distinct_workflows >= 3 AND days_since_creation >= 90 AND decision_validations >= 1:
        → propose: promote to canonical
```

**Output to principal:**

```
─── QUALITY TIER PROMOTION SWEEP — Q[#] [YYYY] ───

Files scanned: [N]
Files with no proposed change: [N — these are healthy]
Files with proposed changes: [N total]

PROPOSED PROMOTIONS:
  unproven → candidate (low risk, low review): [N files]
    - [path] · [loads] loads · [days] days old · no MISS
    [...]

  candidate → proven (worth a glance): [N files]
    - [path] · [loads] loads · [days] days old · no MISS
    [...]

  proven → canonical (highest review weight): [N files]
    - [path] · [distinct_workflows] workflows · [days] days · [decision_validations] decision(s) validated
    [...]

PROPOSED DEMOTIONS:
  Any tier → demoted (MISS triggered): [N files]
    - [path] · current [tier] → propose [new_tier] · reason: [MISS reference summary]
    [...]

  Staleness/disuse demotions: [N files]
    - [path] · current [tier] → propose [new_tier] · reason: [last_validated old / no loads]
    [...]

SURFACE-FOR-ARCHIVE:
  Unproven files with no loads in 90+ days: [N]
    - [path] · last loaded [date or "never"]
    [...]
```

**Confirmation flow:** present the full output, then ask:

```
Confirm in batches:
1. Apply all promotions? (yes / review each / skip)
2. Apply all demotions? (yes / review each / skip)
3. Surface-for-archive items — decide per file (archive / keep / re-validate)?
```

The principal may approve all, review each, or skip the entire sweep. Default: review-each for canonical promotions (high stakes), batch-approve for others.

**Apply confirmed changes:**

For each confirmed promotion or demotion:
- Edit the affected file's frontmatter: update `quality:` to the new tier; update `last_validated:` to today.
- Log to `brain/learning/CHANGELOG.md`:

  ```
  ### [YYYY-MM-DD HH:MM] — [CHANGE] · applied
  **Source:** cos-prompt
  **What happened:** Quality tier change from quarterly_review.md Step 4.5 promotion sweep.
  **Target file:** [path]
  **Change:** quality: [old_tier] → [new_tier]. Reason: [promotion criterion met / demotion trigger fired].
  ```

For archive-surfaced files: if archive confirmed, move file to `brain/learning/archive/orphaned_files/[file_name]` with a note explaining the move; log `[REMOVE] · applied`.

**Rules for the sweep:**

- **No silent tier changes.** Every promotion or demotion requires principal confirmation. The sweep proposes; the principal disposes.
- **Apply in order: demotions first, then promotions, then archives.** Demotions are the safety-default action — if a file fails a demotion check, it can't simultaneously qualify for promotion. Order eliminates the ambiguity.
- **`brain/identity/*.md` files don't promote.** They're canonical by convention (representing the principal's own ground truth, not earned claims). They can demote on a 365-day re-validation gap — but that demotion surfaces a question ("re-validate or accept demotion?") rather than auto-applying.
- **Bulk-imported reference files** (e.g., `brain/knowledge/domain/*.md`) are canonical-by-import and follow the 365-day re-validation rule. They don't go through the unproven → candidate → proven path.
- **The sweep is bounded — quarterly only.** Don't run mid-quarter on demand. The criteria are designed for quarter-scale validation, not weekly thrash.

---

### Step 5 — Stale knowledge audit (full sweep)

Load `engine/skills/operating/knowledge_staleness_rubric.md`. The rubric defines half-life thresholds — these are the **authoritative numbers** (sourced from `engine/skills/knowledge/search.md`):

| Tier | Flag if `last_validated` is older than |
|---|---|
| `canonical` | 365 days (canonical has "no decay" technically, but flag as a sanity check for "still canonical?") |
| `proven` | 180 days |
| `candidate` | 90 days |
| `unproven` | 30 days |

Walk `brain/knowledge/**.md`, `brain/identity/*.md`, `engine/skills/**.md`, `engine/workflows/**.md`. For each file with `quality:` and `last_validated:` frontmatter:
- Check tier-specific threshold
- Check whether the quality tier still matches the evidence (a `canonical` file that hasn't been used in any workflow run this quarter is suspicious — verify or downgrade)

Where `weekly_review.md` Step 4.5f surfaces only newly-stale files (delta since last week), this **full sweep** processes the entire backlog. Files that have been stale for multiple weeks accumulate here even if no longer "newly" stale.

For each flagged file, present to the principal with proposed actions per the rubric: **re-validate / update / downgrade / archive**.

Also flag: any knowledge file that was never referenced in a workflow run (per CHANGELOG) this quarter — it may be orphaned and warrant archive.

Apply confirmed actions in batch. Log each action to CHANGELOG with `[CHANGE]` or `[REMOVE]` and a quarterly batch summary entry.

---

### Step 5b — Voice sample refresh check

The voice drift rubric (`voice_rubric.md`) scores against the gold-standard samples in `brain/identity/voice.md`. The principal's voice naturally evolves over a quarter; samples from 3+ months ago may no longer reflect how the principal writes today.

Ask the principal:
- "It's been [N] days since you last refreshed your voice samples. Skim the current samples and tell me — do these still sound like you, or have you evolved past them?"
- If evolved: the principal updates `brain/identity/voice.md` with 2–3 recent drafts (replacing or supplementing the existing samples). The `Last validated` date updates.
- If still accurate: confirm by updating `Last validated` to today.

If voice samples are >180 days old without refresh, surface as `[ATTENTION REQUIRED]`. Drift detection becomes increasingly noisy as samples age beyond the principal's current voice.

---

### Step 6 — People map refresh

Read `brain/knowledge/people.md`. For each relationship:

- Is the interaction log current? (Any interactions in the quarter not logged?)
- Has the relationship status changed? (More important, less active, now an adversary?)
- Is the relationship score / priority still accurate?
- Anyone new who should be added?
- Anyone who's no longer relevant?

Surface proposed updates; apply on confirmation.

---

### Step 7 — Rules review

Read `brain/knowledge/rules.md`. For each rule:

- Still accurate and in force?
- Being followed in practice? (Cross-reference CHANGELOG for evidence)
- Needs revision based on what happened this quarter?

Also ask: did anything happen this quarter that suggests a new standing rule is needed?

Present proposed changes. Apply on confirmation.

---

### Step 8 — Observation Directives cleanup

Read `brain/learning/Observation_Directives.md`. For each active directive:

- **Confirmed**: Graduate to `brain/knowledge/rules.md` if it's proven out
- **Disconfirmed**: Remove or flag for revision
- **Still watching**: Keep, update the observation window
- **Stale**: No data either way — consider dropping or explicitly extending the watch

---

### Step 9 — Priorities reset

Read `brain/knowledge/priorities.md`. This step replaces the current quarter's priorities with next quarter's.

First, assess the quarter:
- Which priorities were actually worked on?
- Which were aspirational but never operationalized?
- Were there major themes in the work that weren't captured as priorities but should have been?

Then, ask the principal to set 3–5 priorities for next quarter. Probe for specificity:
- What does "success" look like for this priority?
- What's the biggest risk to it?
- What would cause you to deprioritize it mid-quarter?

Draft the new `brain/knowledge/priorities.md` and present for review before applying.

---

### Step 10 — Archive and reset

After all steps are confirmed:

- Archive the quarter's closed commitments to the Archive section of `brain/knowledge/commitments.md`
- Update `brain/knowledge/priorities.md` with new quarter priorities
- Apply confirmed rule changes to `brain/knowledge/rules.md`
- Update `brain/knowledge/people.md` with confirmed changes
- Downgrade any knowledge files flagged in Step 5 if principal confirms
- Update any pending decision outcomes in `brain/knowledge/decisions/raw_log.md`

---

### Step 11 — Quarterly summary

Write a brief summary of the quarter and file it to `brain/learning/`:

```
brain/learning/quarter_review_[YYYY-Q#].md
```

Format:
```
─── QUARTER [Q# YYYY] SUMMARY ───

WHAT HAPPENED:
[2–3 sentences — the shape of the quarter]

DECISIONS: [N total — N right, N wrong, N TBD]
COMMITMENTS: [N completed, N carried over, N dropped]
AGENT AUDIT TREND: [PASS / NEEDS ATTENTION / SYSTEMIC ISSUE]

PRIORITIES RESET:
Previous quarter top priorities:
  1. [priority]
  2. [priority]
  3. [priority]

Next quarter priorities:
  1. [priority]
  2. [priority]
  3. [priority]

KEY LEARNINGS:
[2–4 bullets — specific, not generic]
```

---

### Step 12 — Log to CHANGELOG

Append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [REVIEW] · applied
**Source:** cos-prompt
**What happened:** Quarterly review run — Q[#] [YYYY].
**Target file:** brain/knowledge/priorities.md, brain/knowledge/commitments.md, brain/knowledge/decisions/raw_log.md, brain/knowledge/rules.md, brain/knowledge/people.md
**Change:** Priorities reset for Q[#+1]. [N] decisions audited. [N] commitments archived. [N] stale knowledge files flagged ([N] re-validated, [N] updated, [N] downgraded, [N] archived). Voice samples [refreshed / confirmed]. Capture decay baseline [recomputed / unchanged]. Pushback baseline [recomputed / unchanged]. [N] rules updated. Agent audit: [rating].
```

---

## Output format

Each step produces its own structured output. The quarterly summary (Step 11) is the artifact. The principal reviews and confirms changes step by step — this is not a one-shot run.

---

## Rules

- **Requires live principal engagement.** This is not a headless workflow. The priorities reset (Step 9) and stale knowledge decisions (Step 5) require the principal's input. Do not run this while the principal is away and expect to complete it autonomously.
- **Decision audit must be honest.** Wrong calls should be called wrong. If the agent hedges every wrong decision as "too early to tell," the audit is useless.
- **Don't compress.** The quarterly review covers a full 13 weeks. Shortcuts in the stale knowledge audit or commitment review compound — an incomplete quarterly review is worse than no review.
- **Archive, don't delete.** Completed commitments, retired rules, old priorities — all go to Archive sections or archived files, not into the void.
- **The priorities reset is the most important step.** Everything else is closing. Step 9 is the actual quarterly deliverable.

---

## Relationship to other workflows

| Workflow | Relationship |
|---|---|
| `weekly_review.md` | 13 weeks of weeklies feed into this; quarterly is the synthesis. Weekly does newly-stale; quarterly does the full backlog. Weekly tracks the baseline; quarterly resets it. |
| `dreaming.md` | Quarterly reviews Observation Directives that dreaming generates |
| `session_close.md` | Each session close throughout the quarter populates what this audits |
| `engine/skills/operating/agent_review.md` | Loaded in Step 4 — same skill, quarterly lens |
| `engine/skills/operating/knowledge_staleness_rubric.md` | Loaded in Step 5 — authoritative half-life thresholds + full sweep |
| `engine/skills/operating/capture_decay_rubric.md` | Loaded in Step 4 — baseline recomputation against the quarter |
| `engine/skills/operating/pushback_rubric.md` | Loaded in Step 4 — baseline recomputation against the quarter |
| `engine/skills/operating/voice_rubric.md` | Referenced in Step 5b — voice sample refresh check |
