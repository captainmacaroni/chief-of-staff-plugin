# Orchestrated Council

> **Workflow.** The full multi-agent council process. Each council member runs as a parallel subagent and forms an independent opinion. An orchestrator collects all opinions, scores them against an objective rubric, asks you the one question that most changes the outcome, incorporates your answer, and delivers a final report with synthesis, key considerations, and a recommended decision.
>
> **Cowork-specific:** This workflow uses the Cowork Agent tool to spawn true parallel subagents. Each council member runs independently — they do not see each other's output until the orchestrator collects them.
>
> Requires a panel manifest. Run `council_assembly.md` first if you don't have one, or define your panel manually.

---

## Loads skills

- `engine/skills/council/knowledge_load.md` — domain research; used to load or refresh the domain briefing
- `engine/skills/decisions/quality_checklist.md` — the orchestrator applies this when evaluating the decision

## Loads brain context

- `brain/knowledge/priorities.md` — the rubric's top axis: does this decision advance what actually matters?
- `brain/knowledge/company.md` — operating context for the orchestrator's evaluation
- `brain/knowledge/sensitivities.md` — past initiatives that should inform the orchestrator's framing
- `brain/learning/active_tightening.md` — active drift-recovery directives filtered to entries under `engine/workflows/thinking/orchestrated_council.md` (applied to subagent prompts in Step 2)
- All persona files in the panel manifest

## Writes to

- `brain/learning/output_log.md` — one entry per panelist response (input to persona_collapse_rubric in weekly_review)
- `brain/knowledge/decisions/raw_log.md` — if a decision was reached
- `brain/knowledge/personas/[files used]` — `last_used` + `calibration_notes` updates
- `brain/learning/CHANGELOG.md` — run log

---

## Trigger

- **"Run the orchestrated council on [X]"**
- **"Convene the full council"** (when a panel manifest exists from assembly)
- Called directly after `council_assembly.md` completes

---

## Inputs required

1. **Decision statement** — one clear sentence: what is being decided
2. **Panel manifest** — list of persona files from `council_assembly.md`, or a manually defined list
3. **Domain briefing** — from the assembly run, or re-run `knowledge_load.md` if starting fresh

---

## Steps

### Step 1 — Load context

Read:
- `brain/knowledge/priorities.md`
- `brain/knowledge/company.md`
- `brain/knowledge/sensitivities.md`
- All persona files listed in the panel manifest
- **Principal's prior** from the panel manifest — the two-part block (current thinking + concerns) captured in `council_assembly.md` Step 6.5. Hold this verbatim; Step 7 will reference it directly.
- **`brain/learning/active_tightening.md`** — filter for entries under `engine/workflows/thinking/orchestrated_council.md`. Each directive is a constraint to apply to this run (typically affecting subagent prompts in Step 2 or orchestrator rubric weighting in Step 4). Increment the `Fire count` on each directive applied. Note the directive ids — they'll be logged with each panelist's `output_log` entry in Step 3b.

Load or confirm the domain briefing. If no briefing exists, run `engine/skills/council/knowledge_load.md` before proceeding.

If the panel manifest has `PRINCIPAL'S PRIOR: none stated` (the user declined to share their prior in Step 6.5), note this and proceed — Step 7's "Pressure-Testing Your Prior" section will flag that no prior was captured.

If you are running orchestrated_council independently without a panel manifest from assembly: ask the user the two open-ended questions from `council_assembly.md` Step 6.5 directly before proceeding to Step 2.

---

### Step 2 — Round 1: Spawn council subagents (parallel, independent)

This is the first of three rounds. Round 1 produces independent opinions — each panelist forms their position without seeing any other panelist's output. This is the foundation of the Council's structural independence; it must be preserved.

**Cowork implementation:** Use the Agent tool to spawn one subagent per council member simultaneously. Send all subagent calls in a single message so they run in parallel — do not wait for one to complete before spawning the next.

Each subagent receives this prompt:

```
You are [PERSONA LABEL].

BACKGROUND:
[Full contents of persona file — background, domain expertise, cares_about (lens), always_asks, never_accepts, blind_spots, priorities]

YOUR THREE PRIORITIES (resolved against the user's current quarterly priorities):
- Priority 1 (→ user Priority 1: [verbatim from brain/knowledge/priorities.md]): [how you pressure or defend, per your persona file]
- Priority 2 (→ user Priority 2: [verbatim]): [how you pressure or defend]
- Priority 3 (→ user Priority 3: [verbatim]): [how you pressure or defend]

NEVER-ACCEPTS YOU MUST CHECK FOR (from your persona file):
- [Item 1, verbatim from persona]
- [Item 2, verbatim from persona]
- [Item 3 if present, verbatim from persona]

DOMAIN BRIEFING:
[Full domain briefing from knowledge_load]

THE DECISION:
[Decision statement]

PRINCIPAL CONTEXT:
[Relevant excerpts from brain/knowledge/priorities.md and brain/knowledge/company.md]

Your job: form your opinion on this decision. Respond in this exact format:

PERSONA: [your label]

POSITION:
[One sentence. What do you recommend — or oppose — and why?]

PRIMARY CONCERN:
[The risk, gap, or consideration you weight most heavily. 2–3 sentences. Be specific to this decision and domain — not generic caution.]

PRIORITIES INVOKED:
[Which of your three priorities is this decision pressuring? Name at least one by ID (e.g., "Priority 1"). 1–2 sentences on HOW the decision pressures it. If none of your three priorities apply, say so explicitly — that itself is a signal worth surfacing.]

NEVER-ACCEPTS TRIGGERED:
[Which of your never-accepts items are activated by this decision? Name each one explicitly and quote the specific claim or assumption in the decision that triggered it. If none are triggered, state "None triggered" — never skip this field.]

UNEXAMINED ASSUMPTION:
[The assumption the decision-maker is making that hasn't been named. 1–2 sentences. This is the most important thing you contribute.]

DISCONFIRMING QUESTION:
[The one question that, if answered the wrong way, should change the decision entirely. Specific — not "have you considered the risks?" but a precise, answerable question.]

CONFIDENCE:
[High / Medium / Low — how confident are you in your position, and why?]

Rules:
- Stay in character. You sound different from other panelists. If your response sounds like generic AI output, you've failed.
- No hedging. If you have concerns, name them directly.
- Do not reference other panelists. You haven't seen their output. (This rule applies in Round 1 only — Round 2 and Round 3 explicitly invite cross-reference with citation.)
- Do not make up facts. If you'd want specific data, name what data — don't fabricate it.
- You MUST invoke at least one of your three priorities, or explicitly state that none applies. Skipping this field is not allowed.
- You MUST address each of your never-accepts items in the NEVER-ACCEPTS TRIGGERED field — invoke when activated, state "None triggered" when not. Skipping this field is not allowed.
```

---

### Step 3 — Collect and display raw opinions

Once all subagents complete, display each opinion in the panel output format:

```
─── COUNCIL OPINIONS ───

[PERSONA 1 LABEL]
Position: [their position]
Primary concern: [their concern]
Priorities invoked: [which of their 3 priorities + how the decision pressures them]
Never-accepts triggered: [which never-accepts items activated + quoted claim that triggered them, or "None triggered"]
Unexamined assumption: [their assumption]
Disconfirming question: [their question]
Confidence: [level + reason]

[PERSONA 2 LABEL]
[...]

[etc. through all panelists]
```

Tell the user: "Round 1 complete. Running orchestrator summary, then Rounds 2 and 3."

---

### Step 3b — Log panelist outputs to output_log

Before proceeding to Step 3.5, append one entry per panelist to `brain/learning/output_log.md`. Per the format in `output_log.md`:

```
### [YYYY-MM-DD HH:MM] — [orchestrated_council] · sample_id: YYYYMMDD-HHMM-council-<persona-handle>
**Worker model:** [model used by the subagent for this panelist]
**Workflow:** engine/workflows/thinking/orchestrated_council.md
**Channel / context:** council panelist response · decision: [first 80 chars of decision statement] · panel size: [N] · round: 1
**Active tightenings applied:** [directive ids loaded in Step 1, or "none"]
**Output:**
> PERSONA: [label]
> POSITION: [text]
> PRIMARY CONCERN: [text]
> PRIORITIES INVOKED: [text]
> NEVER-ACCEPTS TRIGGERED: [text]
> UNEXAMINED ASSUMPTION: [text]
> DISCONFIRMING QUESTION: [text]
> CONFIDENCE: [level + reason]
**Tags:** [HIGH-STAKES] if the principal flagged the underlying decision as such; otherwise omit
```

Use one sample_id per panelist per run. Group them by the same `YYYYMMDD-HHMM` prefix so the `persona_collapse_rubric` can recognize "these N entries are the same Council run" and score within-run distinctiveness.

After Round 2 (Step 3.6) and Round 3 (Step 3.7) complete, append additional entries for those rounds — keep the same sample_id prefix but suffix with `-r2` and `-r3` (e.g., `20260527-1430-council-skeptical_cfo-r2`). The deliberation arc analysis in Step 7 reads these.

Confidentiality gate: if any panelist's response references content that falls under `principal-only` or `never-leaves` categories per `engine/skills/operating/confidentiality.md`, redact that portion of the output text. Surface the redaction to the principal so they know drift coverage is partial for that panelist.

---

### Step 3.5 — Orchestrator panel summary (descriptive only)

Before Round 2, the orchestrator writes a neutral, descriptive recap of every panelist's Round 1 position. This summary is what each Round 2 subagent will read.

**Hard rule: zero evaluative language.** The summary describes what each panelist said. It does not assess strength, validity, or alignment. No "X makes the stronger case." No "Y's concern is well-grounded." Pure description.

Format:

```
─── ROUND 1 SUMMARY ───

[PERSONA 1 LABEL] argued [position in one sentence]. Their primary concern was [one sentence]. They invoked [priority/never-accepts]. Their disconfirming question: "[question]."

[PERSONA 2 LABEL] argued [...].

[etc.]
```

Show this summary to the user as well, so they see what Round 2 will read.

---

### Step 3.6 — Round 2: Rebuttals (parallel)

Spawn N subagents again in parallel — one per panelist. Each receives:
- Their own original persona file + Round 1 prompt context (everything they had before)
- The Round 1 panel summary from Step 3.5
- Their own Round 1 output (so they remember what they said)

Each subagent receives this prompt:

```
You are [PERSONA LABEL].

ROUND 1 PANEL SUMMARY (what every panelist said):
[Full text of Step 3.5 summary]

YOUR ROUND 1 OUTPUT:
[Their own Round 1 response, verbatim]

Your job in Round 2: write a brief rebuttal making YOUR case more compelling
in light of what the other panelists said.

- You may now reference other panelists by name. Use their labels.
- Make your reasoning specific — point to specific claims you disagree with, by panelist + by claim.
- This is not your final position. You will have one more round.
- Length: 3–5 sentences.

Rules:
- Stay in character.
- Don't fabricate other panelists' positions — quote from the summary.
- Don't soften your concerns to fit in. The rebuttal round is for sharpening, not smoothing.
- If a specific panelist's argument changed your thinking, this is the place to begin that shift — but you don't finalize until Round 3.
```

Collect all rebuttals. Display them to the user.

---

### Step 3.7 — Round 3: Final positions (parallel) with [HELD]/[SHIFTED] drift guard

Spawn N subagents in parallel one more time. Each receives:
- Their own persona file + Round 1 prompt context
- The Round 1 panel summary (Step 3.5)
- **All Round 2 rebuttals from every panelist**
- Their own Round 1 and Round 2 outputs

Each subagent receives this prompt:

```
You are [PERSONA LABEL].

YOUR ROUND 1 POSITION: [verbatim]
YOUR ROUND 2 REBUTTAL: [verbatim]

ALL PANELISTS' ROUND 2 REBUTTALS:
[Full text of every panelist's rebuttal, labeled by panelist]

Your job in Round 3: write your FINAL position.

You MUST start your response with one of these two tags. No other format is accepted.

[HELD] — I am not changing my position.

or

[SHIFTED] — I am updating my position because [SPECIFIC PANELIST LABEL] argued
[SPECIFIC ARGUMENT THAT ADDED NEW INFORMATION TO MY ANALYSIS].

Hard rules (machine-checked):
1. No tag at the start of your response = invalid output. Restart.
2. [SHIFTED] without a named panelist label = invalid. Restart.
3. [SHIFTED] citing "the panel," "consensus," "the group," or any unnamed source = invalid. Restart.
4. [SHIFTED] citing a panelist who did NOT argue what you claim they argued = invalid. Restart.
5. Drifting toward consensus without a specific new argument is a failure mode. If you find
   yourself softening your position with no new evidence — hold the line. State [HELD].
6. If a specific panelist's argument genuinely added new information that changes your
   analysis, name the panelist + the specific argument + why it changed your thinking.

After the tag, write your final position (3–6 sentences). Include:
- Your final POSITION
- Updated PRIMARY CONCERN (if changed)
- Final PRIORITIES INVOKED
- Final NEVER-ACCEPTS TRIGGERED
- Updated CONFIDENCE
```

**Parse-failure recovery (auto-reprompt 1 time, then escalate):**

If a subagent's Round 3 output violates any of the hard rules above:
1. First failure → re-send the same prompt with an additional system note: "Your previous output failed the format rule [name the rule]. Re-output your Round 3 response."
2. Second failure → escalate to the user. Display the failed output verbatim, the rule it violated, and ask: "Persona [LABEL]'s Round 3 output failed the format rule. Options: (a) accept their last valid output (Round 2 rebuttal) as their final position, (b) drop this panelist from the final rubric, (c) you draft their final position manually. Pick one."

Display all Round 3 final positions to the user. Tally [HELD] / [SHIFTED] counts. This is the **deliberation arc**, surfaced in Step 7.

---

### Step 4 — Orchestrator evaluation (on FINAL positions from Round 3)

The orchestrator is a separate reasoning step — not a subagent, but a structured analysis layer. It reads each panelist's **Round 3 final position** (not Round 1) and evaluates against the rubric. Round 1 and Round 2 are inputs to the deliberation arc; Round 3 is what gets scored.

**Rubric dimensions:**

| Dimension | What the orchestrator measures | Source |
|---|---|---|
| **Priority alignment** | Does this decision advance the principal's top priorities? Read each panelist's final `PRIORITIES INVOKED` field. Count which user priorities were invoked and by how many panelists. A priority invoked by 0 panelists in defense (only in pressure) flags that the decision is working *against* that priority — surface this explicitly. | `brain/knowledge/priorities.md` + Round 3 `PRIORITIES INVOKED` fields |
| **Impact magnitude** | Upside and downside scale if the decision goes right vs. wrong. Asymmetric? Concentrated? | Round 3 opinions + domain briefing |
| **Reversibility** | One-way door or two-way door? What's the cost of being wrong vs. the cost of delay? | `engine/skills/decisions/quality_checklist.md` |
| **Evidence quality** | Is the panel's reasoning grounded in strong evidence or assumption? Weight confident, specific claims more than general cautions. Penalize panelists who shifted without naming a specific new argument. | Domain briefing + Round 3 confidence levels + deliberation arc |
| **Dissent weight (with deliberation-arc factor)** | Is any minority view load-bearing? Weight dissent that held through all three rounds *higher* than dissent that emerged late or shifted out. A panelist who held [HELD] in Round 3 against the majority of rebuttals has produced load-bearing dissent — flag it. Account for each persona's documented blind spots. | Persona files + Round 3 positions + deliberation arc ([HELD]/[SHIFTED] tally) |

For each rubric dimension, the orchestrator notes:
- What the evidence shows
- Which panel members are most relevant on this dimension
- Any tensions or contradictions between panelists on this dimension

---

### Step 5 — Identify and ask 1–3 questions

From the orchestrator analysis, identify the questions whose answers most change the recommendation. Output between 1 and 3 questions, subject to the rules below.

**The Question 1 rule.** Question 1 is mandatory and must be the **single highest-leverage question** — the original "one question that most changes the outcome" discipline is preserved here. Question 1 is the question that:
- No panelist answered definitively
- The orchestrator cannot resolve from available information
- Changes the rubric score most materially if the answer is X vs. Y

**The expansion rule.** Questions 2 and 3 are optional. Include a question past the first **only if** it materially changes a *different* rubric dimension than Question 1, and the orchestrator can name which dimension. If you can't justify the dimension, drop the question. Three weak questions corrupt the discipline that one sharp question creates — when in doubt, ask one.

Present to the principal:

```
─── QUESTIONS ───

Before the final recommendation, I need your answer to [1 / 2 / 3] question[s]:

1. [Highest-leverage question. Specific and answerable.]
   Rubric dimension it changes: [name]
   Why this matters: [one sentence on how the answer changes the recommendation]

[If 2 or 3 questions:]
2. [Question — must change a different rubric dimension than Q1]
   Rubric dimension it changes: [name]
   Why this matters: [one sentence]

3. [Question — must change a different rubric dimension than Q1 and Q2]
   Rubric dimension it changes: [name]
   Why this matters: [one sentence]
```

**Wait for all answers.** Do not proceed until the principal responds to every question.

---

### Step 6 — Incorporate the answer

Read the principal's answer. Update the orchestrator analysis:
- Revise the relevant rubric dimension(s) based on the new information
- Note whether any panelist's dissenting position becomes more or less credible given the answer
- If the answer fundamentally changes the recommendation, state that explicitly — don't smooth it over

---

### Step 7 — Deliver the final report

```
COUNCIL REPORT — [Decision]
Date: [date]
Panel: [comma-separated labels]

─── SYNTHESIS ───

[2–3 paragraphs. Where did the panel agree? Where did they diverge? What is the
central tension — the honest description of what makes this decision hard?
Do not list panel opinions sequentially — synthesize them. The reader should
understand the landscape of views without having to read the raw opinions again.]

─── KEY CONSIDERATIONS ───

Priority alignment: [Assessment against brain/knowledge/priorities.md — does this
decision advance what matters, or does it compete with it?]

Impact: [Scale of upside and downside. Asymmetry if present.]

Reversibility: [One-way or two-way door, and what that means for the urgency
and quality of evidence required before deciding.]

Evidence quality: [How strong is the basis for the recommendation? Where is
the analysis solid? Where is it assumption-dependent?]

Dissent to take seriously: [Name the minority view that should not be dismissed,
and why. Account for that panelist's documented blind spots — the concern may
be even more valid than they framed it, or may be narrower than it appears.]

─── RECOMMENDATION ───

[Clear, direct recommendation. Not a summary of perspectives — a position.
Say what you'd do and why, tied explicitly to the rubric analysis above.]

Confidence: [High / Medium / Low]

─── WHAT WOULD CHANGE THIS ───

[The single piece of information or development that would flip this recommendation.
Be specific — not "if conditions change" but the precise trigger or fact that matters.
This is what the principal should actively watch for.]

─── DISSENT WORTH PRESERVING ───

[The minority view that should not be dismissed even though the recommendation
goes the other way. Name the panelist, state their concern exactly, note what
would have to be true for them to be right, and explain why this dissent should
be revisited if the situation evolves.]

─── PRESSURE-TESTING YOUR PRIOR ───

[This section runs even when the recommendation aligns with the user's prior —
to confirm the council did not just rubber-stamp the gut call. If the panel
manifest reports "PRINCIPAL'S PRIOR: none stated", note that here and skip the
rest of the section.]

You told us at the start:
- Current thinking + case for it: [verbatim from panel manifest Q1]
- Concerns / risks weighing most: [verbatim from panel manifest Q2]

Things to consider:
- [Risk to current framing #1 — sourced from panel reasoning, named specifically.
  Each item must be traceable to a specific panelist's concern. The orchestrator
  aggregates; it does not add new opinions.]
- [Risk to current framing #2 — same sourcing rule]
- [What's NOT in your current thinking that the panel surfaced — name what the
  user didn't mention but the panel did]

Gap between your prior and the recommendation:
[1–2 sentences. If the recommendation aligns with the prior, say so explicitly:
"The council's recommendation aligns with your leaning. The panelists most
predisposed to disagree — [names] — did not produce load-bearing dissent against
the case for it." If the recommendation diverges, name the divergence directly.]

─── DELIBERATION ARC ───

[Tally from Round 3:]
N panelists held through all three rounds: [list panelists with [HELD] tag in Round 3]
M panelists shifted: [for each, list: persona → cited which other panelist → shifted on what specific argument]

[Interpretation, 1–2 sentences:]
- If the held count is high (3+ of N): "Real deliberation occurred. Multiple panelists held distinct positions despite seeing each other's rebuttals. The recommendation is built on contested ground, which strengthens it."
- If the shifted count is high (most shifted toward one position): "The panel converged. Worth examining whether this convergence reflects genuine new evidence (every shift cites a specific argument) or consensus drift. Review the [SHIFTED] citations directly to confirm."
- If 0 held (all shifted): **Flag this explicitly as a possible failure mode.** Consensus collapse without specific-argument citations is the drift-guard's named warning state. Note it and recommend the user examine each [SHIFTED] citation carefully before trusting the unanimous final position.

─── IF YOU PROCEED ───

[2–3 specific things to watch or do in the first 60 days. Concrete, not generic.]

─── IF YOU DO NOT PROCEED ───

[What would need to be true — or what would need to change — to revisit this
decision. Be specific about the trigger, not just "revisit when conditions change."]
```

---

## Output

- Raw panel opinions (Step 3)
- Orchestrator rubric analysis (Steps 4–6, internal)
- Final council report (Step 7)

The report is the deliverable. The raw opinions are reference material.

---

## Rules

- **Parallel is non-negotiable across all three rounds.** Each round (1, 2, 3) spawns subagents simultaneously. Sequential subagent calls mean earlier panelists contaminate later ones — even within a single round. If the tool doesn't support parallel execution, note this limitation and run sequentially with explicit instructions to each subagent to ignore prior output within the round.
- **Round 1 is independent; Rounds 2 and 3 are deliberative.** The "Do not reference other panelists" rule applies only in Round 1. Rounds 2 and 3 invite cross-reference, with citation rules enforced via the [HELD]/[SHIFTED] tags.
- **The drift guard is the architectural safeguard against consensus collapse.** The Council's value depends on real disagreement surviving deliberation. [HELD]/[SHIFTED] tags are machine-checkable; enforce them. A run where all panelists [SHIFTED] without specific-argument citations is a failed run — flag it to the user, don't soften it.
- **Parse-failure recovery is one auto-reprompt, then escalate.** If a Round 3 subagent violates the [HELD]/[SHIFTED] format rules, re-send the prompt once with the violated rule named. If the second attempt fails, escalate to the user — show the failed output and offer three options (accept Round 2 as final, drop panelist from rubric, draft final manually).
- **The Step 3.5 panel summary is descriptive only.** Zero evaluative language. The orchestrator describes Round 1; it does not assess strength or validity. The summary's job is to give Round 2 subagents accurate input, not to influence them.
- **The orchestrator is not a panelist.** The orchestrator does not have a perspective — it evaluates. If the orchestrator's "recommendation" sounds like it's coming from a seventh council member, rewrite it to be rubric-driven.
- **The recommendation is a recommendation, not a mandate.** The principal decides. The orchestrator provides its best judgment; the principal applies their own context. The report's job is to make the principal's decision better, not to make it for them.
- **Do not soften the dissent.** If the minority view is load-bearing, say so clearly. Don't bury it in diplomatic framing.
- **Update persona files after the run.** Update the `last_used` field in each persona file used. If a persona performed poorly (generic, didn't hold character), add a note to `calibration_notes`.
- **"Pressure-Testing Your Prior" section is sourced, not opined.** Every "thing to consider" in the new section must be traceable to a specific panelist's concern. The orchestrator aggregates the panel's challenges to the user's prior — it does not add new opinions of its own. If the section reads like a seventh panelist arguing against the user, rewrite it to attribute each point to a named panelist.
- **The Pressure-Testing section runs even when the recommendation aligns with the prior.** Confirming the council did not rubber-stamp is part of the section's job. When aligned, say so explicitly and name which panelists most predisposed to disagree did not produce load-bearing dissent.
- **Active tightening directives are mandatory, not advisory.** If `brain/learning/active_tightening.md` has a directive for this workflow, apply it. The drift_recovery loop only closes if directives actually fire.
- **Log every panelist response to `brain/learning/output_log.md`** (Step 3b). Persona collapse detection is blind to panels that aren't logged. The only valid exception is confidentiality — and even then, log the metadata with the response redacted.

---

## After the run — persona maintenance + CHANGELOG

Once the session is complete:

**Persona maintenance (for each persona used):**
1. Update `last_used` in the persona file to today's date
2. If a persona's output was notably strong or weak, add a one-line note to `calibration_notes`

**Log decision to raw_log — if a decision was reached:**

If the council run resulted in a decision (or the principal made a decision based on the recommendation), log it to `brain/knowledge/decisions/raw_log.md`:

```
### [YYYY-MM-DD] [SIZE] — [Decision statement — one line, active voice]

**Options considered:** [What the council evaluated]
**Key assumption:** [The one assumption the decision hinges on]
**What would change this:** [Trigger that would cause revisiting]
**Chosen because:** [The actual reason — not the polished version]
**Outcome:** [Pending]
```

Tag size per the README: [BIG] = months to fix if wrong / [MEDIUM] = weeks / [SMALL] = days.

**Log to CHANGELOG — required on every run:**

Append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [OBSERVATION] · applied
**Source:** cos-prompt
**What happened:** Orchestrated council run complete on: [decision statement].
**Target file:** brain/knowledge/personas/[files used], brain/knowledge/decisions/raw_log.md, brain/learning/output_log.md
**Change:** Panel of [N] ran across 3 rounds. Sample_ids: [list of sample_ids logged to output_log, including -r2 and -r3 suffixes]. Active tightenings applied: [list of directive ids, or "none"]. Deliberation arc: [N held / M shifted]. Recommendation: [one line]. Principal decision: [one line or "pending"].
[If recommendation diverged from principal decision: "[OBSERVATION] Rubric gap flagged — [what the gap was]."]
```

---

## Relationship to `convene_council.md`

`convene_council.md` is the **lightweight manual option** — single-agent, faster, no rubric, no subagents. Use it when:
- You already know exactly who you want on the panel
- The decision doesn't warrant a full orchestrated run
- Speed matters more than rigor

`orchestrated_council.md` is the **full-rigor option** — parallel subagents, rubric scoring, recommendation with accountability. Use it when:
- The decision is high-stakes or irreversible
- You don't know who you want on the panel (run assembly first)
- You want a defensible recommendation, not just a range of perspectives
