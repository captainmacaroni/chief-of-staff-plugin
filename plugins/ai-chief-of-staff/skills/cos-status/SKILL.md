---
name: cos-status
description: Honest capability dashboard for the AI Chief of Staff. Use when the user says "system status", "health check", "what's on and off", "is drift detection working", "why didn't X run", or after any plugin update. Reports every promised capability as ON, CALIBRATING, DEGRADED, or OFF — with the reason and the one action that fixes it.
---

# Chief of Staff — System Status

**Path resolution:** plugin root is two directories above this file; `engine/...` resolves there, `brain/...` resolves in the user's project folder. If no `brain/` exists → offer cos-setup and stop.

Follow `engine/workflows/execution/system_status.md` exactly: assess each capability from evidence (config values, log dates, populated flags — never report ON without evidence), deliver the dashboard, sync the one-line summary into `brain/STATE.md` `## System`, and log the run.

Additional plugin-mode check: compare `brain/.kit_version` to `engine/VERSION` — a mismatch is reported as DEGRADED ("engine updated, brain migrations pending — say 'update my kit'").

Honesty rules are non-negotiable: deliberate trade-offs (manual scheduling, human spot-check judging) are stated as choices with consequences, one line each, no nagging and no hiding.
