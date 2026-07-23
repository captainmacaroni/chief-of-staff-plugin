---
name: cos-morning-brief
description: The daily morning briefing from the AI Chief of Staff. Use when the user says "morning briefing", "morning brief", "daily brief", "good morning", "start my day", "prep my day", or asks what's on their plate today in a project with a brain/ folder.
---

# Chief of Staff — Morning Brief

**Path resolution:** plugin root is two directories above this file; `engine/...` resolves there, `brain/...` resolves in the user's project folder. If no `brain/` exists → offer cos-setup and stop.

The morning brief is the boot brief plus today's shape. Steps:

1. Run `engine/workflows/execution/session_start.md` (fast path from `brain/STATE.md` + `brain/config.md`; full pass if stale) and deliver its brief — objectives, overdue commitments, pending items, directives, brain fuel, SYSTEM line if anything is degraded.
2. **Add TODAY:** if a calendar connector is available (check `brain/config.md` §0 R1 — reads are autonomous by default), append a "TODAY" section: meetings in order, each with one prep line; flag any meeting that deserves a full brief ("want the meeting brief for X?" → `engine/workflows/execution/meeting_brief.md`). No calendar connected → say so in one line, skip gracefully.
3. Close with the single most important thing to protect today (drawn from priorities + calendar collisions).

Keep the whole thing under 60 seconds' read. Log the run per session_start's CHANGELOG step.
