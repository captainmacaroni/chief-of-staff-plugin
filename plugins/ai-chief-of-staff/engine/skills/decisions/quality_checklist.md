---
skill_type: decisions
loaded_by: engine/workflows/thinking/orchestrated_council.md, engine/workflows/thinking/pre_mortem.md, engine/workflows/execution/meeting_debrief.md
trigger: Any decision review — Council orchestrator evaluation, pre-mortem, or post-decision audit
summary: Five-factor checklist (reversibility, options, sunk cost, second-order effects, evidence quality) for evaluating decision quality independent of outcome.
context_cost: medium
---

# Decision Quality Checklist

> How to think about whether a decision is being made well, regardless of which way it lands.

---

## The five factors

A decision is high-quality when these five are addressed. Note: "high-quality" is about the **process**, not the **outcome**. You can make a high-quality decision that turns out badly (you got unlucky), or a low-quality decision that happens to work out (you got lucky). Outcome is one input; process is the only thing you control.

### 1. Reversibility (the Bezos two-way door)

> "There are decisions which are consequential and irreversible — Type 1. And there are decisions that are changeable, reversible — Type 2." — Jeff Bezos

For each decision, ask: **if this turns out wrong, how easy is it to undo?**

- **Two-way door (Type 2 — reversible):** Move fast. Make the call. If wrong, fix it.
- **One-way door (Type 1 — irreversible):** Slow down. Demand more rigor. Make sure all five factors are addressed before committing.

A common failure is treating Type 2 decisions like Type 1 (overthinking reversible calls) or treating Type 1 like Type 2 (under-thinking irreversible ones). Both waste resources.

### 2. Options canvassed

> "I never allow myself to have an opinion on anything that I don't know the other side's argument better than they do." — Charlie Munger

For each decision, ask: **have at least three real alternatives been considered?**

- If only one option is on the table, the decision isn't a decision — it's a foregone conclusion.
- If two options are on the table, you're often missing the dark-horse third (do nothing, do the opposite, do something orthogonal).
- The third option's job is to stress-test the first two by making them defend themselves.

The Council workflow (`engine/workflows/thinking/convene_council.md`) is one way to generate alternatives that don't pattern-match to your default.

### 3. Sunk-cost guard

> "Past costs don't matter. Only future expected value matters." — economic principle

For each decision, ask: **am I keeping going because it's right, or because I've already invested?**

The sunk-cost trap is everywhere — a project, a hire, a market entry, an initiative. You spent money or time on it; the future return looks marginal; the temptation is to "see it through" because of what's already gone in.

The test: imagine you were making the decision today from scratch, with no prior investment. Would you still proceed? If no, the sunk cost is talking.

### 4. Second-order effects

> "Failing to consider second-order effects is the cause of disastrous decisions." — Howard Marks (paraphrased)

For each decision, ask: **and then what?**

First-order thinking stops at the immediate effect. ("We'll launch this feature → customers will use it.")
Second-order thinking continues. ("We'll launch this feature → customers will use it → competitors will copy it within 6 months → our differentiation will erode → we need a Plan B for that erosion.")

Many decisions look great at first order and terrible at second. Some look painful at first and brilliant at second. Both are missed without the explicit prompt.

### 5. Pre-mortem viability

For each decision, ask: **could I name three plausible ways this fails?**

If you can't name three, you haven't thought hard enough. The pre-mortem workflow (`engine/workflows/thinking/pre_mortem.md`) is the structured way to do this.

If you can name three but dismiss them all, you've thought about failure abstractly but not seriously. Treat each plausible failure as if it were the one that actually happened — what would you have wished you knew?

---

## When to escalate to the Council or Pre-mortem

The five factors above are the floor. For some decisions, that floor isn't enough.

| Trigger | Escalation |
|---------|------------|
| **One-way door (Type 1)** | Always run a pre-mortem (`engine/workflows/thinking/pre_mortem.md`). The asymmetry of consequences justifies the extra time. |
| **Decision affects >10 people or >$100K** | Convene the Council (`engine/workflows/thinking/convene_council.md`). |
| **Everyone around you agrees too easily** | Convene the Council. Easy agreement is a yellow flag. |
| **You feel personally invested or defensive** | Convene the Council. Strong personal stake distorts judgment. |
| **The decision feels obvious** | Convene the Council. "Obvious" is the most expensive word in decision-making. |

---

## Anti-patterns

| Anti-pattern | Why it's wrong |
|--------------|----------------|
| **Confusing outcome with process** | A bad outcome from a good process is unlucky. A good outcome from a bad process is dangerous — it teaches you to repeat the bad process. |
| **Treating irreversible as reversible** | Hiring decisions, capital commitments, public statements. These look reversible but aren't — undoing them carries reputational and operational cost. |
| **Running the checklist as ritual instead of test** | If every decision passes every factor every time, you're not actually applying the test — you're rubber-stamping. |
| **Outsourcing the call to a framework** | Frameworks inform decisions. They don't make them. If the framework says one thing and your gut says another, that's a signal to dig deeper — not to ignore one or the other. |

---

## Loaded by

- `engine/workflows/execution/calendar_audit.md` — to flag flagged meetings that are actually decision-disguised
- `engine/workflows/execution/weekly_prep.md` — to surface the week's reversible vs. irreversible calls
- `engine/workflows/thinking/convene_council.md` — to anchor the Council's frame
- `engine/workflows/thinking/pre_mortem.md` — to ground the pre-mortem in real quality criteria
