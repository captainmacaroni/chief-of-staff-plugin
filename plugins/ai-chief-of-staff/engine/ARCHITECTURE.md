---
tier: cold
purpose: Full architectural reference for the brain. Load ONLY when editing the brain's structure itself (adding folders, changing conventions, onboarding a contributor). Never load during normal Chief of Staff work.
---

# ARCHITECTURE — How this brain is designed

> Moved out of CLAUDE.md in v3.0.0 to cut per-session context cost. CLAUDE.md is now a router; this file holds the full design.

---

## The organizing model

The mental model has four parts: **Identity, Knowledge, Execution, Connections** — with one refinement: **Execution** breaks into two architecturally distinct primitives — reusable thinking (skills) and executable procedures (workflows).

| Bucket | Folder(s) | What lives here |
|---|---|---|
| **1. Identity** | `brain/identity/` | Who I am, who you are to me, how I communicate |
| **2. Knowledge** | `brain/knowledge/` | Operational context (priorities, people, company, sensitivities, rules) + domain knowledge (domain references, strategic thinking, judgment debiasing) |
| **3. Execution** | `engine/skills/` AND `engine/workflows/` | Skills = reusable thinking (declarative, no side effects). Workflows = executable procedures (active, has outputs). Workflows load skills. |
| **4. Connections** | `brain/connectors/` | What systems you can reach and how |
| **5. Learning** | `brain/learning/` | The feedback loop — CHANGELOG, scheduled review, drift logs, archive |
| **6. Objectives** | `brain/workspaces/` | Living project folders — STATUS, decision log, research digest per objective (v3.0.0) |

### Skills vs. workflows — the architectural distinction

| | Skill (`engine/skills/`) | Workflow (`engine/workflows/`) |
|---|---|---|
| **What it is** | Reusable thinking — principles, rubrics, frameworks | Executable procedure — steps, inputs, outputs |
| **Trigger** | Loaded into context when relevant | Executed step-by-step on command |
| **Form** | Declarative | Procedural |
| **Side effects** | None — pure knowledge | Writes files, calls APIs, updates systems |
| **Reuse** | One skill loaded by many workflows | Built for one specific outcome |
| **Example** | `engine/skills/calendar/triage_principles.md` | `engine/workflows/execution/calendar_audit.md` |

**Composition pattern:** every workflow declares which skills it loads at the top. Write the skill once; use it everywhere a workflow needs that judgment. Full spec: `engine/workflows/workflow_composition_framework.md`.

## Context tiers (v3.0.0)

Every file belongs to a tier. Defaults are set per folder; frontmatter `tier:` overrides.

| Tier | Loaded when | Default for |
|---|---|---|
| `hot` | Every session, at boot | `brain/STATE.md`, `brain/config.md` only. Budget: ≤2k words total. |
| `warm` | When a workflow's manifest declares it, or an MOC line justifies it | `brain/identity/`, `brain/knowledge/` flat files, `engine/skills/`, `engine/workflows/`, `brain/connectors/`, `brain/learning/` logs, `brain/workspaces/*/STATUS.md` |
| `cold` | Only on explicit request or when editing the brain itself | `engine/ARCHITECTURE.md`, `engine/ADVANCED.md`, `workflow_composition_framework.md`, `engine/skills/council/reference/`, `engine/evals/`, archives, `brain/knowledge/strategic_thinking/`, `brain/knowledge/judgment_debiasing/` bodies (their MOC is warm) |

**Budgets:** session boot ≤5k tokens. Any single workflow run ≤15k tokens of brain files including its skills. If a manifest would exceed budget, load MOC lines instead of full files and fetch on demand.

**Load MOCs, not folders.** Never read a knowledge folder wholesale. Every folder has (or gets) an index file (`*_moc.md` or `README.md`) with one-line summaries; load the index, then only the entries that earn it.

## Full directory map

```
ai_chief_of_staff_kit/
├── CLAUDE.md                    ← ROUTER: boot protocol, load discipline, path aliases (engine-owned)
├── README.md                    ← start here (engine-owned)
├── INSTALL.md                   ← install/upgrade contract (engine-owned)
│
├── engine/                      ═ THE KIT — replaced wholesale on upgrade; never edit ═
│   ├── VERSION                  ← installed version (read by update_kit + system_status)
│   ├── ARCHITECTURE.md          ← this file (cold): full design reference
│   ├── ADVANCED.md              ← optional power-ups (cold)
│   ├── KIT_CHANGELOG.md         ← version history
│   ├── migrations/              ← <from>-to-<to>.md steps; only these may touch brain/
│   ├── setup/SKILL.md           ← guided "set me up" onboarding
│   ├── skills/                  ← BUCKET 3a — index: skills_moc.md
│   │   ├── calendar/ communication/ decisions/ knowledge/ meetings/ stakeholders/ council/
│   │   └── operating/           ← capture_gates, confidentiality, drift rubrics + recovery, agent_review
│   ├── workflows/               ← BUCKET 3b — catalog: README.md
│   │   ├── execution/           ← onboarding, session_start/close, calendar_audit, weekly_prep,
│   │   │                           meeting_brief/debrief, inbox_triage, weekly/quarterly_review,
│   │   │                           update_brain, dreaming, error_analysis,
│   │   │                           update_kit, system_status, learning_digest (v3.1.0)
│   │   ├── thinking/            ← convene_council, council_assembly, orchestrated_council, pre_mortem
│   │   ├── drafting/            ← voice_match
│   │   └── workflow_composition_framework.md  ← canonical spec (cold)
│   ├── evals/                   ← binary pass/fail tests per workflow (cold)
│   └── scripts/                 ← kb index build/query, dreaming runner (Advanced tier)
│
└── brain/                       ═ THE PRINCIPAL'S — upgrades never touch it ═
    ├── STATE.md                 ← hot cache: written by session_close, read at boot
    ├── config.md                ← control panel: permission matrix, autonomy, judging, scheduling
    ├── identity/                ← BUCKET 1 — setup, about_me, relationship_with_claude, voice
    ├── knowledge/               ← BUCKET 2 — priorities, commitments, sensitivities, rules,
    │   │                           people, company
    │   ├── decisions/           ← global decision journal (README + raw_log)
    │   ├── personas/            ← council member profiles
    │   ├── domain/              ← bulk-imported references — enter via domain_moc.md
    │   ├── strategic_thinking/  ← 8 mental models — enter via _moc.md (cold bodies)
    │   └── judgment_debiasing/  ← 10 bias profiles — enter via _moc.md (cold bodies)
    ├── workspaces/              ← BUCKET 6 — living objectives (STATUS, CHANGELOG, influences)
    ├── connectors/              ← BUCKET 4 — calendar, email, docs, obsidian (conditional)
    └── learning/                ← BUCKET 5 — README, CHANGELOG, scheduled_review,
                                    Observation_Directives, output/pushback logs, active_tightening,
                                    brain_fuel_LOG, handoffs/ (session handoffs), archive/
```

## The engine/state split (v3.1.0)

The upgrade contract that makes the kit a product:

- **`engine/` is code.** Replaced wholesale by `update_kit.md`. User edits to engine files are unsupported and lost on upgrade — customizations belong in `brain/` (rules, voice, personas) or upstream.
- **`brain/` is data.** No upgrade writes into it except a migration step, shown and confirmed line by line. Rollback = restore old engine; brain stays forward-compatible.
- **Root files** (`CLAUDE.md`, `README.md`, `INSTALL.md`) are engine-owned despite living at root (Cowork reads CLAUDE.md there).
- **Path aliases:** legacy unprefixed references resolve per the table in CLAUDE.md — this makes missed path rewrites non-breaking.
- **Fail loudly:** `system_status.md` is the honesty layer — every promised capability reports ON / CALIBRATING / DEGRADED / OFF with reasons; the boot brief surfaces degradation every session.

## Knowledge quality tiers — full promotion/demotion spec

Every knowledge file carries `quality:` frontmatter. Search weighting: canonical 4.0× · proven 2.0× · candidate 1.0× (default for new notes) · unproven 0.5×.

```yaml
---
quality: candidate
last_validated: YYYY-MM-DD
---
```

Tier movement is governed by these criteria — not by feel. `agent_review.md` Dimension 4 *detects* violations weekly; `quarterly_review.md` Step 4.5 *applies* changes (with principal confirmation).

**Promotion rules:**

| Transition | Required criteria (all must hold) |
|---|---|
| `candidate` → `proven` | (1) Loaded by 5+ workflow runs per CHANGELOG. (2) Zero `[MISS]` entries reference it. (3) ≥30 days since creation. |
| `proven` → `canonical` | (1) Loaded by 3+ different workflows. (2) ≥90 days as `proven` without content revision. (3) Referenced in ≥1 `[DECISION]` outcome later resolved "right call." |
| `unproven` → `candidate` | (1) Loaded by ≥1 workflow run. (2) No `[MISS]` references. (3) ≥14 days since creation. |

**Demotion rules (any one fires):**

| Trigger | Action |
|---|---|
| `[MISS]` with `[FACTUAL]` or `[CONTRADICTION]` sub-tag references the file | Demote one full tier |
| `canonical` not validated in 365 days | Demote to `proven` |
| `proven` not loaded in 180 days | Demote to `candidate` |
| `candidate` not loaded in 90 days | Demote to `unproven` |
| `unproven` not loaded in 90 days | Surface for archive (principal decides) |
| `[QUESTION]` "is X still accurate?" unresolved after 30 days | Demote one tier |

**Edge cases:** re-promoted files reset the clock (prior demotion doesn't count against them). Bulk-imported `brain/knowledge/domain/` files ship as `canonical` (externally validated) and follow the 365-day re-validation rule. `brain/identity/` files are always `canonical` by convention.

## Skills frontmatter convention

Every skill file carries an index block so the agent can scan metadata before loading the body:

```yaml
---
skill_type: [operating | communication | calendar | council | decisions | knowledge | meetings | stakeholders | drafting | thinking | index]
loaded_by: [comma-separated workflow paths, or "many workflows"]
trigger: [1-line: when this skill loads]
summary: [1-2 sentences: what this skill provides]
context_cost: [low | medium | high]
---
```

The `summary` field populates `engine/skills/skills_moc.md`. When adding a skill: frontmatter first, then a row in the MOC.

## Write-side discipline (v3.0.0)

- **Word caps.** Operational files may declare `max_words:` in frontmatter. `update_brain.md` refuses to append past cap without condensing first.
- **Rotation.** Quarterly review archives not just `brain/learning/CHANGELOG.md` but also `brain_fuel_LOG.md`, `pushback_log.md`, `output_log.md`, and `brain/knowledge/decisions/raw_log.md` — keep the last 30 days hot, move the rest to `brain/learning/archive/`.
- **Summarize-on-write.** When a log entry supersedes an older one, collapse the old entry to a single line.
- **Onboarding writes thin.** Bootstrapped brain/identity/knowledge files are capped at ~150 words; depth accrues through the learning loop, not the interview.

## Foundations & references

- **Workflow Composition Framework** — canonical workflow structure spec (`engine/workflows/workflow_composition_framework.md`)
- **Skills vs Workflows field note** — the declarative/procedural split
- **Anthropic's CLAUDE.md convention** — project-level instruction files
- **Tiago Forte's PARA** — organizing knowledge by purpose; `brain/workspaces/` ≈ Projects
- **David Allen's GTD weekly review** — the learning loop cadence
- **Gary Klein's pre-mortem**; **Bezos two-way doors / Munger second-order thinking**; **PDCA**
- **chief-of-staff-macos kit (v3.0.0 merge donor)** — objective workspaces model and per-action permission matrix
