---
tier: warm
purpose: Format spec and lifecycle for objective workspaces. Imported from the chief-of-staff-macos kit in v3.0.0.
---

# Workspaces — Living Objectives

One folder per active objective. `brain/knowledge/priorities.md` says *what matters*; a workspace is *where the work lives* — its state, its decisions, its research, its artifacts.

## Structure

```
brain/workspaces/
  <objective-slug>/          ← kebab-case, e.g. q3-board-narrative
    STATUS.md                ← current state, next steps, blockers (the file session_start briefs from)
    CHANGELOG.md             ← objective-scoped decision log
    influences/
      DIGEST.md              ← index of research: - [Title](file.md) — one-line summary
      *.md                   ← filed research and shared articles (Gate D targets)
    internal/                ← working notes, drafts-in-progress
    external/                ← deliverables and artifacts shared outside
  archive/                   ← completed objectives, moved whole
```

## STATUS.md format (keep under 150 words)

```markdown
# <Objective name>
**Headline:** [one line — where this stands right now]
**Last touched:** YYYY-MM-DD

## Next steps
- [ ] ...

## Blockers
- [blocker + who/what unblocks it, or "—"]

## Key context
[2–3 lines max — enough for a cold read]
```

## Lifecycle

- **Create:** when a priority becomes real work ("new workspace <name>", onboarding Step 3b, or weekly review). Scaffold the full structure; a 5-line STATUS.md is enough to start.
- **Maintain:** `session_close.md` Step 4.5 updates STATUS.md for every objective touched. Gate A files objective decisions to the workspace CHANGELOG; Gate D files objective research to `influences/` + DIGEST line.
- **Review:** `weekly_review.md` sweeps for stale STATUS (>7 days untouched while listed as a priority) and archive candidates.
- **Archive:** move the whole folder to `brain/workspaces/archive/` when done. Never delete.

## Decision journal linkage

Objective-scoped decisions live in the workspace `CHANGELOG.md`. **[BIG] decisions are additionally logged as one line + link in `brain/knowledge/decisions/raw_log.md`** so the global journal stays complete — link, don't duplicate content.
