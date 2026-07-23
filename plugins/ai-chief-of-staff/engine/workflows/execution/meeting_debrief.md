---
workflow_type: execution
trigger: "Debrief [meeting name]" / "Log the meeting" / run immediately after a meeting
owner: agent
last_calibrated: 2026-05-26
task_type: capture
estimated_context_cost: low
---

# Meeting Debrief

> **Workflow.** The companion to `meeting_brief.md`. Brief handles prep; debrief handles capture. Runs immediately after a meeting and takes 2–3 minutes. Extracts decisions made, commitments taken, new intel on people, and open questions — and files everything to the right brain locations before the context fades.
>
> Without this workflow, meeting intel only enters the brain if someone remembers to manually run `update_brain.md`. That means it usually doesn't.

---

## Loads skills

- `engine/skills/operating/confidentiality.md` — some meeting content is principal-only or never-leaves
- `engine/skills/stakeholders/mapping.md` — when new relationship intel surfaces, apply mapping thinking

## Loads brain context

- `brain/knowledge/people.md` — Gate C: update attendee profiles + interaction logs
- `brain/knowledge/commitments.md` — append new commitments taken in this meeting
- `brain/knowledge/decisions/raw_log.md` — log any decisions made

## Writes to

- `brain/knowledge/people.md` — interaction log lines + profile updates
- `brain/knowledge/commitments.md` — new commitments
- `brain/knowledge/decisions/raw_log.md` — decisions logged with tag
- `brain/learning/CHANGELOG.md` — run log

---

## Trigger

- **"Debrief [meeting name]"**
- **"Log the [meeting name] meeting"**
- **"What came out of [meeting name]?"** (captures and files, not just recalls)
- Pair with `meeting_brief.md` — run brief before, debrief after

---

## Inputs required

1. **Meeting name** — which meeting this covers
2. **What happened** — free-form notes, transcript, or verbal recap from the principal

If a transcript is available (Granola, Otter, Fathom, etc.), use it. If not, ask the principal to give a 2-minute verbal recap and work from that. Do not wait for perfect notes — a rough debrief filed immediately beats a thorough one filed never.

---

## Steps

### Step 1 — Extract the raw content

From the notes or transcript, identify:

- **Decisions made** — anything that was decided in the meeting (not just discussed)
- **Commitments taken** — anything anyone agreed to do, decide, or follow up on (with owner + timeline if stated)
- **New intel on people** — anything learned about an attendee's priorities, concerns, relationships, or stance
- **Open questions** — things raised but not resolved that need follow-up
- **Context changes** — anything that updates the principal's understanding of a project, relationship, or situation

Present the extraction for review before filing:

```
─── MEETING DEBRIEF — [Meeting name] [Date] ───

DECISIONS:
- [Decision — one line. Tag: [BIG] / [MEDIUM] / [SMALL]]

COMMITMENTS:
- [Who] committed to [what] by [when]. Source: this meeting.

PEOPLE INTEL:
- [Person]: [What you learned]

OPEN QUESTIONS:
- [Question — who needs to answer it?]

CONTEXT CHANGES:
- [What changed in your understanding]
```

---

### Step 2 — Confirm and file

Ask: "Anything to add, change, or flag as sensitive before I file?"

On confirmation:

**Decisions** → append to `brain/knowledge/decisions/raw_log.md`:
```
### [YYYY-MM-DD] [SIZE] — [Decision statement]

**Options considered:** [If discussed in the meeting]
**Key assumption:** [If surfaced]
**What would change this:** [If surfaced]
**Chosen because:** [Reason given in the meeting]
**Outcome:** [Pending]
```

**Commitments** → append to `brain/knowledge/commitments.md` open table:
```
| [Date] | [Commitment] | [Owner] | [Due date or "no date"] | [Meeting name] | open |
```

**People intel** → append interaction log lines to `brain/knowledge/people.md` for each person mentioned. Update profile notes if new intel is material.

**Open questions** → if actionable, add to `brain/knowledge/commitments.md` as an open commitment (owner: me, due: TBD). If not actionable yet, note in the debrief log only.

---

### Step 3 — Flag anything sensitive

Apply `engine/skills/operating/confidentiality.md`. Anything that should not appear in the handoff file (principal-only, never-leaves) — flag it now so `session_close.md` handles it correctly.

---

### Step 4 — Log to CHANGELOG

Append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [ADD] · applied
**Source:** cos-prompt
**What happened:** Meeting debrief filed for: [meeting name].
**Target file:** brain/knowledge/commitments.md, brain/knowledge/decisions/raw_log.md, brain/knowledge/people.md
**Change:** [N] decisions logged. [N] commitments added. [N] people updated. [N] open questions noted.
```

---

## Output format

The extraction summary (Step 1) for review, then confirmation that everything was filed (Step 2). One final line: "Debrief filed. [N] decisions, [N] commitments, [N] people updated."

---

## Rules

- **File immediately, not later.** Context fades fast. A 60% complete debrief filed in 3 minutes is worth more than a 100% complete one filed tomorrow.
- **Don't invent details.** If the notes are ambiguous, use `[VERIFY]` and note the gap. Never fill uncertainty with a plausible reconstruction.
- **Commitments need an owner.** If someone said "we should do X" without naming an owner, flag it as unowned rather than defaulting to the principal.
- **Tag every decision.** Do not log a decision without a [BIG] / [MEDIUM] / [SMALL] tag. If genuinely unsure, tag [MEDIUM] and note the uncertainty.
- **Applies to all meetings** — internal or external, formal or informal. A 15-minute 1:1 where a decision was made needs a debrief as much as a board meeting.

---

## Relationship to other workflows

| Workflow | Relationship |
|---|---|
| `meeting_brief.md` | Prep companion — brief before, debrief after |
| `session_close.md` | Debrief files to brain/knowledge/; session_close writes the handoff. Run debrief first if a meeting happened in the session. |
| `update_brain.md` | For ad-hoc brain updates outside of meetings. Debrief is the structured meeting-specific path. |
