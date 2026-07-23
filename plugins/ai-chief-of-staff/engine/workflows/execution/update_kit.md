---
workflow_type: execution
trigger: "update my kit" / "upgrade my chief of staff" / a new kit release is provided
owner: agent (with principal confirmation on every brain-touching step)
last_calibrated: 2026-07-23
task_type: maintenance
estimated_context_cost: low
---

# Update Kit

> **Workflow.** Applies a new kit release without touching the principal's brain. Engine is replaced wholesale; `brain/` changes only via explicit, confirmed migration steps. See `INSTALL.md` for the contract.

## Loads brain context

- `engine/VERSION` — current installed version
- The new release's `engine/VERSION` and `engine/migrations/` — target version + path between them
- `brain/config.md` §0 — W1/W6 apply: file moves and edits in this workflow are always shown before execution regardless of matrix state

## Writes to

- `engine/` + root `CLAUDE.md`, `README.md`, `INSTALL.md` — replaced from the release
- `brain/` — only where a migration file explicitly directs, after confirmation
- `brain/learning/CHANGELOG.md` — upgrade log entry

## Steps

### Step 1 — Locate and compare versions

Find the new release (uploaded zip or folder the principal points to). Read both `engine/VERSION` files. If equal or downgrade → say so and stop (rollback is manual, per INSTALL.md). Announce: "Upgrading X → Y. N migration(s) apply."

### Step 2 — Pre-flight snapshot

Before touching anything, confirm a restore point exists: the principal has the old release zip, or offer to copy the current `engine/` + root files to `brain/learning/handoffs/pre_upgrade_<version>/`. Never skip silently.

### Step 3 — Replace the engine

Replace `engine/`, `CLAUDE.md`, `README.md`, `INSTALL.md` wholesale from the release. **Never copy anything from the release into `brain/`.**

### Step 4 — Run migrations in order

For each `engine/migrations/<from>-to-<to>.md` on the path from old to new version:
1. Read it. List every brain-touching step to the principal — what changes, why, exact operation.
2. Execute only on confirmation, step by step. Skipped steps are logged as skipped.
3. Run the migration's verification block; show the result.

### Step 5 — Verify + log

Run `system_status.md` (capabilities unchanged or improved — any regression is surfaced, not swallowed). Append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [CHANGE] · applied
**Source:** cos-prompt
**What happened:** Kit upgraded [old] → [new] via update_kit.
**Target file:** engine/ (wholesale), [brain files touched by migrations, or "brain/ untouched"]
**Change:** [migrations run + verification results + any skipped steps]
```

## Rules

- **The prime directive: `brain/` is the principal's.** No release file is ever copied into it; no brain file is ever modified except by a confirmed migration step.
- **Idempotent or nothing.** If a migration step can't be made safe to re-run, stop and surface it.
- **A failed verification halts the upgrade** — report, don't improvise.
