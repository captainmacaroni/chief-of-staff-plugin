# Releasing

How to ship a new plugin version through this marketplace.

## Checklist

1. Make changes in the plugin's `engine/` (never in a user's brain — that's theirs). Update `engine/KIT_CHANGELOG.md`.
2. If the change requires users' `brain/` folders to change shape, add `engine/migrations/<from>-to-<to>.md` (idempotent steps + verification + reverse steps).
3. Bump the version in **three places** (they must match):
   - `plugins/ai-chief-of-staff/engine/VERSION`
   - `plugins/ai-chief-of-staff/.claude-plugin/plugin.json` → `version`
   - `.claude-plugin/marketplace.json` → the plugin entry's `version`
4. Smoke test locally: install the plugin from the repo folder into a fresh Cowork project, run "set me up", "catch me up", "system status", and (if a migration shipped) "update my kit" against a copy of an old brain.
5. Commit and push to the default branch. Users refresh with `/plugin marketplace update dearborn-labs` (Claude Code) or their next Cowork plugin refresh.

## Rules

- **Never** ship a release that writes into users' `brain/` outside a confirmed migration step.
- Version bumps follow semver: engine-only fixes = patch; new workflows/skills = minor; anything requiring a migration = major or minor with a migration file, never silent.
- The org (private) marketplace, if any, should be updated from the same commit to keep internal and public users on the same version.
