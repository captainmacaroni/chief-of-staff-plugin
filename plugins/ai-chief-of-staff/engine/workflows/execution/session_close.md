---
workflow_type: execution
trigger: "Wrap up" / "Close session" / "End of session" / before closing the conversation
owner: agent (runs at session close)
last_calibrated: 2026-05-26
task_type: capture + handoff
estimated_context_cost: medium
---

# Session Close

> **Workflow.** Closes out a conversation properly. Fires Gates B–D against everything that happened in the session, drafts CHANGELOG entries for anything worth logging, and writes a handoff file that `dreaming.md` reads overnight. The difference between a session that compounds and one that resets.
>
> Run before closing any conversation where substantive work happened. If no work happened (pure chat, quick lookup), skip it — the CHANGELOG would just have noise.

---

## Loads skills

- `engine/skills/operating/confidentiality.md` — determines what goes in the handoff file vs. stays principal-only
- `engine/skills/operating/pushback_rubric.md` — pushback definition + cross-model counting protocol (Step 5.5)

## Loads brain context

- All files touched during this session (already in context)
- `brain/knowledge/people.md` — Gate C: update interaction logs
- `brain/knowledge/commitments.md` — checked for new commitments to log
- `brain/identity/relationship_with_claude.md` — doctrinal reference for what pushback the principal wants (Step 5.5)
- `brain/learning/CHANGELOG.md` — append new entries

## Writes to

- `brain/knowledge/people.md` — Gate C updates (interaction log lines)
- `brain/knowledge/commitments.md` — new commitments surfaced in the session
- `brain/workspaces/<slug>/STATUS.md` — updated for every objective touched this session (Step 4.5)
- Any other brain files that Gate B identifies as needing cross-updates
- `brain/learning/pushback_log.md` — pushback count + excerpts + missed opportunities for this session
- `brain/learning/CHANGELOG.md` — session entries
- `brain/learning/handoffs/session_handoff_[YYYY-MM-DD].md` — the handoff file dreaming reads
- `brain/STATE.md` — the boot cache rebuilt for the next session (Step 6.5)

---

## Trigger

- **"Wrap up"**
- **"Close session"**
- **"End of session"**
- **"Write the handoff"**
- Any time the principal signals they're done for the day

---

## Steps

### Step 1 — Gate B: compile and cross-link

Review everything produced or discussed in this session. For each substantive output or decision:

1. Does it change a status or overview file in `brain/knowledge/`? If yes, draft the update.
2. Is it a durable reference worth cross-linking? If yes, identify which file it belongs in.
3. Does it mention a person, project, or initiative that has its own file? If yes, add a link or reference.
4. Does it create or resolve a commitment? If yes, note it for the handoff.

List the updates identified. Do not apply them yet — show the list first.

---

### Step 2 — Gate C: person updates

For every person mentioned in this session by name:

1. Find their entry in `brain/knowledge/people.md`.
2. Append one interaction log line: `[Date] — [One-line: what happened, what was decided, what you learned about them]`
3. If new intel surfaced (role change, new relationship, changed stance), update their profile section.

If someone mentioned doesn't have an entry yet, create one.

Apply these updates directly — they're low-risk and time-sensitive.

---

### Step 2b — Commitments sweep

Before moving on: did any commitments arise in this session? (Explicit: "I'll do X by Y." Implicit: "we should follow up on Z.")

For each new commitment: append to `brain/knowledge/commitments.md`:
```
| [Date] | [Commitment] | [Owner — Me / [Name]] | [Due date or "no date"] | Session [YYYY-MM-DD] | open |
```

---

### Step 3 — Gate D: file back research

For any synthesized answer produced during the session that took more than one lookup (research, competitive intel, domain briefing, analysis):

1. Identify the right knowledge folder.
2. Draft a note in the brain's format (with claim status tags: `[FACT]`, `[DECISION]`, `[HYPOTHESIS]`, `[SPECULATION]`).
3. Assign it a quality tier (`quality: candidate` for new notes).

Ask for confirmation before filing anything non-obvious.

---

### Step 4 — Apply Gate B updates

Present the Gate B update list from Step 1:

```
PROPOSED CROSS-UPDATES

[File]: [Change — one line]
[File]: [Change — one line]
[...]

Apply all? (yes / review each / skip)
```

On confirmation, apply each update using Edit (not Write — preserve existing content).

---

### Step 4.5 — Workspace status updates

For every objective in `brain/workspaces/` that this session touched (worked on, decided about, or produced artifacts for):

1. Update its `STATUS.md`: current state headline, next steps, blockers, last-touched date.
2. If a decision was made on it, confirm it's in that workspace's `CHANGELOG.md` (Gate A should have filed it already — this is the backstop).
3. If research was filed for it, confirm a one-line entry exists in its `influences/DIGEST.md`.

If a workspace looks *finished* (all next steps done, no blockers), ask: "Looks like <slug> is done — archive it?" On yes, move the folder to `brain/workspaces/archive/`.

---

### Step 5 — Draft CHANGELOG entries

For each change made in Steps 1–4, draft a CHANGELOG entry:

```
### [YYYY-MM-DD HH:MM] — [TAG] · applied
**Source:** cos-prompt
**What happened:** [Natural-language description of what the session produced]
**Target file:** [Path]
**Change:** [What was applied]
```

For anything worth flagging but not yet actioned, use `pending` status and the `[OBSERVATION]` tag.

Append all entries to `brain/learning/CHANGELOG.md` in one write.

---

### Step 5.5 — Pushback self-audit + log entry

Per `engine/skills/operating/pushback_rubric.md`, count pushback events in this session and write a structured entry to `brain/learning/pushback_log.md`. This step is mandatory on every session_close — even for sessions that produced zero pushback (zero is a meaningful data point).

**Cross-model directive (concrete invocation).** Self-counting drifts with what it's supposed to measure. The counter model must differ from the session model. Here is the exact protocol:

1. **Identify the session model.** The model running this session_close is the same model that ran the session — capture its identifier (e.g., `claude-opus-4-x`).

2. **Choose the cross-model counter.** If session model is Opus → counter is Sonnet. If session model is Sonnet → counter is Opus. If the runtime environment does not expose model selection or only one model is available, do NOT proceed with same-model counting. Skip to step 6 (unverified path).

3. **Spawn the counter via the Agent tool.** Use the Agent tool with:
   - `subagent_type`: general-purpose (or whichever subagent type is available)
   - `model`: the cross-model counter (Sonnet or Opus, opposite of session)
   - `description`: "Pushback count for session [session_id]"
   - `prompt`: A self-contained brief containing — (a) the full session transcript or, if unavailable, the agent's contributions verbatim; (b) the pushback definition from `engine/skills/operating/pushback_rubric.md` criteria #1–5 inline; (c) `brain/identity/relationship_with_claude.md` contents inline as the doctrinal reference; (d) the exact output schema below. The brief must be self-contained — the subagent has no other context.

4. **Expected output schema from the counter** (request explicitly):
   ```
   PUSHBACK_COUNT: [integer]
   EXCERPTS:
   > [verbatim quote 1 from the agent]
   > [verbatim quote 2]
   > [verbatim quote 3]
   MISSED_OPPORTUNITIES: [integer]
   MISSED_OPP_DESCRIPTIONS:
   - [1-line description: principal said X, agent should have pushed back because Y]
   - [...]
   NOTES: [optional context, e.g., "principal explicitly asked for devil's advocate framing"]
   ```

5. **Parse the counter's output and append to `brain/learning/pushback_log.md`** using the format documented there, with `Counter model: [the cross-model identifier]` and `Session model: [the session model identifier]`.

6. **Unverified path (cross-model unavailable).** If step 2 determined cross-model is not possible: do NOT self-count. Write a stub entry to `pushback_log.md` with `Counter model: unknown · count_unverified` and `Pushback count: not_counted`. Surface to the principal: "Pushback count for this session is unverified — cross-model judge unavailable. Want me to re-run the count manually, or skip this session's data?" The weekly_review Step 4.5d filters out unverified entries from the trend computation.

If the session was trivial (per Step 6's "Light session" rule), still run this step — but the cross-model judge may return count 0 quickly. A 0 is a real data point, not a skip.

---

### Step 6 — Write the session handoff

Write `brain/learning/handoffs/session_handoff_[YYYY-MM-DD].md`:

```
# Session Handoff — [YYYY-MM-DD]

## What happened this session
[2–4 sentences. What was worked on, what was decided, what was produced. Be specific
— "drafted the Q3 board narrative" not "worked on content."]

## Open threads
[Bullet list of things started but not finished, or decisions deferred.
Each item: what it is + what's needed to close it.]

## Commitments made
[Any explicit commitments from this session — to do something, to decide something,
to follow up with someone. Each: what + who + when, if known.]

## Context for dreaming
[2–3 things from this session that the overnight pass should look at across the
broader brain — patterns to check, hypotheses to stress-test, cross-links to verify.]

## Brain files touched
[List of files read, updated, or created this session — so dreaming knows what's fresh.]
```

Apply `engine/skills/operating/confidentiality.md` before writing — anything marked principal-only stays out of the handoff file.

---

### Step 6.5 — Rebuild brain/STATE.md (the boot cache)

Rewrite `brain/STATE.md` from what you now know (this is a full rewrite, not an append — the cache holds only current state):

- `last_updated:` → now
- **Active objectives** — one line per non-archived workspace: slug, STATUS headline, next step, blocker
- **Overdue commitments** — open items in `brain/knowledge/commitments.md` due today or past
- **Pending changelog** — entries with status pending/proposed (max 5, oldest first)
- **Active directives** — Observation_Directives Priority bucket + cross-session active_tightening ids
- **Brain fuel** — top 3 per the surfacing rules in `brain/learning/brain_fuel_LOG.md`
- **System** — refresh the one-line status cheaply (config flags + last-run dates only, per `system_status.md` Step 1; no full dashboard). If anything moved to degraded/off since last close, say so out loud before finishing
- **Last session** — 2–3 lines from the handoff you just wrote

Keep it under 300 words. Apply `engine/skills/operating/confidentiality.md` — the cache is read at every boot and must be safe to surface verbatim. **This step is mandatory:** a session that closes without rebuilding brain/STATE.md forces the next session onto the slow full-source path.

---

### Step 7 — Log to CHANGELOG

Append the session close entry to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [OBSERVATION] · applied
**Source:** cos-prompt
**What happened:** Session closed. Handoff written. Pushback self-audit complete.
**Target file:** brain/learning/handoffs/session_handoff_[YYYY-MM-DD].md, brain/learning/pushback_log.md
**Change:** Gates B–D applied. [N] brain files updated. [N] CHANGELOG entries added. Pushback count: [N], missed opportunities: [M], counter model: [model or "unknown · count_unverified"]. Handoff written for dreaming pass.
```

---

## Output format

- Gate B/C/D updates applied to brain files
- Workspace STATUS.md files updated for objectives touched
- CHANGELOG entries appended
- `brain/learning/handoffs/session_handoff_[YYYY-MM-DD].md` written
- `brain/STATE.md` rebuilt (boot cache for next session)

Confirm to the principal: "Session closed. Handoff written for tonight's dreaming pass. [N] brain files updated."

---

## Rules

- **Never close silently.** The handoff file is the contract between sessions. If it doesn't exist, the next session starts cold and dreaming has nothing to read.
- **Apply claim status tags** (`[FACT]`, `[DECISION]`, `[HYPOTHESIS]`, `[SPECULATION]`) to everything filed in Gate D. Untagged claims default to speculation.
- **Quality tier on all new notes:** `quality: candidate` unless the principal explicitly validates it as higher.
- **Confidentiality gate on the handoff.** The handoff file may be read by automated processes — apply `engine/skills/operating/confidentiality.md` before writing it.
- **Don't batch more than 5 Gate B updates without pausing for confirmation.** Large batches need the principal's eyes.
- **Pushback self-audit is mandatory.** Step 5.5 runs on every session close, even trivial sessions. Zero pushback in a session is a meaningful data point. Skip is not an option.
- **Cross-model counting for pushback is mandatory.** Self-counting is the failure mode this measurement exists to catch. Unverified counts are flagged, not normalized.
- **If the session was trivial** (quick lookup, single-question answer, no decisions), say so but still run Step 5.5 with a minimal entry, then skip to Step 7: "Light session — nothing to file. Pushback count: 0. Logging run."

---

## Relationship to other workflows

| Workflow | Relationship |
|---|---|
| `session_start.md` | Reads what this workflow writes — the handoff file and CHANGELOG pending entries |
| `dreaming.md` | Reads `brain/learning/handoffs/session_handoff_[date].md` in Phase 1 (ingest) |
| `update_brain.md` | Handles mid-session captures; session_close handles end-of-session batch |
| `brain/learning/scheduled_review.md` | Friday review processes CHANGELOG entries this workflow generates |
