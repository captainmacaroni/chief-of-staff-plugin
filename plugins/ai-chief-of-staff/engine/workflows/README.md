# Workflows

> **Executable procedures.** Active. Procedural. Has side effects.

---

## What a workflow is

A **workflow** is a structured plan to produce a specific outcome: defined inputs, ordered steps, human checkpoints, and outputs. Workflows orchestrate skills (`../skills/`) — they're the recipe; skills are the ingredients and the chef's training.

**A workflow answers:** "How do I produce Y?"

A workflow has side effects: writes files, calls APIs, updates systems, drafts artifacts, returns reports.

**Two standing obligations (v3.0.0):** before any side-effecting action, check the permission matrix in `brain/config.md` §0. And any workflow that touches an active objective updates its `brain/workspaces/<slug>/STATUS.md` (session_close Step 4.5 is the backstop, not the primary).

> Rule of thumb: if you're describing **how to produce** something → write a workflow. If you're describing **how to think about** something → write a skill (see `../skills/`). If a workflow has only one step and loads no skills, it's probably a skill in disguise.

---

## How workflows are structured

Every workflow file follows this shape:

```markdown
# [Workflow Name]

> One-line description.

## Loads skills
- engine/skills/[path] — what this skill contributes
- engine/skills/[path] — what this skill contributes

## Loads brain context
- brain/knowledge/[file] — why it's needed
- brain/identity/[file] — why it's needed

## Reads connectors (if applicable)
- brain/connectors/[file] — what data the workflow pulls

## Writes to (if applicable)
- [file paths the workflow modifies]

## Trigger
When I say "[phrase]" or similar, run this workflow.

## Steps
1. [Step]
2. [Step]
...

## Output format
[What the result looks like]

## Rules
- [Hard rule]
- [Hard rule]
```

The **Loads skills** declaration is the most important line in a workflow. It makes the composition explicit — anyone reading the workflow can see which thinking modules shape it.

The structure shown above is a **simplified starting template.** For workflows you intend to run regularly, follow the full canonical structure in `workflow_composition_framework.md` (see next section).

---

## The Workflow Composition Framework — canonical reference

`workflow_composition_framework.md` (in this folder) is the canonical specification for how to design, document, and maintain workflows. It is the most important file in this folder. Read it before writing any new workflow you intend to run regularly.

What's in it:

| Part | What it covers |
|------|----------------|
| **Part 1 — Principles** | Why composition matters. The three properties (skill independence, emergent value, workflow-level orchestration). The composition hierarchy. |
| **Part 2 — Workflow Anatomy** | The 7 required sections of a full workflow file (header block, purpose, steps, manifest, boundaries, output spec, calibration log). |
| **Part 3 — Composition Manifest** | The three-tier structure (always-load / conditional-load / never-load). Sequence positions (1-first foundation, 2-middle execution, 3-last quality). Authority hierarchy for conflicting skills. |
| **Part 4 — Skill File Standards** | What a well-formed skill looks like (frontmatter, structure, the compiled-skill pattern). |
| **Part 5 — Maintenance Protocol** | New skill integration rule. Calibration cadences. File migration checklist. Stress testing before production. |
| **Part 6 — Building Composition From Scratch** | 6-step process to derive workflows from a library of skills you already have. |
| **Part 7 — Multi-Agent Orchestration** | How this framework extends when you graduate from single-agent composition to multi-agent systems. |
| **Appendix A** | Worked examples for LinkedIn posts, prospect deep-dives, and LinkedIn inbound responses. |
| **Appendix B** | Quick-reference completeness checklist for auditing any workflow. |

When the framework says something different from what you see in the existing simplified workflow files in this template, **the framework wins.** The simplified versions are starting templates; the framework is the canonical spec.

---

## The workflow inventory

### execution/ — Chief of Staff jobs

| File | What it produces | Trigger phrases |
|------|------------------|-----------------|
| `execution/onboarding.md` | First-run setup — asks tooling choice, timezone, working style, top priorities; writes brain/identity/setup.md + brain/identity/about_me.md + brain/identity/relationship_with_claude.md + brain/knowledge/priorities.md | "Set me up" / "Run onboarding" / auto-detected when setup.md is blank |
| `execution/session_start.md` | Boot brief — checks setup.md first, then reads Observation Directives, pending CHANGELOG, priorities, overdue commitments; delivers "here's where we are" in <60s | "Boot up" / "Where are we?" / "Catch me up" / auto at session open |
| `execution/session_close.md` | Session wrap-up — fires Gates B–D, logs new commitments, drafts CHANGELOG entries, writes handoff file for dreaming | "Wrap up" / "Close session" / "Write the handoff" |
| `execution/calendar_audit.md` | Flagged audit of the next 14 days — push, convert, delegate, keep recommendations | "Run my Calendar Audit" / "Audit my calendar" |
| `execution/weekly_prep.md` | Sunday/Monday brief on the week ahead | "Prep my week" / "What's on this week?" |
| `execution/meeting_brief.md` | One-page brief on a specific meeting | "Brief me on the [meeting name]" |
| `execution/meeting_debrief.md` | Post-meeting capture — extracts decisions, commitments, people intel, open questions; files to raw_log.md, commitments.md, people.md | "Debrief [meeting name]" / "Log the [meeting name] meeting" |
| `execution/inbox_triage.md` | Structured inbox pass — classifies email into Act/Decide/Intel/FYI/Noise; files commitments; flags decisions | "Triage my inbox" / "Process my email" |
| `execution/weekly_review.md` | GTD-style weekly review — closes open loops, runs agent audit, checks priorities + rules + directives | "Weekly review" / "Run my weekly review" |
| `execution/quarterly_review.md` | Full quarterly audit — decision review, brain staleness check, priorities reset, commitment archive, people map refresh | "Quarterly review" / "Run my quarterly review" |
| `execution/update_brain.md` | Conversational brain update — finds target file, drafts change, asks confirmation, writes, logs to CHANGELOG | "Add [X] to my brain" / "Update [target]" |
| `execution/dreaming.md` | Scheduled overnight synthesis pass — ingests brain state, finds patterns, generates hypotheses, stress-tests them, writes Observation Directives + Dream Log + CHANGELOG entries | "Run dreaming" / "Run the overnight pass" / cron at 5:00am |
| `execution/error_analysis.md` | Front-end of the learning loop — clusters accumulated `[MISS]` entries into failure modes and proposes new eval cases, watch-directives, or rule changes (proposes only) | "Run error analysis" / "Analyze my misses" |

### thinking/ — Council / critical thinking jobs

| File | What it produces | Trigger phrases |
|------|------------------|-----------------|
| `thinking/convene_council.md` | Lightweight single-agent council: panel reaction from manually defined personas, disagreement identification, named assumption, one question | "Convene my Council" / "Run this past the Council" |
| `thinking/council_assembly.md` | Assembled panel for a specific decision: extracts topic context, runs domain research, matches stored personas, constructs new ones, proposes panel for approval, persists new personas | "Assemble my council for [X]" / "Build a panel for this decision" |
| `thinking/orchestrated_council.md` | Full orchestrated council: parallel subagents per persona + orchestrator rubric evaluation + one clarifying question + final report with synthesis, considerations, and recommendation. Cowork-specific (uses Agent tool). | "Run the orchestrated council on [X]" / "Convene the full council" |
| `thinking/pre_mortem.md` | A pre-mortem report — 5–7 failure narratives, where you're blind, tripwires | "Run a pre-mortem on this" |

### drafting/ — Voice work

| File | What it produces | Trigger phrases |
|------|------------------|-----------------|
| `drafting/voice_match.md` | Text drafted in my voice using `brain/identity/voice.md` and `engine/skills/communication/executive_voice.md` | "Draft this in my voice" |
| `drafting/voice_framework_extraction.md` | Falsifiable voice spec extracted from 90 days of sent email — quantitative profile per register, hard rules with verbatim examples, anti-patterns, validation; writes the canonical `brain/identity/voice.md` | "Extract my voice framework" / "Analyze my voice" |

### Reference (not a runnable workflow)

| File | What it provides |
|------|------------------|
| `workflow_composition_framework.md` | The canonical specification for workflow file structure, composition manifests, sequence logic, maintenance protocol, and stress testing. Read before writing any new workflow. |

---

## How workflows depend on skills

Quick map — which skills get loaded by which workflows:

| Skill | Loaded by |
|-------|-----------|
| `engine/skills/calendar/triage_principles.md` | calendar_audit, weekly_prep |
| `engine/skills/communication/executive_voice.md` | weekly_prep, meeting_brief, voice_match, voice_framework_extraction |
| `engine/skills/council/knowledge_load.md` | council_assembly, orchestrated_council |
| `engine/skills/decisions/council_design.md` | convene_council |
| `engine/skills/decisions/quality_checklist.md` | calendar_audit, weekly_prep, convene_council, pre_mortem, orchestrated_council, dreaming |
| `engine/skills/knowledge/search.md` | knowledge_load (via council_assembly + orchestrated_council), dreaming |
| `engine/skills/meetings/hygiene_rubric.md` | calendar_audit, meeting_brief |
| `engine/skills/operating/agent_review.md` | weekly_review, quarterly_review |
| `engine/skills/operating/confidentiality.md` | weekly_prep, meeting_brief, meeting_debrief, inbox_triage, update_brain, voice_match, voice_framework_extraction, session_close, quarterly_review |
| `engine/skills/stakeholders/mapping.md` | weekly_prep, meeting_brief, meeting_debrief, inbox_triage, convene_council, pre_mortem |

Notice: every skill is loaded by 2+ workflows. That's the test — if a skill is loaded by only one workflow, it should probably be inlined into that workflow. (`knowledge_load` is the current exception — it's architecturally distinct enough to warrant a standalone skill even with two consumers. `search.md` is loaded directly by `dreaming` and indirectly via `knowledge_load` — this two-path pattern is intentional.)

---

## Universal CHANGELOG requirement

**Every workflow must append a CHANGELOG entry when it completes.** No exceptions. Each workflow file contains a dedicated "Log to CHANGELOG" section as its final step. This is how the audit trail stays complete, how dreaming knows what happened, and how the Friday review has something to act on.

When writing a new workflow: the "Log to CHANGELOG" section is required — as mandatory as the trigger and output spec.

---

## How to add a new workflow

The full process. Each step references the canonical framework where applicable.

1. **Confirm it's a workflow, not a skill.** Apply the rule of thumb above. If it describes how to *think* about something, it's a skill — write it in `../skills/` instead.

2. **Read `workflow_composition_framework.md`** if you haven't recently. Especially Part 2 (Workflow Anatomy) and Part 3 (Composition Manifest).

3. **Pick the right subfolder** (`execution/`, `thinking/`, `drafting/`), or propose a new one via the changelog if none fit.

4. **Write the workflow file** following the canonical structure from the framework:
   - **Header block** — YAML frontmatter with `workflow_type`, `trigger`, `owner`, `last_calibrated`, `task_type`, `estimated_context_cost`
   - **Purpose statement** — one testable sentence
   - **Steps** — each with action / skills loaded / input / output / checkpoint
   - **Composition manifest** — three tiers (always-load ≤4 skills, conditional-load ≤6 skills with testable triggers, never-load with rationale)
   - **Boundaries** — what's automatic vs. what needs human approval, each with a WHY
   - **Output specification** — format, location, naming convention, downstream consumers
   - **Calibration log** — even empty, the structure must exist

5. **If you're using a skill that doesn't exist yet, write the skill first.** Follow Part 4 (Skill File Standards) for what a well-formed skill looks like. Apply the new-skill integration rule (Part 5.1) before considering the skill complete.

6. **Stress test the workflow end-to-end** before it counts as production-ready. See Part 5.5 of the framework for the stress test protocol. This catches structural issues that calibration won't.

7. **Add the workflow to the inventory** in this README + the dependency map.

8. **Log the addition** via `brain/learning/CHANGELOG.md`.

9. **Set the calibration cadence** per Part 5.2 (daily → every 2 weeks; weekly → monthly; monthly → quarterly). Without an active calibration schedule, the workflow will calcify.

---

## Foundations

The engine/skills/workflows distinction comes from a **field note on AI Agent Primitives**. The composition pattern (workflows load skills) is a common internal pattern for knowledge-base systems.

The canonical specification — `workflow_composition_framework.md` — is the DL framework for building, documenting, and maintaining workflow systems. It applies whether you're working in this brain or in any other workflow library.
