---
name: dynamic-council
description: Convene a council of distinct perspectives to pressure-test a decision before you make it. The council is composed per-decision — you design it, or your agent designs it for you based on the decision at hand. Each member argues from a different lens; the agent synthesizes agreement, dissent, and a recommendation.
package: Advanced Capabilities — Chief of Staff
capability: 4 of 4
---

# Capability 4 — Dynamic Council

**What this adds:** For a hard decision, one agent gives you one perspective with one set of blind spots. A council gives you several deliberately *different* perspectives, run in parallel, then synthesized. The "dynamic" part: the council isn't a fixed panel — it's assembled fresh for each decision. You can name the members yourself, or let your agent design the right council based on what you're deciding.

**Requires:** an agent that can spawn parallel sub-agents (or run multiple perspective-passes sequentially) and then synthesize their outputs.

---

## When to convene a council (and when not to)

Councils cost time and tokens. Use them for decisions that are **high-stakes, hard to reverse, or genuinely uncertain**:
- A pricing or packaging change, a hire/fire, a big partnership, a strategy pivot, a board narrative, an irreversible architecture choice.

**Don't** convene for routine or easily-reversible calls. For those, the agent's normal judgment plus a quick challenge ("what's the strongest counterargument?") is enough. A council on a trivial decision is theater.

---

## How a council is composed (the dynamic part)

A council is **3–5 members**, each defined by three things:
- **Role/persona** — whose chair are they sitting in
- **Mandate** — what they're responsible for catching
- **Lens** — the angle they argue from

Two ways to assemble it:

### Mode 1 — You design it
You name the members for this decision. Example for a pricing decision:
> "Convene a council: a skeptical CFO, a churned customer, a competitor's head of sales, and our most ambitious AE."

### Mode 2 — Your agent designs it
You describe the decision; the agent proposes the council and explains *why* those seats. This is the default for "I'm not even sure who should weigh in." The agent should:
1. Classify the decision (financial / strategic / people / product / risk / reputational).
2. Pull relevant archetypes from the library below + generate any bespoke seats the decision needs.
3. Show you the proposed roster and let you add/cut a seat before it runs.

A good agent-designed council deliberately includes at least one member who is **predisposed to disagree** with the likely answer. A council that only confirms is worthless.

---

## Archetype library (reusable seats to draw from)

Keep these as a menu; mix bespoke seats in as needed.

| Archetype | Mandate / lens |
|---|---|
| **Skeptical CFO** | Stress the economics. Where's the math? What's the downside case? |
| **Red-team adversary** | Assume this fails. Argue the strongest case *against*. |
| **Customer advocate** | Speak for the user/buyer. What do they actually experience? |
| **Competitor strategist** | How would a smart rival exploit this move? |
| **Operator** | Can this actually be executed with the team/time we have? |
| **Domain expert [X]** | Bring deep knowledge of a specific field the decision touches |
| **Long-term steward** | Second-order and 5-year effects, not just the immediate win |
| **Pragmatist** | What's the simplest version that captures 80% of the value? |
| **Risk/compliance** | What breaks, what's exposed, what's irreversible |

---

## Decision frameworks to layer in

Have the council (or the synthesis step) run the decision through one or more proven frameworks rather than just vibes:
- **Pre-mortem** — "It's a year later and this failed. Why?" Each member answers.
- **Inversion** — instead of "how do we succeed," ask "how would we guarantee failure," then avoid that.
- **Second-order thinking** — "and then what?" two steps past the obvious effect.
- **SPADE** — Setting, People, Alternatives, Decide, Explain — for structuring the call and who owns it.
- **Debiasing pass** — check the leading option for anchoring, confirmation bias, sunk cost, base-rate neglect.

---

## Output format (the synthesis)

After the members run, the agent produces one brief:

```
## Council on: [decision]
**Members:** [roster + one-line why each was seated]

### Each seat's take (2–4 sentences each)
- [Member]: [their strongest point]
...

### Where they agree
[the consensus, if any]

### Where they split (the real tension)
[the genuine disagreement — this is usually the most valuable part]

### Recommendation
[the call, with confidence level]

### What would change this
[the one piece of information that would flip the recommendation]

### Dissent worth preserving
[any minority view strong enough to revisit if things go sideways]
```

The synthesis must **preserve dissent**, not average it away. The point of a council is to surface the disagreement you'd otherwise miss, not to manufacture consensus.

---

## Self-install (have your agent run this)

```
1. Save this file as a skill the agent loads when a decision is flagged "council-worthy."
2. Add a convening trigger to standing instructions:
   "For high-stakes / irreversible / genuinely uncertain decisions, offer to convene a
    council. Propose a roster (Mode 2) or accept a user-specified one (Mode 1)."
3. Save the archetype library as a reusable note the agent can pull seats from.
4. Implementation: spawn one sub-agent per seat in parallel, each prompted with its
   role + mandate + lens + the decision context (and relevant KB notes via Capability 3).
   Collect outputs, then run the synthesis template.
   (No parallel sub-agents in your runtime? Run the seats sequentially in one context —
    same result, slower.)
5. File the resulting council brief to Decisions/ so the reasoning is captured (Capability 1).
```

## Where this lives in your COS

- **This skill** → `.claude/skills/dynamic-council/SKILL.md` (matches your Skills Library's SKILL.md convention)
- **Archetype library** → `.claude/skills/dynamic-council/archetypes.md` (a reference template, like the other skills)
- **Convening trigger** → add to your `.claude/rules/` session-protocol rule
- **Council briefs** → filed to a `Decisions/` folder in your KB (Capability 1 captures the reasoning)

## Operating rules

- **Real disagreement, not roleplay theater.** Seat members who genuinely see it differently. If every seat agrees, the council was designed wrong.
- **Cap the size.** 3–5 seats. More becomes noise.
- **Always seat a dissenter** on a decision you're already leaning toward — that's where the value is.
- **Let the principal edit the roster** before it runs (Mode 2). It's their decision; they may know a seat is missing.
- **The agent recommends; the principal decides.** A council informs a judgment call, it doesn't make it.

---

*Capability 4 of the Chief of Staff Advanced Capabilities Package. Pairs with: [[03_advanced_kb_search]] (feeds each seat the right context), [[02_dreaming_introspection]] (can convene a council overnight on a hard open question), [[01_kb_auto_capture]] (captures the council's reasoning for later).*
