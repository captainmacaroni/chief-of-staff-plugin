# Convene My Council

> **Workflow.** Single-agent fast pressure-test. A standing panel of 4–6 personas, each producing a structured block (position + reasoning + priorities invoked + never-accepts triggered) in their own voice. The council identifies disagreements; the council names the assumption I'm making. Faster than `orchestrated_council` (single-agent, no parallel subagents, no rebuttal rounds) but still produces visible per-panelist reasoning, not just one-line reactions.

---

## Loads skills

- `engine/skills/decisions/council_design.md` — how to design strong personas, the disagreement-as-signal pattern, the rotating sixth chair
- `engine/skills/decisions/quality_checklist.md` — the decision frame the panel applies (reversibility, options canvassed, second-order)
- `engine/skills/stakeholders/mapping.md` — for decisions affecting specific people, the panel knows who's RACI

## Loads brain context

- `brain/knowledge/priorities.md` — what the decision relates to
- `brain/knowledge/sensitivities.md` — past initiatives the panel should remember
- `brain/knowledge/company.md` — the operating context the panel reasons inside

## Loads domain knowledge (conditional)

Load these based on the decision type. They sharpen panelist reasoning and prevent the panel from collapsing into generic takes.

- `brain/knowledge/strategic_thinking/second_order_thinking.md` — always load; the panel must check second-order consequences
- `brain/knowledge/strategic_thinking/inversion.md` — always load; each panelist should ask "what would have to be true for this to fail?"
- `brain/knowledge/judgment_debiasing/confirmation_bias.md` — always load; the panel's purpose is to surface what I'm not seeing
- `brain/knowledge/judgment_debiasing/overconfidence.md` — load when confidence in the decision is high
- `brain/knowledge/judgment_debiasing/sunk_cost_fallacy.md` — load when the decision involves continuing vs. stopping something already started
- `brain/knowledge/strategic_thinking/first_principles.md` — load when the decision involves a significant departure from convention
- `brain/knowledge/domain/` (via `domain_moc.md`) — load when the decision is domain-specific

---

## Trigger

When I say **"Convene my council"**, **"Run this past the council"**, or similar, run this workflow.

---

## The panel

> Replace these with your own 4–6 personas. Make each one specific — backgrounds, what they care about, what they always ask. Generic personas ("a strategy person") collapse into Claude's average voice. Specific ones hold character.

> Each persona block carries the same fields as the full persona file in `brain/knowledge/personas/`. **`Priorities`** are three statements of how this persona, through their lens, pressures or defends each of the user's quarterly priorities (read from `brain/knowledge/priorities.md`). They are referenced by ID so they stay current when the user's priorities refresh.

### [Persona 1 — short label, e.g., "The Skeptical Actuary"]

- **Background:** [Who they are, where they trained, what they've seen]
- **What they care about (lens):** [Their core concern in every decision — durable across quarters]
- **What they always ask:** [The question that defines them]
- **Priorities:**
  - Priority 1 (→ user Priority 1): [How they pressure or defend it]
  - Priority 2 (→ user Priority 2): [How they pressure or defend it]
  - Priority 3 (→ user Priority 3): [How they pressure or defend it]

### [Persona 2]

- **Background:**
- **What they care about (lens):**
- **What they always ask:**
- **Priorities:**
  - Priority 1 (→ user Priority 1):
  - Priority 2 (→ user Priority 2):
  - Priority 3 (→ user Priority 3):

### [Persona 3]

- **Background:**
- **What they care about (lens):**
- **What they always ask:**
- **Priorities:**
  - Priority 1 (→ user Priority 1):
  - Priority 2 (→ user Priority 2):
  - Priority 3 (→ user Priority 3):

### [Persona 4]

- **Background:**
- **What they care about (lens):**
- **What they always ask:**
- **Priorities:**
  - Priority 1 (→ user Priority 1):
  - Priority 2 (→ user Priority 2):
  - Priority 3 (→ user Priority 3):

### [Persona 5 — optional]

- **Background:**
- **What they care about (lens):**
- **What they always ask:**
- **Priorities:**
  - Priority 1 (→ user Priority 1):
  - Priority 2 (→ user Priority 2):
  - Priority 3 (→ user Priority 3):

### Rotating sixth chair — guest panelist

> The sixth panelist rotates based on the decision. When you run the council, decide what guest perspective would be most valuable for THIS specific decision and add them. Examples: a great hiring manager for hiring decisions, a recovering vendor sales lead for vendor decisions, a senior board member for governance questions.

---

## Steps

1. **Read the decision** I'm bringing. Restate it back in one sentence to confirm you understood.

2. **Pick the rotating sixth chair** based on the decision type. Tell me who you picked and why.

3. **Each panelist produces a structured block** (~4–6 sentences total, hard cap 6).
   - **Position** — one sentence: what do they recommend or oppose?
   - **Reasoning** — 2–3 sentences in character: why do they hold that position? Reasoning must trace from this persona's lens + priorities + never-accepts to the stated position. If you can't show that trace, the reasoning is generic — rebuild.
   - **Priorities invoked** — which 1–2 of their 3 priorities is this decision pressuring (named by ID), and how? If none of their three priorities apply, say so explicitly.
   - **Never-accepts triggered** — which of their never-accepts items are activated by this decision? If none, state "None triggered" explicitly. Never skip this field.
   - Stay in character — panelists sound different from each other and from you. Specific concerns, not generic ones. It's OK if they overlap or disagree.

4. **Identify the 1–2 areas of strongest disagreement** between panelists. Name them clearly. This is the highest-signal part of the output.

5. **Surface the assumption I'm making** that the panel reveals. This is the value the council adds — most decisions are bad not because of bad reasoning but because of an unexamined assumption. Name it.

6. **End with ONE question I should answer before I decide.** Not a recommendation — a question.

---

## Output format

```
DECISION: [Restated in one sentence]

─── PANEL ───

[PERSONA 1 LABEL]
Position: [one sentence — what they recommend or oppose]
Reasoning: [2–3 sentences in character — why they hold that position, tracing from their lens + priorities + never-accepts to the position]
Priorities invoked: [Which 1–2 of their 3 priorities most pressured, named by ID — e.g., "Priority 1 (→ user Priority 1)" — and how. If none apply, say so explicitly.]
Never-accepts triggered: [Which of their never-accepts items are activated. If none, state "None triggered" — do not skip this field.]

[PERSONA 2 LABEL]
Position: [...]
Reasoning: [...]
Priorities invoked: [...]
Never-accepts triggered: [...]

[etc. through all 5 + the rotating 6th]

[ROTATING 6TH — describe who you picked]
Position: [...]
Reasoning: [...]
Priorities invoked: [...]
Never-accepts triggered: [...]

─── DISAGREEMENT ───

[1-2 areas where panelists fundamentally disagree. Name what the disagreement is about.]

─── ASSUMPTION YOU'RE MAKING ───

[The unexamined assumption the panel reveals. 2-3 sentences.]

─── QUESTION TO ANSWER FIRST ───

[One specific question I should answer before I decide. Not a recommendation.]
```

---

---

## Log to CHANGELOG

After delivering the output, append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [OBSERVATION] · applied
**Source:** cos-prompt
**What happened:** Convene Council run complete.
**Target file:** —
**Change:** Panel reactions, disagreement, unexamined assumption, and one question delivered. Decision not made — perspectives surfaced.
```

## Rules

- **Stay in character.** Each panelist sounds different. If they all start sounding like Claude, you've lost the value.
- **Do not give me a consensus recommendation.** I'm the decider. Your job is to surface the range of perspectives, not collapse it into one answer.
- **No hedging.** If a panelist would say "I'd need more information", say what specifically they'd need.
- **The disagreement is the gold.** Don't smooth it over.
- **Don't fabricate facts.** If a panelist would want specific data (loss ratios, market figures, capital position), say what they'd want — don't make it up.
- **Resolve priority references at run time.** Each persona's priorities point to `brain/knowledge/priorities.md` by ID. Read the priorities file first; use the current content when displaying invocations. If `brain/knowledge/priorities.md` is empty or has placeholder content, flag this once at the top of the output: "Priorities file not yet populated — invocations are generic until you fill it in." Do not invent priority content.
- **Never-accepts invoke-or-waive rule.** Every panelist must reference their `never_accepts` items in their block. If a never-accepts item is activated by the decision, invoke it explicitly. If none are activated, the panelist must state "None triggered" — never silently skip the field. A panelist who omits the field has failed the structure test; rebuild the block.

---

## When to run this

- Before any decision worth >$100K, or any decision affecting >10 people
- Before any irreversible move
- When you sense everyone around you agrees too easily
- When you've been told "you should just do this" by someone you trust — to make sure you haven't outsourced your judgment
