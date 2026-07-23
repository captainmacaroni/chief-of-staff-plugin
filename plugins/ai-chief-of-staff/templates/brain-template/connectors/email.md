# Email Connector

> The email account(s) Claude can read.

---

## What's connected

- **Platform:** [Gmail / Outlook / Other]
- **Account:** [Email]
- **Folders / labels in scope:**
  - Inbox
  - Sent
  - [Specific labels — e.g., "Important", "Follow-up"]

---

## Scope

- **Mode:** [Read-only / Read-write]
- **What Claude can see:** subject, sender, recipient, body, attachments metadata, thread history
- **What Claude cannot see:** [e.g., emails in folders flagged "Private", deleted/archived items beyond X days]
- **What Claude can do:** [e.g., draft replies (show me first) / send autonomously (named senders only) / mark as read / etc.]

---

## How skills use this connector

- **`engine/skills/execution/meeting_brief.md`** — reads recent email history with named attendees
- **`engine/skills/execution/weekly_prep.md`** — surfaces "you owe a reply to..."
- **`engine/skills/drafting/voice_match.md`** — uses past emails to calibrate voice (when explicitly asked)

---

## Setup notes

- [Your authentication setup notes]
- [Any quirks — e.g., "Outlook on-prem requires the MCP connector, not direct OAuth"]

---

## What I want Claude to never do via this connector

- [e.g., "Never send an email on my behalf without showing me first"]
- [e.g., "Never read emails in the 'Personal' folder"]
- [e.g., "Never search through anything from [specific sender] without explicit ask"]

---

## What I want Claude to do proactively

> Things Claude should surface during weekly prep or calendar audit without being asked.

- [e.g., "Surface threads I haven't replied to in 5+ days"]
- [e.g., "Flag emails from board members that don't yet have a reply"]
- [e.g., "Flag email exchanges where I committed to something with no follow-through visible"]
