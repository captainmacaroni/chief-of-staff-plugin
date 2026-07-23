# Decisions

> Running log of decisions made — tagged by size, with reasoning preserved. The point is not to log the decision itself but the reasoning, assumptions, and what would prove it wrong. That's what's invisible six months later.

---

## What goes here

Every decision worth preserving reasoning for. The threshold is: **would future-you benefit from knowing why this was decided, not just what was decided?**

If yes, log it. If it's genuinely trivial with no reasoning value, skip it.

**Workspace decisions (v3.0.0):** decisions scoped to an active objective are logged in that objective's `brain/workspaces/<slug>/CHANGELOG.md`. `[BIG]` decisions are *additionally* logged here as one line + a link to the workspace entry — link, don't duplicate the reasoning. This log stays the complete cross-cutting journal; workspaces hold the project-level detail.

---

## Size tags

| Tag | Criteria | Test |
|---|---|---|
| `[BIG]` | Hard or impossible to reverse AND affects multiple people or significant resources, OR board/exec visibility | If you were wrong: months to fix + real damage |
| `[MEDIUM]` | Reversible but costs meaningful effort/time to undo, OR affects one person significantly, OR moderate resource commitment | If you were wrong: weeks to fix + real friction |
| `[SMALL]` | Easily reversible, low cost, routine — but reasoning worth preserving | If you were wrong: days to fix + annoyance |

When in doubt: tag smaller, not bigger. An over-tagged log is as useless as an empty one.

---

## Entry format

```
### [YYYY-MM-DD] [SIZE] — [Decision statement — one line, active voice]

**Options considered:** [What else was on the table. If you only considered one option, note that explicitly.]
**Key assumption:** [The one thing that, if wrong, makes this the wrong call.]
**What would change this:** [The specific trigger or information that would cause you to revisit.]
**Chosen because:** [The actual reason — not the polished reason. 2–3 sentences.]
**Outcome:** [Fill in later. Leave blank at time of logging.]
```

---

## How decisions get logged

- `engine/workflows/thinking/orchestrated_council.md` — logs automatically after each run
- `engine/workflows/thinking/pre_mortem.md` — logs the decision being stress-tested
- `engine/workflows/execution/update_brain.md` — logs `[DECISION]`-tagged items explicitly
- `engine/workflows/execution/session_close.md` — logs decisions from the session
- Manually: any time you say "log this decision"

---

## File

All entries go in `raw_log.md` in this folder. Do not create separate files per decision — keep one running log, newest first.
