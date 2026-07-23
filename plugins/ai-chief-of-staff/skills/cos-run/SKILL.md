---
name: cos-run
description: Run any AI Chief of Staff workflow by name. Use when the user says "run my calendar audit", "triage my inbox", "prep my week", "brief me on [meeting]", "debrief [meeting]", "run my weekly review", "quarterly review", "what did you learn this week" / "learning digest", "run dreaming", "draft this in my voice", or "update the brain" / asks to add something to their Chief of Staff's memory.
---

# Chief of Staff — Run a Workflow

**Path resolution:** plugin root is two directories above this file; `engine/...` resolves there, `brain/...` resolves in the user's project folder. If no `brain/` exists → offer cos-setup and stop.

## Steps

1. **Match the request to a workflow.** Catalog: `engine/workflows/README.md`. Common mappings — calendar audit → `execution/calendar_audit.md`; inbox triage → `execution/inbox_triage.md`; week prep → `execution/weekly_prep.md`; meeting brief/debrief → `execution/meeting_brief.md` / `execution/meeting_debrief.md`; weekly review → `execution/weekly_review.md` (leads with the learning digest); learning digest alone → `execution/learning_digest.md`; quarterly review → `execution/quarterly_review.md`; brain update → `execution/update_brain.md`; dreaming → `execution/dreaming.md`; council → `thinking/convene_council.md` (lightweight) or `thinking/orchestrated_council.md` (full, subagents); pre-mortem → `thinking/pre_mortem.md`; voice drafting → `drafting/voice_match.md`.
2. **Load only the workflow file + the skills its manifest declares.** Respect the load discipline: MOCs not folders, ≤15k tokens of kit/brain files per run.
3. **Check permissions first.** `brain/config.md` §0 governs every side-effecting step — reads autonomous, writes gated unless a row says otherwise.
4. **Execute the workflow's steps exactly**, including its final CHANGELOG entry to `brain/learning/CHANGELOG.md`. Update any touched workspace's `brain/workspaces/<slug>/STATUS.md`.
