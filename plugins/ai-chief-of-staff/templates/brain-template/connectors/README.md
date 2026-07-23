# Connectors

> What systems Claude can reach, what scope of access, and what to ask of each.

---

## What a connector is

A connector is the bridge between Claude and a live system — calendar, email, document store, CRM, etc. Without connectors, Claude is reading static files. With connectors, Claude can see your real week, your real inbox, the document you're working on right now.

---

## Permissions principle

**Default to read-only.** Let Claude *see* before you let it *act*. After a week or two, you'll know which connectors should also get write access (drafting calendar holds, sending replies) and which should stay read-only forever.

**The authority is the permission matrix in `brain/config.md` §0** (reads autonomous, writes gated). This file tracks what each connector is *technically* granted; the matrix governs what the agent *actually does* with that access — the stricter of the two always wins. Loosening happens through the weekly review's evidence-based proposals, one row at a time.

---

## Inventory

| Connector | Status | Scope | File |
|-----------|--------|-------|------|
| Calendar | [Connected / Not connected] | [Read-only / Read-write] | `calendar.md` |
| Email | [Connected / Not connected] | [Read-only / Read-write] | `email.md` |
| Documents (SharePoint / Drive / Notion) | [Connected / Not connected] | [Read-only / Read-write] | `docs.md` |
| [Other — CRM, BI, etc.] | [Status] | [Scope] | [File] |

---

## What each connector unlocks

### Calendar
- Weekly prep
- Calendar audit
- Meeting briefs
- Focus block detection

### Email
- "What did I commit to in last week's exchanges?"
- Meeting prep enrichment (history with attendees)
- Drafting in your voice (with thread context)

### Documents
- Reading the doc before the meeting
- Surfacing prior decisions from internal memos
- "Find me the note where we decided X"

### [Other]
- [What it unlocks]

---

## Adding a new connector

1. Set it up in your AI environment (Settings → Integrations, or wherever your platform exposes connectors).
2. Authorize with the narrowest scope that does the job. Start read-only.
3. Add it to the Inventory table above.
4. Create a file (`[connector].md`) in this folder describing what's connected, what's accessible, and what Claude should ask.
5. Log the addition via the changelog (`brain/learning/CHANGELOG.md`, tag `[ADD]`).

---

## Removing or revoking a connector

1. Revoke access in the source system.
2. Update the Inventory above to "Not connected".
3. Log via the changelog (`brain/learning/CHANGELOG.md`, tag `[REMOVE]`).
4. Note: any skill that depended on the connector will need to be updated or paused.
