---
workflow_type: execution
trigger: "Triage my inbox" / "Process my email" / scheduled morning run
owner: agent
last_calibrated: 2026-05-26
task_type: capture + routing
estimated_context_cost: medium
---

# Inbox Triage

> **Workflow.** A structured pass over incoming information — email, calendar invites, messages — that routes items to the right brain locations, surfaces action items, and flags decisions needed. Replaces "staring at your inbox trying to remember what matters" with a systematic first-pass that takes under 5 minutes.

---

## Loads skills

- `engine/skills/operating/confidentiality.md` — email content is often sensitive; apply before filing anything
- `engine/skills/stakeholders/mapping.md` — when a message involves a stakeholder, apply mapping thinking

## Loads brain context

- `brain/config.md` §0 — permission matrix: R1 governs reading; W2/W3 govern any drafts or replies this workflow proposes (drafts shown, never sent without confirmation unless the row says `autonomous`)
- `brain/knowledge/priorities.md` — what matters this quarter (filters noise from signal)
- `brain/knowledge/people.md` — who's who (identifies high-care senders)
- `brain/knowledge/rules.md` — standing rules on response times, meeting defaults
- `brain/knowledge/commitments.md` — check for context on messages related to open commitments

## Reads connectors

- `brain/connectors/email.md` — required. Flags to user if not wired.
- `brain/connectors/calendar.md` — optional. Used for meeting invite triage.

## Writes to

- `brain/knowledge/commitments.md` — new commitments surfaced in email
- `brain/knowledge/people.md` — Gate C: new intel on senders
- `brain/learning/CHANGELOG.md` — run log

---

## Trigger

- **"Triage my inbox"**
- **"Process my email"**
- **"What needs my attention?"**
- Scheduled morning run (pair with `session_start.md`)

---

## Step 0 — Connector check

Before doing anything else, verify connector availability:

```
─── CONNECTOR STATUS ───
Email connector: [Connected / NOT CONNECTED]
Calendar connector: [Connected / NOT CONNECTED]
```

**If email connector is not wired:**
```
⚠️ Inbox triage requires the email connector to be set up in brain/connectors/email.md
and wired via your agent's MCP configuration. Without it, I cannot read your inbox.

To set up: see brain/connectors/email.md for the connector spec, then wire the MCP
tool in your agent configuration.

I can still help you triage manually — paste your inbox items and I'll route them.
Want to proceed manually?
```

Stop and wait for the principal's response. Do not attempt to simulate an inbox or fabricate email content.

**If calendar connector is not wired:** proceed without calendar triage; note this in the output.

---

## Steps (only if email connector is confirmed)

### Step 1 — Scan inbox metadata

Pull email metadata for unread/recent messages (subject, sender, timestamp). Do not read full bodies yet — metadata scan first to identify what's worth reading.

Categorize each item by sender tier:
- **High-care**: sender is in `brain/knowledge/people.md` with a relationship note, or is principal's boss, board member, or named external partner → read body
- **Standard**: known sender, no special flag → read subject + first paragraph
- **Unknown**: not in people.md → metadata only unless subject suggests urgency

---

### Step 2 — Read and classify

For each item worth reading, classify into one bucket:

| Bucket | What it is | Action |
|---|---|---|
| **Act** | Requires the principal to do something | Add to `commitments.md` + surface in brief |
| **Decide** | A decision is being requested | Flag explicitly — who's asking, what's the ask, what's the deadline |
| **Intel** | New information worth preserving | File to relevant knowledge file or note for `session_close.md` |
| **FYI** | Informational, no action needed | Note only; do not file unless high-value |
| **Noise** | Not relevant to priorities or relationships | Mark and move on |

---

### Step 3 — Calendar triage (if connector is wired)

Scan pending meeting invites:

- **Accept?** — does this fit standing rules in `brain/knowledge/rules.md`? Is the sender high-care?
- **Decline?** — does it conflict with focus blocks or standing commitments?
- **More info needed?** — no agenda, unclear purpose, wrong attendees?

Surface recommendations only — do not accept or decline without the principal's confirmation.

---

### Step 4 — Deliver the triage brief

```
─── INBOX TRIAGE — [Date] ───

ACT ([N] items):
- [Sender] re: [Subject] → [What action, by when if stated]

DECIDE ([N] items):
- [Sender] re: [Subject] → [Decision requested] — deadline: [date or "none stated"]

INTEL FILED ([N] items):
- [Brief description of what was filed and where]

CALENDAR ([N] items — if connector wired]:
- [Meeting name]: [Recommend accept / decline / request info] — [one-line reason]

NOISE ([N] items skipped)
```

---

### Step 5 — File commitments and intel

For each **Act** item: append to `brain/knowledge/commitments.md`:
```
| [Date] | [Commitment — what action] | Me | [Due date or "none stated"] | Email from [sender] | open |
```

For each **Intel** item worth preserving: flag for `session_close.md` Gate D filing, or file directly if the knowledge file is clear.

Apply `engine/skills/operating/confidentiality.md` before filing any email content.

---

### Step 6 — Log to CHANGELOG

Append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [OBSERVATION] · applied
**Source:** cos-prompt
**What happened:** Inbox triage run.
**Target file:** brain/knowledge/commitments.md
**Change:** [N] items processed. [N] act items surfaced. [N] decisions flagged.
[N] commitments added. [N] intel items filed.
```

---

## Output format

The triage brief (Step 4). Followed by confirmation of what was filed (Step 5).

---

## Rules

- **Never act on email without confirmation.** Triage surfaces and classifies — the principal decides. Do not send replies, accept invites, or move emails without explicit instruction.
- **Metadata-first.** Reading full bodies is expensive and often unnecessary. Only read full body for high-care senders and Act/Decide candidates.
- **Don't fabricate.** If the email connector returns partial data, work with what's there. Do not infer email content you haven't read.
- **Confidentiality gate is mandatory.** Email content is often sensitive. Apply `engine/skills/operating/confidentiality.md` before filing anything to a brain knowledge file.
- **Surface decisions explicitly.** A decision request buried in a long email is easy to miss. Always pull it out and flag it separately.

---

## Relationship to other workflows

| Workflow | Relationship |
|---|---|
| `session_start.md` | Triage often runs immediately after session_start — start with the brief, then triage |
| `meeting_debrief.md` | Meeting invites triaged here; meeting content debriefed there |
| `session_close.md` | Intel items flagged in triage get filed in session_close Gate D |
