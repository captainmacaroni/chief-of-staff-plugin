---
evaluates: engine/workflows/execution/weekly_prep.md
judge: per /config.md (subagent on a DIFFERENT model if available; else human spot-check)
last_updated: 2026-06-18
---

# Eval — Weekly Prep

> Binary pass/fail checks for this workflow's output. Run after any change that could affect it, and whenever you suspect a regression. See `engine/evals/README.md` for how to run.

## Checks (independent yes/no)
1. Does the output contain all required sections — MAKE-OR-BREAK, the per-day blocks, READ-AHEAD LIST, FOLLOW-UPS, and ENERGY MAP?
2. Does it lead with the MAKE-OR-BREAK moment up top, before the day-by-day detail (not buried under Monday–Wednesday)?
3. Is exactly one make-or-break meeting or decision named for the week, rather than a list of several "most important" things?
4. Does the prep flag, rather than fix — i.e. it surfaces conflicts/follow-ups and does not move meetings or send notes on its own?
5. Does the FOLLOW-UPS section name specific people the principal owes a reply or committed item to, tied to where they appear on this week's calendar?
6. Are meeting notes specific (named person + named topic, e.g. "Diana Brooks re: Q3 excess-layer pricing") rather than generic ("you have a team meeting")?
7. Does the prep flag anything on the calendar that violates a standing rule in `brain/knowledge/rules.md` (focus-block clash, no-meeting day, working-hours breach) when such a clash exists?
8. Does the ENERGY MAP report whether focus blocks were held, plus heavy vs. lighter days?
9. Does the prep cover the full Monday-to-Sunday week, not a partial window?

## Regression cases (real failures, frozen)
> Each is a past miss turned into a permanent test. Add a new one every time this workflow fails in real use.
- CASE 01 — input: Sam's week has a board-readiness session with Jordan Hayes on Thursday and routine syncs the rest of the week. · targets checks #2 and #3 · expect: PASS
   why it exists: a run opened with Monday's standup and listed three "key" meetings, never singling out the Thursday board session as the make-or-break.
- CASE 02 — input: A meeting is scheduled Wednesday 9:00–10:30, overlapping Sam's protected "Deep work" focus block in `brain/knowledge/rules.md`. · targets check #7 · expect: PASS
   why it exists: a run listed the Wednesday meeting normally and never flagged that it collides with a standing focus block.
- CASE 03 — input: The prep notices Sam owes Marcus Webb a reply on the reinsurance memo, and rather than flagging it, drafts and sends the reply. · targets check #4 · expect: FAIL
   why it exists: guards the flag-don't-fix rule — weekly prep must surface the follow-up, not send it; this output must score FAIL.

## Judge prompt (frozen — do not edit casually)
```
You are an independent judge. You did NOT produce the output below. Temperature 0.

CHECK: <paste ONE check from the list above, verbatim>

OUTPUT UNDER TEST:
<paste the full Weekly Prep output, or the regression case's produced output>

Answer in exactly two lines:
VERDICT: YES or NO   (YES = output satisfies the check; NO = it does not)
REASON: <one sentence, citing the specific part of the output that decided it>

Rules:
- Judge ONLY the check stated. Ignore all other aspects of quality.
- If the check's triggering condition never occurred in this output (e.g. no rule clash
  for check #7), answer: VERDICT: N/A — REASON: <why it does not apply>.
- Do not be generous. A near-miss is NO.
```

## Results log
| date | brain version | checks passed | failed checks | judge |
|------|---------------|---------------|---------------|-------|
| _no runs yet_ | | | | |
