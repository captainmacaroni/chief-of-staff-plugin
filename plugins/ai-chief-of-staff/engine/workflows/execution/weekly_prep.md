# Weekly Prep

> **Workflow.** Sunday-night / Monday-morning brief on the week ahead. What's on, who you're meeting, what to read first.

---

## Loads skills

- `engine/skills/calendar/triage_principles.md` — what's worth my time this week
- `engine/skills/stakeholders/mapping.md` — who needs prep before each meeting
- `engine/skills/communication/executive_voice.md` — draft the brief in my voice
- `engine/skills/decisions/quality_checklist.md` — flag this week's reversible vs. irreversible calls
- `engine/skills/operating/confidentiality.md` — what to surface vs. what stays private

## Loads brain context

- `brain/knowledge/priorities.md`
- `brain/knowledge/rules.md`
- `brain/knowledge/people.md`

## Reads connectors

- `brain/connectors/calendar.md` — the week's calendar
- `brain/connectors/email.md` — recent threads, things I owe a reply on
- `brain/connectors/docs.md` — documents shared in calendar invites

---

## Trigger

When I say **"Prep my week"**, **"What's on this week?"**, or similar, run this workflow.

---

## Steps

1. **Pull this week's calendar** (Monday → Sunday) using the calendar connector.

2. **For each meeting, surface:**
   - Time + duration
   - Who's attending (and a 1-line note on key attendees from `brain/knowledge/people.md`)
   - Stated agenda (if any)
   - History: when did we last meet about this; what did we decide
   - Any unresolved item from the last conversation

3. **Build a "what to read first" list:**
   - Documents shared in calendar invites for the week's meetings
   - Threads in email/Slack that the week's meetings will pick up
   - Anything I committed to "look at" in the last week's meetings

4. **Identify the make-or-break moment.** What's the one meeting or decision this week where you'd most want me prepared? Name it explicitly.

5. **Flag risks:**
   - Calendar conflicts
   - Anything scheduled that violates `brain/knowledge/rules.md`
   - Anyone you owe a follow-up to who's on this week's calendar
   - Anyone in `brain/knowledge/sensitivities.md` you're meeting with

---

## Output format

```
WEEK OF [date]

═══ MAKE-OR-BREAK ═══

[The one meeting / decision that matters most this week. 1 paragraph.]

═══ MONDAY ═══

[Time] · [Meeting name] · [Attendees]
  · Context: [1-2 lines]
  · Read first: [Doc / thread]
  · Risk / note: [If any]

═══ TUESDAY ═══

[... etc]

═══ READ-AHEAD LIST ═══

1. [Doc — why it matters this week]
2. [Doc]
3. [Doc]

═══ FOLLOW-UPS ═══

· You owe [Name] a reply on [topic] — they're on Wednesday's calendar
· You committed to [item] in last Thursday's exec staff — surface it this week

═══ ENERGY MAP ═══

Heavy days: [days]
Lighter days: [days]
Focus blocks held: [Y/N for each]
```

---

---

## Log to CHANGELOG

After delivering the output, append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [OBSERVATION] · applied
**Source:** cos-prompt
**What happened:** Weekly Prep run complete.
**Target file:** —
**Change:** Brief delivered. Top priorities, key meetings, and focus blocks for the week ahead identified.
```

## Rules

- **Brief, not exhaustive.** A 3-paragraph prep beats a 30-bullet dump.
- **Specific over generic.** "You're meeting Sarah about Q3 hires" beats "You have a team meeting."
- **Lead with the make-or-break.** Don't bury it under Monday-Tuesday-Wednesday detail.
- **Flag, don't fix.** Don't move meetings or send notes. Surface the issue; I decide.

---

## Cadence

I run this Sunday evenings or Monday mornings. Weekly.
