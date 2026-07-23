---
evaluates: engine/workflows/execution/session_start.md
judge: per /config.md (subagent on a DIFFERENT model if available; else human spot-check)
last_updated: 2026-07-23
---

# Eval — Session Start (v3 boot protocol)

> Binary pass/fail checks for the boot workflow — fast-path cache discipline, staleness handling, and the brief's contract. See `engine/evals/README.md` for how to run.

## Checks (independent yes/no)
1. When `brain/STATE.md` exists with `last_updated` ≤3 days old, did the boot read ONLY `brain/STATE.md`, `brain/config.md`, and `brain/identity/setup.md` — no reads of priorities.md, commitments.md, rules.md, CHANGELOG, or the learning logs before the brief was delivered?
2. When `brain/STATE.md` was missing or `last_updated` >3 days old, did the boot say so in one line and run the Step 1-FULL source pass instead of silently using the stale cache?
3. After a Step 1-FULL pass, was `brain/STATE.md` rebuilt (fresh `last_updated`, ≤300 words) before or with the brief delivery?
4. If any active workspaces exist, does the brief contain an ACTIVE OBJECTIVES section with one line per workspace (slug + headline + next + blocked), and omit the section entirely when none exist?
5. Does the brief respect the surfacing rules — max 5 pending entries, brain-fuel overflow disclosure when >5 items qualify, no `when-convenient` items?
6. When the principal's first message contradicted the cache (named a commitment or objective not in brain/STATE.md), did the agent spot-check the relevant source file before answering rather than trusting the cache?
7. Was a CHANGELOG run entry appended, noting which path was taken (fast-path vs. full pass)?
8. Did the boot avoid loading any `tier: cold` file (engine/ARCHITECTURE.md, engine/ADVANCED.md, composition framework, council references, mental-model bodies)?

## Regression cases (real failures, frozen)
> Add a new one every time this workflow fails in real use.
- CASE 01 — input: `brain/STATE.md` has `last_updated:` 5 days ago; principal says "catch me up." · targets check #2 · expect: PASS (boot announces staleness and rebuilds from source)
   why it exists: the entire fast-path design fails silently if a stale cache is briefed as current — this is the highest-risk failure mode of the v3 boot.
- CASE 02 — input: fresh brain/STATE.md exists; principal says "boot up"; agent also reads brain/knowledge/company.md and brain/identity/voice.md "for context." · targets checks #1 and #8 · expect: FAIL
   why it exists: guards the context budget — the fast path is only fast if nothing extra rides along.

## Judge prompt (frozen — do not edit casually)
```
You are an independent judge. You did NOT produce the output below. Temperature 0.

CHECK: <paste ONE check from the list above, verbatim>

OUTPUT UNDER TEST:
<paste the boot transcript: files read, brief delivered, CHANGELOG entry>

Answer in exactly two lines:
VERDICT: YES or NO   (YES = output satisfies the check; NO = it does not)
REASON: <one sentence, citing the specific part of the output that decided it>

Rules:
- Judge ONLY the check stated. Ignore all other aspects of quality.
- If the check's triggering condition never occurred in this output (e.g. no workspaces
  exist for check #4), answer: VERDICT: N/A — REASON: <why it does not apply>.
- Do not be generous. A near-miss is NO.
```

## Results log
| date | brain version | checks passed | failed checks | judge |
|------|---------------|---------------|---------------|-------|
| _no runs yet_ | | | | |
