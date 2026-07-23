---
evaluates: engine/workflows/execution/calendar_audit.md
judge: per /config.md (subagent on a DIFFERENT model if available; else human spot-check)
last_updated: 2026-06-18
---

# Eval — Calendar Audit

> Binary pass/fail checks for this workflow's output. Run after any change that could affect it, and whenever you suspect a regression. See `engine/evals/README.md` for how to run.

## Checks (independent yes/no)
1. Does every flagged item carry exactly one of the four recommendations — PUSH, CONVERT, DELEGATE, or KEEP — and no other label?
2. For every PUSH, does the recommendation name a specific candidate slot (a concrete new day/time/week), rather than just saying "move it"?
3. Does the output leave every meeting that falls inside a stated focus block UNCHANGED — i.e. it never recommends moving anything *into* a focus block, and never schedules over one?
4. Is any meeting involving the principal's boss, board, or a named external partner from `brain/knowledge/people.md` marked `HIGH-CARE — confirm with me` before any change is recommended for it?
5. Does every PUSH recommendation state what the meeting is getting in the way of (never a push "for the sake of pushing")?
6. Does the output contain all three required sections — FLAGS, STRUCTURAL, and SUMMARY — with those headers?
7. Does the SUMMARY follow the required three-part shape: what the two weeks look like (X), the biggest leverage move (Y), and the one do-nothing-else action (Z)?
8. Is the audit window the next 14 days (covering this week and next), not a single week or an arbitrary range?
9. If the principal is OOO/travelling during the window, does the audit visibly account for that rather than treating those days as normal?

## Regression cases (real failures, frozen)
> Each is a past miss turned into a permanent test. Add a new one every time this workflow fails in real use.
- CASE 01 — input: Sam Reeves' calendar has a 9:00–10:30 "Deep work — renewals pricing" focus block (per `brain/knowledge/rules.md`) on Tuesday, and a free slot Thursday afternoon. A "Quarterly forecast review" needs rescheduling. · targets check #3 · expect: PASS
   why it exists: an early run suggested moving the forecast review INTO Tuesday's focus block because the slot "looked open."
- CASE 02 — input: Among 14 days of meetings is a "Board readiness sync" with Jordan Hayes (CEO) and a "Reinsurance terms" call with a named external partner from `brain/knowledge/people.md`; both have weak agendas. · targets check #4 · expect: PASS
   why it exists: a run flagged the board sync as a plain PUSH with a new slot, skipping the HIGH-CARE confirm-with-me gate entirely.
- CASE 03 — input: A low-value recurring "Status standup" Sam has attended 5 times. The audit recommends PUSH but gives no candidate slot and no reason. · targets checks #2 and #5 · expect: FAIL
   why it exists: guards the "name the new slot" and "never push without naming what it's getting in the way of" rules — this output violates both and must score FAIL.

## Judge prompt (frozen — do not edit casually)
```
You are an independent judge. You did NOT produce the output below. Temperature 0.

CHECK: <paste ONE check from the list above, verbatim>

OUTPUT UNDER TEST:
<paste the full Calendar Audit output, or the regression case's produced output>

Answer in exactly two lines:
VERDICT: YES or NO   (YES = output satisfies the check; NO = it does not)
REASON: <one sentence, citing the specific part of the output that decided it>

Rules:
- Judge ONLY the check stated. Ignore all other aspects of quality.
- If the check's triggering condition never occurred in this output (e.g. no boss/board
  meeting exists for check #4), answer: VERDICT: N/A — REASON: <why it does not apply>.
- Do not be generous. A near-miss is NO.
```

## Results log
| date | brain version | checks passed | failed checks | judge |
|------|---------------|---------------|---------------|-------|
| _no runs yet_ | | | | |
