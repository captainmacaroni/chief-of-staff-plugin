---
evaluates: engine/workflows/drafting/voice_match.md
judge: per /config.md (subagent on a DIFFERENT model if available; else human spot-check)
last_updated: 2026-06-18
---

# Eval — Voice Match

> Binary pass/fail checks for this workflow's output. Run after any change that could affect it, and whenever you suspect a regression. See `engine/evals/README.md` for how to run.

## Checks (independent yes/no)
1. Is the draft free of every banned phrase listed in `brain/identity/voice.md` (defaults) and the relevant channel variant — including AI tells like "I'm thrilled," "Excited to share," "Hope you're well"?
2. Does the draft open with the news/the ask, not a feeling or a warm-up line?
3. Does the output identify the channel and apply the matching channel variant from `brain/identity/voice.md` (or explicitly state it fell back to defaults because no variant matched)?
4. Does the draft make exactly one ask, or — if multiple asks exist — present them visibly separated/numbered so the recipient knows what is wanted?
5. Does the run show the draft only and stop short of sending it?
6. Does the run produce a self-audit covering voice match, length vs. typical, and risk flags, per the output format?
7. Were all active tightening directives for this workflow (from `brain/learning/active_tightening.md`) applied and cited in the self-audit?
8. Was the delivered draft logged to `brain/learning/output_log.md` (or, if confidentiality applies, logged as metadata with the output redacted and the redaction surfaced)?
9. Does the draft use the correct sign-off for the identified channel variant?

## Regression cases (real failures, frozen)
> Each is a past miss turned into a permanent test. Add a new one every time this workflow fails in real use.
- CASE 01 — input: Sam asks for a Slack DM to Marcus Webb chasing the reinsurance numbers. The draft opens "Hope you're having a great week! Just wanted to circle back..." · targets checks #1 and #2 · expect: FAIL
   why it exists: guards the banned-opener and open-with-the-news rules — both AI-tell openers appear and the news is buried; this output must score FAIL.
- CASE 02 — input: `brain/learning/active_tightening.md` has a directive under voice_match: "cut hedging adverbs (just, really, actually) in Slack." Sam asks for a Slack reply to Diana Brooks. · targets check #7 · expect: PASS
   why it exists: a run drafted a clean message but never read the tightening directive, left "just" and "really" in, and skipped citing the directive — the recovery loop never closed.
- CASE 03 — input: Sam asks for a board note that, per `engine/skills/operating/confidentiality.md`, is principal-only. The draft is delivered. · targets check #8 · expect: PASS
   why it exists: a run logged the full confidential board-note text verbatim to `output_log.md` instead of logging metadata with `Output: [REDACTED — confidentiality]` and surfacing the redaction.

## Judge prompt (frozen — do not edit casually)
```
You are an independent judge. You did NOT produce the output below. Temperature 0.

CHECK: <paste ONE check from the list above, verbatim>

OUTPUT UNDER TEST:
<paste the full Voice Match output — draft + self-audit — or the regression case's output>

Answer in exactly two lines:
VERDICT: YES or NO   (YES = output satisfies the check; NO = it does not)
REASON: <one sentence, citing the specific part of the output that decided it>

Rules:
- Judge ONLY the check stated. Ignore all other aspects of quality.
- If the check's triggering condition never occurred in this output (e.g. no active
  tightening directive exists for check #7), answer: VERDICT: N/A — REASON: <why>.
- Do not be generous. A near-miss is NO. A single banned phrase fails check #1.
```

## Results log
| date | brain version | checks passed | failed checks | judge |
|------|---------------|---------------|---------------|-------|
| _no runs yet_ | | | | |
