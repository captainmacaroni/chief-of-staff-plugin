# Install & Update

## The contract (read this first)

The kit is two parts:

| Folder | Owner | On upgrade |
|---|---|---|
| `engine/` + root `CLAUDE.md`, `README.md`, `INSTALL.md`, `LEGAL.md` | **The kit.** Never edit — your edits are lost on upgrade. Customizations belong in `brain/`. | Replaced wholesale |
| `brain/` | **You.** Your identity, knowledge, workspaces, learning history, settings. | **Never touched** — except by an explicit migration step that asks first |

If you can't tell where something goes: content about *you* → `brain/`. Logic about *how the assistant works* → `engine/` (and belongs upstream, not in your copy).

## Fresh install

> By installing or using the Kit you accept the product disclosure, Terms of Service, and Privacy Policy (`LEGAL.md` summary; canonical at cos.dearbornlabs.com/ai-chief-of-staff-setup-wizard-disclosure, dearbornlabs.com/terms, and dearbornlabs.com/privacy).

1. Upload this whole folder into a new Claude Cowork project (or clone into your workspace).
2. Say: **`set me up`** — the guided setup (engine/setup/SKILL.md) takes ~17 minutes.

## Update to a new version

1. Download the new kit release.
2. Say: **`update my kit`** — the assistant runs `engine/workflows/execution/update_kit.md`, which:
   - reads your current `engine/VERSION` and the new release's `engine/VERSION`
   - replaces `engine/`, `CLAUDE.md`, `README.md`, `INSTALL.md` wholesale
   - runs each applicable migration in `engine/migrations/` **in order**, showing you every step that would touch `brain/` before doing it
   - logs the upgrade to `brain/learning/CHANGELOG.md`

Manual equivalent (no assistant): replace the engine-owned files listed above, then open `engine/migrations/` and follow each `<from>-to-<to>.md` between your version and the new one, in order. Never let an upgrade write into `brain/` except where a migration file explicitly says so.

## Rollback

Keep the old release zip. Rollback = restore the old `engine/` + root files. `brain/` is forward-compatible by design; if a migration changed `brain/` files, the migration doc lists the reverse steps.
