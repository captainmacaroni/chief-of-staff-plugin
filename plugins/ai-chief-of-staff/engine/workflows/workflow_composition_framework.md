# Workflow Composition Framework

A framework for building, documenting, and maintaining AI workflow systems where skills compose into task-specific reasoning chains. Designed as a personal reference and future foundation for agent orchestration.

---

## Part 1: Principles

### 1.1 What Composition Solves

A general-purpose LLM can do many things adequately. It cannot do specific complex tasks at expert level without being told *how to think about this particular kind of problem*. A skill file is a thinking framework compressed into text. Composition is assembling the right combination of thinking frameworks for a given task.

### 1.2 Three Properties of Strong Composition

Every composition model must satisfy all three:

**P1: Skill Independence.** Each skill is self-contained and single-purpose. It does one thing well and makes no assumptions about what other skills are loaded alongside it. A skill that references or depends on another skill by name is a coupled skill — refactor it into either a standalone skill or merge them into a compiled skill.

**P2: Emergent Value.** The combination produces something the individual skills cannot. If loading Skill A + Skill B produces the same quality as loading only Skill A, then Skill B is either redundant for this task or the skills aren't interacting. Test for this: remove one skill from a chain and see if output quality drops. If it doesn't, that skill doesn't belong in the chain.

**P3: Workflow-Level Orchestration.** Individual skills don't know about each other. Workflows know exactly which skills to combine, in what order, and under what conditions. Composition logic lives in workflows, never in skills.

### 1.3 The Composition Hierarchy

```
Task Type (what you're doing)
  └── Workflow (how it gets done — steps, checkpoints, outputs)
        └── Composition Manifest (which skills load, when, and why)
              └── Individual Skills (single-purpose thinking frameworks)
                    └── Context Files (facts and reference data)
                          └── Influence Files (reasoning priming — worldview, not instructions)
```

Each level depends on the levels below it. Each level is documented separately but connected via explicit references.

---

## Part 2: Workflow Anatomy

Every workflow file must contain these seven sections. No exceptions. A workflow missing any section is incomplete and should be flagged.

### Section 1: Header Block

```yaml
---
workflow_type: [execution | research | creation | analysis | communication]
trigger: "The exact phrase or condition that activates this workflow"
owner: [who maintains this workflow]
last_calibrated: [date of last calibration cycle]
task_type: [the repeating task category this serves]
estimated_context_cost: [low <5K tokens | medium 5-15K | high 15K+]
---
```

**Why `workflow_type` matters:** Different types have different composition patterns.
- `execution` workflows (prospect deep-dive, deal update) are sequential — skills fire in strict order.
- `research` workflows (competitor analysis, market sizing) are exploratory — skills may fire in parallel or iteratively.
- `creation` workflows (content drafting, deck building) are layered — domain skills first, craft skills second, quality skills last.
- `analysis` workflows (pipeline review, strategic assessment) are convergent — multiple frameworks applied to the same input.
- `communication` workflows (outreach, responses) are audience-shaped — skill selection depends on who receives the output.

**Why `estimated_context_cost` matters:** Every skill loaded consumes context window. A workflow that loads 8 skills at once may degrade quality on a smaller context model. Cost awareness forces you to be disciplined about what's actually needed versus nice-to-have.

### Section 2: Purpose Statement

One sentence. What this workflow accomplishes and for whom.

```
PURPOSE: Generate a fully qualified prospect profile with scoring, 
stakeholder map, methodology recommendation, and draft outreach plan 
for the principal's review before first contact.
```

**Test:** If someone reads only this sentence, do they know whether this workflow applies to their current task? If not, rewrite it.

### Section 3: Steps

Numbered sequence of what happens. Each step has:

```markdown
### Step N: [Name]

**Action:** What happens in this step (1-2 sentences)
**Skills loaded:** [list — from the Composition Manifest]
**Input:** What this step needs from previous steps or from the user
**Output:** What this step produces (specific artifact, not vague "analysis")
**Checkpoint:** [none | self-review | human-review]
**Checkpoint criteria:** [if human-review: what specifically must be approved before proceeding]
```

**Rules for steps:**
- Each step produces a *concrete artifact* (a document section, a score, a draft, a decision). "Think about the problem" is not a step.
- Steps with `human-review` checkpoints are hard stops. The workflow does not proceed until approval. This is not optional politeness — it's architectural.
- If a step requires more than 3 skills, consider splitting it into sub-steps. Overloaded steps produce muddy output because the LLM is juggling too many frameworks simultaneously.

#### Conditional Steps

Some steps only execute when a trigger condition is met. This is different from conditional *skills* (which change how a step executes) — a conditional step changes *whether* a step executes at all.

Add a trigger field to conditional steps:

```markdown
### Step N: [Name]

**Trigger:** [condition that must be true for this step to execute — if false, skip entirely]
**Skip behavior:** [what happens to downstream steps when this is skipped]
**Action:** ...
```

**Common patterns for conditional steps:**
- **Post-approval optional additions:** The core deliverable is approved, then an optional enhancement is proposed. The human can decline, and the deliverable ships without it. (Example: proposing an infographic after newsletter text is locked.)
- **Exception handling:** A step that fires only when an earlier step detects an anomaly. (Example: a data quality review that fires only when enrichment contradicts input data.)
- **Override at intake:** An input provided during the first step causes a later step to be skipped because its function was already handled. (Example: user provides custom content that replaces a section the workflow would normally generate.)

**Rule:** Every conditional step must document its skip behavior — what happens downstream when the step doesn't fire. If skipping a step leaves a gap in the output (an empty section, a missing artifact), the skip behavior must address it (remove the section, insert a placeholder, use a default).

### Section 4: Composition Manifest

The core of the framework. Documented separately in Part 3 below due to its importance.

### Section 5: Human-in-the-Loop Boundaries

Explicit two-column specification:

```markdown
## Boundaries

### What the system does automatically
- [specific action 1]
- [specific action 2]

### What requires human input or approval
- [specific decision 1] — WHY: [reason this can't be automated]
- [specific decision 2] — WHY: [reason this can't be automated]
```

**Rule:** Every boundary must have a WHY. "The principal needs to approve" is not sufficient. "The principal needs to approve because outreach tone reflects their personal brand and any misfire damages relationship trust" is sufficient. The WHY prevents boundary erosion — without it, someone will eventually automate the checkpoint because it "seems like overhead."

#### Standing Rules

Some workflows need a third boundary category beyond "system does automatically" and "requires human approval": **standing rules** — hard constraints that don't change between runs and are not subject to any learning or calibration adjustment.

```markdown
### Standing rules (hard rules, no exceptions)
These rules are structural and do not change between runs. They are not subject to
learning log adjustments, active calibration changes, or human override during execution.

1. [Rule] — [Why this is immutable, not learnable]
2. [Rule] — [Why]
```

**When to use standing rules:**
- Content boundaries that protect brand or legal exposure (e.g., "no competitor content," "no unverified claims")
- Structural elements that define the deliverable's identity (e.g., a fixed opener, a mandatory section order)
- Quality gates that must fire every time without exception (e.g., "every story must pass all three selection criteria")

**The distinction matters for workflows with learning systems.** If a workflow has a calibration log or learning mechanism that adjusts behavior over time (like a max-N active adjustments model), standing rules create guardrails the learning system cannot cross. Without this distinction, a well-intentioned learning adjustment could gradually erode a hard constraint — "the last 3 issues got better engagement without the opener, so let's drop it" is exactly the kind of drift standing rules prevent.

**Test:** If removing or modifying this rule would change what the deliverable fundamentally *is* (not just how good it is), it's a standing rule. If it's about quality or style that could reasonably evolve, it's a learnable behavior.

### Section 6: Output Specification

```markdown
## Output

**Format:** [markdown file | structured YAML | draft message | slide brief | etc.]
**Location:** [file path where output is saved]
**Naming convention:** [pattern, e.g., YYYY-MM-DD_CompanyName_ProspectDeepDive.md]
**Downstream consumers:** [what other workflows or humans use this output]
```

**Why downstream consumers matter:** If the output feeds into another workflow, the output format is a contract. Changing it breaks the downstream workflow. Documenting this prevents silent breakage.

### Section 7: Calibration Log

```markdown
## Calibration Log

| Date | Run # | Skills Loaded | Output Quality (1-5) | What Worked | What Was Missing/Wrong | Chain Adjusted? |
|------|-------|---------------|----------------------|-------------|----------------------|-----------------|
| | | | | | | |
```

This is the feedback loop **at the workflow level**. Every time the workflow runs, a row gets added. After 3-5 runs, patterns emerge: a skill that never contributes gets dropped, a missing capability gets added, the sequence gets reordered. Without this log, composition knowledge calcifies — you keep loading the same chain forever even as the work evolves.

**Important — two distinct logs:**

| Log | Lives at | Tracks |
|-----|----------|--------|
| **Calibration Log** (this section) | Inside each workflow file, as Section 7 | Per-run quality of *this* workflow — which skills fired, output quality (1–5), what was missing |
| **Brain CHANGELOG** | `brain/learning/CHANGELOG.md` (single file, brain-level) | State changes to brain *content* — new person, voice rule, priority shift, sensitivity update |

The Calibration Log answers "is this workflow tuned correctly?" The Brain CHANGELOG answers "what changed in the world the brain models?" Both are necessary. Neither replaces the other.

Full brain CHANGELOG protocol — tags, status flow, source attribution, auto-apply rules — is documented in **Part 5.6** below.

---

## Part 3: Composition Manifest Specification

The manifest is the most important section of any workflow. It answers: which skills load, when, and why.

### 3.1 Structure

Every manifest has three tiers:

```markdown
## Composition Manifest

### Always-Load (fires every time this workflow runs)

| Skill | Role in Chain | Sequence Position |
|-------|--------------|-------------------|
| [skill file path] | [1 sentence: what this skill contributes to THIS workflow] | [1-first, 2-middle, 3-last] |

### Conditional-Load (fires when trigger condition is met)

| Skill | Trigger Condition | Role in Chain | Sequence Position |
|-------|-------------------|--------------|-------------------|
| [skill file path] | [specific, testable condition] | [what it contributes] | [position] |

### Never-Load (explicitly excluded to prevent context waste)

| Skill | Why Excluded |
|-------|-------------|
| [skill file path] | [why this skill seems relevant but isn't for this workflow] |
```

### 3.2 Rules for Each Tier

**Always-Load Rules:**
- Maximum 4 skills in the always-load set. If you need more, your workflow is doing too many things — split it.
- Every always-load skill must demonstrably improve output quality on *every* run. Test this via the calibration log — if a skill is always-loaded but the calibration log shows no quality drop when it's removed, move it to conditional.
- Sequence position matters. Domain/research skills fire first (position 1), craft/execution skills fire in the middle (position 2), quality/filter skills fire last (position 3). This mirrors how expert humans work: understand the problem, do the work, check the work.

**Conditional-Load Rules:**
- Every trigger condition must be *testable by the system* without human judgment. "If the topic is technical" is not testable. "If the task mentions a specific insurance product line (auto, homeowners, commercial, workers comp)" is testable.
- Conditional skills should never exceed 6. If your workflow has 10 conditional skills, most of them will rarely fire — which means you're maintaining 10 skill files for marginal value. Consolidate or drop.
- If a conditional skill fires on >80% of runs (check the calibration log), promote it to always-load. If it fires on <10% of runs, consider dropping it entirely.

**Never-Load Rules:**
- This section exists to prevent context window waste and to document decisions. Skills end up here because they *seem* relevant to the task type but empirically don't improve output.
- A never-load entry means "we tested this and it didn't help," not "we haven't considered this." Untested skills should be in the conditional set until calibration proves they don't contribute.

### 3.3 Sequence Logic

Skills don't all dump into context simultaneously. They apply at specific phases of the workflow. The three-position model:

**Position 1 — Foundation (load first, sets the frame)**
- Domain knowledge skills (insurance fundamentals, industry context)
- Research frameworks (how to investigate, what to look for)
- Audience/persona definitions (who we're thinking about)

**Position 2 — Execution (load during the work, shapes the output)**
- Craft skills (copywriting, data storytelling, sales methodology)
- Strategy frameworks (positioning, competitive models, pricing)
- Behavioral/persuasion techniques (if applicable)

**Position 3 — Quality Gate (load last, checks the output)**
- Content filters and quality checklists
- Voice/brand compliance checks
- Sensitivity and safety reviews
- Source annotation requirements

**Why sequence matters:** If you load a quality filter at Position 1, the LLM starts self-censoring during the creative phase, producing safer but blander output. If you load domain knowledge at Position 3, it's too late to shape the substance. Sequence aligns skills with the phase of work where they add the most value.

#### Dual-Position Loading

Some skills legitimately serve two roles in the same workflow — shaping the work at Position 2 and then checking the work at Position 3. When this happens, document both positions in the manifest:

| Skill | Role in Chain | Sequence Position |
|-------|--------------|-------------------|
| `voice_principles.md` | Shapes editorial voice during drafting; then re-fires as voice compliance check during editing | 2-middle (craft) + 3-last (quality) |

**When dual-position loading is appropriate:**
- The skill contains both creative guidance (how to write) and quality criteria (how to evaluate writing). Voice and brand skills commonly fit this pattern.
- The skill's quality-check function is meaningfully different from just re-reading the same guidance — it's applied as a systematic review, not just ambient context.

**When dual-position loading signals a problem:**
- If the Position 2 and Position 3 uses feel like completely different functions, the skill should probably be split into two: a craft skill and a quality skill. The test: could someone use the Position 2 function without the Position 3 function, or vice versa? If yes, split.
- If more than one skill in the manifest has dual positions, the workflow may have too many editing passes. Check whether the quality gates are redundant.

### 3.4 Manifest Anti-Patterns

**The Kitchen Sink.** Loading every possibly-relevant skill "just in case." This wastes context window and creates noise. The LLM tries to satisfy all frameworks simultaneously and produces muddy, committee-written output. Fix: enforce the 4+6 limit (4 always-load, 6 max conditional).

**The Implicit Chain.** A workflow that describes steps but doesn't specify which skills load at each step. The person running the workflow has to *guess* which skills matter based on their own judgment. Fix: every step must reference specific skills from the manifest.

**The Frozen Chain.** A manifest that was written once and never updated. The calibration log is empty or hasn't been touched in months. The chain may include skills that were relevant when written but no longer apply, or may be missing skills added to the library after the workflow was created. Fix: enforce calibration log entries and schedule periodic chain reviews.

**The Dependency Chain.** Skill A references Skill B by name, or assumes Skill B's output is available. This creates coupling — if Skill B changes or gets renamed, Skill A breaks silently. Fix: skills should be written to work independently. If two skills are genuinely interdependent, merge them into a compiled skill (the Deck Builder is an example of this done well).

**The Orphan Skill.** A skill exists in the library but isn't referenced in any workflow's manifest. It's maintained but never used. Over time, the library accumulates orphans, making the manifest of available skills harder to navigate. Fix: periodic audit — every skill should appear in at least one workflow's manifest (always-load, conditional, or never-load). If it appears in none, archive it.

### 3.5 Authority Hierarchy

When two or more always-load skills give conflicting guidance, the workflow must declare which skill wins. Without an explicit authority hierarchy, the LLM arbitrates the conflict silently — and the resolution may vary between runs, producing inconsistent output.

**When authority conflicts arise:**
- A domain skill says "include this detail for accuracy" but a quality skill says "cut for brevity"
- A voice skill says "use casual tone" but a brand skill says "maintain formality"
- A workflow's own instructions include quality criteria that overlap with (and may contradict) a loaded quality skill

**How to resolve:**
In the composition manifest, designate one skill as the **authority** for each type of decision. Document this in the skill's Role in Chain column:

| Skill | Role in Chain | Sequence Position |
|-------|--------------|-------------------|
| `content_filter.md` | **THE quality authority** — if this filter conflicts with any other quality guidance (including the workflow's own review checklist), the filter wins. | 3-last (quality gate) |
| `newsletter_instructions.md` | Domain reference for structure and formatting. Quality checklist in Section 9 is supplementary to `content_filter.md`, not authoritative. | 1-first (domain) |

**The propagation benefit:** When the authoritative skill is updated, every workflow that loads it inherits the update automatically. If authority is split across multiple skills, updates to one skill may create contradictions with another that go undetected until a stress test or calibration review catches them.

**Anti-pattern: Silent Authority.** Two skills cover the same domain (e.g., both have quality checklists) and neither is designated as authoritative. The LLM picks whichever feels more relevant on a given run. Fix: designate one as authoritative, demote the other to supplementary, and document the hierarchy in the manifest.

---

## Part 4: Skill File Standards

For composition to work, individual skill files need to follow consistent standards. A workflow can only compose skills that are well-formed.

### 4.1 Required Metadata (YAML Frontmatter)

```yaml
---
skill_type: [domain | craft | strategy | quality | persona | reference]
purpose: "One sentence: what thinking framework this skill provides"
objectives: [which strategic workstreams this serves]
topics: [subject tags for routing/retrieval]
related_skills: [skills that frequently compose alongside this one]
standalone_usable: [true | false — can this skill produce useful output alone?]
last_reviewed: [date]
---
```

**Why `skill_type` matters for composition:**
- `domain` skills (insurance, B2B, technology) load at Position 1
- `craft` skills (copywriting, data storytelling) load at Position 2
- `strategy` skills (positioning, competitive models) load at Position 2
- `quality` skills (content filter, voice compliance) load at Position 3
- `persona` skills (principal persona, audience profiles) load at Position 1 or 2 depending on workflow type
- `reference` skills (benchmarks, glossaries) load on-demand, not by default

**Why `standalone_usable` matters:** Some skills only work in combination (a quality filter is useless without something to filter). Marking this prevents someone from trying to use a non-standalone skill as the only skill in a workflow.

### 4.2 Skill File Structure

Every skill file should have:

1. **Purpose block** — what thinking framework this provides (1-2 sentences)
2. **When to use** — conditions under which this skill adds value
3. **When NOT to use** — explicit exclusions (prevents over-application)
4. **The framework itself** — the actual content (templates, checklists, decision trees, principles)
5. **Application examples** — 2-3 concrete examples of the skill applied to real tasks
6. **Interaction notes** — how this skill behaves differently when composed with other common skills

Section 6 (interaction notes) is the least common but most valuable for composition. Example: "When loaded alongside behavioral_science.md, this skill's 'simplify the message' principle may conflict with behavioral_science's 'add social proof and urgency' principle. Resolution: let behavioral_science set the persuasion strategy, then apply this skill's simplification to the execution."

### 4.3 The Compiled Skill Pattern

When 3+ skills are *always* loaded together for a specific task type, consider merging them into a single compiled skill. This reduces context window cost and eliminates coordination issues.

**When to compile:**
- The same 3+ skills appear in the always-load set of multiple workflows
- The skills have known interaction patterns that need to be resolved consistently
- Loading them separately causes the LLM to produce inconsistent output depending on which skill it "listens to" more

**When NOT to compile:**
- The skills are used independently in other workflows (compiling would create duplication)
- The skills are still being calibrated (wait until the chain stabilizes)

The Deck Builder in the example system is a good example of compilation done well — it folds pitch frameworks, brand compliance, data storytelling, and audience playbooks into a single file with a 7-step pipeline. The tradeoff: you lose modularity (can't update the brand compliance section independently) but gain reliability (the compiled skill always produces consistent output).

#### When a Compiled Skill Is Actually a Workflow

Compiled skills and workflows can look similar — both have multiple steps and produce structured output. The difference is architectural, not cosmetic. Use this test:

A compiled skill that meets **any** of these criteria is actually a workflow and should be reclassified:

1. **It has human-review checkpoints.** A skill shapes thinking; it doesn't pause for approval. If the file includes a hard stop where a human must approve before proceeding, it's a workflow.
2. **Steps have sequential dependencies.** In a compiled skill, the steps are phases of a single thinking process — the model applies them fluidly. In a workflow, Step 3 literally cannot execute until Step 2's output exists. If removing or reordering a step would break the output (not just degrade it), that's a workflow.
3. **It produces a deliverable consumed downstream.** A skill produces better *thinking*. A workflow produces a *thing* — a document, a dataset, a CRM record — that another person or system uses. If the output has a naming convention and downstream consumers, it's a workflow.

Failing this test doesn't mean the file is bad — it means it's miscategorized. Move it to the workflow directory, add the missing workflow sections (boundaries, output spec, calibration log), and update any manifests that reference it.

---

## Part 5: Maintenance Protocol

Composition knowledge decays in two predictable ways: new skills get added without being wired into existing chains (invisible additions), and existing chains become stale as work evolves (invisible drift). The maintenance protocol counters both.

### 5.1 New Skill Integration Rule

When any new skill file is created, the creator must answer three questions before the skill is considered complete:

1. **Which existing workflows should load this skill?** List specific workflow files and whether the skill is always-load or conditional (with trigger condition).
2. **Which existing workflows should explicitly NOT load this skill?** Add it to their never-load section with rationale.
3. **Does this skill replace or overlap with an existing skill?** If yes, update or deprecate the existing skill and update all manifests that reference it.

A skill file without answers to these three questions is an orphan from birth.

### 5.2 Calibration Cadence

Each workflow has a calibration schedule based on how frequently it runs:

| Run Frequency | Calibration Cadence | What to Review |
|---------------|--------------------|-|
| Daily / multiple times per week | Every 2 weeks | Calibration log patterns, conditional-to-always promotions |
| Weekly | Monthly | Full manifest review, check for orphan skills |
| Monthly or less | Quarterly | Full manifest review, check if workflow is still needed |

**Calibration review checklist:**
- [ ] Are any always-load skills not contributing? (Check: remove one, compare output quality)
- [ ] Are any conditional skills firing >80% of the time? (Promote to always-load)
- [ ] Are any conditional skills firing <10% of the time? (Consider dropping)
- [ ] Have new skills been added to the library since last review? (Check if any belong in this chain)
- [ ] Has the task type evolved since the chain was written? (Steps, audience, output format changed?)
- [ ] Is the estimated context cost still accurate? (Skills may have grown or shrunk)

### 5.3 Chain Versioning

When a manifest changes, note the version:

```markdown
### Manifest Changelog
| Date | Version | Change | Reason |
|------|---------|--------|--------|
| 2026-03-28 | v1.0 | Initial manifest | Created from task audit |
| 2026-04-15 | v1.1 | Promoted behavioral_science to always-load | Fired on 90% of runs per calibration log |
| 2026-05-01 | v1.2 | Dropped competitive_models from conditional | Never fired, zero quality impact when removed |
```

This creates an audit trail for composition decisions. When output quality shifts, you can check whether a recent manifest change caused it.

### 5.4 File Migration Checklist

When moving a skill or workflow file to a new location (renaming, reorganizing directories, consolidating duplicates), run this checklist before committing:

1. **Composition manifests:** Search all workflow files for references to the old filename or path. Update any that reference it by path. References by name only (without directory) are usually safe but verify.
2. **Documentation files:** Check `CLAUDE.md`, `README.md`, and any onboarding docs that describe the file structure. Update directory descriptions.
3. **Internal references:** Read the file being moved. Check its `related_skills` field and any internal references to other files — these may use relative paths that break after the move.
4. **Never-load lists:** The file may appear in other workflows' never-load sections. These references are functional (they prevent loading) but become confusing if the path is wrong.
5. **Downstream consumers:** If the file's output feeds into another workflow, verify that workflow can still find it.
6. **Duplicate management:** If keeping copies in both locations (e.g., during a gradual migration), document which copy is canonical and set a deadline for removing the duplicate.

**Rule:** A file move is not just a filesystem operation — it's a reference update across every file that knows about the moved file. Grep the entire repository for the filename before committing.

### 5.5 Stress Testing Before Production

Calibration assumes the workflow structure is sound and fine-tunes execution over time. But a structurally flawed workflow — wrong step ordering, missing checkpoints, contradictory rules — will produce bad output on every run, and the calibration log will just record repeated failures.

Before a new workflow enters production, run a **stress test**: execute the full workflow end-to-end with real (or realistic) inputs and evaluate the output against the workflow's own quality standards.

**When to stress test:**
- Before any new workflow goes live
- After major structural changes (steps added/removed/reordered, new checkpoint types, new boundary rules)
- NOT required for minor manifest changes (promoting a conditional skill, updating a trigger condition) — those are calibration, not structural

**How to stress test:**
1. Choose a realistic input that exercises the workflow's main paths (not a trivial case)
2. Run every step in sequence, producing all artifacts
3. At each checkpoint, evaluate as if this were a real production run
4. Log every issue: rule violations, step ordering problems, ambiguous instructions, missing inputs, quality gate failures
5. Fix structural issues and re-run affected steps (you don't need to restart from Step 1 unless the fix changes upstream outputs)
6. The workflow is production-ready when a full run completes with zero structural issues. Quality of individual outputs will improve through calibration — the stress test validates the structure, not the polish.

**What stress testing catches that calibration doesn't:**
- Steps in the wrong order (e.g., building a visual before the content it visualizes is approved)
- Rules that contradict each other or that the workflow's own steps violate
- Checkpoints placed too early or too late
- Missing boundary rules that only surface when real content flows through the workflow
- Ambiguous step instructions that produce inconsistent results

**Output of a stress test:** A version bump in the manifest changelog and, optionally, the stress test artifacts (drafts, decision logs) as reference for what "good" looks like for calibration purposes.

### 5.6 Brain-Level Change Capture (Changelog Protocol)

The per-workflow Calibration Log (Section 2.7) tracks how each workflow is performing. But workflows also produce **changes to brain content** — adding a new person to `brain/knowledge/people.md`, updating a rule in `brain/knowledge/rules.md`, flagging a banned phrase in `brain/identity/voice.md`. Those changes need their own audit trail. That trail lives in **`brain/learning/CHANGELOG.md`** — one file, brain-level, capturing every change regardless of which workflow or path produced it.

#### 5.6.1 The three update paths

There are three valid ways to update brain content. All three converge on `CHANGELOG.md` for the audit trail.

| Path | How the brain file gets changed | How the changelog entry gets written |
|------|--------------------------------|--------------------------------------|
| **1. Direct edit** | User opens the file in a text editor and modifies it directly | **Manual** — convention says to append a one-line entry to `CHANGELOG.md` afterward. Not enforced; the weak spot for audit-trail integrity |
| **2. Conversational via workflow** | A workflow (typically `update_brain.md`) parses a natural-language request, drafts the change, asks for human confirmation, then writes | **Automatic** — the workflow's steps include writing the change AND appending an entry with `source: cos-prompt` |
| **3. Changelog-driven (async)** | User writes a tagged entry to `CHANGELOG.md` describing the desired change; the scheduled review reads pending entries, synthesizes, and applies | **Manual write, auto-process** — the user writes the changelog entry; the scheduled review applies it to the target brain file and updates the entry status |

**Which path for which job:**
- Direct edit → planned, batched updates (quarterly priorities refresh, big restructures)
- Conversational → real-time updates ("Add Sarah as my new direct report")
- Changelog-driven → mid-flight observations and misses you want batched into a Friday review

#### 5.6.2 Tag taxonomy

Every changelog entry has one tag:

| Tag | Meaning | Common source |
|-----|---------|---------------|
| `[ADD]` | New fact, person, rule, or priority to add | Path 2 or 3 |
| `[CHANGE]` | Existing thing has shifted (priority, tone, structure) | Path 1 (direct edit) for big batched ones; Path 2 for targeted ones |
| `[REMOVE]` | Something is no longer true | Path 2 (always needs confirmation) |
| `[MISS]` | Claude got something wrong in a workflow output; the fix is the rule that prevents it next time | Path 3 (changelog-driven) |
| `[OBSERVATION]` | Noticed something during work that might inform the brain — uncertain | Path 3 |
| `[QUESTION]` | Needs human review before deciding (e.g., "should I add this person? unclear if relationship is durable") | Path 3 |

#### 5.6.3 Status workflow

```
pending → proposed → applied / declined → archived
```

| Status | Meaning |
|--------|---------|
| `pending` | Awaiting scheduled review (changelog-driven path) |
| `proposed` | Scheduled review has synthesized a proposed change; awaiting user approval |
| `applied` | Change is in the brain |
| `declined` | Reviewed and decided not to apply (kept for audit) |
| `archived` | Quarterly move to `brain/learning/archive/[quarter].md` |

#### 5.6.4 Source attribution

Every entry carries a `source:` field that records *which path produced it*. This matters for audit reconstruction.

| Source | When to use |
|--------|-------------|
| `direct-edit` | User edited a brain file by hand and logged after the fact |
| `cos-prompt` | A workflow (typically `update_brain`) wrote it automatically as part of its steps |
| `changelog` | User wrote it as a pending request to `CHANGELOG.md` for the scheduled review to process |

#### 5.6.5 The architectural rule for workflows

> **Any workflow that modifies a brain file MUST also append a `CHANGELOG.md` entry as part of the same execution, with `source: cos-prompt`.**

This is a structural rule, not a guideline. A workflow that writes to `brain/identity/voice.md`, `brain/knowledge/people.md`, `brain/knowledge/rules.md`, or any other brain file without logging the change has a structural defect. The audit trail integrity is part of the workflow's contract.

When designing a new workflow that touches brain content:
- The `Writes to` section in the workflow header must include both the target brain file AND `brain/learning/CHANGELOG.md`
- Steps must explicitly include the changelog write as a named step, not assumed
- The stress test (Section 5.5) must verify that a CHANGELOG entry is created on every run that modifies brain content

#### 5.6.6 Auto-apply rules in scheduled review

The scheduled review (typically a Friday 4pm cron task — see `brain/learning/scheduled_review.md` in the this kit) processes `pending` entries from Path 3. Auto-apply rules are graded by risk:

| Change category | Confidence | Default action |
|-----------------|------------|----------------|
| Additive (new person, new rule that doesn't conflict, new fact) | High | **Auto-apply.** Status → `applied`. |
| Additive | Medium / low (target ambiguous) | **Propose.** Status → `proposed`. Surface in review report. |
| Modifying (changes an existing thing) | Any | **Propose.** Always wait for approval — modifications can cascade. |
| Destructive (removes information) | Any | **Propose.** Destructive changes never auto-apply. |
| `[QUESTION]` tag | Any | **Surface in report.** Tag signals user wants to discuss. |

These defaults can be tightened (require approval for everything during the first 30 days while building trust) or loosened (permissive mode after 90 days of clean operation). Configuration lives in `brain/learning/scheduled_review.md`.

#### 5.6.7 The single failure mode to watch

Direct edits (Path 1) don't auto-log. This is the only update path where audit-trail integrity depends on human discipline. The mitigation: a Friday review pass that diffs the brain files against the last quarter's archive — if a file changed but no `CHANGELOG.md` entry exists for that change, flag it. (Not built into the current template; future enhancement.)

---

## Part 6: Building Composition Knowledge From Scratch

Step-by-step process for someone starting with a library of skills but no documented composition.

### Step 1: Task Audit (1 week)

Log every distinct task type you perform. Not individual tasks — categories.

```markdown
| Task Type | Frequency | Complexity | Current Approach |
|-----------|-----------|------------|-----------------|
| [category] | [daily/weekly/monthly] | [low/medium/high] | [how you currently do it — which files do you reference?] |
```

Target: 8-15 distinct task types. If you have more than 15, some are probably subtypes that can be grouped.

### Step 2: Reverse-Engineer Chains (1 task type per day)

For each task type, run it once while explicitly tracking:
- Which files you opened or referenced
- What order you used them
- Which ones actually influenced the output versus just sat open
- What was missing — where did you have to improvise without a framework?

### Step 3: Draft Manifests (1-2 hours total)

Convert Step 2 observations into composition manifests using the three-tier structure. Don't over-polish — these are drafts that will be calibrated.

### Step 4: Calibration Runs (3-5 runs per task type)

Execute each task type using *only* the documented chain. After each run:
- Log the result in the calibration log
- Note what worked, what was missing, what was unnecessary
- Adjust the manifest

The chain should stabilize after 3-5 runs. If it's still changing significantly after 5 runs, the task type may be too broad — consider splitting it.

### Step 5: Formalize Workflows

Once chains are stable, build out the full workflow file (all 7 sections from Part 2). The composition manifest is the seed; the workflow is the full specification.

### Step 6: Schedule Maintenance

Set calibration cadences per Part 5.2. Put reminders in your system. This is the step that separates a living system from a documentation graveyard.

---

## Part 7: Preparing for Agent Orchestration

This framework is designed for single-agent composition (one LLM loading different skills). If you later build a multi-agent orchestration system, here's how this framework extends:

### From Skill Composition to Agent Specialization

In a multi-agent system, instead of one agent loading 8 skills, you'd have specialized agents that each own a subset of skills. The composition manifest becomes an *orchestration manifest* — specifying which agent handles which step, what data passes between agents, and where human checkpoints live.

```
Single-Agent Composition:
  One agent loads: MEDDIC + Challenger + Stakeholder Management + ...

Multi-Agent Orchestration:  
  Research Agent (owns: company research, stakeholder mapping)
    → passes structured profile to →
  Qualification Agent (owns: MEDDIC, ICP scoring)
    → passes scored profile to →
  Strategy Agent (owns: Challenger Sale, positioning, negotiation)
    → passes strategy to →
  Communication Agent (owns: copywriting, voice DNA, content filter)
    → produces draft outreach for human review
```

The workflow structure (steps, checkpoints, outputs) stays the same. The composition manifest evolves from "which skills load" to "which agent runs this step." The principles (independence, emergent value, workflow-level orchestration) apply identically.

### What Changes in Multi-Agent

- **Handoffs become explicit data contracts.** In single-agent composition, all skills share the same context window — data flows implicitly. In multi-agent, each agent has its own context, so you must define what data passes between them and in what format.
- **Error handling becomes critical.** If one agent in a chain fails or produces bad output, downstream agents inherit the problem. You need validation at each handoff point.
- **Context window pressure decreases per agent but coordination overhead increases.** Each agent loads fewer skills (good) but the orchestration layer adds complexity (tradeoff).
- **Calibration becomes per-agent AND per-chain.** You need to calibrate both individual agent quality and end-to-end chain quality. An agent that scores 5/5 in isolation may produce 3/5 results in a chain if the handoff format is wrong.

### When to Move from Single-Agent to Multi-Agent

Don't move prematurely. Multi-agent orchestration is justified when:
- Context window limits prevent loading all needed skills in one session
- Different steps require fundamentally different model capabilities (e.g., cheap/fast for research, expensive/smart for synthesis)
- Different steps need different tool access (e.g., one agent needs web search, another needs CRM access, a third needs code execution)
- Parallel execution would meaningfully speed up the workflow (research on 5 competitors simultaneously)

If none of these conditions are met, single-agent with skill composition is simpler, cheaper, and easier to debug.

---

## Appendix A: Worked Examples

### Example 1: LinkedIn Post Workflow (Creation Type)

**Current state:** No formal workflow exists. Posts are drafted by pulling voice and content files ad hoc.

**Proposed composition manifest:**

```markdown
## Composition Manifest: LinkedIn Post

### Always-Load
| Skill | Role | Position |
|-------|------|----------|
| voice_dna.md | Sentence-level craft in the principal's voice | 2-middle |
| content_voice_principles.md | Brand tone and anti-patterns | 2-middle |
| content_filter.md | 13-point quality gate | 3-last |

### Conditional-Load
| Skill | Trigger | Role | Position |
|-------|---------|------|----------|
| domain_fundamentals.md (or specific sub-skill from MOC) | Topic involves insurance operations | Domain accuracy | 1-first |
| behavioral_science.md | Post has persuasion objective (CTA, perception shift) | Persuasion technique selection | 2-middle |
| copywriting.md | Post is long-form (>500 words) or includes a narrative arc | Structure and hook frameworks | 2-middle |
| content_strategy.md | Post is part of a planned content series, not standalone | Series coherence and topic clustering | 1-first |

### Never-Load
| Skill | Why Excluded |
|-------|-------------|
| enterprise_sales_process.md | LinkedIn posts are awareness/credibility, not direct sales |
| deck_builder.md | Wrong format entirely |
| email_sequence.md | Different channel, different craft |
```

### Example 2: Prospect Deep-Dive Workflow (Execution Type)

**Current state:** Well-documented skill chain exists. Manifest below formalizes it into the framework structure.

```markdown
## Composition Manifest: Prospect Deep-Dive

### Always-Load
| Skill | Role | Position |
|-------|------|----------|
| b2b_sales_methodology.md | MEDDIC scoring framework | 1-first |
| enterprise_sales_process.md | Pipeline stages, happy path, pricing tiers | 2-middle |
| stakeholder_management.md | Org mapping, power/interest grid | 1-first |

### Conditional-Load
| Skill | Trigger | Role | Position |
|-------|---------|------|----------|
| domain_fundamentals.md + relevant sub-skill | Prospect is a carrier or MGA (always true for this venture, but framework should be generic) | Domain context for ICP scoring | 1-first |
| challenger_sale.md | Prospect is in a competitive/bake-off situation or has strong incumbent vendor | Teaching point construction | 2-middle |
| positioning_workshop.md | Known competitor overlap (Guidewire, Duck Creek implementation in progress) | Competitive differentiation framing | 2-middle |
| negotiation_prep.md | Deal is at Stage 3+ and pricing discussion is imminent | BATNA/ZOPA pre-loading | 2-middle |
| command_of_the_message.md | Multiple stakeholders with different value priorities identified | Per-stakeholder value framing | 2-middle |

### Never-Load
| Skill | Why Excluded |
|-------|-------------|
| copywriting.md | This is research and qualification, not content creation |
| content_filter.md | Output is internal (the principal's eyes only), not external publication |
| referral_program.md | Wrong domain entirely |
```

### Example 3: Identifying a Gap — LinkedIn Inbound Workflow

**Current state:** The LinkedIn Inbound System file (2026-03-05) describes a 4-step process but has NO composition manifest. It says "the assistant drafts a response using the brand's social engagement voice principles" without specifying which skill files that involves.

**Proposed manifest (derived from task analysis):**

```markdown
## Composition Manifest: LinkedIn Inbound Response

### Always-Load
| Skill | Role | Position |
|-------|------|----------|
| voice_dna.md | The principal's voice for response drafting | 2-middle |
| content_voice_principles.md | Brand tone for external engagement | 2-middle |

### Conditional-Load
| Skill | Trigger | Role | Position |
|-------|---------|------|----------|
| enterprise_sales_process.md | Inbound categorized as HOT (direct product inquiry, warm referral) | Response should move toward meeting, not just acknowledge | 2-middle |
| domain_fundamentals.md | Sender is from a carrier/MGA and mentions specific insurance operations | Domain credibility in response | 1-first |
| behavioral_science.md | Response goal is to convert inquiry to meeting (reciprocity, scarcity) | Persuasion technique in CTA | 2-middle |
| stakeholder_management.md | Sender is a known contact at a target company | Pull context on their role, prior interactions | 1-first |

### Never-Load
| Skill | Why Excluded |
|-------|-------------|
| content_filter.md | LinkedIn DM responses are conversational, not published content — the 13-point checklist would over-formalize them |
| deck_builder.md | Wrong format |
| b2b_sales_methodology.md | Too heavy for an initial response — save MEDDIC for the actual prospect deep-dive after meeting is booked |
```

**This example demonstrates the framework's diagnostic value:** by trying to write a manifest for an existing workflow, you immediately discover what's undocumented and make implicit decisions explicit.

---

## Appendix B: Quick-Reference Checklist

Use this to audit any workflow file:

```markdown
## Workflow Completeness Checklist

### Structure
- [ ] Header block with all required YAML fields
- [ ] Purpose statement (one sentence, testable)
- [ ] Numbered steps with action/skills/input/output/checkpoint per step
- [ ] Composition manifest (all three tiers)
- [ ] Human-in-the-loop boundaries with WHY for each
- [ ] Output specification with format, location, naming, downstream consumers
- [ ] Calibration log (even if empty — the structure must exist)

### Composition Quality
- [ ] Always-load set has ≤4 skills
- [ ] Every always-load skill demonstrably improves every run
- [ ] Conditional set has ≤6 skills
- [ ] Every conditional trigger is testable without human judgment
- [ ] Never-load section exists and documents exclusion reasoning
- [ ] Sequence positions assigned (1-first, 2-middle, 3-last)
- [ ] No skill-to-skill dependencies (all skills are independent)

### Maintenance Readiness
- [ ] Calibration cadence set based on run frequency
- [ ] Manifest changelog initialized
- [ ] New skill integration questions answered for all skills in manifest
- [ ] Owner assigned for maintenance
```
