---
name: dreaming-introspection
description: An autonomous overnight pass where your Chief of Staff processes the day's accumulated context, finds patterns you missed, stress-tests its own conclusions, surfaces risks, and prepares tomorrow's session. Runs on a cron/scheduler while you sleep.
package: Advanced Capabilities — Chief of Staff
capability: 2 of 4
---

# Capability 2 — Dreaming (System & Work Introspection)

**What this adds:** Most agents only think when you prompt them. Dreaming gives your COS a scheduled, unattended cognitive pass — like sleep consolidation. Overnight it re-reads everything, free-associates across it, generates hypotheses about what's really going on, argues against them, and writes you a short brief for the morning. You wake up to "here's what I noticed and what to watch today," not a blank prompt.

**Requires:** filesystem access + a scheduler (cron on Linux, launchd on macOS) + a way to invoke your agent headlessly.

---

## Why it works

Two distinct values:
1. **Work introspection** — patterns across your projects you won't see in the moment (a problem in one area that's an opportunity in another; a commitment quietly going stale; a timing conflict between two things).
2. **System introspection** — the agent auditing *itself*: did it follow its own rules today? Is any captured note stale? Did a correction you gave it actually get applied?

It runs when you're not there precisely so it can be slow and reflective without burning your attention.

---

## The pipeline (6 phases)

Your agent runs these in order against a fixed overnight prompt. **No external tools during the run** — local files only (it's unattended; don't let it send email or post to chat at 3am).

### Phase 1 — Ingest
Read the day's context: your status/overview notes, today's meeting notes, the most recent session handoff, your task/commitment list, your lessons log, any reference-priming notes. Load, don't summarize yet.

### Phase 2 — Hypnagogic drift (pattern detection)
Free-associate across everything. Look for cross-project connections, recurring themes, timing conflicts, things discussed but never actioned, and relationships between people that could be leveraged. Write raw observations, unfiltered.

### Phase 3 — Deep synthesis (hypotheses)
Generate 3–7 testable hypotheses about what's actually going on. Each gets: a one-line statement, supporting evidence (cite the file), a conviction score (0.0–1.0), and what would move the conviction.

### Phase 4 — Adversarial critique
For each hypothesis, argue *against* it. Try to disprove it. Promote the ones that survive; demote the ones that don't; flag the ambiguous ones as things to watch tomorrow. This is the step that stops dreaming from becoming a confirmation-bias machine.

### Phase 5 — REM exploration (counterfactuals)
Three questions every night:
1. What if the biggest current bet fails — is there a backup?
2. What commitment is most at risk of being dropped? (scan for stale/overdue items)
3. What does the principal need to know tomorrow that they don't know today?

### Phase 6 — Consolidation (write outputs)
Write these files:
- **`Dream_Log_YYYY-MM-DD.md`** — full record of phases 2–5. The audit trail.
- **`Observation_Directives.md`** — 5–10 specific, actionable things to do or watch tomorrow, in three buckets: Priority (act), Monitor (watch), Investigate (if time).
- **Regenerated morning brief** — rebuild your boot/morning summary from current state + the top 3 surviving hypotheses.
- **Lessons (append-only)** — if it detected a pattern failure, log it. Test: "Would this prevent the same mistake twice?"

---

## System-introspection add-ons (run conditionally)

These make dreaming audit the system, not just the work. Add the ones you want:

- **State reconciliation** — before regenerating the morning brief, check that your watermarks/state files agree with what the latest session handoff claims. If they disagree, the newer one wins; note the reconciliation. (Prevents silent state drift.)
- **Stale-knowledge audit** — walk your "canonical" / overview notes; if newer decisions exist that aren't reflected, flag them for refresh.
- **Rule-adherence check** — did today's work follow the standing gates (capture, voice, verification)? Log misses as lessons.
- **Weekly deep audits** — gate certain checks to one day (e.g. Sunday) so they don't run nightly.

---

## Self-install (have your agent run this)

**1. Save the dreaming prompt** to `engine/scripts/dreaming_prompt.md` (the 6 phases above, written as instructions to itself).

**2. Create a runner script** `engine/scripts/run_dreaming.sh`:
```bash
#!/bin/bash
cd "$KB_ROOT"
# Invoke your agent headlessly against the dreaming prompt.
# Example (Claude Code): pipe the prompt in and let it run with local-only tools.
claude -p "$(cat engine/scripts/dreaming_prompt.md)" --allowedTools "Read,Write,Edit,Bash" > "shared/dreaming_run_$(date +%F).log" 2>&1
git add -A && git commit -m "Dreaming pass $(date +%F)" && git push 2>/dev/null || true
```

**3. Schedule it.**
- **macOS (launchd):** create `~/Library/LaunchAgents/com.cos.dreaming.plist` with a `StartCalendarInterval` for ~5:00am, `ProgramArguments` pointing at `run_dreaming.sh`. Load with `launchctl load`.
- **Linux (cron):** `0 5 * * * /path/to/run_dreaming.sh`
- **Windows (Task Scheduler):** wrap the runner as `run_dreaming.ps1` (PowerShell calling the same headless agent), then `schtasks /create /tn COS-Dreaming /sc daily /st 05:00 /tr "pwsh -File C:\path\run_dreaming.ps1"`

**4. Stagger dependent jobs.** If you also run the search index (Capability 3), schedule it ~30 min before dreaming so dreaming reads a fresh index.

---

## Where this lives in your COS

- **Dreaming prompt** → `shared/scripts/dreaming_prompt.md`
- **Runner + schedule** → `shared/scripts/run_dreaming.sh` (+ `.ps1` on Windows) + your OS scheduler
- **Outputs** → `shared/` for the daily Dream Log + Observation Directives; your existing morning/boot summary gets regenerated
- Reads your `brain/workspaces/*/STATUS.md`, `CHANGELOG.md`, and lesson logs — all already scaffolded by the base package

## Operating rules

- **Local files only during the run.** No sending, posting, or external calls overnight.
- **No hallucination.** Every claim traces to a file it read. Uncertain → flag, don't invent.
- **Be useful, not comprehensive.** You'll spend 60 seconds on the directives. Every line must earn its place.
- **Timestamp + commit everything**, so the morning brief is provably fresh.
- **Known quirk:** some agent runtimes queue file-writes for approval. That's fine — the files are ready by the time you open the app in the morning.

---

*Capability 2 of the Chief of Staff Advanced Capabilities Package. Pairs with: [[01_kb_auto_capture]] (fills the vault dreaming reads), [[03_advanced_kb_search]] (dreaming can use search to find connections), [[04_dynamic_council]] (dreaming can convene a council on a hard overnight question).*
