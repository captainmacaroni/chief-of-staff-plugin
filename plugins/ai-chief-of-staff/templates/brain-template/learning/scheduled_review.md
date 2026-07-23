# Scheduled Review

> The spec for the autonomous task that processes `CHANGELOG.md` and applies / proposes updates to the brain.

---

## What this task does

Reads pending entries in `brain/learning/CHANGELOG.md`, synthesizes proposed updates, and applies them according to the auto-apply rules below. Generates a summary report of what was applied and what's awaiting your approval.

---

## Schedule

- **Default cadence:** Weekly, Fridays at 4:00 PM your time (set in `brain/config.md`).
- **Why Fridays:** Aligns with David Allen's GTD weekly review pattern — end of week, before the weekend, when you're already in reflective mode.
- **Why 4pm:** Late enough to catch the week's observations, early enough that you can act before you log off.

### How it runs (portable-first)

- **Manual (default — always works):** say "Run my weekly review" any time. No setup.
- **Cowork scheduled task (recommended):** the setup skill registers a weekly task; set the day/time in `brain/config.md`.
- **Cron (Advanced tier, Claude Code only):** e.g. `0 16 * * 5` (Fri 4pm), `0 16 * * 3,5` (Wed + Fri).

---

## Inputs

- `brain/learning/CHANGELOG.md` — the changelog
- All files in `brain/identity/`, `brain/knowledge/`, `engine/skills/`, `brain/connectors/` — to understand the current brain state and where each change belongs

---

## Process

For each entry in `CHANGELOG.md` with status `pending` and source `changelog`:

### 1. Parse

Extract:
- Timestamp
- Tag
- What happened
- Target file (if specified)
- Proposed change (if specified)

### 2. Classify

Determine the change category:

- **Additive** — adding new information that doesn't contradict existing brain content (new person, new fact, new rule that doesn't override an existing one)
- **Modifying** — changing an existing fact, rule, or relationship
- **Destructive** — removing information

### 3. Apply auto-apply rules

> **Your `autonomy` setting in `brain/config.md` gates this table.**
> `human-gated` (default for a new install): nothing auto-applies — *every* change is proposed for your approval. `additive-auto`: the table below applies as written. `permissive`: also auto-applies high-confidence modifications. Start human-gated; loosen only once you trust the system.

| Change category | Confidence | Action |
|-----------------|------------|--------|
| Additive | High (clear target file, unambiguous change) | **Auto-apply.** Update status to `applied`. |
| Additive | Medium / low (target file ambiguous, change needs interpretation) | **Propose.** Update status to `proposed`. Surface in the report. |
| Modifying | High | **Propose.** Always wait for approval — modifications can cascade. |
| Modifying | Low | **Propose** + flag for careful review. |
| Destructive | Any | **Propose.** Always wait for approval. Destructive changes never auto-apply. |
| `[QUESTION]` tag | Any | **Surface in report.** Never auto-apply — the tag signals user wants to discuss. |

### 4. For auto-applied entries

- Append the change to the target file (in the right section, matching the file's existing format)
- Update the changelog entry status to `applied`
- Add a one-line note: `**Applied:** [timestamp] — [scheduled-review]`

### 5. For proposed entries

- Update the changelog entry status to `proposed`
- Draft the proposed change clearly: `**Change (proposed):** [the change in the format that would land in the target file]`
- Include in the report

### 6. Generate the weekly report

Write to `brain/learning/last_review_report.md` (overwritten each run):

```markdown
# Scheduled Review Report — [date]

## Summary
- Entries processed: [N]
- Auto-applied: [N]
- Awaiting your approval: [N]
- Declined / no action: [N]

## Auto-applied this week
1. [Brief description + target file] — [tag]
2. ...

## Awaiting your approval
1. **[Tag]** [Brief description] → [Target file]
   - Proposed change: [text]
   - Approve / Decline / Modify
2. ...

## Open questions
1. [Any [QUESTION]-tagged entries surfaced for discussion]
```

---

## Approval flow (for proposed entries)

After the review runs, you have three options for each proposed entry:

- **Approve** — The task applies the change. Update changelog status to `applied`.
- **Decline** — The task does not apply. Update changelog status to `declined`. Keep for audit.
- **Modify** — You edit the proposed change in the changelog. Re-run picks up the modified version.

You can do this in batch ("approve all", "approve except #3") or one at a time, depending on the UI your scheduler provides.

---

## Quarterly archive

At the end of each quarter:

1. Move all `applied` and `declined` entries from `CHANGELOG.md` to `archive/[quarter].md` (e.g., `archive/2026-Q2.md`)
2. Keep `pending` and `proposed` entries in `CHANGELOG.md`
3. Update the archive index in `archive/README.md` (if you create one)

You can do this manually or as part of a quarterly-scheduled version of this task.

---

## Auto-apply rules — customizing

You can tighten or loosen these rules in this file:

### Stricter mode (default OFF)
Set `auto_apply = false` to require approval for ALL changes regardless of category. Useful for the first 30 days while you build trust in the system.

```
auto_apply: false
```

### More permissive mode (default OFF)
Set `auto_apply_modifying = true` to auto-apply high-confidence modifications too. NOT recommended unless you've been using the brain for 90+ days and trust the synthesis quality.

```
auto_apply_modifying: true
```

### Current settings

```
auto_apply: true
auto_apply_modifying: false
auto_apply_destructive: false
```

---

## Failure modes

- **The review proposes a change that already exists in the brain.** → Decline the proposal. Update `CHANGELOG.md` entry status to `declined` with a note.
- **The review can't determine which file to update.** → Surface in the report under "Open questions". You decide and re-run.
- **Multiple pending entries propose contradictory changes.** → Surface all as conflicting proposals. Don't auto-apply any until you resolve.
- **The scheduled task didn't run (scheduler down, auth expired).** → Pending entries pile up. Next run catches them all. No data loss.

---

## Manual run

You don't have to wait for Friday. You can trigger the review at any time:

> "Run the scheduled review now"

Claude will execute this spec on demand and produce the same report.

---

## Versions

- **v1.0** — Weekly Friday 4pm. Auto-apply additive + high-confidence, gated by `brain/config.md`.
