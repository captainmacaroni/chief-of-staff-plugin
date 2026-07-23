---
workflow_type: execution
trigger: "what did you learn this week" / "learning digest" / delivered with every weekly_review Step 8
owner: agent
last_calibrated: 2026-07-23
task_type: reporting
estimated_context_cost: low-medium
---

# Learning Digest

> **Workflow.** The retention artifact. The kit's core promise — *it gets sharper every week* — is invisible unless it's shown. This digest is the weekly proof: what I learned, what changed, what I want to change next, with evidence, in under a minute's read. If a week's digest is empty, that is itself the finding — say so and say why.

## Loads skills

- `engine/skills/operating/confidentiality.md` — the digest may be forwarded; keep it shareable-tier

## Loads brain context

- `brain/learning/CHANGELOG.md` — past 7 days: applied / proposed / pending, by tag and source
- `brain/learning/Observation_Directives.md` — directives created, confirmed, or graduated this week
- `brain/learning/pushback_log.md` + drift verdicts from the week's `[DRIFT-CHECK]` entries
- `engine/evals/*.md` results logs — any runs this week
- `brain/workspaces/*/STATUS.md` — objectives advanced this week (headline deltas only)

## Steps

### Step 1 — Mine the week

From the last 7 days of CHANGELOG (plus the sources above), collect:
- **Learned:** new facts, rules, sensitivities, people intel filed ([ADD] entries + Gate A/C/D captures) — pick the 3–5 that most change future behavior
- **Changed:** applied changes to how I operate ([CHANGE] entries, tier promotions, permission rows loosened/tightened, directives graduated to rules)
- **Corrected:** [MISS] entries and what each now prevents (misses are wins here — the loop caught them)
- **Wants:** pending/proposed entries awaiting the principal + observation directives being watched
- **Proof:** eval pass rates, drift verdicts (HEALTHY/DRIFTING), capture counts vs. baseline, objectives advanced

### Step 2 — Deliver

```
─── WHAT I LEARNED THIS WEEK — [date range] ───

LEARNED (now permanent):
- [item — one line each, concrete: "Board pre-reads go out Thursday, not Friday — filed as standing rule"]

CHANGED (how I operate differently now):
- [item + what triggered it: "Stopped opening emails with context recaps — you corrected this twice"]

CAUGHT & CORRECTED:
- [each MISS → what it now prevents. If zero: "No misses caught this week" — and if capture
  counts are also near zero, flag that honestly: quiet can mean healthy or asleep.]

WANT TO CHANGE (your call):
- [pending proposals, one line + what approving does]

PROOF:
- [evals: N/N checks passing (delta vs. last week)] · [drift: verdicts] · [captured: N
  decisions, N commitments, N people updates] · [objectives advanced: slug — delta]

One thing to know: [the single most consequential line of the week]
```

Hard rules: under 250 words. Every line traceable to a CHANGELOG entry or log — no vibes, no padding, no manufactured wins. An honest thin week beats an inflated one; inflation is voice-of-the-product suicide.

### Step 3 — Log

Append `[REVIEW]` entry to `brain/learning/CHANGELOG.md`: digest delivered, period covered, counts per section.

## Relationship to other workflows

| Workflow | Relationship |
|---|---|
| `weekly_review.md` | Step 8 delivers this digest as the opening of the weekly brief — the review is the engine room, the digest is the deck |
| `dreaming.md` | Directives it created this week appear under WANT TO CHANGE |
| `system_status.md` | If a PROOF source is unavailable (evals never run, judging off), the digest says so rather than skipping the line |
