---
skill_type: decisions
loaded_by: engine/workflows/thinking/council_assembly.md, engine/workflows/thinking/orchestrated_council.md
trigger: Building or evaluating a Council panel manifest
summary: Principles for designing a Council that pressure-tests rather than confirms — codified persona priors, mandatory dissent, cross-domain diversity, lens specificity.
context_cost: medium
---

# Council Design

> How to design a Council panel that actually pressure-tests decisions.

---

## The point of the Council

Asking an AI for an opinion gets you the average. The average is rarely wrong, but it's also rarely sharp — it smooths over the disagreement that contains the signal.

A Council is a panel of distinct personas, each held in character, each pushing in a different direction. **The disagreement between Council members is where the value is.** A consensus Council is useless; a Council where one panelist disagrees with three others is doing the job.

---

## What makes a strong persona

A strong persona has three things:

### 1. Specific background

Generic: "A finance person."
Specific: "A 25-year carrier CFO who lived through 2008. Cares about combined ratio above all. Skeptical of growth bets that haven't priced in soft-market risk."

The specificity is what lets the AI hold the character. Without it, the persona drifts into the AI's average voice within two sentences.

### 2. A core concern they always bring (the lens)

Each persona should have one thing they care about more than anything else. When they react to a decision, that concern is their lens. The lens is **durable** — it does not change quarter to quarter.

- The Skeptical Actuary's concern: **loss-ratio impact**
- The Customer-First PM's concern: **what does this change about the operator's Monday morning?**
- The S&P-Disciplined CFO's concern: **what does this do to our margin story?**
- The 30-Year Operator's concern: **who actually does the work after launch?**
- The Contrarian Outsider's concern: **why do we do it this way?**

When you read their reaction, you should be able to predict the lens they'll bring before they speak.

### 2a. Three priorities — how the lens applies to the user's quarter

A persona's lens is durable. The user's priorities are not — they refresh quarterly. The bridge between the two is the persona's **three priorities**: a structured statement of how their lens pressures or defends each of the user's current quarterly priorities (from `brain/knowledge/priorities.md`).

Each persona file declares its three priorities by **reference** — `Priority 1 (→ user Priority 1)` — rather than by inline content. That way the persona never goes stale when priorities refresh; the workflow resolves the reference at run time.

What the three priorities are for:

- **Round 1 in any council mode** — each persona must invoke at least one of their three priorities in their reasoning. This forces the panel to keep the user's quarter on the table; without it, councils drift into abstract strategy debates that have nothing to do with what actually matters this quarter.
- **The orchestrator's rubric** — the `Priority alignment` dimension reads directly off these invocations. If no panelist invokes a priority, the orchestrator flags that the decision may not actually advance the quarter — even if it sounds strategic.
- **The user, when reading the report** — three priorities per persona, surfaced visibly in the output, makes it easy to see whether the council is grading the decision against what the user said matters, or against what the AI thinks should matter.

A persona without three priorities is allowed in the library but is treated as a generic perspective — it will not be invoked unless `brain/knowledge/priorities.md` is empty (in which case all personas degrade to generic mode and the workflow flags this).

### 3. A question they always ask

Each persona has a default question. It's the thing they ask in every meeting, the thing colleagues tease them about, the thing that defines them.

- "Show me the math."
- "What does this change for the user?"
- "What's the worst-case narrative?"
- "Who's the named operator?"
- "Why do you do it that way?"

These signature questions are the persona's calling card. They're what makes the Council readable — when you scan the output, you immediately know which panelist is talking.

---

## How many panelists

**Four to six.** Lower than four → not enough range. Higher than six → the output dilutes, individual voices blur, the disagreement signal gets harder to spot.

The standard structure:

- **Three or four core personas** that you keep for every Council session — your standing panel
- **One or two rotating personas** that change based on the decision type

The standing panel gives you continuity. The rotating chair gives you fresh range.

---

## The rotating sixth chair

The rotating chair is selected based on the decision:

| Decision type | Rotating chair |
|---------------|----------------|
| Hiring decision | A great hiring manager from a different industry |
| Vendor / build vs. buy | A recovering vendor sales lead |
| Pricing decision | A behavioral economist or pricing strategist |
| Org structure | A consultant who's seen 50+ reorgs |
| Communications / PR | A crisis communications veteran |
| Technical architecture | A senior staff engineer who's burned by past tech debt |

When the Council workflow runs, the AI should propose the rotating chair before convening — give you a chance to redirect if the picked persona isn't right for this specific decision.

---

## Anti-patterns

| Anti-pattern | Why it's wrong | The fix |
|--------------|----------------|---------|
| **Generic personas** | They collapse into the AI's average voice. Output reads as one indistinct voice. | Specific background + core concern + signature question. All three. |
| **Personas that all roughly agree** | Defeats the point. The Council is for disagreement. | When building the panel, deliberately include perspectives that disagree on prior decisions. |
| **The "yes-man" persona** | A panelist who exists to validate your instinct is dead weight on the panel. | Every persona should be willing to disagree with you. If a panelist is always nodding, drop them. |
| **Inviting the actual person as the persona** | Modeling a real, named person creates two problems: (a) they may behave differently than the model, and (b) it feels like you're putting words in their mouth. | Use archetypes informed by people you know. "A 30-Year Operator like [Name]" not "[Name]". |
| **Convening without a real decision** | The Council is a heavy tool. Using it for low-stakes choices makes you stop using it for high-stakes ones. | Reserve for decisions affecting >10 people, >$100K, or that are irreversible. |
| **Personas without specific `never_accepts`** | They state concerns but don't push back. Output reads as polite skepticism — diplomats with no positions. The Council's job is pressure-testing; politeness defeats it. | Every persona must have 2–3 specific `never_accepts` items grounded in the domain briefing. Generic caution ("might be risky") doesn't count. Test: can you predict what kind of claim the persona would reject before they speak? If no, the items are too vague. |

---

## The disagreement-as-signal pattern

After all panelists have reacted, the Council should identify **the 1–2 areas of strongest disagreement** and treat them as the primary output.

Three things to look for in the disagreement:

1. **Conflicting success criteria.** One panelist defines success one way, another defines it another way. You haven't picked which one matters most. → That's the assumption you're making.
2. **Different time horizons.** One panelist is optimizing for next quarter, another for next decade. You may be solving the wrong-horizon problem.
3. **Different risk priors.** One panelist sees this as bet-the-company; another sees it as routine. You need to know which prior is right.

The Council's job is to surface these disagreements clearly, not to resolve them. **Resolution is your job.**

---

## What the Council should NOT do

- **Give you a consensus recommendation.** You're the decider. The Council surfaces; it does not decide.
- **Soften the disagreement.** "The Council generally agreed that..." is a Council that failed.
- **Speak with one voice.** If all the panelists sound the same, they've drifted into the AI's average. Recalibrate.
- **Apply the standing panel mechanically.** If a decision doesn't suit the standing panel, swap personas — don't force-fit.

---

## The rebuttal architecture (Mode 3) and the consensus-drift failure mode

Mode 3 (`orchestrated_council.md`) runs three rounds of parallel reasoning: Round 1 (independent opinions), Round 2 (rebuttals with cross-reference), and Round 3 (final positions with machine-checkable [HELD]/[SHIFTED] tags). The architecture solves a real problem and creates a real risk that must be guarded against.

### What three rounds buy you

The Council's value depends on real disagreement surviving deliberation. Single-round parallel reasoning produces independent opinions, but never tests them against each other. The user reads the panel output, sees the disagreement, and has to do the work of figuring out which dissent is load-bearing under pressure.

Three rounds — Round 1 independent, Round 2 rebuttal, Round 3 final with citation — let the panel pressure-test each other. Dissent that survives three rounds is much stronger signal than dissent that exists in isolation. A panelist who [HELD] in Round 3 against the majority of rebuttals has produced something specifically defensible.

### The consensus-drift failure mode

The risk: people (and LLMs in character) often soften their position when they see disagreement, especially when an orchestrator has just summarized everyone's view. The deliberation can collapse into a consensus that wasn't actually earned by new evidence — just by social pressure rendered in tokens.

This is named in the AI debate literature as the dominant failure mode for iterative deliberation. Without a guard, three rounds of "discussion" produce one comfortable agreement, and the Council's whole signal disappears.

### The drift guard

The [HELD] / [SHIFTED] tag system in Round 3 is the machine-checkable defense. The rules are strict on purpose:

1. **Every Round 3 output must start with [HELD] or [SHIFTED].** No tag = invalid output.
2. **[SHIFTED] without a named panelist label is invalid.** Citing "the panel" or "consensus" doesn't count.
3. **[SHIFTED] citing a panelist who didn't argue what you claim they argued is invalid.** Hallucinated arguments are filtered out.
4. **The deliberation arc (held count vs. shifted count, with citations) is surfaced in the final report.** The user can see how the deliberation actually unfolded.

The held count is the signal. Five panelists, zero held = consensus collapse, run is suspect. Five panelists, four held, one shifted citing a specific argument = real deliberation happened, the unanimous-ish recommendation is trustworthy.

### Implications for persona design

If you're building a persona, design it to hold positions under pressure. Strong personas have specific `never_accepts` items that don't bend to social proof. Weak personas drift toward whoever sounds most confident in Round 2. The Council's drift guard catches this *as a system property*, but the underlying fix is in the persona file: specific lens, specific `never_accepts`, specific blind spots that the orchestrator can use to weight the dissent.

---

## Loaded by

- `engine/workflows/thinking/convene_council.md`
- `engine/workflows/thinking/council_assembly.md`
- `engine/workflows/thinking/orchestrated_council.md`
