---
workflow_type: scheduled
trigger: "Run dreaming" / "Run the overnight pass" / cron at 5:00am daily
owner: system (headless)
last_calibrated: 2026-05-26
task_type: synthesis
estimated_context_cost: high (reads most of the brain)
---

# Dreaming — Overnight Synthesis Pass

> **Workflow.** A scheduled, unattended cognitive pass that runs while the principal sleeps. The brain re-reads everything, free-associates across it, generates and stress-tests hypotheses about what's really going on, surfaces risks, and writes a morning brief. You wake up to specific directives — not a blank prompt.
>
> **Runs headless** via `engine/scripts/run_dreaming.sh` on a cron/launchd schedule. No human present during execution. Local files only — no external calls at night.
>
> **Two distinct values:** (1) Work introspection — patterns across your projects you won't see in the moment. (2) System introspection — the brain auditing itself: are captured notes stale? Did a correction actually get applied?

---

## Loads skills

- `engine/skills/knowledge/search.md` — semantic retrieval to find cross-context connections during the pass
- `engine/skills/decisions/quality_checklist.md` — Phase 4 adversarial critique uses the reversibility and evidence-quality rubric

## Loads brain context

- `brain/knowledge/priorities.md` — Phase 1 (ingest) and Phase 5 (what commitment is most at risk?)
- `brain/knowledge/rules.md` — Phase 1
- `brain/knowledge/people.md` — Phase 1
- `brain/knowledge/company.md` — Phase 1
- `brain/knowledge/sensitivities.md` — Phase 1
- `brain/learning/CHANGELOG.md` (last 30 entries) — Phase 1
- `brain/knowledge/judgment_debiasing/confirmation_bias.md` — Phase 4 (adversarial critique)

## Writes to

- `brain/learning/Dream_Log_[YYYY-MM-DD].md` — full audit trail of the run
- `brain/learning/Observation_Directives.md` — today's action/monitor/investigate list (overwritten each run)
- `brain/learning/CHANGELOG.md` — appends `[OBSERVATION]` entries for detected pattern failures

---

## Trigger

- **Manual (default — always works):** say "Run dreaming" / "Run the overnight pass". Runs in-session, no setup.
- **Cowork scheduled task (recommended):** the setup skill can register a daily task that runs this pass automatically. Portable; no command line.
- **Cron / launchd (Advanced tier, Claude Code only):** `engine/scripts/run_dreaming.sh` at 5:00am. See `engine/scripts/README.md`.
- **From orchestrated council** — can be invoked post-council to synthesize the session's outputs overnight.

> Scheduling mode is set in `brain/config.md`. The kit works fully on **manual** triggers — scheduling is a convenience, not a requirement.

---

## Inputs required

- A populated brain (at minimum: `brain/knowledge/priorities.md`, `brain/knowledge/rules.md`, `brain/learning/CHANGELOG.md`)
- No other inputs — the workflow reads the brain itself

---

## Steps

### Phase 1 — Ingest

Read the day's context: `brain/knowledge/priorities.md`, `brain/knowledge/rules.md`, `brain/knowledge/people.md`, `brain/knowledge/company.md`, `brain/knowledge/sensitivities.md`, the last 30 `brain/learning/CHANGELOG.md` entries, and any `brain/learning/handoffs/` files from the last 7 days.

If `engine/skills/knowledge/search.md` is loaded and the index is available:
```bash
python3 engine/scripts/kb_index_query.py "recent decisions and open commitments" --top 10
```
Load but do not yet summarize. The goal of this phase is ingestion, not synthesis.

---

### Phase 2 — Hypnagogic drift (pattern detection)

Free-associate across everything just read. Look for:
- Cross-domain connections (a problem in one area that is an opportunity in another)
- Recurring themes across multiple files or conversations
- Timing conflicts between two things in flight
- Commitments discussed but never actioned (no owner, no due date)
- Relationships between people that could be leveraged or that present risk

Write raw observations, unfiltered. Label each `[OBSERVATION]`.

---

### Phase 3 — Deep synthesis (hypotheses)

From the observations, generate 3–7 testable hypotheses about what is actually going on. For each:

```
[HYPOTHESIS]
Statement: [One-line claim about what's really happening]
Evidence: [Specific file + claim that supports this]
Conviction: [0.0–1.0]
What moves conviction: [What information would confirm or disprove this]
```

---

### Phase 4 — Adversarial critique

For each hypothesis, argue against it. Reference `brain/knowledge/judgment_debiasing/confirmation_bias.md` to guard against selecting only confirming evidence.

For each hypothesis: state the strongest counterargument. Then classify:
- **Promote** — hypothesis survives the critique; high-conviction
- **Demote** — counterargument is stronger; flag as speculation
- **Watch** — ambiguous; add to the Monitor bucket in Phase 6

---

### Phase 5 — REM exploration (counterfactuals)

Three questions, every night:

1. **What if the biggest current bet fails?** Is there a documented backup? If not, flag it.
2. **What commitment is most at risk of being dropped?** Scan CHANGELOG for pending entries and priorities.md for items with no recent update.
3. **What does the principal need to know tomorrow that they don't know today?** One thing. Specific.

---

### Phase 6 — Consolidation (write outputs)

Write three things:

**1. `brain/learning/Dream_Log_[YYYY-MM-DD].md`**
Full record: files read, raw observations, hypotheses with evidence and conviction, critique results, counterfactual answers.

**2. `brain/learning/Observation_Directives.md`** (overwrite)
5–10 specific, actionable directives. Three buckets:

```
─── OBSERVATION DIRECTIVES — [Date] ───

PRIORITY (act today):
- [Specific action — concrete, ownable, doable today]

MONITOR (watch, no action yet):
- [Specific thing to observe — what would be the signal that it matters?]

INVESTIGATE (if time allows):
- [Specific question to answer — what would you read or ask?]
```

Every line must earn its place. No generic cautions. No padding.

**3. Append to `brain/learning/CHANGELOG.md`**
For each pattern failure or new insight:
```
### [YYYY-MM-DD] — [OBSERVATION] · pending
**Source:** dreaming-pass
**What happened:** [One sentence on what the pass noticed.]
**Target file:** [Which brain file should be updated, if any]
**Change:** [Proposed change] / [Flag for review]
```

---

## Output

- `brain/learning/Dream_Log_[YYYY-MM-DD].md` — audit trail
- `brain/learning/Observation_Directives.md` — action brief for the morning
- `brain/learning/CHANGELOG.md` (appended) — pending observations for the Friday review

The Observation Directives file is the deliverable. The Dream Log is the audit trail.

---

## System-introspection add-ons (run on Sundays)

These run weekly rather than nightly — gate them with a day-of-week check in the runner script:

- **Stale-knowledge audit** — walk canonical and proven knowledge files; if newer decisions exist that aren't reflected, flag them for refresh
- **Rule-adherence check** — did the week's work follow the standing capture gates (Gates A–D)? Log misses as `[OBSERVATION]` entries
- **CHANGELOG hygiene** — are there pending entries older than 14 days that haven't been applied or declined? Flag for the Friday review

---

## Rules

- **Local files only during the run.** No sending, posting, or external calls overnight.
- **No hallucination.** Every claim traces to a file that was actually read. If uncertain, write `[VERIFY]` — never fill a gap with a plausible guess.
- **Be useful, not comprehensive.** The principal will spend 60 seconds on the directives. Every line must earn its place.
- **Timestamp everything.** The morning brief is only useful if it's provably current.
- **Do not modify brain files silently.** Dreaming writes to `brain/learning/` only — it proposes changes via CHANGELOG entries but never edits `brain/knowledge/` or `brain/identity/` directly. Changes go through the normal update path.

---

## Scheduling

**Default (portable):** manual, or a Cowork scheduled task created during setup. Just say "Run dreaming," or let the setup skill register a daily task. Nothing below is required.

**Advanced tier (Claude Code only):** run headless on a system scheduler.

| Platform | Command |
|---|---|
| **macOS (launchd)** | `launchctl load ~/Library/LaunchAgents/com.cos.dreaming.plist` — see `engine/scripts/run_dreaming.sh` for the plist spec |
| **Linux (cron)** | `0 5 * * * <brain-root>/scripts/run_dreaming.sh` |

The semantic index (`kb_index_build.py`) is also Advanced/optional — without it, search falls back to plain-text search. If you use it, schedule it ~30 min before dreaming:
```
30 4 * * * cd <brain-root> && python3 engine/scripts/kb_index_build.py
```

---

## Relationship to other workflows

| Workflow | Relationship |
|---|---|
| `update_brain.md` | Conversational, real-time updates. Dreaming is the overnight complement — patterns across everything, not just what was discussed today. |
| `council_assembly.md` | Assembly can trigger a dreaming pass post-council to synthesize the session's open questions overnight. |
| `brain/learning/scheduled_review.md` | Friday 4pm review applies CHANGELOG entries. Dreaming's `[OBSERVATION]` entries appear in CHANGELOG as input to that review. |
