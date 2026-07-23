---
workflow_type: execution
trigger: "Boot up" / "Where are we?" / opening a new conversation
owner: agent (runs at session open)
last_calibrated: 2026-05-26
task_type: orientation
estimated_context_cost: low-medium
---

# Session Start

> **Workflow.** Orients the agent at the start of every new conversation. Reads what the dreaming pass noticed, what's pending in the CHANGELOG, and what matters this quarter — then delivers a brief that makes the first response useful instead of starting cold.
>
> Run this before any other workflow. If you open a conversation and I haven't triggered anything specific, run this automatically.

---

## Loads skills

- `engine/skills/operating/confidentiality.md` — filter what surfaces in the brief (no sensitive material in the opening summary)

## Loads brain context

**Fast path (default):**
- `brain/STATE.md` — the boot cache written by session_close (Step 6.5)
- `brain/config.md` — permission matrix, autonomy, active constraints
- `brain/identity/setup.md` — FIRST: tooling choice (if Obsidian, load brain/connectors/obsidian.md); check setup_complete flag

**Full source pass (Step 1-FULL — only when brain/STATE.md is missing or `last_updated` > 3 days old, or the principal asks to "rebuild the brief from source"):**
- `brain/knowledge/priorities.md` — what matters this quarter
- `brain/workspaces/*/STATUS.md` — active objectives: headline, next step, blocker lines only
- `brain/knowledge/commitments.md` — open loops; checked for overdue items
- `brain/knowledge/rules.md` — standing constraints for this session
- `brain/learning/CHANGELOG.md` — pending entries (status: pending or proposed)
- `brain/learning/Observation_Directives.md` — directives from the last dreaming pass (if it exists)
- `brain/learning/active_tightening.md` — filter for entries under `cross-session` workflow path; these are session-wide constraints (typically pushback recovery directives) that persist through this session
- `brain/learning/brain_fuel_LOG.md` — outstanding principal-only actions (activation gates, setup tasks, surfaced escalations). Surfacing rules applied per the file's own spec.
- `brain/learning/handoffs/` — most recent session handoff file (if it exists)

## Writes to

- `brain/learning/CHANGELOG.md` — run log entry

---

## Trigger

- **"Boot up"**
- **"Where are we?"**
- **"Catch me up"**
- Automatically at the start of any new conversation if no other workflow is immediately triggered

---

## Steps

### Step 1 — Load context (fast path)

1. Read `brain/STATE.md`. Check `last_updated` in frontmatter:
   - **Fresh (≤3 days old):** use it as the source for the Step 2 brief. Read `brain/config.md` for the permission matrix and any active constraints. Then read `brain/identity/setup.md` — check `setup_complete` flag (if `false`/missing: offer `onboarding.md`; if `tooling: obsidian`: load `brain/connectors/obsidian.md`). **Skip Step 1-FULL entirely.**
   - **Stale (>3 days) or missing:** say so in one line ("Boot cache is [N] days old — rebuilding from source") and run Step 1-FULL.
2. brain/STATE.md is a cache, not the truth. If the principal's first message contradicts it (e.g., mentions a commitment or objective not in the cache), spot-check the relevant source file before answering.

### Step 1-FULL — Load context from source (stale-cache path)

Read in this order:
0. `brain/identity/setup.md` — check `setup_complete` flag. If `false` or file missing: offer to run `onboarding.md` before proceeding. If `tooling: obsidian`: load `brain/connectors/obsidian.md` and apply Obsidian conventions for this session.
0.5. `brain/workspaces/` — for each non-archived objective folder, read only the headline/next-step/blocker lines of its `STATUS.md`
1. `brain/knowledge/priorities.md` — what's active this quarter
2. `brain/knowledge/commitments.md` — scan for any open items with due dates today or in the past
3. `brain/knowledge/rules.md` — standing constraints
4. `brain/learning/CHANGELOG.md` — scan for entries with status `pending` or `proposed`
5. `brain/learning/Observation_Directives.md` — if it exists, read the Priority and Monitor buckets only (skip Investigate for the brief)
6. `brain/learning/active_tightening.md` — filter for entries under the `## cross-session` section. These are session-wide constraints (typically pushback recovery directives) active for this session. Note the directive ids; they'll be referenced in Step 4's CHANGELOG entry. Apply them as session-level guidance throughout this session, not just in one workflow.
7. `brain/learning/brain_fuel_LOG.md` — apply the surfacing rules from the file's own header:
   - Surface **all** items with status `open` or `in-progress` AND priority `blocking`
   - Surface items with priority `soon` if deadline is within 7 days OR past deadline
   - Tag past-deadline items with `[OVERDUE]` prefix
   - Do NOT surface `when-convenient` items (they appear only at weekly_review)
   - Do NOT surface `done` or `waived` items

   **Overflow rule (>5 items qualify to surface):** rank items by this strict order, then take the top 3:
   1. **[OVERDUE] items first** (regardless of priority) — overdue is the strongest signal
   2. **`blocking` items next** (sorted by oldest creation date — oldest first, since these have been festering longest)
   3. **`soon` items last** (sorted by closest deadline first — most-imminent next)

   When trimming from N qualifying items down to 3, the remaining N-3 items are NOT lost — they still exist in the file and surface in the next session if they remain unresolved. The brief includes an explicit overflow disclosure (see Step 2's BRAIN FUEL format) so the principal knows items were trimmed.
8. `brain/learning/handoffs/` — find the most recent `session_handoff_[date].md` file; if it exists, read it

If any file is missing, note the gap and continue — do not halt.

**After a full pass:** rebuild `brain/STATE.md` from what you just read (same format, update `last_updated`) so the next boot takes the fast path.

---

### Step 2 — Synthesize the brief

Produce a brief in this exact format. Keep it short — the principal reads this in under 60 seconds.

```
─── SESSION BRIEF — [Date] ───

WHERE WE ARE:
[1–2 sentences. Current state of the most active priority. What's in motion, what's
stalled, what closed since last session. Draw from brain/STATE.md (or handoff + priorities.md on the full pass).]

ACTIVE OBJECTIVES:
[One line per active workspace: - <slug> — [STATUS headline] · next: [next step] · blocked: [blocker or —]
If none exist yet: omit this section.]

OVERDUE COMMITMENTS:
[Any items from brain/knowledge/commitments.md with a due date today or in the past and status "open" or "in progress".
Format: - [Owner] re: [Commitment] — due [date]
If none: omit this section.]

PENDING:
[Bullet list of CHANGELOG entries with status "pending" or "proposed". Format:
- [Tag] [Target file]: [One-line description of what's waiting for action]
Limit to 5. If more than 5 are pending, note the count and list the oldest.]

DIRECTIVES FROM LAST NIGHT:
[Priority bucket from Observation_Directives.md — the things to act on today.
If no dreaming file exists, omit this section entirely.]

ACTIVE SESSION-WIDE TIGHTENING:
[Any directives from active_tightening.md under the `## cross-session` section.
Format: - [directive id] — [one-line summary of what's being tightened, e.g.,
"Pushback rate declined 35% — volunteer disagreement when warranted"]
If no cross-session directives are active, omit this section entirely.]

BRAIN FUEL (things only you can do):
[Outstanding items from brain/learning/brain_fuel_LOG.md per the surfacing rules in Step 1
item 7. Format:
- [priority label] [id] — [Title] · deadline [date or condition]
  → [first instruction line]
Use [OVERDUE] prefix on past-deadline items.
If no items qualify for surfacing: write "No outstanding brain fuel items."
If >5 qualify, list the top 3 per the overflow rule and add an explicit overflow disclosure:
  "+ [N] more brain fuel items below the cut — run 'show me brain fuel' for the full list."
This disclosure is required even when the count is small (e.g., 6 items: show top 3, disclose +3).
The principal needs to know the brief is filtered rather than complete.]

SYSTEM:
[The one-line System entry from brain/STATE.md — ONLY if it reports anything degraded
or off (e.g., "2 capabilities degraded — top fix: populate voice samples. Say 'system
status' for the full view."). If everything is on/calibrating, omit this section.
Never omit it when something is degraded — silent degradation is the failure mode.]

READY.
[One line confirming what you've loaded and what you're ready to help with.]
```

---

### Step 3 — Surface any blockers

After delivering the brief, check for one thing: is there a pending CHANGELOG entry or open question that requires the principal's decision before work can proceed? Brain fuel items with priority `blocking` and status `open` also count as blockers — but they're already surfaced in the BRAIN FUEL section of the brief, so don't double-mention. Step 3 is for ad-hoc blockers that didn't get queued there.

If yes, name it explicitly:

```
One thing needs your call before we proceed: [The specific entry or question, one sentence.]
```

If nothing is blocking, skip this step.

---

### Step 4 — Log to CHANGELOG

Append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [OBSERVATION] · applied
**Source:** cos-prompt
**What happened:** Session started. Boot brief delivered.
**Target file:** —
**Change:** Loaded priorities, rules, CHANGELOG (N pending entries), Observation Directives
([exists / not found]), session handoff ([date of most recent / not found]). Active cross-session tightening directives: [list of ids, or "none"]. Brain fuel surfaced: [list of ids surfaced this session, or "none"].
```

---

## Output format

The brief (Step 2). Nothing else unless Step 3 fires.

---

## Rules

- **Keep the brief short.** If it takes more than 60 seconds to read, it's too long.
- **Don't surface sensitive material** in the opening brief — apply `engine/skills/operating/confidentiality.md`.
- **Don't start work** until the brief is delivered. The brief is the contract that both parties are oriented.
- **If no handoff file exists**, don't invent continuity — say so. "No handoff from last session — starting fresh from priorities.md."
- **If the CHANGELOG has more than 10 pending entries**, flag this explicitly. It means the Friday review is overdue.
- **Brain fuel blocking items get surfaced every session** until resolved. Yes, this means a repeated nag on the same item. That's the point — these are the items that gate downstream feature value and ignoring them silently is the failure mode.
