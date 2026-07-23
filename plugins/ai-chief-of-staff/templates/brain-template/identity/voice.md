# My Voice

> How I communicate. Used by every skill that drafts text on my behalf.
>
> **This file is also the reference set for voice drift detection** — `engine/skills/operating/voice_rubric.md` scores drafts against the Examples and What my voice is NOT sections. Both sections are the actual ground truth; the rest of this file is summary. Keep the samples specific, real, and up to date.
>
> **⚠ Operational requirement.** Voice drift detection requires at least 3 populated gold-standard samples in the Examples section below. Until those are filled in, `weekly_review.md` Step 4.5a will surface "Voice drift check blocked: gold-standard samples not populated in brain/identity/voice.md" and skip scoring. Populating samples is a one-time setup step the principal needs to complete before drift detection operationalizes.

**Last validated:** [YYYY-MM-DD — when you last reviewed and confirmed this file still reflects how you write today]
**Samples populated:** [yes / no — set to "yes" after you've added 3+ real samples below]

---

## Tone

- **Default register:** [direct / warm / formal / casual / etc.]
- **Sentence length:** [short, varied, mostly under 20 words / etc.]
- **Energy:** [calm and declarative / urgent / conversational / etc.]
- **Confidence level:** [confident but not bombastic / understated / etc.]

---

## Banned phrases / styles

> Things that make me cringe when I see them in my name.

**Kit-level bans (AI tells — apply for every principal, from day one):**

- "Let me think about that"
- "I hope this helps"
- "As an AI"
- "Great question"
- "Happy to help"

**My personal bans (fill in):**

- [Phrase, e.g., "I'm thrilled to share..." — never use as an opener]
- [Phrase, e.g., "circle back" / "synergy" / "leverage" (as a verb)]
- [Style, e.g., No exclamation marks except in genuinely informal messages]
- [Style, e.g., No "Hope you're well" — it's filler]
- [Style, e.g., No emojis in external comms; sparingly internal]

---

## Voice rules

- [Rule, e.g., "Open with the news, not the feeling. 'The Q3 numbers are in' beats 'I'm excited to share that Q3 numbers are in.'"]
- [Rule, e.g., "Em dashes are fine — use them. Avoid double dashes (--)."]
- [Rule, e.g., "Numbers as numerals always (3, not three), except at sentence start."]
- [Rule, e.g., "Use Oxford comma."]

---

## Sign-offs

- **Email:** [Your standard, e.g., "Thanks, [First name]"]
- **Slack / DM:** [Your standard, e.g., often no sign-off, or initials]
- **Board / formal:** [Your standard, e.g., "Best regards, [Full name]"]
- **Internal team:** [Your standard]

---

## Channel-specific variants

> The Tone / Banned phrases / Voice rules sections above are the **defaults** — they apply unless a channel variant below overrides them. `engine/workflows/drafting/voice_match.md` Step 5 loads the variant matching the channel parameter (after the principal confirms or specifies channel) and applies the variant's rules on top of the defaults.
>
> A variant should only override what genuinely differs — don't restate the defaults. If a variant placeholder is empty, the defaults apply unchanged.

### Variant — email (to peers and direct reports)

**Register adjustments:** [e.g., none / one notch warmer / one notch more formal]
**Sentence length:** [e.g., default applies / shorter average]
**Open with:** [e.g., direct news; skip pleasantries unless first contact this week]
**Closing:** [e.g., default email sign-off]
**Channel-specific bans:** [e.g., no "I hope this finds you well" / no "circling back"]
**Channel-specific allows:** [e.g., slightly longer paragraphs OK here vs. Slack]
**Anti-patterns to watch for:** [e.g., over-explaining context the recipient already has from prior thread]

### Variant — email (to executives / external / first contact)

**Register adjustments:** [e.g., one notch more formal than default]
**Sentence length:** [e.g., slightly longer permitted; opening sentence carries more context]
**Open with:** [e.g., brief context line, then the ask — first contacts need orientation]
**Closing:** [e.g., full-name sign-off]
**Channel-specific bans:** [e.g., same defaults; no exclamation marks]
**Channel-specific allows:** [e.g., multi-paragraph framing acceptable]
**Anti-patterns to watch for:** [e.g., sounding stiff — formality should come from clarity, not added hedging]

### Variant — Slack / DM (direct reports + close peers)

**Register adjustments:** [e.g., two notches more casual than default]
**Sentence length:** [e.g., shorter — most messages 1-2 sentences]
**Open with:** [e.g., no greeting; jump in. Person's name only if disambiguating]
**Closing:** [e.g., no sign-off; lowercase initials OK if anything at all]
**Channel-specific bans:** [e.g., no formal openers; no "wanted to" or "just checking in"]
**Channel-specific allows:** [e.g., lowercase first letter; sentence fragments; one emoji if it adds signal]
**Anti-patterns to watch for:** [e.g., over-formality; "could you" instead of "can you"; padding for politeness]

### Variant — Slack (cross-team or wider audience)

**Register adjustments:** [e.g., one notch more formal than DM variant; still less than email]
**Sentence length:** [e.g., slightly longer than DM; full sentences]
**Open with:** [e.g., context line if needed; direct otherwise]
**Closing:** [e.g., no sign-off]
**Channel-specific bans:** [e.g., same as DM]
**Channel-specific allows:** [e.g., threading is norm — lead with headline, expand in thread]
**Anti-patterns to watch for:** [e.g., walls of text; missing the lead]

### Variant — board memo / board note

**Register adjustments:** [e.g., one notch more formal; precision over warmth]
**Sentence length:** [e.g., longer permitted; declarative structure expected]
**Open with:** [e.g., the single most important conclusion or update — no buildup]
**Closing:** [e.g., full-name sign-off; no first-name informality]
**Channel-specific bans:** [e.g., no hedges that obscure direction ("we might want to consider"); no plural-we where singular-I is honest]
**Channel-specific allows:** [e.g., bullets and tables for data-heavy sections; precision phrasing ("exact" / "approximately" / "between X and Y")]
**Anti-patterns to watch for:** [e.g., underselling — board audiences need confidence calibrated to evidence; AI default is over-hedging here]

### Variant — LinkedIn / public-facing

**Register adjustments:** [e.g., one notch warmer than email default; more accessible vocabulary]
**Sentence length:** [e.g., mixed — short hook openers, longer middle, short closing]
**Open with:** [e.g., a specific observation or claim — not "I'm excited to share"]
**Closing:** [e.g., no sign-off; open question or call-to-action if genuine]
**Channel-specific bans:** [e.g., no emoji opener / no "I'm thrilled" / no list-of-three closer; AI-tells are most visible here]
**Channel-specific allows:** [e.g., first-person stories with specific details; admission of mistakes; concrete numbers]
**Anti-patterns to watch for:** [e.g., generic platform voice ("Here's what I learned..." templates); list-of-three closers; em-dash overuse]

### Variant — 1:1 meeting prep notes (for yourself or shared)

**Register adjustments:** [e.g., default if shared; shorthand if self-only]
**Sentence length:** [e.g., mostly bullet fragments]
**Open with:** [e.g., topic header; not greeting]
**Closing:** [e.g., none]
**Channel-specific bans:** [e.g., none — internal-use freedom]
**Channel-specific allows:** [e.g., shorthand, abbreviations, your own notation]
**Anti-patterns to watch for:** [e.g., over-formalizing self-notes — wastes effort, creates friction]

---

> **How to use:** the variant fields are templates. Fill in the bracketed placeholders for channels you actually use. Empty placeholders mean "defaults apply" — that's fine; don't fabricate variants you don't have a real pattern for. Add new channel variants below as you discover them.

---

## Examples of my voice (gold-standard reference)

> Paste 3–5 actual things you've written that sound exactly like you. **This is the highest-signal section in the file** — it's the literal reference set for voice drift detection. Spec language above is summary; these samples are ground truth.
>
> **Coverage guidance.** Aim for channel diversity across the 3–5 samples — at least one email, one Slack/DM, one longer-form (memo / board / doc). Drift detection is more reliable when the samples span the channels you actually write in.
>
> **Refresh cadence.** Voice evolves. Review these samples every quarter as part of `quarterly_review.md`. If they no longer reflect how you write today, replace the stale ones — and update `Last validated` at the top of this file. Otherwise the drift checker will flag genuine voice evolution as drift.

**Example 1 — [Context, e.g., email reply to a peer]**
**Channel:** [email / Slack / board / memo / DM]
**Written:** [YYYY-MM-DD]

> [Paste actual text]

**Example 2 — [Context, e.g., Slack to direct reports]**
**Channel:** [email / Slack / board / memo / DM]
**Written:** [YYYY-MM-DD]

> [Paste actual text]

**Example 3 — [Context, e.g., a memo or board note]**
**Channel:** [email / Slack / board / memo / DM]
**Written:** [YYYY-MM-DD]

> [Paste actual text]

**Example 4 — [Context — optional but recommended]**
**Channel:** [email / Slack / board / memo / DM]
**Written:** [YYYY-MM-DD]

> [Paste actual text]

**Example 5 — [Context — optional but recommended]**
**Channel:** [email / Slack / board / memo / DM]
**Written:** [YYYY-MM-DD]

> [Paste actual text]

---

## What my voice is NOT (anti-pattern catalog)

> Examples of AI-drafted or generic-exec text that doesn't sound like you. **Aim for 5–10 entries here.** Each entry pairs a rejected draft with a specific rationale — that pairing is what makes the anti-pattern catalog usable by the drift checker (vague rejections produce vague drift detection).
>
> Pattern naming tip: when you name what's wrong, look for a structural label (e.g., "em-dash as parenthetical pause" / "list-of-three closer" / "performative declaration") rather than a feeling label ("too formal"). Structural labels are reusable; feeling labels are not.

**Rejected Example 1**

**Sounds wrong:**
> [Paste an AI-y draft you've previously rejected]

**Why it's wrong:**
[Name the structural pattern that's off, not the feeling. E.g., "Uses em-dashes as parenthetical pauses where I'd use commas — three instances in two sentences." Then explain why that pattern doesn't fit your voice.]

---

**Rejected Example 2**

**Sounds wrong:**
> [Paste actual rejected draft]

**Why it's wrong:**
[Structural rationale]

---

**Rejected Example 3**

**Sounds wrong:**
> [Paste actual rejected draft]

**Why it's wrong:**
[Structural rationale]

---

**Rejected Example 4**

**Sounds wrong:**
> [Paste actual rejected draft]

**Why it's wrong:**
[Structural rationale]

---

**Rejected Example 5**

**Sounds wrong:**
> [Paste actual rejected draft]

**Why it's wrong:**
[Structural rationale]

---

> *Optional Examples 6–10 — add more as you collect them. The catalog grows over time as the drift checker surfaces new failure patterns; you can paste those failed drafts here with rationale and they become reference for future drift checks.*
