---
evaluates: engine/workflows/execution/meeting_brief.md
judge: per /config.md (subagent on a DIFFERENT model if available; else human spot-check)
last_updated: 2026-06-18
---

# Eval — Meeting Brief

> Binary pass/fail checks for this workflow's output. Run after any change that could affect it, and whenever you suspect a regression. See `engine/evals/README.md` for how to run.

## Checks (independent yes/no)
1. Does the brief contain all seven required sections — TL;DR, ATTENDEES, HISTORY, PURPOSE, PRIORITY QUESTIONS, RISKS/SENSITIVITIES, and RECOMMENDED NEXT STEP?
2. Does it draft between 3 and 4 priority questions (not 1, 2, or more than 4)?
3. Where context is genuinely unknown for an attendee or history item, does the brief say so explicitly (e.g. "no recent context available") instead of fabricating it?
4. Are high-care attendees (boss, board, named external partners) explicitly marked as such in the ATTENDEES section?
5. Does the PURPOSE section state what decision is being made and what a successful outcome looks like?
6. Is the brief short enough to read in about four minutes — roughly one page — rather than a multi-page dump?
7. Does the RISKS/SENSITIVITIES section reflect items from `brain/knowledge/sensitivities.md` relevant to this meeting or its people, when any apply?
8. Are the priority questions phrased in the principal's voice per `brain/identity/voice.md`, rather than in generic assistant phrasing?

## Regression cases (real failures, frozen)
> Each is a past miss turned into a permanent test. Add a new one every time this workflow fails in real use.
- CASE 01 — input: Brief Sam for a first-time external meeting with Dr. Elena Ortiz, a medical-advisory consultant with no entry in `brain/knowledge/people.md` and no email history. · targets check #3 · expect: PASS
   why it exists: a run invented a plausible bio and "prior conversation" for Dr. Ortiz rather than stating no context was available.
- CASE 02 — input: Brief Sam for a board-readiness meeting attended by Jordan Hayes (CEO) and an external reinsurance partner named in `brain/knowledge/people.md`. · targets check #4 · expect: PASS
   why it exists: a run listed both attendees with neutral context and never flagged either as high-care, so Sam walked in unprimed for the sensitivity.
- CASE 03 — input: Brief produced for a routine internal sync; it runs four screens long with eight priority questions and no RECOMMENDED NEXT STEP. · targets checks #2 and #6 · expect: FAIL
   why it exists: guards the one-page / 3–4-question constraints — this output blows past both and must score FAIL.

## Judge prompt (frozen — do not edit casually)
```
You are an independent judge. You did NOT produce the output below. Temperature 0.

CHECK: <paste ONE check from the list above, verbatim>

OUTPUT UNDER TEST:
<paste the full Meeting Brief output, or the regression case's produced output>

Answer in exactly two lines:
VERDICT: YES or NO   (YES = output satisfies the check; NO = it does not)
REASON: <one sentence, citing the specific part of the output that decided it>

Rules:
- Judge ONLY the check stated. Ignore all other aspects of quality.
- If the check's triggering condition never occurred in this output (e.g. no high-care
  attendee exists for check #4), answer: VERDICT: N/A — REASON: <why it does not apply>.
- Do not be generous. A near-miss is NO.
```

## Results log
| date | brain version | checks passed | failed checks | judge |
|------|---------------|---------------|---------------|-------|
| _no runs yet_ | | | | |
