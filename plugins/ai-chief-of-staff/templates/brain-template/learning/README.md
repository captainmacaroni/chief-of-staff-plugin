# Learning — The Feedback Loop

> How the brain stays sharp. This is the most important file in the system after CLAUDE.md.

---

## The principle

A brain that doesn't evolve goes stale in two weeks. A brain that evolves haphazardly drifts in two months. This folder gives you a disciplined way to keep the brain current — three paths to update it, all flowing into a single audit trail.

---

## The three update paths

There are three ways to update the brain. Use whichever fits the moment.

### Path 1 — Direct edit

You open a file in `brain/identity/`, `brain/knowledge/`, `engine/skills/`, or `brain/connectors/` and edit it directly.

**Best for:**
- Planned, deliberate updates (quarterly priorities refresh, big restructures, voice example updates)
- Big rewrites that are easier in a text editor than in chat
- Updates you want to make in batch (sitting down for 30 minutes to refresh `brain/knowledge/company.md`)

**Convention:** After a direct edit, append a one-line entry to `CHANGELOG.md` with source `direct-edit` so you have a complete audit trail. Optional but recommended for the first 90 days while you're building the muscle.

### Path 2 — Conversational via Chief of Staff

You ask Claude to make the update in natural language: *"Add Sarah Chen as my new direct report, joining 6/1, ops focus, came from State Farm."*

Claude runs the **`engine/workflows/execution/update_brain.md`** workflow:
1. Reads the right brain file (`brain/knowledge/people.md` in this example)
2. Drafts the addition in the right format
3. Shows you the proposed change for confirmation
4. Writes it on your approval
5. Logs to `CHANGELOG.md` with source `cos-prompt`

**Best for:**
- Real-time updates while you're already in chat
- Updates you'd otherwise forget by the end of the day
- When you don't remember which file the update belongs in

### Path 3 — Changelog-driven (asynchronous)

You append a tagged entry to `CHANGELOG.md`. The scheduled review (see `scheduled_review.md`) picks it up, synthesizes the change, and either auto-applies it or queues it for your approval.

**Best for:**
- Quick observations during work ("Claude got my voice wrong — too excited" / "Need to add Sarah's preferred meeting times")
- Misses you spot mid-conversation
- Batched processing on Friday afternoon (the rhythm)

---

## When to use which path

| Situation | Path |
|-----------|------|
| Quarterly priorities refresh, batched | Direct edit |
| Voice example update after rewriting a recent email | Direct edit |
| New direct report joining next month | Conversational (Path 2) |
| Adding a new skill to the catalog | Direct edit (or conversational if simple) |
| Mid-conversation, Claude misnamed a competitor | Changelog (Path 3) — log it, keep going |
| Mid-prep, Claude flagged a meeting wrong | Changelog (Path 3) |
| End-of-week reflection: "I want Claude to push back harder" | Changelog (Path 3) — let the review pick it up |
| Quarterly: numbers in `brain/knowledge/company.md` are stale | Direct edit |

---

## CHANGELOG.md — the audit trail

Every change to the brain — regardless of path — should ultimately be visible in `CHANGELOG.md`. This gives you:

- A complete audit trail (what changed, when, why, via which path)
- Quarterly reviewable history
- Protection against accidental drift (you can see if the brain has been edited in ways you don't remember)

**Each entry has:**

```
### [YYYY-MM-DD HH:MM] — [TAG] · [status]
**Source:** [direct-edit | cos-prompt | changelog]
**What happened:** [Description]
**Target file:** [Path]
**Change:** [What was added/changed/removed]
```

Tags: `[MISS]` `[ADD]` `[CHANGE]` `[REMOVE]` `[OBSERVATION]` `[QUESTION]`.
Status: `pending` → `proposed` → `applied` / `declined` → `archived`.
Sources: `direct-edit` / `cos-prompt` / `changelog`.

For full format and examples, see `CHANGELOG.md`.

---

## The scheduled review

A scheduled task (default: Fridays at 4pm in your time zone) reads pending changelog entries and synthesizes updates. See `scheduled_review.md` for the full spec.

**Auto-apply rules:**
- High-confidence + additive (new person, new fact, new rule that doesn't conflict) → auto-apply
- Medium-confidence or changes an existing thing → propose, wait for your approval
- Destructive (remove a person, contradict a stated priority) → always wait for approval

You can change these defaults in `scheduled_review.md`.

---

## The cadence

| When | What |
|------|------|
| **Throughout the week** | Use whichever update path fits the moment. No need to overthink it. |
| **Friday ~4pm (10 min)** | Scheduled review runs. You see the day's proposed changes. Approve or decline. |
| **Quarterly (30 min)** | Big-picture refresh. Priorities update. Move old changelog entries to `archive/`. Audit which skills you actually use. |

---

## Common failure modes

- **Drift.** Direct edits without changelog entries accumulate. After a quarter, you can't reconstruct why something changed. Fix: discipline yourself to log direct edits for the first 90 days.
- **Stale changelog.** Pending entries pile up because the scheduled review isn't running. Fix: make sure the schedule is actually set (see `scheduled_review.md`).
- **Over-edit via prompt.** You use Path 2 for everything, and the brain accumulates inconsistent voice. Fix: batch your direct edits weekly to keep the brain coherent.
- **Under-use Path 3.** You don't log misses in real time, then forget them by Friday. Fix: lower the friction — one sentence in `CHANGELOG.md`, no formatting perfection.

---

## Where this pattern comes from

This three-path model is a synthesis:

- **Anthropic Claude Code's CLAUDE.md convention** — direct edits + project instructions
- **GitHub commit / PR pattern** — every change auditable, multiple contributors safe
- **GTD weekly review (David Allen)** — the Friday cadence
- **PARA + evergreen notes (Tiago Forte / Andy Matuschak)** — knowledge organization
- **PDCA (Plan-Do-Check-Act)** — the iterative improvement model behind the changelog loop
