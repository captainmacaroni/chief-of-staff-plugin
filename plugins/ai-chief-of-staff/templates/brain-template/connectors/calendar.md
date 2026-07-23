# Calendar Connector

> The calendar Claude can read.

---

## What's connected

- **Platform:** [Google Calendar / Outlook / Other]
- **Account:** [Email / account name]
- **Calendars in scope:**
  - [Your primary calendar] — full access
  - [Shared team calendar, if applicable]
  - [Other calendar]

---

## Scope

- **Mode:** [Read-only / Read-write]
- **What Claude can see:** event titles, times, attendees, descriptions, locations
- **What Claude cannot see:** [e.g., calendars from other accounts, private events flagged as private]
- **What Claude can do:** [e.g., propose holds — but always show me first / book holds autonomously / etc.]

---

## How skills use this connector

- **`engine/skills/execution/calendar_audit.md`** — reads the next 14 days
- **`engine/skills/execution/weekly_prep.md`** — reads the current week + next week
- **`engine/skills/execution/meeting_brief.md`** — reads a specific meeting's metadata + attendees

---

## Setup notes

- [Any quirks of your specific setup — e.g., "My organization restricts third-party calendar access; the connector authorizes via personal account"]
- [Authentication renewal cadence — most OAuth tokens need re-auth every 90 days]

---

## What I want Claude to never do via this connector

- [e.g., "Never decline an invite on my behalf without asking first"]
- [e.g., "Never schedule anything during my Friday afternoon focus block"]
- [e.g., "Never accept a meeting from someone in `brain/knowledge/sensitivities.md` without flagging"]
