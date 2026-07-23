# Skills

> **Reusable thinking.** Declarative knowledge that workflows load when relevant.

---

## What a skill is

A **skill** is a self-contained module of thinking — principles, rubrics, frameworks, anti-patterns. Passive. Declarative. Loaded on demand.

Skills don't *do* anything on their own. They shape how the AI reasons when a workflow loads them.

**A skill answers:** "How should I think about X?"

A **workflow** (see `engine/workflows/`) is the active counterpart — an executable procedure with defined steps, inputs, outputs, and side effects. Workflows orchestrate skills; skills don't execute on their own.

> Rule of thumb: if you're describing **how to think** about something → write a skill. If you're describing **how to produce** something → write a workflow. If a workflow has only one step and loads no skills, it's probably a skill in disguise.

---

## How skills compose with workflows

Each workflow file declares which skills it loads at the top:

```
## Loads skills
- engine/skills/calendar/triage_principles.md
- engine/skills/stakeholders/mapping.md
- engine/skills/communication/executive_voice.md
```

The same skill can be loaded by multiple workflows. `calendar/triage_principles.md` is loaded by `calendar_audit`, `weekly_prep`, and `meeting_brief` — write it once, use it everywhere.

---

## The skills inventory

### communication/
| File | What it covers |
|------|----------------|
| `executive_voice.md` | Universal principles of executive voice — what to do, what to avoid, the AI-slop tells. Pairs with `brain/identity/voice.md` (your specific voice). |

### calendar/
| File | What it covers |
|------|----------------|
| `triage_principles.md` | The hierarchy for calendar decisions: priorities first, focus second, relationships third. The protect / decline / batch / delegate framework. |

### stakeholders/
| File | What it covers |
|------|----------------|
| `mapping.md` | RACI principles, influence vs. authority, who needs prep vs. who needs the recap. |

### meetings/
| File | What it covers |
|------|----------------|
| `hygiene_rubric.md` | What a good meeting requires: agenda, owner, decision needed, follow-ups, time-to-value. The anti-patterns. |

### decisions/
| File | What it covers |
|------|----------------|
| `quality_checklist.md` | Reversibility, options canvassed, sunk-cost guard, second-order effects, when to trigger pre-mortem vs. Council. |
| `council_design.md` | How to design a strong Council panel: specific personas, rotating sixth chair, the disagreement-as-signal pattern. |

### operating/
| File | What it covers |
|------|----------------|
| `confidentiality.md` | Information categories — shareable / principal-only / never-leaves — and how to handle each. |
| `agent_review.md` | Agent self-audit across 6 dimensions: capture gate adherence, CHANGELOG discipline, claim integrity, quality tier honesty, commitment tracking, decision logging. Loaded by weekly_review and quarterly_review. |

### brain/knowledge/
| File | What it covers |
|------|----------------|
| `search.md` | Semantic KB search — quality-weighted and recency-adjusted retrieval over brain knowledge files. Scoring formula: `cosine_similarity × quality_weight × recency_factor`. Quality tiers: canonical (4×) / proven (2×) / candidate (1×) / unproven (0.5×). Falls back to lexical grep if no index. Loadable by any workflow that needs to pull relevant context before acting. Uses `engine/scripts/kb_index_build.py` and `engine/scripts/kb_index_query.py`. |

### council/
| File | What it covers |
|------|----------------|
| `knowledge_load.md` | How to research a decision topic — web search + repo search strategy (loads `engine/skills/knowledge/search.md` for semantic retrieval), source tier hierarchy, synthesis format. Produces a domain briefing that calibrates council personas and informs the orchestrator. Loaded by `council_assembly` and `orchestrated_council`. |
| `reference/` | Source documents from the Advanced Capabilities package (KB Auto-Capture, Dreaming, Advanced KB Search, Dynamic Council). Reference only — the the kit implementations supersede them. |

---

## How to add a new skill

1. Decide if it's actually a skill (thinking) and not a workflow (doing). Apply the rule of thumb above.
2. Pick the right subfolder, or propose a new one via the changelog.
3. Write it: principles, rubrics, anti-patterns. **No steps. No triggers. No outputs.**
4. Add it to the inventory above.
5. Update the workflows that should load it (add to their `Loads skills` declaration).
6. Log the addition via `brain/learning/CHANGELOG.md`.

---

## The skill template

```markdown
# [Skill Name]

> [One-sentence description.]

## Principles
- [Principle — declarative, not procedural]
- [Principle]

## Rubric (if applicable)
[A framework, scorecard, or checklist that helps apply the principles in practice]

## Anti-patterns
- [What to avoid + why]
- [What to avoid + why]

## Examples
[Worked examples that illustrate the principles in action]

## Loaded by
- engine/workflows/[path]
- engine/workflows/[path]
```

---

## Foundations

The engine/skills/workflows distinction comes from a **field note on AI Agent Primitives**. The pattern splits `engine/skills/` (declarative modules) from `engine/workflows/` (procedural specs).
