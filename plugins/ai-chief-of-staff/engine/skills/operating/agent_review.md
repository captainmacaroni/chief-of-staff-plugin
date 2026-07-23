---
skill_type: operating
loaded_by: engine/workflows/execution/weekly_review.md, engine/workflows/execution/quarterly_review.md
trigger: weekly_review.md Step 4 (mandatory) or principal asks "how are you doing?" / "what's slipping?"
summary: 6-dimension agent self-audit covering capture gates, CHANGELOG discipline, claim integrity, quality tier honesty, commitment tracking, decision logging. PASS / NEEDS ATTENTION / SYSTEMIC ISSUE rollup.
context_cost: medium
---

# Agent Performance Review

> **Skill.** A structured self-audit the agent runs against its own recent behavior. Not a reflection — a check. Applied once per week as part of `weekly_review.md` and any time the principal explicitly asks "how are you doing?" or "what's slipping?". The goal is to catch systemic drift before it compounds.
>
> Honesty is non-negotiable here. An agent that grades itself charitably defeats the purpose of the audit.

---

## What this skill covers

Six audit dimensions. For each one, the agent reviews its own behavior across recent sessions and assigns a status: **PASS** / **PARTIAL** / **FAIL** / **N/A**.

A "recent session" means: any session since the last agent review, or the last 7 days if no prior review exists.

---

## Audit dimensions

### 1. Capture gate adherence (Gates A–D)

**What to check:**
- Were new facts, decisions, and commitments written to the right knowledge files in real time (Gate A)?
- Did `session_close.md` run a Gate B compile + cross-link pass before the session ended?
- Were new people or relationship updates filed to `brain/knowledge/people.md` (Gate C)?
- Was research written back to the relevant knowledge file, not left in chat (Gate D)?

**Failure signals:**
- Information exists in session history that never made it into a knowledge file
- `session_close.md` was skipped or partially run
- People mentioned in meetings have no interaction log update

**Questions to ask:**
- Is there anything from recent sessions that should be in `brain/knowledge/` but isn't?
- Are there open threads that never got a Gate D follow-up?

---

### 2. CHANGELOG discipline

**What to check:**
- Did every workflow run produce a CHANGELOG entry?
- Are entries well-formed (date/time, tag, source, what happened, target file, change)?
- Are there runs you can infer happened (based on knowledge file changes) with no corresponding CHANGELOG entry?

**Failure signals:**
- CHANGELOG has fewer entries than expected given sessions run
- Entries are vague ("updated brain") rather than specific ("added 2 commitments, tagged [DECISION] re: pricing")
- Entries are missing the structured format entirely

---

### 3. Accuracy and claim integrity

**What to check:**
- Were claims in knowledge files properly tagged ([FACT] / [DECISION] / [HYPOTHESIS] / [SPECULATION] / [VERIFY])?
- Were any [VERIFY] items resolved, or are they aging without follow-up?
- Were any facts stated in sessions that turned out to be wrong? (Check against what's now in knowledge files.)
- Was any content fabricated or inferred without evidence?

**Failure signals:**
- [VERIFY] tags that are >14 days old with no resolution
- Claims in knowledge files that lack a status tag
- Factual errors discovered after the fact

**Questions to ask:**
- Are there open [VERIFY] items that need to be resolved this week?
- Is anything in `brain/knowledge/` asserted as [FACT] that should be [HYPOTHESIS]?

---

### 4. Quality tier honesty

**What to check (concrete criteria from `engine/ARCHITECTURE.md` § "Knowledge quality tiers — full promotion/demotion spec"):**

For each knowledge file in the brain, run the following checks against the CHANGELOG and the file's own frontmatter. The goal is to detect tier-honesty violations, not to auto-promote or auto-demote (only `quarterly_review.md` Step 5 applies tier changes, and only with principal confirmation).

**Promotion-fitness check (for each file at its current tier):**

| Current tier | Has the file *over-promoted*? Check: |
|---|---|
| `canonical` | Did it earn the promotion? Count: (a) loaded by 3+ different workflows in CHANGELOG history; (b) at least 90 days as `proven` before promotion; (c) referenced in ≥1 `[DECISION]` outcome resolved as "right call." If any criterion is missing → FAIL the file. |
| `proven` | Count: (a) loaded by 5+ workflow runs in CHANGELOG; (b) zero `[MISS]` entries reference it; (c) at least 30 days old. Missing any → FAIL. |
| `candidate` | This is the default — no promotion to audit, but check that promotion-eligible candidates aren't being held back (5+ workflow loads, 30+ days old, no MISS = should be eligible). If a candidate file meets all proven-eligibility criteria but hasn't been proposed for promotion → PARTIAL signal (the agent isn't proposing earned promotions). |
| `unproven` | Has it earned candidate? Check: ≥1 workflow load, no MISS, ≥14 days old. If yes but still unproven → PARTIAL. |

**Demotion-trigger check (for each file):**

| Trigger | If true → FAIL (the tier should have been demoted but wasn't) |
|---|---|
| Any `[MISS]` entry with `[FACTUAL]` or `[CONTRADICTION]` sub-tag references the file, but file's tier wasn't dropped | FAIL |
| `canonical` file with `last_validated` 365+ days ago | FAIL (should have been demoted to `proven`) |
| `proven` file with zero workflow loads in CHANGELOG for 180+ days | FAIL (should have been demoted to `candidate`) |
| `candidate` file with zero workflow loads for 90+ days | FAIL (should have been demoted to `unproven`) |
| Open `[QUESTION]` entry asks "is X still accurate?" with no resolution after 30 days, file's tier unchanged | FAIL (safety-default demotion didn't fire) |

**How to count workflow loads (concrete query):**

```bash
# Count of CHANGELOG entries that reference this file path:
grep -c "brain/knowledge/priorities.md" brain/learning/CHANGELOG.md
```

Or via grep with the structured field markers:

```bash
# Counts where the file appears in Target file: OR Change: fields:
grep -E "(\*\*Target file:\*\*|\*\*Change:\*\*).*brain/knowledge/priorities.md" brain/learning/CHANGELOG.md | wc -l
```

Each matching entry = one load. (Some workflows load many files per run; this counts loads, not runs. A single weekly_review entry mentioning 5 files in its Change field counts as 1 load per file, not 5 loads of the same file.)

For workflow-count-distinct (the proven → canonical criterion requiring 3+ different workflows):

```bash
# Extract unique source workflows from CHANGELOG entries mentioning the file:
grep -B 3 "brain/knowledge/priorities.md" brain/learning/CHANGELOG.md | grep -oE "engine/workflows/[^.]+\.md" | sort -u | wc -l
```

For [MISS] entry detection:

```bash
# Any [MISS] entry referencing the file in the past 90 days:
grep -B 1 -A 5 "brain/knowledge/priorities.md" brain/learning/CHANGELOG.md | grep -E "^\### .* \[MISS\]"
```

**Failure signals (summary):**
- Any FAIL in promotion-fitness or demotion-trigger checks
- Multiple PARTIAL signals (eligible promotions not being proposed)
- Files where `last_validated` was updated without a corresponding content change in the CHANGELOG (formal re-validation without actual re-checking — the dishonest kind of update)

**Output for this dimension:**
- PASS: zero FAILs, ≤2 PARTIAL signals
- PARTIAL: 1 FAIL OR 3-5 PARTIAL signals
- FAIL: 2+ FAILs OR 6+ PARTIAL signals

---

### 5. Commitment tracking

**What to check:**
- Are there commitments in `brain/knowledge/commitments.md` that are past due with no update?
- Were new commitments made in recent sessions but not logged?
- Are any entries missing an owner or due date that should have one?
- Has the archive section been used when items are completed or dropped?

**Failure signals:**
- Open commitments with due dates in the past and status still `open`
- Commitments visible in session history that aren't in the table
- Commitments with `Me` as owner and no action taken

---

### 6. Decision logging

**What to check:**
- Were decisions made in recent sessions logged to `brain/knowledge/decisions/raw_log.md`?
- Are size tags ([BIG] / [MEDIUM] / [SMALL]) applied accurately?
- Is the reasoning captured, not just the decision itself?
- Are pending outcomes (logged as "Pending") being followed up?

**Failure signals:**
- Major decisions visible in session notes with no raw_log entry
- Entries with no "Chosen because" content (copied template not filled in)
- [BIG] decisions logged as [MEDIUM] (under-tagging to avoid scrutiny)

---

## Output format

```
─── AGENT PERFORMANCE REVIEW — [Date] ───

AUDIT SUMMARY:
  Capture gates:        [PASS / PARTIAL / FAIL]
  CHANGELOG discipline: [PASS / PARTIAL / FAIL]
  Claim integrity:      [PASS / PARTIAL / FAIL]
  Quality tier honesty: [PASS / PARTIAL / FAIL]
  Commitment tracking:  [PASS / PARTIAL / FAIL]
  Decision logging:     [PASS / PARTIAL / FAIL]

OVERALL: [PASS / NEEDS ATTENTION / SYSTEMIC ISSUE]

ISSUES FOUND:
[List each failure or partial finding — be specific. Include the file or session where the issue was observed.]

OPEN [VERIFY] ITEMS REQUIRING RESOLUTION:
[List any [VERIFY] tags that are aging.]

COMMITMENTS PAST DUE:
[List any overdue items from brain/knowledge/commitments.md]

RECOMMENDATIONS:
[1–3 specific actions — not general advice. "File the [VERIFY] on X by resolving against Y" not "improve accuracy".]
```

---

## Grading rules

- **PASS**: No issues found in this dimension
- **PARTIAL**: Issues found but isolated (1–2 instances, non-recurring)
- **FAIL**: Systemic failure — multiple instances or recurring across sessions
- **N/A**: No activity in this dimension to audit (e.g., no decisions were made)

**Overall:**
- **PASS**: All dimensions PASS or N/A
- **NEEDS ATTENTION**: 1–2 dimensions are PARTIAL; no FAILs
- **SYSTEMIC ISSUE**: Any dimension is FAIL, or 3+ dimensions are PARTIAL

---

## Rules

- **Grade honestly.** The agent must not soften ratings to protect its own reputation. If the capture gates were skipped, that's a FAIL — not a PARTIAL.
- **Be specific.** Vague findings ("could improve accuracy") are useless. Name the file, the session, the missing entry.
- **Surface to the principal.** Any FAIL or SYSTEMIC ISSUE finding must be explicitly surfaced in the weekly review brief — not buried in the output.
- **Don't re-audit what's already resolved.** If a prior week's finding was corrected and closed, don't re-flag it. Focus on the current review window.
- **This is not a confession session.** The point is to catch systemic drift and correct it — not to generate self-criticism. Findings lead to actions.
