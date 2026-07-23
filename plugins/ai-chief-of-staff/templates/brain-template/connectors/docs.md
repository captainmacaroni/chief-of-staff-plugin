# Documents Connector

> The document store(s) Claude can read.

---

## What's connected

- **Platform:** [SharePoint / Google Drive / Notion / Box / OneDrive / Other]
- **Account:** [Email / account]
- **Scope:**
  - [Folder or workspace 1]
  - [Folder or workspace 2]

---

## Scope

- **Mode:** [Read-only / Read-write]
- **What Claude can see:** document content, metadata (author, last modified, sharing)
- **What Claude cannot see:** [e.g., documents in restricted folders, files older than X, comment threads]
- **What Claude can do:** [e.g., read only / draft new docs (in my workspace) / edit existing docs (only ones I've named) / etc.]

---

## How skills use this connector

- **`engine/skills/execution/meeting_brief.md`** — reads documents shared in calendar invites
- **`engine/skills/execution/weekly_prep.md`** — builds the read-ahead list
- **Ad-hoc** — "What did we decide in the [doc name]?" / "Pull the latest version of [doc]"

---

## Setup notes

- [Permissions structure — e.g., "Claude can only see folders explicitly shared with the integration service account"]
- [Authentication notes]

---

## What I want Claude to never do via this connector

- [e.g., "Never edit documents I haven't named explicitly"]
- [e.g., "Never read documents in the 'Board Materials' folder without explicit ask"]
- [e.g., "Never create new documents in shared spaces — only in my personal workspace"]

---

## Naming conventions in my doc store

> Helps Claude find things. If you have a standard structure for naming or folder organization, document it here.

- **Meeting notes:** [Convention, e.g., "YYYY-MM-DD — [Meeting name]"]
- **Decision docs:** [Convention]
- **Strategy docs:** [Convention]
- **Brief / one-pagers:** [Convention]
