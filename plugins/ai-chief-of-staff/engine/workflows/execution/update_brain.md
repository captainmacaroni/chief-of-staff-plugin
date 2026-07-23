# Update Brain

> **Workflow.** The conversational update path. When I tell Claude in chat to update the brain, this workflow identifies the right file, drafts the change, asks for confirmation, applies it, and logs to the changelog.

---

## Loads skills

- `engine/skills/operating/confidentiality.md` — handle anything sensitive before writing

## Loads brain context

- `brain/config.md` §0 — permission matrix: W1 governs brain-file edits (draft → confirm → write, unless loosened). Also check the target file's `max_words:` frontmatter — if the append would exceed the cap, condense the file first (summarize-on-write) rather than growing it
- The full brain — but **navigate via index files** (`engine/skills/skills_moc.md`, `brain/knowledge/domain/domain_moc.md`, folder READMEs) or grep to find the right target file; do not read folders wholesale
- `brain/learning/CHANGELOG.md` — for the audit log entry

## Writes to

- Whichever brain file is the target
- `brain/learning/CHANGELOG.md` — every change gets logged here

---

## Trigger

When I say things like:
- **"Add [person/fact/rule] to my brain"**
- **"Update my [target] — [change]"**
- **"Remember that [fact]"**
- **"Add a new direct report — [name], [details]"**
- **"My priorities have shifted — [details]"**
- **"From now on, [rule]"**
- **"Remind me to [do X to the brain]"** / **"Queue [X] in my brain fuel"** / **"Add [X] to brain fuel"** — these route to `brain/learning/brain_fuel_LOG.md` (see Step 1's routing table below)

...run this skill.

---

## Steps

### 1. Parse the request

Identify:
- **Tag** — is this an `[ADD]`, `[CHANGE]`, `[REMOVE]`, or something else?
- **Target file** — which brain file does this belong in?
  - New person → `brain/knowledge/people.md`
  - New rule / habit / time pref → `brain/knowledge/rules.md`
  - Priority shift → `brain/knowledge/priorities.md`
  - Voice rule → `brain/identity/voice.md`
  - Behavior preference → `brain/identity/relationship_with_claude.md`
  - New sensitivity → `brain/knowledge/sensitivities.md`
  - Number / company fact → `brain/knowledge/company.md`
  - New skill → `engine/skills/[subfolder]/[name].md` (create new file)
  - Connector update → `brain/connectors/[name].md`
  - Domain reference knowledge → `brain/knowledge/domain/` (likely a direct edit — these are reference files, not personal notes)
  - Mental model / strategic thinking → `brain/knowledge/strategic_thinking/` (same — direct edit preferred for new model files)
  - Cognitive bias note → `brain/knowledge/judgment_debiasing/` (same — direct edit preferred)
  - **Reminder for the principal to do something to the brain → `brain/learning/brain_fuel_LOG.md`** (e.g., "remind me to populate persona X", "queue refreshing voice samples next quarter", "add to brain fuel: re-validate the insurance files in 2 months"). Format per the brain_fuel_LOG.md spec — set category (typically `setup` or `surfaced`), priority (`blocking` / `soon` / `when-convenient`), deadline, and concrete instructions.
  - Anything else → ask

### 2. If the target file or change is ambiguous, ask ONE specific question

Examples:
- "Should this go under your team or under stakeholders in `brain/knowledge/people.md`?"
- "Is this a permanent rule or just for this quarter?"
- "Should I add this as a voice rule (banned phrase) or as a sensitivity (loaded topic)?"

Don't ask 3 questions. Ask the one that's actually blocking.

### 3. Tag and verify the claim

Before drafting, tag the information being captured:

| Tag | When to use |
|---|---|
| `[FACT]` | Sourced — traceable to a specific document, data source, or verified statement |
| `[DECISION]` | Committed — the principal has decided this; it is now a standing rule or plan |
| `[HYPOTHESIS]` | Discussed but unvalidated — worth tracking, not worth acting on yet |
| `[SPECULATION]` | Brainstormed — may be useful framing but has no evidence basis |

If uncertain, mark `[VERIFY]` and note what would confirm it. **Never fill a gap with a plausible guess.** Untagged numbers default to speculation.

Include the tag inline in the change being drafted so future readers know the confidence level.

### 4. Draft the change

Read the current state of the target file. Draft the change in the file's existing format — match its section headers, indentation, conventions.

For additions, identify the right section. For changes, name the old value and the new value clearly.

### 5. Show me the draft and ask for confirmation

Format:

```
PROPOSED UPDATE

Target file: [path]
Section: [which H2/H3 section]
Tag: [ADD / CHANGE / REMOVE / etc.]

─── Current state ───
[Existing content of the section, or "[New section to be added]"]

─── Proposed change ───
[The new content, with the change highlighted or marked]

OK to apply? (yes / no / modify)
```

### 6. On confirmation: write the change

- Edit the target file (using the file edit tool, not write — preserve everything else)
- Append a `CHANGELOG.md` entry:

```
### [YYYY-MM-DD HH:MM] — [TAG] · applied
**Source:** cos-prompt
**What happened:** [The natural-language ask from the user]
**Target file:** [Path]
**Change:** [What was applied]
```

### 7. Confirm to me what you did

One line: "Updated [target file] — [brief description]. Logged to CHANGELOG."

---

## Output format

See Steps 4 and 6 above.

---

## Rules

- **Always confirm before writing.** Even for clear additions. The confirmation gate is the safety net.
- **Match the target file's format.** Don't introduce new conventions — read the file first, mirror its structure.
- **Use Edit, not Write.** You're appending or modifying — never replacing the whole file (unless I explicitly ask for a rewrite).
- **One change per ask.** If I bundle 3 updates into one prompt, propose them one at a time so I can approve / decline each.
- **For destructive changes** (`[REMOVE]`), confirm twice — once before drafting, once before writing.
- **For voice rule changes** (`brain/identity/voice.md`), show the change in context — what would a sample draft have looked like before vs. after?
- **Always log to CHANGELOG.md.** No exceptions. The audit trail is part of the contract.

---

## When to refer me to a different path

Some updates are easier as a direct edit or a changelog entry. If I ask for one of these, suggest the alternate path:

| Request | Suggested path |
|---------|----------------|
| "Rewrite my voice file from scratch" | Direct edit — it's faster |
| "I want to think about whether to add this person" | Changelog entry with tag `[QUESTION]` — save it for the weekly review |
| "Refresh my whole priorities file for Q3" | Direct edit — too many sections to do conversationally |
| "I noticed Claude was wrong about X, but I'm not sure of the fix yet" | Changelog entry with tag `[OBSERVATION]` — let the weekly review propose a fix |
| "Remind me to populate / refresh / re-validate X" | `brain/learning/brain_fuel_LOG.md` — this is what the file is for |

When in doubt, default to running this skill — it's safest.
