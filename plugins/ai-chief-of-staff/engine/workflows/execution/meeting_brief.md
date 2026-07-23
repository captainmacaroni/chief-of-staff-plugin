# Meeting Brief

> **Workflow.** One-page brief on a specific upcoming meeting. Attendees, history, suggested questions, risks.

---

## Loads skills

- `engine/skills/stakeholders/mapping.md` — who's RACI on what's being decided in this meeting
- `engine/skills/meetings/hygiene_rubric.md` — does this meeting have what it needs (agenda, owner, decision)?
- `engine/skills/operating/confidentiality.md` — what's sharable in the brief
- `engine/skills/communication/executive_voice.md` — phrase priority questions in my voice

## Loads brain context

- `brain/knowledge/people.md` — attendee context
- `brain/knowledge/sensitivities.md` — anything loaded about the topic or the people

## Reads connectors

- `brain/connectors/calendar.md` — meeting metadata
- `brain/connectors/email.md` — recent exchanges with attendees
- `brain/connectors/docs.md` — documents shared in the invite

---

## Trigger

When I say **"Brief me on the [meeting name] meeting"**, **"Prep me for [time/date] meeting"**, or similar, run this workflow.

---

## Steps

1. **Find the meeting** on my calendar.

2. **Identify the attendees.** For each:
   - Pull notes from `brain/knowledge/people.md` if they're listed
   - If they're external, pull from email history (using the email connector) — last few exchanges, key context
   - If they're brand new and you don't have info, say so explicitly — don't fabricate

3. **Reconstruct the history.** What's the thread of conversation leading to this meeting?
   - Previous meetings on this topic (calendar lookback)
   - Email threads (use the email connector — search by attendee + topic keywords)
   - Documents shared in the invite
   - My own notes from the last conversation (if available)

4. **Identify the meeting's purpose.** What decision is being made? What outcome would make this meeting a success?

5. **Draft 3–4 priority questions I should ask.** Use my voice (see `brain/identity/voice.md`).

6. **Flag risks:**
   - Anything in `brain/knowledge/sensitivities.md` relevant to this meeting
   - Anyone whose interests are misaligned with the stated purpose
   - Anything I committed to in a prior meeting that I haven't done yet

---

## Output format

```
MEETING BRIEF — [Meeting name]
[Date], [Time] · [Duration] · [Location/platform]

═══ TL;DR ═══

[1 paragraph: what this meeting is for, who's in the room, what good looks like.]

═══ ATTENDEES ═══

[Name] — [Role] · [1-2 line context]
[Name] — [Role] · [1-2 line context]

═══ HISTORY ═══

· [Previous touchpoint date] — [What happened / what was decided]
· [Previous touchpoint date] — [What happened]
· [Key documents already in play]

═══ PURPOSE ═══

[1-2 sentences: what decision needs to be made, what good looks like.]

═══ PRIORITY QUESTIONS ═══

1. "[Question — in your voice]"
2. "[Question — in your voice]"
3. "[Question — in your voice]"

═══ RISKS / SENSITIVITIES ═══

· [Risk or sensitivity to be aware of]
· [Risk or sensitivity to be aware of]

═══ RECOMMENDED NEXT STEP ═══

[If the meeting goes well, what's the close? 1-2 sentences.]
```

---

---

## Log to CHANGELOG

After delivering the output, append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [OBSERVATION] · applied
**Source:** cos-prompt
**What happened:** Meeting Brief run complete.
**Target file:** —
**Change:** One-page brief delivered for [meeting name]. Decision required, attendee prep, and suggested framing included.
```

## Rules

- **One page.** If the brief is longer than what I can read in 4 minutes, it's too long.
- **Don't fabricate.** If you don't know something, say "no recent context available" — don't fill the gap.
- **High-care attendees** (boss, board, named external partners): mark them. Be specific about sensitivities.
- **Use my voice for the questions.** They should sound like I'd actually say them.

---

## Cadence

Run before any meeting I'm uncertain about — typically external, high-stakes, or first-time meetings. Not every meeting needs a brief.

---

## Relationship to other workflows

| Workflow | Relationship |
|---|---|
| `meeting_debrief.md` | Companion — run brief before, debrief immediately after. Brief is prep; debrief is capture. |
| `inbox_triage.md` | Meeting invites triaged in inbox; meeting content debriefed here |
