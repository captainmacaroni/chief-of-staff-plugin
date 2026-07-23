---
workflow_type: execution
trigger: "Set me up" / "Run onboarding" / auto-detected when brain/identity/setup.md is blank or missing
owner: agent
last_calibrated: 2026-05-26
task_type: setup
estimated_context_cost: low
---

# Onboarding

> **Workflow.** First-run setup. Asks the questions that all other workflows depend on — tooling, timezone, working style — and writes the answers to the right files so future sessions start with full context.
>
> Takes 5–10 minutes. Run it once. If circumstances change (you switch note-taking tools, move time zones, change roles), re-run just the relevant section.

---

## When to trigger

- **Automatically:** if `brain/identity/setup.md` has `setup_complete: false` or doesn't exist. The agent should detect this at session_start and offer: "I don't have your setup on file. Want to run the onboarding? It takes 5–10 minutes."
- **Manually:** "Set me up" / "Run onboarding" / "Reconfigure my brain"

---

## Writes to

- `brain/identity/setup.md` — tooling choice, timezone, preferred name, kb_root, onboarded date
- `brain/identity/about_me.md` — bootstrapped from onboarding answers (role, company, what you actually do)
- `brain/identity/relationship_with_claude.md` — bootstrapped from working style answers
- `brain/knowledge/priorities.md` — bootstrapped with the principal's top 3 priorities
- `brain/learning/CHANGELOG.md` — run log

**Write-thin rule:** every file bootstrapped here is capped at ~150 words. Capture headlines, not essays — depth accrues through the learning loop. If an answer runs long, file the headline and queue the rest in `brain/learning/brain_fuel_LOG.md`.

**Hand-offs when run inside guided setup (`engine/setup/SKILL.md`):** permissions (brain/config.md §0) are handled by setup Step 1.5, and the first workspace by setup Step 3b — don't duplicate them here. If this workflow is run standalone and `brain/config.md` §0 rows have never been confirmed, ask the three permission questions from setup Step 1.5 at the end.

---

## Steps

### Step 1 — Orientation

Deliver once:

```
─── BRAIN SETUP ───

I'm going to ask you 5 short sets of questions to configure your AI Chief of Staff.
Once this is done, I'll know your tooling, your working style, and your current priorities —
and every future workflow will work correctly from the start.

Let's go. You can always say "skip" and fill something in later.
```

---

### Step 2 — Tooling

Ask:

```
What tool do you use to read and edit your notes/files?

Options:
  A. Obsidian (vault-based, wikilinks, graph view)
  B. Plain files (just a folder of markdown files, no special renderer)
  C. VS Code (markdown with standard links)
  D. Logseq (block-based, page links with [[brackets]])
  E. None — I don't read the files directly; the AI manages them
  F. Other — I'll describe it

Your choice (A–F or describe):
```

**Based on answer:**

| Choice | Agent action |
|--------|-------------|
| **A (Obsidian)** | Record `tooling: obsidian` in setup.md. Ask for vault path → write to `kb_root`. Load `brain/connectors/obsidian.md` now and walk through its conventions briefly. |
| **B (Plain files)** | Record `tooling: plain-files`. Note: use relative markdown links `[text](path/to/file.md)`, standard frontmatter. |
| **C (VS Code)** | Record `tooling: vscode`. Same as plain-files conventions. |
| **D (Logseq)** | Record `tooling: logseq`. Note: use `[[Page Name]]` syntax for links; avoid block references. |
| **E (None)** | Record `tooling: none`. Note: files are maintained by the agent, not read by the user in a renderer. Agent may use simpler formatting. |
| **F (Other)** | Record `tooling: other`. Ask: "Describe your renderer so I can apply the right link and formatting conventions." Write free-text note to setup.md. |

**If Obsidian:** Ask:
```
What's the full path to your Obsidian vault (or the parent folder that contains this brain)?
Example: the folder you uploaded this kit into

Path:
```
Write to `kb_root` in setup.md. (Only needed for the optional Advanced-tier semantic search — safe to skip.)

---

### Step 3 — Basic info

Ask:

```
What's your name (or what should I call you)?

What's your role? (e.g., "VP of Operations at Acme" or "solo founder of a B2B startup")

What do you actually spend most of your time on day-to-day?
(Be concrete — not "strategy" but "1:1s, email, board prep, pipeline reviews")
```

Write answers **into the existing `brain/identity/about_me.md` template** — fill the fields you have, and leave the other sections as their placeholders so the principal can expand later. Do **not** replace the file with a stub:

```markdown
## Name & role
**Name:** [preferred_name]
**Title:** [role]
**Company:** [company, if given]
**Location:** [city / timezone]

## What I actually do day-to-day
- [concrete description from their answers]
```
Leave the remaining sections (How I think about my work, What I'm best at, What "great" looks like, Background) as their template placeholders.

Also record `preferred_name` and `timezone` (next step) in setup.md.

---

### Step 4 — Time and location

Ask:

```
What time zone are you in? (e.g., America/Chicago, Europe/London)

What are your typical working hours? (e.g., 8am–6pm CT, weekdays)
```

Write to setup.md. Also capture any working-hours, focus-block, or hard "never" rules the user stated into `brain/knowledge/rules.md` — these power the calendar audit and scheduling:
```
**Working hours:** [hours, time zone]
**Focus blocks / no-meeting windows:** [e.g., no meetings before 9am; Friday afternoons]
**Hard rules:** [e.g., never schedule X; always Y]
**After-hours:** Do not schedule or surface items outside working hours unless explicitly urgent.
```

---

### Step 5 — Working style

Ask:

```
How do you want me to behave? A few specific questions:

1. When you ask me something, should I ask clarifying questions first,
   or just give you my best answer and flag assumptions at the end?

2. When I disagree with your approach, should I say so directly, or just complete
   the task and note my concern?

3. How formal should my tone be? (e.g., direct and terse / conversational / formal)

4. Anything specific you want me to always do or never do?
```

Write answers to `brain/identity/relationship_with_claude.md` using the existing template structure.

---

### Step 6 — Top priorities

Ask:

```
What are your top 3 priorities right now — the things that matter most
over the next 90 days?

Be specific. Not "grow the business" but "close the Acme pilot and get
a second reference customer." Not "get organized" but "clear my email
backlog and get to inbox zero by end of month."

1.
2.
3.

Anything you're explicitly NOT prioritizing right now?
```

Write to `brain/knowledge/priorities.md`.

---

### Step 7 — Connector status

Ask:

```
Which systems can I connect to? (Check all that apply)

  [ ] Email — which provider? (Gmail / Outlook / other)
  [ ] Calendar — which? (Google Calendar / Outlook / other)
  [ ] Documents — which? (Google Drive / Dropbox / local folder)
  [ ] Chat — which? (Slack / Teams / other)

For each connected system, see the relevant file in brain/connectors/ to wire it up.
If you're not sure yet, say "skip" and we'll come back to this.
```

Note the user's answers. If any connectors are declared: point them to the relevant `brain/connectors/[tool].md` file. Do not attempt to wire connections during onboarding — that's a separate step the user does manually.

---

### Step 8 — Confirm and write

Present a summary:

```
─── SETUP SUMMARY ───

Tooling:       [choice]
Vault/KB path: [path or "not set"]
Name:          [preferred_name]
Timezone:      [timezone]
Working hours: [hours]

Files I'm about to write:
  brain/identity/setup.md          ← your configuration
  brain/identity/about_me.md       ← your role and day-to-day focus
  brain/identity/relationship_with_claude.md ← how you want me to behave
  brain/knowledge/priorities.md    ← your top 3 priorities

Proceed? (yes / make changes)
```

On confirmation: write all files. Mark `setup_complete: true` and `onboarded: [date]` in setup.md.

---

### Step 9 — First run

After writing:

```
─── SETUP COMPLETE ───

Your brain is configured. A few things to know:

NEXT STEP: Fill in brain/knowledge/people.md with the 5–10 people who matter most
to your work. That's what makes the weekly review and meeting briefs actually useful.

FIRST WORKFLOW TO RUN: "Brief me on [meeting name]" or "Prep my week"
Both work immediately with what you've set up.

IF YOU USE OBSIDIAN: see brain/connectors/obsidian.md for how the agent writes files
into your vault — links, tags, and frontmatter that render correctly.

You can always say "update my brain" to add anything that's missing.
```

---

### Step 10 — Log to CHANGELOG

Append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [ADD] · applied
**Source:** cos-prompt
**What happened:** Onboarding complete.
**Target file:** brain/identity/setup.md, brain/identity/about_me.md, brain/identity/relationship_with_claude.md, brain/knowledge/priorities.md
**Change:** Brain configured. Tooling: [choice]. Timezone: [timezone]. Top priorities set. [N] connectors declared (not yet wired).
```

---

## Output format

The setup summary (Step 8) for confirmation. Followed by the Step 9 next-step note. No full output file — the deliverable is the written brain files.

---

## Rules

- **Never skip the tooling question.** Every other file-writing decision (link syntax, frontmatter, cross-references) depends on it. If the user says "skip," record `tooling: none` and note that conventions will default to plain markdown.
- **Don't fabricate priorities.** If the user says "I'll fill in priorities later," leave `brain/knowledge/priorities.md` with just the template and a `# TODO: fill in your top 3 priorities` header. Do not invent plausible-sounding goals.
- **Don't bootstrap everything at once.** Capture only what the user states directly: working hours, focus blocks, and hard "never" rules belong in `brain/knowledge/rules.md`. Everything else (`brain/knowledge/people.md`, sensitivities, voice samples) is for the user to fill in as they go — never invent content.
- **Obsidian path is confirmed, not assumed.** If tooling = Obsidian, ask for the vault path explicitly. Don't guess from the file path the agent is running from — paths in development environments often differ from the user's actual vault location.
- **Setup is idempotent.** If re-run after initial setup, warn: "Setup has already been run on [date]. Running again will overwrite [files]. Want to update a specific section instead?" Then offer to re-run only the relevant step.

---

## Relationship to other workflows

| Workflow | Relationship |
|---|---|
| `session_start.md` | Detects missing/blank setup.md and offers to run onboarding |
| `update_brain.md` | Use for incremental updates after onboarding is complete |
| `brain/connectors/obsidian.md` | Loaded in Step 2 if tooling = Obsidian; agent reviews conventions with the principal |
| `quarterly_review.md` | Priorities set in onboarding are refreshed here each quarter |
