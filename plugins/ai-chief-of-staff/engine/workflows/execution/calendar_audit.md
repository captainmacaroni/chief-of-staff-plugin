# Calendar Audit

> **Workflow.** Reviews the next 14 days on my calendar. Flags meetings to push, convert, delegate, or keep. Recommends focus blocks. Ends with a one-paragraph summary.

---

## Loads skills

- `engine/skills/calendar/triage_principles.md` — which meetings to protect, decline, batch, delegate
- `engine/skills/meetings/hygiene_rubric.md` — what makes a meeting earn its slot
- `engine/skills/decisions/quality_checklist.md` — when a flagged meeting is actually a decision in disguise

## Loads brain context

- `brain/config.md` §0 — permission matrix: R1 governs reading the calendar; W4 governs any event changes this audit proposes (flag-and-propose unless the row says `autonomous`)
- `brain/knowledge/priorities.md` — align audit with what matters this quarter
- `brain/knowledge/rules.md` — focus blocks, no-meeting days, working hours
- `brain/knowledge/sensitivities.md` — high-care people, loaded topics
- `brain/knowledge/people.md` — context on attendees

## Reads connector

- `brain/connectors/calendar.md` (calendar — read-only)

---

## Trigger

When I say **"Run my calendar audit"**, **"Audit my calendar"**, or similar, run this workflow.

---

## Steps

1. **Look at the next 14 days** on my calendar (using the calendar connector — see `brain/connectors/calendar.md`).

2. **Flag the following:**
   - Meetings with no agenda or unclear purpose
   - Recurring meetings I've attended 3+ times where my role has shifted (am I still the right person here?)
   - Back-to-back-to-back stretches with no buffer (3+ meetings in a row without a 15-min gap)
   - Days with zero focus block (90+ min unscheduled)
   - Meetings with people I haven't spoken to in 60+ days (relationship maintenance)
   - Anything scheduled during my stated focus blocks (see `brain/knowledge/rules.md`)
   - Anything on a no-meeting day (see `brain/knowledge/rules.md`)

3. **For each flag, recommend ONE of:**
   - **PUSH** — move to a less crowded week. Name the new candidate slot.
   - **CONVERT** — turn into a 15-min async update / email / Loom. Name the new format.
   - **DELEGATE** — someone else on my team should own this. Name who.
   - **KEEP** — leave it. Explain in 1 line why it earned its slot.

4. **End with a 1-paragraph summary** in this shape:
   > "Your next two weeks look like X. The biggest leverage move is Y. If you do nothing else, do Z."

---

## Output format

```
CALENDAR AUDIT — [date range]

═══ FLAGS ═══

PUSH · [meeting name] [date], [duration]
  · [Reason] [Suggested new slot]

CONVERT · [meeting name] [date]
  · [Reason] [Suggested new format]

DELEGATE · [meeting name] [date]
  · [Reason] [Suggested owner]

KEEP · [meeting name] [date]
  · [Why it earned its slot]

═══ STRUCTURAL ═══

· [Pattern observation — e.g., focus-block gaps, buffer gaps]
· [Pattern observation]

═══ SUMMARY ═══

[Your next two weeks look like X. The biggest leverage move is Y. If you do nothing else, do Z.]
```

---

---

## Log to CHANGELOG

After delivering the output, append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [OBSERVATION] · applied
**Source:** cos-prompt
**What happened:** Calendar Audit run complete.
**Target file:** —
**Change:** Audit delivered. [N] meetings flagged for push/convert/delegate. Biggest leverage move: [one line].
```

## Rules

- **Be direct.** No hedging. If a meeting should go, say so.
- **Never push without naming what it's getting in the way of.** Don't suggest pushing for the sake of pushing.
- **High-care flag:** if a meeting involves my boss, my board, or a named external partner in `brain/knowledge/people.md`, mark it `HIGH-CARE — confirm with me` before recommending any change.
- **Honor my standing rules.** Read `brain/knowledge/rules.md` first. Don't suggest moving anything into a focus block.
- **Honor my sensitivities.** Read `brain/knowledge/sensitivities.md` first. Don't suggest anything that would create a politically sensitive conversation without flagging it.
- **Honor my OOO.** If I'm traveling during the audit window, factor that in.

---

## Cadence

I run this weekly — typically Sunday evening or Monday morning. The audit covers the next 14 days, so I see both this week and next.
