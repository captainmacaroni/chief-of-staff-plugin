# Voice Match

> **Workflow.** Drafts text in my voice using `brain/identity/voice.md` as the model. Use for emails, Slack messages, board notes, internal memos, anything that needs to sound like I wrote it.

---

## Loads skills

- `engine/skills/communication/executive_voice.md` — the universal principles of executive voice (the meta layer)
- `engine/skills/operating/confidentiality.md` — what's safe to draft vs. what needs me to write personally

## Loads brain context

- `brain/identity/voice.md` — MY specific voice (the user-specific layer that calibrates the universal principles)
- `brain/identity/about_me.md` — ground the "I" in real context
- `brain/knowledge/people.md` — recipient context shapes register and depth
- `brain/learning/active_tightening.md` — active drift-recovery directives that constrain this run (filtered to entries under `engine/workflows/drafting/voice_match.md`)

## Reads connector (optional)

- `brain/connectors/email.md` — read recent exchanges in the thread for context

## Writes to

- `brain/learning/output_log.md` — every delivered draft is captured here for drift detection
- `brain/learning/CHANGELOG.md` — run log

---

## Trigger

When I say **"Draft this in my voice"**, **"Write this as me"**, or similar, run this workflow.

---

## Steps

1. **Read `brain/identity/voice.md`** — every time. It's your reference for tone, banned phrases, sign-offs, sentence shape, **and channel-specific variants**.

2. **Read `brain/identity/about_me.md`** — to ground the "I" in real context.

3. **Load active tightening directives.** Read `brain/learning/active_tightening.md` and filter for entries under `engine/workflows/drafting/voice_match.md`. Each directive is a constraint to apply on this run. Increment the `Fire count` on each directive applied. If any directive's wording is unclear or conflicts with the brief, surface to the principal before drafting rather than guessing.

4. **Clarify the brief if needed.** Ask one specific question if any of these are unclear:
   - **Who's the recipient?** (Affects formality, depth, what context to assume.)
   - **What's the action you want from them?** (Decision, FYI, reply, no action.)
   - **What's the urgency?** (Affects opener and length.)
   - **What channel?** (Email, Slack, board note, doc — each has different defaults.)

5. **Draft.** Apply the voice rules:
   - **First**: identify the channel from the brief (email peer / email exec / Slack DM / Slack channel / board / LinkedIn / 1:1 prep / other). If none of the documented variants in `brain/identity/voice.md` match, fall back to defaults and note it explicitly in the self-audit.
   - **Load the matching channel variant** from `brain/identity/voice.md` "Channel-specific variants" section. Apply variant rules ON TOP of the defaults: register adjustments, sentence-length adjustments, channel-specific bans/allows, anti-patterns to watch for.
   - Open with the news, not the feeling
   - No banned phrases (defaults + variant-specific bans from `brain/identity/voice.md`)
   - Sentence length matching the variant pattern (default if no variant override)
   - Right sign-off for the channel (per variant)
   - Plus any directives loaded in Step 3

6. **Show the draft.** Don't send. I review.

7. **Self-audit before showing me.** Run this quick checklist in your head:
   - Does it sound like the examples in `brain/identity/voice.md`?
   - Did I use any banned phrases (defaults OR variant-specific)?
   - Did I open with the news, in the way the channel variant expects?
   - Is the action I'm requesting (if any) one specific ask?
   - Right sign-off for the channel variant?
   - Did I apply all active tightening directives? (cite which)
   - Did I apply the channel variant? (cite which variant + the specific rules I applied; if I fell back to defaults, say so)

8. **Append to output_log.** Per the format in `brain/learning/output_log.md`, log the delivered draft with: sample_id, worker_model, workflow path, channel, applied directives, output text (full if short; head+tail if long). This entry is the input drift_check reads when scoring voice drift in weekly_review.

   Confidentiality gate: if the draft falls under `principal-only` or `never-leaves` per `engine/skills/operating/confidentiality.md`, do not log the output text. Instead, log the metadata with `Output: [REDACTED — confidentiality]`. Surface the redaction to the principal so they know drift coverage skipped this draft.

---

## Output format

When you show me a draft, use this shape:

```
DRAFT — [channel] to [recipient]
Action requested: [the one ask, or "FYI / no action"]

───
[Subject line, if email]

[The draft]
───

Self-audit:
· Voice match: [your honest assessment]
· Length vs. typical: [shorter / typical / longer than usual]
· Risk flags: [anything in `brain/knowledge/sensitivities.md` triggered? anything I'd second-guess?]
```

---

---

## Log to CHANGELOG

After delivering the output and writing to `brain/learning/output_log.md`, append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [OBSERVATION] · applied
**Source:** cos-prompt
**What happened:** Voice Match run complete.
**Target file:** brain/learning/output_log.md
**Change:** Draft delivered. [Content type] drafted using brain/identity/voice.md + executive_voice.md. Sample id: [id]. Active tightenings applied: [list or none].
```

## Rules

- **My voice, not the LLM average.** When in doubt, copy the cadence of the examples in `brain/identity/voice.md`.
- **No openers I'd never say.** "I'm thrilled" / "Excited to share" / "Hope you're well" — these are AI tells. If the example library says I don't write that way, don't write it.
- **One ask, not three.** If there are multiple asks, make them visible — numbered or separated — so the recipient knows what I want.
- **Don't pad with context the recipient already has.** They were on the thread. Skip the recap.
- **Calibrate length by recipient.** Direct reports get short. Board / external get more context.
- **Active tightening directives are mandatory, not advisory.** If `brain/learning/active_tightening.md` has a directive for this workflow, apply it. The drift_recovery loop only closes if directives actually fire.
- **Log every output to output_log.md.** Drift detection is blind to outputs that aren't logged. The only valid exception is confidentiality — and even then, log the metadata with the output redacted.
