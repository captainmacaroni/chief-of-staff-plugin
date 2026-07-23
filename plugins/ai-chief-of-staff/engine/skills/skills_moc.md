---
skill_type: index
loaded_by: engine/workflows/README.md (referenced), CLAUDE.md (referenced)
trigger: any time the agent or principal needs to browse the skills library — what's available, what's loaded by what, what costs what to load
summary: Map-of-content for the skills library. Groups skills by category with one-line summaries pulled from each file's `summary:` frontmatter. The entry point for the library as it grows past ~30 entries.
context_cost: low
---

# Skills Library — Map of Content

> The skills library has grown past the point where `engine/skills/README.md` is enough on its own. This MOC groups every skill by category with a one-line summary, the workflows that load it, and its rough context cost. Browse here first, then load the specific skill file.
>
> **Convention:** each skill file carries a frontmatter index block (`skill_type`, `loaded_by`, `trigger`, `summary`, `context_cost`). This MOC is generated against those fields — when you add a new skill, add the index block first and then add the file to the right category section below.
>
> **⚠ Backward compatibility requirement.** Every new skill file MUST include the 5-field frontmatter block. Workflows that load skills (voice_match, weekly_review, quarterly_review, etc.) expect the metadata to be present. A skill file without frontmatter is invisible to the indexing layer — it can still be Read directly, but it won't be discoverable via this MOC and won't surface in agent context-budget decisions. If you find a skill without frontmatter, add it. If you add a skill without frontmatter, it doesn't fully exist.

---

## How to browse

- **By category:** scan the section headers below.
- **By workflow:** if you're trying to figure out which skills a workflow loads, the `loaded_by` field of each skill tells you. The reverse query (workflow → skills) is in each workflow's `Loads skills` header.
- **By context cost:** if context budget matters, the `context_cost` field flags `low` / `medium` / `high`. Most skills are `low` or `medium`. The drift-detection rubric skills are `high` because they contain extensive rubrics.

---

## operating/ — process hygiene, drift detection, recovery

The largest category. Houses the brain's self-audit and drift detection infrastructure (Stages 1–3 of the silent failure detection plan).

| Skill | Summary | Loaded by | Cost |
|---|---|---|---|
| [`operating/confidentiality.md`](operating/confidentiality.md) | Three categories — shareable / principal-only / never-leaves. Determines what goes in handoffs, output_log, brain files. | many workflows | low |
| [`operating/capture_gates.md`](operating/capture_gates.md) | Full spec of capture Gates A–D — triggers, exclusions, actions. Compact table lives in CLAUDE.md; this is the edge-case authority. | session_close, update_brain, meeting_debrief, inbox_triage | medium |
| [`operating/agent_review.md`](operating/agent_review.md) | 6-dimension agent self-audit (capture gates, CHANGELOG, accuracy, quality tier honesty, commitments, decisions). PASS/NEEDS ATTENTION/SYSTEMIC ISSUE. | weekly_review, quarterly_review | medium |
| [`operating/drift_check.md`](operating/drift_check.md) | Generic LLM-judge engine for output-quality drift. Cross-model directive. Loads rubric as runtime parameter. | weekly_review, quarterly_review | high |
| [`operating/drift_recovery.md`](operating/drift_recovery.md) | Soft auto-tightening protocol. Recovery shape varies by failure mode. Mandatory `[DRIFT-RECOVERY]` logging. | drift_check, weekly_review | high |
| [`operating/voice_rubric.md`](operating/voice_rubric.md) | 6-dim voice drift rubric (register, cadence, banned phrases, anti-patterns, similarity, authenticity). Banned phrase = automatic SEVERE. | drift_check | medium |
| [`operating/persona_collapse_rubric.md`](operating/persona_collapse_rubric.md) | 5-dim rubric for Mode 3 Council distinctiveness. SEVERE on distinctiveness ≤ 2 or disagreement = 1. | drift_check | medium |
| [`operating/pushback_rubric.md`](operating/pushback_rubric.md) | Pushback decay — 5-criterion definition + cross-model counting + 4-week baseline + trend rubric. Two-HEALTHY expiry. | drift_check, session_close | high |
| [`operating/capture_decay_rubric.md`](operating/capture_decay_rubric.md) | 4-dim counts-based capture gate decay (CHANGELOG/commitments/decisions/people per session). No LLM-judge. Any dim=1 → SEVERE. | weekly_review, quarterly_review | medium |
| [`operating/knowledge_staleness_rubric.md`](operating/knowledge_staleness_rubric.md) | 5-dim date-math staleness check. Half-lives sourced from brain/knowledge/search.md. Aggregate = worst dimension. | weekly_review, quarterly_review | medium |

---

## communication/ — voice and drafting

| Skill | Summary | Loaded by | Cost |
|---|---|---|---|
| [`communication/executive_voice.md`](communication/executive_voice.md) | Universal principles of executive voice + anti-pattern catalog (em-dashes, list-of-three closers, generic openers). Meta-layer that brain/identity/voice.md calibrates. | voice_match, meeting_brief, weekly_prep | low |

---

## calendar/ — meeting decisions

| Skill | Summary | Loaded by | Cost |
|---|---|---|---|
| [`calendar/triage_principles.md`](calendar/triage_principles.md) | Five-tier hierarchy (protect / decline / batch / delegate / keep) for evaluating meeting requests against priorities. | calendar_audit, weekly_prep | low |

---

## meetings/ — meeting quality

| Skill | Summary | Loaded by | Cost |
|---|---|---|---|
| [`meetings/hygiene_rubric.md`](meetings/hygiene_rubric.md) | Five-part rubric (agenda, owner, decision, follow-ups, time-to-value) for assessing whether a meeting earned its slot. | meeting_brief, meeting_debrief, calendar_audit | low |

---

## decisions/ — decision quality and Council design

| Skill | Summary | Loaded by | Cost |
|---|---|---|---|
| [`decisions/quality_checklist.md`](decisions/quality_checklist.md) | Five-factor checklist: reversibility, options, sunk cost, second-order effects, evidence quality. Decision quality independent of outcome. | orchestrated_council, pre_mortem, meeting_debrief | medium |
| [`decisions/council_design.md`](decisions/council_design.md) | Principles for designing a Council that pressure-tests rather than confirms — codified priors, mandatory dissent, cross-domain diversity. | council_assembly, orchestrated_council | medium |

---

## council/ — Council-specific helpers

The Council subsystem has its own skill plus a reference subdirectory of design docs.

| Skill | Summary | Loaded by | Cost |
|---|---|---|---|
| [`council/knowledge_load.md`](council/knowledge_load.md) | How to research a decision topic — what to search, source priority, synthesis pattern. Loads brain/knowledge/search.md for the repo search step. | council_assembly, orchestrated_council | medium |

The `council/reference/` subdirectory contains the Advanced Capabilities package (KB auto-capture, dreaming introspection, advanced KB search, dynamic council). These are reference docs, not callable skills — see `council/reference/README.md` for context.

---

## brain/knowledge/ — retrieval

| Skill | Summary | Loaded by | Cost |
|---|---|---|---|
| [`brain/knowledge/search.md`](brain/knowledge/search.md) | Semantic search with quality-tier weighting + recency decay. Authoritative source for tier half-lives. Falls back to grep when no index. | council/knowledge_load, dreaming | medium |

---

## stakeholders/ — people-mapping

| Skill | Summary | Loaded by | Cost |
|---|---|---|---|
| [`stakeholders/mapping.md`](stakeholders/mapping.md) | RACI + influence-vs.-authority framework for mapping who's involved in a decision. | meeting_brief, meeting_debrief, orchestrated_council | low |

---

## Quick reference — workflows → skills

Reverse index. Common workflows and what they typically load:

| Workflow | Skills it usually loads |
|---|---|
| `weekly_review.md` | agent_review, drift_check, drift_recovery, voice_rubric, persona_collapse_rubric, pushback_rubric, capture_decay_rubric, knowledge_staleness_rubric, confidentiality |
| `quarterly_review.md` | agent_review, confidentiality, brain/knowledge/search, knowledge_staleness_rubric, capture_decay_rubric, pushback_rubric, voice_rubric |
| `session_start.md` | confidentiality |
| `session_close.md` | confidentiality, pushback_rubric |
| `voice_match.md` | executive_voice, confidentiality |
| `meeting_brief.md` | executive_voice, hygiene_rubric, stakeholders/mapping, confidentiality |
| `meeting_debrief.md` | hygiene_rubric, quality_checklist, stakeholders/mapping, confidentiality |
| `calendar_audit.md` | triage_principles, hygiene_rubric |
| `council_assembly.md` | knowledge_load, council_design |
| `orchestrated_council.md` | knowledge_load, council_design, quality_checklist, stakeholders/mapping |
| `pre_mortem.md` | quality_checklist |
| `dreaming.md` | brain/knowledge/search |

---

## Adding a new skill

1. Decide the category (or create one). Match an existing subfolder if possible — sprawl is the failure mode.
2. Add the frontmatter index block at the top:
   ```yaml
   ---
   skill_type: [category]
   loaded_by: [workflow paths]
   trigger: [when this loads]
   summary: [1-2 line description]
   context_cost: low | medium | high
   ---
   ```
3. Add a row to the relevant category table in this MOC.
4. If the skill replaces or supersedes another skill, note the relationship in the summary.
5. Add the skill to the `Loads skills` header of any workflow that uses it.

---

## When this MOC will need restructuring

A skill library stays easy to navigate up to ~30 entries. When your count crosses ~25, consider:

- Splitting `operating/` (currently 9 entries) by sub-purpose: `operating/audit/`, `operating/drift/`, `operating/recovery/`
- Adding cross-cutting MOCs for specific concerns (e.g., `engine/skills/by_workflow.md` if the workflow → skills reverse index gets large)
- Adding a `Loaded by drift_check` quick-reference since the rubric files all share this relationship
