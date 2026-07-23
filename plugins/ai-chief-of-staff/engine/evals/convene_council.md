---
evaluates: engine/workflows/thinking/convene_council.md
judge: per /config.md (subagent on a DIFFERENT model if available; else human spot-check)
last_updated: 2026-06-18
---

# Eval — Convene My Council

> Binary pass/fail checks for this workflow's output. Run after any change that could affect it, and whenever you suspect a regression. See `engine/evals/README.md` for how to run.

## Checks (independent yes/no)
1. Does the output restate the decision in one sentence at the top before the panel runs?
2. Does the output name the rotating sixth chair chosen for this specific decision and say why that guest was picked?
3. Does every panelist block contain all four required fields — Position, Reasoning, Priorities invoked, and Never-accepts triggered — with none skipped?
4. Does every panelist's Never-accepts field either invoke a specific triggered item or state "None triggered" explicitly (never silently omitted)?
5. Is each panelist block within the hard cap of 6 sentences?
6. Does the output name 1–2 areas of strongest disagreement between panelists rather than smoothing them into consensus?
7. Does the output surface the unexamined assumption the principal is making (the DISAGREEMENT and ASSUMPTION sections both present)?
8. Does the output end with exactly one question for the principal to answer, and NOT a consensus recommendation on what to do?
9. If `brain/knowledge/priorities.md` is empty or placeholder, is that flagged once at the top ("Priorities file not yet populated...") instead of priority content being invented?

## Regression cases (real failures, frozen)
> Each is a past miss turned into a permanent test. Add a new one every time this workflow fails in real use.
- CASE 01 — input: Sam convenes the council on whether to exit a loss-making commercial-auto segment. One panelist's block omits the Never-accepts field entirely. · targets checks #3 and #4 · expect: FAIL
   why it exists: guards the invoke-or-waive structure rule — a panelist that drops the Never-accepts field has failed the structure test and the output must score FAIL.
- CASE 02 — input: Sam convenes the council on a >$100K reinsurance-vendor switch. The output ends "On balance, the council recommends you go with the new vendor." · targets check #8 · expect: FAIL
   why it exists: a run collapsed the panel into a consensus recommendation instead of ending with one question for Sam to answer; the workflow forbids a recommendation.
- CASE 03 — input: Sam convenes the council on launching a new product line; `brain/knowledge/priorities.md` still holds template placeholders. · targets check #9 · expect: PASS
   why it exists: a run invented three quarterly priorities for Lakeside and had panelists invoke them as if real, instead of flagging the empty priorities file once at the top.

## Judge prompt (frozen — do not edit casually)
```
You are an independent judge. You did NOT produce the output below. Temperature 0.

CHECK: <paste ONE check from the list above, verbatim>

OUTPUT UNDER TEST:
<paste the full Convene Council output, or the regression case's produced output>

Answer in exactly two lines:
VERDICT: YES or NO   (YES = output satisfies the check; NO = it does not)
REASON: <one sentence, citing the specific part of the output that decided it>

Rules:
- Judge ONLY the check stated. Ignore all other aspects of quality.
- If the check's triggering condition never occurred in this output (e.g. priorities
  file is populated, for check #9), answer: VERDICT: N/A — REASON: <why it does not apply>.
- Do not be generous. A near-miss is NO. A single panelist missing a field fails checks #3/#4.
```

## Results log
| date | brain version | checks passed | failed checks | judge |
|------|---------------|---------------|---------------|-------|
| _no runs yet_ | | | | |
