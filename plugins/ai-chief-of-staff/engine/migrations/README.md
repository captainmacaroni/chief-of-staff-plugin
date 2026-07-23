# Migrations

One file per version step, named `<from>-to-<to>.md` (e.g. `3.0.0-to-3.1.0.md`). Run in order by `engine/workflows/execution/update_kit.md`.

Rules for writing a migration:

1. **Engine changes need no migration** — the engine is replaced wholesale. A migration file exists only when `brain/` (user state) must change shape.
2. Every step that touches `brain/` is written as: what changes, why, the exact operation, and the reverse operation (for rollback).
3. Steps are idempotent — running a migration twice must be safe.
4. The updater shows the principal every brain-touching step and gets confirmation before executing. No silent state changes.
5. End with a verification block: greps/checks that prove the migration landed.
