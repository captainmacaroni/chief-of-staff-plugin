---
workflow_type: execution
trigger: "system status" / "what's on and off" / "health check" / after any upgrade
owner: agent
last_calibrated: 2026-07-23
task_type: diagnostics
estimated_context_cost: low
---

# System Status

> **Workflow.** The fail-loudly dashboard. Every capability the kit promises is either ON, DEGRADED (running below its design), or OFF — with the reason and the one action that would fix it. Silent degradation is the failure mode this workflow exists to kill.

## Loads brain context

- `brain/config.md` — autonomy, judge, scheduling, cadence, permission matrix
- `brain/identity/setup.md` — setup_complete, tooling
- `brain/identity/voice.md` — `Samples populated:` flag
- `brain/learning/CHANGELOG.md` — last-run dates per workflow (dreaming, weekly_review, evals)
- `brain/learning/pushback_log.md` + `brain/learning/output_log.md` — baseline progress, unverified-count rate
- `brain/connectors/README.md` — connector inventory status
- `brain/learning/brain_fuel_LOG.md` — open activation gates

## Steps

### Step 1 — Assess each capability

| Capability | ON when | DEGRADED / OFF when |
|---|---|---|
| **Capture + changelog** | CHANGELOG has entries from recent sessions | No entries in 7+ days of active use → DEGRADED (capture decay suspected) |
| **Boot cache** | `brain/STATE.md` fresh (≤3 days) | Stale/missing → DEGRADED (sessions boot slow) |
| **Scheduled passes** | `scheduling: cowork-tasks` (or cli-cron) and last dreaming/review runs match cadence | `scheduling: manual` → DEGRADED by design (say so: "runs only when you ask"); scheduled but last run overdue → DEGRADED (scheduler broken) |
| **Dreaming** | Ran within its `dreaming_frequency` window | Never ran / overdue → OFF or DEGRADED with reason |
| **Cross-model judging** | `judge: subagent` and last judged run wasn't `unverified` | `judge: human-spot-check` → DEGRADED by design; recent runs `count_unverified` → DEGRADED (second model unreachable) |
| **Voice drift detection** | Voice samples populated (3+) and judging available | Samples missing → OFF (blocked on principal, cite the brain-fuel item) |
| **Pushback / capture-decay trends** | Baseline window (28d) complete | In baseline → "calibrating, N days left" (that's ON, not an error — say it plainly) |
| **Weekly review** | Ran within 9 days | Overdue → DEGRADED; pending CHANGELOG >10 entries → flag |
| **Evals** | At least one results-log row this quarter | Never run → OFF |
| **Connectors** | Inventory rows marked Connected | Not connected → OFF per connector (name what each unlocks) |
| **Permission autonomy** | — | Report rows loosened vs. default; never editorialize |

### Step 2 — Deliver the dashboard

```
─── SYSTEM STATUS — [date] · kit v[engine/VERSION] ───

ON:        [list — one line each]
CALIBRATING: [baseline items with days remaining]
DEGRADED:  [capability — reason — the one action that fixes it]
OFF:       [capability — reason — the one action that turns it on]

Bottom line: [1 sentence — e.g., "Core loop healthy; drift detection blocked on your voice samples; nothing broken."]
```

Honesty rules: DEGRADED-by-design (manual scheduling, human spot-check) is stated as a *choice with a consequence*, not hidden and not nagged — one line each. Never report a capability ON that you cannot evidence from a log or config value.

### Step 3 — Sync the STATE cache + log

Write the one-line summary into the `## System` section of `brain/STATE.md` (count of degraded/off items + the single most important fix). Append a `[REVIEW]` CHANGELOG entry: capabilities by state, evidence checked.

## Relationship to other workflows

| Workflow | Relationship |
|---|---|
| `session_start.md` | Surfaces the STATE.md System line at every boot; full dashboard on request |
| `session_close.md` | Step 6.5 refreshes the System section cheaply (config flags + last-run dates only) |
| `update_kit.md` | Runs this after every upgrade as the post-flight check |
| `weekly_review.md` | Step 8 brief includes the Bottom line |
