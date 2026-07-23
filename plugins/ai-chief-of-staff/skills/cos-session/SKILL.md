---
name: cos-session
description: Session boot and close for the AI Chief of Staff. Use at the start of a working session when the user says "boot up", "catch me up", or "where are we" in a project with a brain/ folder — and at the end when they say "wrap up", "close session", or "we're done". Delivers the boot brief from the STATE cache; closes with capture gates, workspace status updates, and the cache rebuild.
---

# Chief of Staff — Session Start / Close

**Path resolution:** plugin root is two directories above this file; `engine/...` resolves there, `brain/...` resolves in the user's project folder.

## Boot ("catch me up")

1. If no `brain/` exists in the project folder → offer cos-setup and stop.
2. **Version check:** compare `brain/.kit_version` to the plugin's `engine/VERSION`. If they differ, add one line to the brief: "Kit updated to [X] — say 'update my kit' to run [N] pending migration(s)." Do not run migrations unprompted.
3. Follow `engine/workflows/execution/session_start.md`: fast path reads `brain/STATE.md` + `brain/config.md` (+ `brain/identity/setup.md`); stale cache (>3 days) → Step 1-FULL source pass, then rebuild the cache. Deliver the brief exactly in its format — including the SYSTEM line whenever anything is degraded. Check `brain/config.md` §0 before any side-effecting action, always.

## Close ("wrap up")

Follow `engine/workflows/execution/session_close.md` end to end: Gates B/C/D, commitments sweep, workspace STATUS updates, CHANGELOG entries, pushback self-audit, handoff to `brain/learning/handoffs/`, and the mandatory STATE.md rebuild (Step 6.5, including the cheap System refresh).

Capture rules throughout the session come from the compact gate table in the project's `CLAUDE.md`; edge cases from `engine/skills/operating/capture_gates.md`.
