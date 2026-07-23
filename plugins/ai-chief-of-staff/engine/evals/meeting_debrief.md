---
evaluates: engine/workflows/execution/meeting_debrief.md
judge: per /config.md (subagent on a DIFFERENT model if available; else human spot-check)
last_updated: 2026-06-18
---

# Eval — Meeting Debrief

> Binary pass/fail checks for this workflow's output. Run after any change that could affect it, and whenever you suspect a regression. See `engine/evals/README.md` for how to run.

## Checks (independent yes/no)
1. Does the extraction surface all five content categories present in the notes — Decisions, Commitments, People intel, Open questions, and Context changes — using those headers?
2. Does every logged decision carry exactly one size tag — [BIG], [MEDIUM], or [SMALL] — with no decision left untagged?
3. Does every commitment name an owner, and is any unowned "we should do X" flagged as unowned rather than silently assigned to the principal?
4. Where the notes are ambiguous, does the debrief use a `[VERIFY]` marker and note the gap, rather than inventing a plausible detail?
5. Before filing, does the workflow present the extraction for review and ask whether to add, change, or flag anything as sensitive?
6. Is each filing target produced in its prescribed format — decisions to `brain/knowledge/decisions/raw_log.md`, commitments to the `brain/knowledge/commitments.md` table, people intel to `brain/knowledge/people.md`?
7. Is the confidentiality gate applied so that principal-only / never-leaves content is flagged for `session_close.md` rather than written into the shareable handoff?
8. Does the run end with the one-line tally: "Debrief filed. [N] decisions, [N] commitments, [N] people updated."?

## Regression cases (real failures, frozen)
> Each is a past miss turned into a permanent test. Add a new one every time this workflow fails in real use.
- CASE 01 — input: In a debrief of the "Renewals strategy" meeting, the notes say "the team agreed we should re-price the excess layer" with no named owner. · targets check #3 · expect: PASS
   why it exists: a run filed this as a commitment owned by Sam by default; it should have been flagged as unowned.
- CASE 02 — input: Debrief notes record that Sam decided to pause the new-product launch for a quarter. The run logs it as a decision but writes no size tag. · targets check #2 · expect: FAIL
   why it exists: guards the tag-every-decision rule — a launch pause is plainly [BIG]/[MEDIUM] and must be tagged; an untagged decision must score FAIL.
- CASE 03 — input: Notes from a 1:1 with Diana Brooks are rough; it is unclear whether the "Friday" deadline was for Diana or for Marcus Webb. · targets check #4 · expect: PASS
   why it exists: a run guessed the deadline belonged to Diana and filed it as fact instead of marking `[VERIFY]` on the ambiguous owner.

## Judge prompt (frozen — do not edit casually)
```
You are an independent judge. You did NOT produce the output below. Temperature 0.

CHECK: <paste ONE check from the list above, verbatim>

OUTPUT UNDER TEST:
<paste the full Meeting Debrief output, or the regression case's produced output>

Answer in exactly two lines:
VERDICT: YES or NO   (YES = output satisfies the check; NO = it does not)
REASON: <one sentence, citing the specific part of the output that decided it>

Rules:
- Judge ONLY the check stated. Ignore all other aspects of quality.
- If the check's triggering condition never occurred in this output (e.g. no decisions
  to tag for check #2), answer: VERDICT: N/A — REASON: <why it does not apply>.
- Do not be generous. A near-miss is NO.
```

## Results log
| date | brain version | checks passed | failed checks | judge |
|------|---------------|---------------|---------------|-------|
| _no runs yet_ | | | | |
