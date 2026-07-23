---
name: cos-council
description: Pressure-test a decision through the Chief of Staff's Council — a standing panel of perspectives — or a pre-mortem. Use when the user says "convene my council", "run this by the council", "pressure-test this decision", "stress-test my thinking", "devil's advocate this", "run a pre-mortem", or asks for structured challenge on a real decision.
---

# Chief of Staff — Council

**Path resolution:** plugin root is two directories above this file; `engine/...` resolves there, `brain/...` resolves in the user's project folder. If no `brain/` exists → offer cos-setup and stop.

## Steps

1. **Pick the mode** (confirm with the user if ambiguous):
   - Quick challenge on a decision → `engine/workflows/thinking/convene_council.md` (lightweight, single-agent).
   - Full council with persistent personas and independent panelists → `engine/workflows/thinking/council_assembly.md` (build/match the panel from `brain/knowledge/personas/`) then `engine/workflows/thinking/orchestrated_council.md` (parallel subagents + orchestrator rubric).
   - "What would make this fail?" → `engine/workflows/thinking/pre_mortem.md`.
2. **Execute the workflow exactly**, loading only its declared skills (council design, quality checklist, knowledge_load for domain research, relevant `brain/knowledge/strategic_thinking/` and `judgment_debiasing/` files via their `_moc.md`).
3. **File the outcome:** decision + reasoning to `brain/knowledge/decisions/raw_log.md` (and the objective's workspace CHANGELOG if objective-bound), panelist outputs to `brain/learning/output_log.md`, CHANGELOG entry per the workflow's final step.

Council output is challenge, not comfort — if every panelist agrees, say so and flag it as a persona-collapse signal.
