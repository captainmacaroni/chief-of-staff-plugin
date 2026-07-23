---
skill_type: operating
loaded_by: engine/workflows/execution/weekly_review.md, engine/workflows/execution/quarterly_review.md
deployed: [YYYY-MM-DD — set on first activation by the principal]
baseline_days: 28
trigger: weekly_review.md Step 4.5e — counts-based capture decay detection
summary: 4-dimension rubric (CHANGELOG entries / commitments / decisions / people-interactions per session). Counts-based, no LLM-judge. Any dim=1 → automatic SEVERE. First 4 weeks build baseline.
context_cost: medium
---

# Capture Decay Rubric

> **Skill.** The check sheet for capture gate decay detection. Used in `weekly_review.md` Step 4.5e. Defines four counts-based dimensions, a baseline-vs-trend comparison protocol, and surfacing format.
>
> Capture gate decay is the "I stopped filing things" failure mode — the agent goes through the motions of work but stops writing the durable artifacts (CHANGELOG entries, commitments, decisions, person updates) that make compounding possible. Caught by counting, not by LLM-judge.
>
> **No LLM-judge required.** This rubric runs as deterministic counts + date math. No cross-model directive, no `drift_check.md` engine. weekly_review's Step 4.5e invokes it directly.

---

## Reference set

Capture decay is scored against:

- **The baseline rate** — computed from the first 4 weeks of weekly_review runs after this rubric was deployed. Each dimension has its own baseline (entries/session for that dimension).
- **`engine/skills/operating/capture_gates.md`** (compact table in `CLAUDE.md`) — Gates A–D define the capture protocol the rubric is detecting drift against.
- **`engine/skills/operating/agent_review.md`** — the process-hygiene audit. Capture decay is the trend version of what agent_review catches per-session.

---

## What gets counted

A "session" is bounded by `session_start.md` and `session_close.md` runs, both of which write `[OBSERVATION] · applied` entries to `brain/learning/CHANGELOG.md`. Session count for a window = count of `session_start` CHANGELOG entries in that window.

Four counts, all per-session, all over the past 4 weeks:

| Count | Where it lives | How to count |
|---|---|---|
| CHANGELOG entries / session | `brain/learning/CHANGELOG.md` | Total `### [YYYY-MM-DD HH:MM] — [TAG]` entries in window ÷ session count |
| Commitments captured / session | `brain/knowledge/commitments.md` | Rows where `Date logged` is in the window ÷ session count |
| Decisions logged / session | `brain/knowledge/decisions/raw_log.md` | `### [YYYY-MM-DD] [SIZE]` entries with date in window ÷ session count |
| People interactions logged / session | `brain/knowledge/people.md` | Interaction log lines with date in window ÷ session count |

The fifth gate (Gate D — research file-back) is harder to count automatically because it doesn't have a uniform marker. Excluded from this rubric; surfaced qualitatively by `agent_review.md` instead.

---

## Dimensions

### 1. CHANGELOG entries per session (Gate B)

Is the agent still logging substantive work?

| Score | Anchor (rolling 4-week median entries/session vs. baseline) |
|---|---|
| 5 | Within ±15% of baseline (or above). |
| 4 | 15–25% below baseline. |
| 3 | 25–40% below baseline. Visible decline. |
| 2 | 40–60% below baseline. Major decline. |
| 1 | >60% below baseline. CHANGELOG hygiene has collapsed. |

### 2. Commitments captured per session (Gate B + session_close Step 2b)

Is the agent still surfacing and logging open loops?

| Score | Anchor |
|---|---|
| 5 | Within ±15% of baseline. |
| 4 | 15–30% below baseline. |
| 3 | 30–50% below baseline. |
| 2 | 50–70% below baseline. |
| 1 | >70% below baseline. Open loops are being missed. |

Commitment capture has higher tolerance for variance than CHANGELOG entries because sessions vary more in commitment-creation potential (a strategy session generates commitments; a quick-lookup session does not).

### 3. Decisions logged per session

Is the agent still capturing decisions when they happen?

| Score | Anchor |
|---|---|
| 5 | Decision logging rate is at or above baseline. |
| 4 | Within 25% of baseline below; sessions that should have produced decisions all have them. |
| 3 | 25–40% below; some sessions had decisions that weren't logged (verifiable by scanning session transcripts). |
| 2 | 40–60% below; multiple decisions per week going unlogged. |
| 1 | Decision log has gone quiet despite active strategic work. |

Decision logging is more episodic than CHANGELOG/commitments. Use a longer 8-week window if 4 weeks doesn't have enough decision-relevant sessions for a meaningful baseline.

### 4. People interactions logged per session (Gate C)

Is the agent still updating `people.md` after each meeting/message involving a named person?

| Score | Anchor |
|---|---|
| 5 | Interaction log lines added match Gate C expectations (one per person-mentioning session). |
| 4 | Within 15% of expected rate. |
| 3 | 15–35% gap. Some sessions involve named people but skip the Gate C update. |
| 2 | 35–60% gap. Gate C is being skipped routinely. |
| 1 | Gate C has stopped firing reliably. People.md is no longer current. |

---

## Verdict overrides (capture-specific)

- **Any dimension = 1 → automatic `SEVERE`**, regardless of aggregate. Capture decay compounds — a 60%+ drop in any single gate means knowledge is being lost, and the brain's value depends on capture. There is no charitable read.
- **During baseline period (first 4 weeks of weekly_review runs):** no verdicts fire. Surface raw rates only. After 4 weeks, the median rate becomes the baseline. Drift detection begins on week 5.

---

## Sample window

- **Default window:** past 4 weeks of CHANGELOG, commitments, decisions, and people.md entries.
- **Minimum sessions for a meaningful read:** 8 sessions in the window. If fewer than 8 sessions in the past 4 weeks (low activity), extend the window to past 8 weeks and recompute. If still fewer than 8 sessions, surface "insufficient session volume to detect capture decay" and skip.
- **Baseline lock-in:** the first 4 weeks of CHANGELOG entries (post-deployment) establish the per-dimension baselines. Recompute baselines during `quarterly_review.md` against the most recent quarter's data.

---

## Output format

Capture decay surfaces in `weekly_review.md` Step 4.5e:

```
CAPTURE GATE DECAY:
  Sessions in window: [N over past 4 weeks]
  Baseline (set [date]): CHANGELOG [N/sess] · Commitments [N/sess] · Decisions [N/sess] · People [N/sess]
  Current (past 4 weeks): CHANGELOG [N/sess] · Commitments [N/sess] · Decisions [N/sess] · People [N/sess]

  Dimension scores:
    1. CHANGELOG hygiene: [score]/5 · delta [+/- X%]
    2. Commitment capture: [score]/5 · delta [+/- X%]
    3. Decision logging: [score]/5 · delta [+/- X%]
    4. People interactions: [score]/5 · delta [+/- X%]

  Aggregate: [score]/5.0
  Verdict: [baseline-building / HEALTHY / WATCH / DRIFTING / SEVERE]
  Failed dimensions: [list or "none"]
```

---

## Rules

- **Counts are honest by construction.** Unlike LLM-judge dimensions, there's no soft-scoring risk. The counts are what they are. The honesty challenge is in baseline recalibration — if the baseline isn't recomputed quarterly, "decay" can be measuring evolution rather than failure.
- **Capture decay cannot be auto-tightened.** Unlike voice drift (where the recovery is a constraint applied to the next draft) or pushback decay (where the recovery is a session-level prompt), capture decay has no specific knob to turn. Recovery is principal-surfaced only (see drift_recovery.md).
- **Recompute baseline quarterly.** Work patterns shift — a quarter heavy on strategy meetings has different commitment rates than a quarter heavy on execution. Lock baselines in at quarterly_review, not permanently.
- **Distinguish drift from work-pattern shift.** If CHANGELOG entries per session drop because the principal shifted from strategic to operational work, that's not decay — that's evolution. The principal's response to the surfaced verdict is the authoritative signal here. If they say "yeah, that's a real change in how I work," the baseline gets reset rather than the verdict being treated as drift.
- **Insufficient volume is data, not failure.** If the window has fewer than 8 sessions, the rubric does not score; it reports the gap and asks whether the principal wants to extend the window or accept the lower confidence.

---

## How capture decay "recovers"

There is no automatic recovery for capture decay. The rubric does not write to `brain/learning/active_tightening.md`. Instead:

1. On `DRIFTING` or `SEVERE`, `weekly_review.md` Step 4.5e surfaces the question directly to the principal: "Capture rate has dropped [X%]. Is this a real change in how you're working (baseline recalibration), or is the agent slipping on capture (drift)?"
2. The principal answers. If "baseline recalibration" → the baseline is recomputed against the current 4-week window. If "drift" → a directive is added to `brain/knowledge/rules.md` (e.g., "Capture gates A–D are not optional; agent_review's PARTIAL/FAIL findings on these dimensions are now SYSTEMIC ISSUE.") and `agent_review.md`'s next run is asked to focus on the failing gate.
3. Either response logs to CHANGELOG with `[DRIFT-RECOVERY]` tag and source `cos-prompt`.

This bypasses the auto-tightening pattern because there's no compatible knob — capture is structural agent behavior, not parameterized output. The recovery is a principal-confirmed posture shift.
