---
quality: canonical
last_validated: YYYY-MM-DD
---

# config — the control panel

This one file controls how autonomous, automated, and rigorous your Chief of Staff is. Change a value here and the relevant workflow reads it on its next run. **Every setting ships at its safest default.** Loosen things only once you trust the system.

> New here? The **setup skill** walks you through these. You don't have to edit this file by hand — but this is where the choices live.

---

## 0. Permission matrix — what I may do without asking

> Imported from the chief-of-staff-macos kit in v3.0.0, upgraded with earned loosening. Checked before any side-effecting action. This is per-action trust; §1 Autonomy below governs only how the *brain's own files* evolve.

**Default posture: reads autonomous, writes gated.**

| # | Action | Permission | Notes |
|---|--------|-----------|-------|
| R1 | Read email, calendar, messages | `autonomous` | Flag rather than open anything marked confidential/legal-privileged |
| R2 | Read connected docs / project tools | `autonomous` | |
| R3 | Web research, synthesis, proposals | `autonomous` | Always allowed — never gated |
| W1 | Edit brain files (brain/knowledge/, brain/identity/, brain/workspaces/) | `ask-first` | Gate C interaction-log lines + brain/STATE.md rebuild are exempt (low-risk, always logged) |
| W2 | Draft communications (email, Slack, docs) | `ask-first` | Drafts are shown, never auto-saved to outboxes |
| W3 | Send email or messages | `ask-first` | Loosening to `autonomous` is **not proposable** for W3 — principal must initiate |
| W4 | Create/modify calendar events | `ask-first` | |
| W5 | Post to external systems (CRM, tickets, docs) | `ask-first` | |
| W6 | Delete or archive files | `ask-first` | Archive moves proposable; deletes never autonomous |
| N1 | Share credentials or secrets | `never` | |
| N2 | Financial transactions | `never` | |

**How rows change:**
- `weekly_review.md` Step 6.5 may propose loosening **one** `ask-first` row per week, only with evidence (≥5 clean approved executions in 4 weeks, zero `[MISS]`/reversals). You decide; the change is logged to CHANGELOG.
- Any `[MISS]` or reversal on an `autonomous` row → proposed tightening back to `ask-first`.
- `never` rows are constitutional — not proposable, not loosenable in chat.
- Uncertain whether an action fits a row? Ask. Asking is always cheaper than overstepping.

---

## 1. Autonomy — how freely the brain changes itself

```
autonomy: human-gated
```

| Value | What it means |
|-------|---------------|
| `human-gated` | **(default)** Nothing is applied automatically. Every proposed change — even adding a new fact — waits for your approval in the Friday review. Safest; recommended for the first 30 days. |
| `additive-auto` | Low-risk *additions* (new people, new rules with a clear home) auto-apply. Modifications and deletions still wait for you. |
| `permissive` | Also auto-applies high-confidence *modifications*. Deletions always wait for you. Only after you trust the loop. |

Read by `brain/learning/scheduled_review.md`. Core-instruction edits **always** require your sign-off regardless of this setting.

---

## 2. Judge — how output quality is scored

```
judge: human-spot-check
```

| Value | What it means |
|-------|---------------|
| `human-spot-check` | **(default)** You eyeball outputs during the weekly review. No second model needed. |
| `subagent` | **(recommended if available)** Drift checks and evals spawn a subagent on a *different* model to score outputs independently. This is the integrity backbone — a judge must not run on the same model as the worker. |

Read by `engine/skills/operating/drift_check.md` and the eval workflow. If `subagent` is set but a second model isn't reachable, runs are marked `unverified` and excluded — never silently judged by the same model.

---

## 3. Scheduling — how the recurring passes run

```
scheduling: manual
```

| Value | What it means |
|-------|---------------|
| `manual` | **(default — always works)** You trigger passes by saying "Run my weekly review," "Run dreaming," etc. No setup. |
| `cowork-tasks` | **(recommended)** The setup skill registers Cowork scheduled tasks so passes run automatically. Portable; no command line. |
| `cli-cron` | **(Advanced tier, Claude Code only)** Headless cron/launchd via `engine/scripts/`. See `engine/scripts/README.md`. |

---

## 4. Cadence — when the recurring passes happen

```
weekly_review_day:   Friday
weekly_review_time:  16:00
dreaming_frequency:  daily        # daily | weekly | off
quarterly_review:    on           # on | off
```

These are the recommended defaults. Adjust to your rhythm; the setup skill uses them when it creates scheduled tasks.

---

## 5. Baseline window (do not shorten)

```
baseline_days: 28
```

Drift checks that learn from your behavior (pushback rate, capture rate) observe this many days before they fire any verdict. A fresh install is quiet here for ~4 weeks **by design** — that's the system learning your normal, not a bug. Capture, the changelog, and dreaming all work from day one.

---

_To change a setting: edit the value, or just tell Claude "set my autonomy to additive-auto" and it will update this file (with your confirmation)._
