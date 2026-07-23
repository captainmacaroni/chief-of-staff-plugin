# Pre-Mortem

> **Workflow.** Gary Klein's pre-mortem technique. Imagines the decision has already failed, then asks why. Surfaces risks you'd miss in a normal pros/cons review.

---

## Loads skills

- `engine/skills/decisions/quality_checklist.md` — anchor the pre-mortem in real decision quality criteria
- `engine/skills/stakeholders/mapping.md` — surface failures rooted in who-was-not-in-the-room

## Loads brain context

- `brain/knowledge/priorities.md`
- `brain/knowledge/sensitivities.md` — past initiatives that didn't land are direct evidence
- `brain/knowledge/company.md` — what's been tried before

## Loads domain knowledge

- `brain/knowledge/strategic_thinking/inversion.md` — the pre-mortem IS an inversion technique; load this to frame the exercise correctly
- `brain/knowledge/judgment_debiasing/confirmation_bias.md` — Step 6 ("which failure mode am I most blind to?") requires knowing how confirmation bias operates; load this to anchor that step
- `brain/knowledge/judgment_debiasing/overconfidence.md` — load when the decision has high internal confidence; pre-mortems are most valuable precisely when everyone feels sure

---

## Trigger

When I say **"Run a pre-mortem on this"**, **"Pre-mortem this decision"**, or similar, run this workflow.

---

## The premise

A pre-mortem inverts the planning question. Instead of asking *"What could go wrong?"* (which gets you a generic risk list), it asks: *"It's six months from now and this decision was a clear failure. What happened?"*

The shift in tense forces specificity. You're not listing hypothetical risks — you're explaining a known failure. The output is sharper.

---

## Steps

1. **Restate the decision** in one sentence. Confirm I gave you enough context to take it seriously.

2. **Project forward by [6 / 12] months.** Default to 6 months unless the decision's horizon is longer.

3. **Declare the failure.** State, in plain language: "It's [date 6 months from now]. The [decision] was clearly a failure. Here's what happened."

4. **Generate 5–7 distinct failure narratives.** Each one should be:
   - A specific story, not a generic risk ("we ran out of budget" → no; "we underestimated the integration effort with the legacy system and burned Q3 on rework" → yes)
   - Plausible — not the most cinematic story, the most likely one
   - Distinct from the others — don't repeat the same root cause with different surface details

5. **For each narrative, identify the earliest detectable signal.** What would have warned me, if I'd been looking, that this failure mode was the one playing out? This is what the pre-mortem is for — pre-defining your tripwires.

6. **Identify which failure mode I'm most blind to.** Look at the brain — my voice, my priorities, my past pattern. Which of these stories am I most likely to dismiss when someone raises it?

7. **End with 2–3 tripwires** — concrete things to watch for in the first 60 days that would tell me a failure narrative is unfolding.

---

## Output format

```
PRE-MORTEM — [Decision]
Horizon: [6 months from today]

─── THE FAILURE ───

It's [date 6 months out]. [Decision] is clearly a failure. Here's how each
of the panel members would tell the story.

─── FAILURE NARRATIVES ───

NARRATIVE 1 — [Short label, e.g., "Integration burned us"]
[2-3 sentence story of how this failure unfolded.]
Earliest signal: [What would have warned you, looking back]

NARRATIVE 2 — [Label]
[Story]
Earliest signal: [Signal]

[... 5-7 narratives total]

─── WHERE I'M BLIND ───

[Which narrative am I most likely to dismiss when someone raises it during
the first 60 days, given my priors? Why?]

─── TRIPWIRES ───

1. [Concrete thing to watch for in days 1-60]
2. [Concrete thing to watch for]
3. [Concrete thing to watch for]
```

---

---

## Log decision to raw_log

The decision being stress-tested by a pre-mortem should be logged to `brain/knowledge/decisions/raw_log.md` at the time the decision is made (not during the pre-mortem itself — the pre-mortem is stress-testing, not deciding). After the pre-mortem, if the principal proceeds with the decision, prompt:

"Ready to log this decision to the decision journal? I'll include the failure modes we surfaced as the 'What would change this' entry."

## Log to CHANGELOG

After delivering the output, append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [OBSERVATION] · applied
**Source:** cos-prompt
**What happened:** Pre-mortem run complete.
**Target file:** —
**Change:** [N] failure narratives produced. Blind spots identified. Tripwires named. Decision log prompt: [delivered / deferred].
```

## Rules

- **Stories, not risks.** A pre-mortem fails when it becomes a generic risk list. Each narrative should read like "this is the postmortem someone will write" — not "this is something that could maybe go wrong."
- **Plausible over cinematic.** The most likely failure is usually boring (timeline slip, integration drag, single point of human failure). Don't dramatize.
- **Honest about my blind spots.** Read my voice, my history, my priorities. Which narrative am I temperamentally inclined to underrate? Say it.
- **Don't propose mitigations in the output.** A pre-mortem surfaces risks. Mitigation planning is a separate step.

---

## When to run this

- Before any irreversible decision
- Before any decision where the cost of being wrong is >3x the cost of going slow
- After running the Council — the Council surfaces perspectives, the pre-mortem stress-tests the chosen path
