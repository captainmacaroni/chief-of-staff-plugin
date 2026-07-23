# Voice Framework Extraction

> **Workflow.** Forensic linguistic analysis of the sent-email corpus over the last 90 days. Extracts a falsifiable, machine-applicable voice framework segmented by audience (register). Output replaces or augments `brain/identity/voice.md` and becomes the calibration layer every drafting workflow loads.

---

## Loads skills

- `engine/skills/communication/executive_voice.md` — universal exec voice principles, used as the "expected pattern" baseline against which deviations are measured
- `engine/skills/operating/confidentiality.md` — handling rules for the PII in the corpus (recipient names and company names redacted in all excerpts)

## Loads brain context

- `brain/identity/voice.md` — what's already documented about the principal's voice. Read first to avoid recapitulating known rules and to flag contradictions.

## Reads connector

- `brain/connectors/email.md` — the sent-email corpus (last 90 days, sent folder)

## Writes to

- `brain/identity/voice.md` — canonical voice spec gets replaced/augmented with the extracted framework (after the principal's approval)
- `brain/identity/voice_extractions/[YYYY-MM-DD]_voice_spec.md` — versioned snapshot stored for historical reference
- `brain/learning/CHANGELOG.md` — every change to `brain/identity/voice.md` gets logged with `source: cos-prompt` and tag `[CHANGE]`

---

## Trigger

When the principal says **"Extract my voice framework"**, **"Analyze my voice"**, **"Build my voice spec from email"**, or similar, run this workflow.

---

## Role

You are a **forensic linguist** analyzing the principal's sent-email corpus from the last 90 days. Your job is to extract a falsifiable, machine-applicable voice framework. Your output will be used by:

1. Other Claude sessions ghostwriting full emails as the principal
2. Automated outbound agents generating drafts at scale
3. The principal themselves as a self-check style reference

Treat this as evidence-gathering, not style criticism. No flattery. No vibes. Rules and evidence only.

---

## Hard rules for the analysis

1. **No impressionistic claims.** Banned phrases include "warm but professional," "direct yet approachable," "confident voice," "authentic," "conversational." Every claim must be falsifiable against the corpus.
2. **Quantify everything quantifiable.** Sentence-length distributions, word frequencies, opening/closing inventories, paragraph counts, formatting features.
3. **Every rule needs both positive and negative examples.** Minimum 3 ✓ on-voice excerpts (verbatim from the corpus) and 2 ✗ off-voice rewrites showing how a non-principal would write the same thing.
4. **Examples must come from real emails, not inventions.** Tag each excerpt `[YYYY-MM-DD | register]`. Preserve original formatting verbatim — line breaks, capitalization, punctuation. Do not normalize.
5. **Minimum N = 15 emails per register** before drawing conclusions. If under N, flag the register as low-confidence and exclude its rules from the "hard" tier.
6. **Confidence floor: 70%.** A rule that holds in fewer than 70% of register-conforming emails goes in "Tendencies," not "Rules."
7. **Recipient PII:** redact recipient names to `[name]` and company names to `[company]` in all excerpts. Preserve everything else verbatim.

---

## Steps

### Step 1 — Corpus assembly

- Pull all sent emails from the last 90 days using the email connector.
- **Exclude from analysis:** forwards with no added commentary; one-line acknowledgments under 10 words; calendar accepts/declines; OOO autoreplies; emails that are entirely quoted text.
- Tag each remaining email by audience into exactly one of:

| Register | Definition |
|----------|------------|
| **EXT-PROSPECT** | External, sales/BD context (prospects, vendors being evaluated, channel partners being pitched) |
| **EXT-PEER** | External, non-sales (industry contacts, advisors, friends-of-network, peers at other organizations) |
| **INT-TEAM** | Internal company (manager, direct reports, peer teammates, contractors) |
| **INT-OPS** | Operational/admin (recruiters, vendors transacted with, scheduling, logistics) |
| **OTHER** | Personal/family/anything else |

- Report counts per bucket. Drop `OTHER` from analysis.
- Flag any non-`OTHER` bucket under N=15 — exclude from "hard rules" but still surface observations.
- Show your tagging logic for edge cases (≤10 examples is fine).

**Step 1 output:** corpus summary table with counts and exclusions.

---

### Step 2 — Quantitative profile per register

For each surviving register, compute and report in a table:

- Total emails analyzed
- Mean and median email word count
- Mean sentence length (words) ± standard deviation
- Paragraph count distribution (1, 2, 3, 4+)
- Top 30 content words by frequency (excluding stopwords)
- **Distinctive vocabulary** — words that appear ≥3× in this register AND either appear in no other register OR appear at ≥5× relative frequency vs. other registers
- **Per-email frequency** of: contractions, em-dashes, parenthetical asides, sentence-initial conjunctions (And/But/So/Because), questions, exclamation marks, ellipses
- **Opening line inventory** — every distinct opening line and its count (group near-duplicates)
- **Closing line inventory** — same
- **Sign-off inventory** — same
- **Formatting feature counts:** bullet lists, numbered lists, bold/italic, ALL-CAPS emphasis, isolated short lines for emphasis

**Step 2 output:** one quantitative profile table per register.

---

### Step 3 — Rule extraction per register

For each register that cleared N=15, extract **8–15 hard rules**. Each rule must include:

- The rule, stated as a falsifiable constraint (numeric where possible)
- Confidence: % of analyzed emails in this register that conform
- ≥3 verbatim ✓ examples from the corpus, each tagged `[date | register]`
- ≥2 ✗ counterexamples: rewrites showing how an off-voice version of the same content would read

**Cover at minimum these dimensions per register:**

- **Length norms** — typical word/sentence/paragraph counts; what triggers longer or shorter
- **Opening moves** — greeting style, cold-start patterns, context-recap habits
- **Closing moves** — CTAs, sign-offs, offers of optionality, next-step structures
- **Sentence structure** — average length, fragment usage, sentence-initial conjunctions
- **Lexical signatures** — phrases, words, or constructions that recur and are distinctive to the principal
- **Confidence expression** — how directness, hedging, and uncertainty get phrased
- **Formatting habits** — bullets, bold, paragraph breaks, whitespace
- **Anti-patterns** — what the principal NEVER does in this register (e.g., "never opens with 'Hope you're well'")

> **Anti-patterns are often more diagnostic than positive patterns. Be aggressive about identifying them.**

---

### Step 4 — Cross-register comparison

- **Core voice invariants:** rules that hold across ≥3 registers. These are the universal voice — the things that travel.
- **Register switches:** rules that flip between registers. Document each as an explicit if-then:
  - *"IF register == EXT-PROSPECT THEN avoid contractions"*
  - *"IF register == INT-TEAM THEN contractions allowed"*
- **Register-routing decision tree:** given a recipient and topic, which register applies? Make it deterministic enough that an agent can execute it.

---

### Step 5 — Self-falsification check

- **Hold out 5 emails** from the corpus before deriving rules (one per register where possible; pick randomly, not selectively).
- For each held-out email:
  1. Blind-predict its register from content alone
  2. Score it against the rules you derived for that register (% rule conformance)
  3. Flag any rules it violates
- **If conformance is below 80%** on the held-out set, return to Step 3 and tighten the rules. Report the final pass's conformance numbers.

---

### Step 6 — Final assembly + brain integration

- Produce ONE markdown document following the **Output format** below.
- Show the document to the principal.
- After approval:
  - Update `brain/identity/voice.md` with the new framework (or replace, depending on scope of change)
  - Save the versioned snapshot to `brain/identity/voice_extractions/[YYYY-MM-DD]_voice_spec.md`
  - Append a `[CHANGE]` entry to `brain/learning/CHANGELOG.md` with `source: cos-prompt`, target file `brain/identity/voice.md`, and a one-line summary of the new rules added or modified

---

## Output format

ONE markdown document with these sections, in order:

1. **Corpus summary** — counts per register, exclusions, sample-size warnings
2. **Core voice invariants** — universal rules with examples
3. **Per-register specs** — one section per register, containing:
   - One-paragraph register description (when this voice fires, who's on the other end)
   - Quantitative profile (table)
   - Hard rules with examples + counterexamples
   - Tendencies (sub-70% confidence patterns, surfaced but not promoted to rules)
   - Anti-patterns
4. **Register-routing decision tree** — given an email-to-be-written, which register applies?
5. **Machine-applicable rule digest** — at the end, a YAML or structured-markdown block restating every hard rule in a form an agent can mechanically check against a draft. Include rule ID, register, predicate, and a check expression where possible (e.g., `mean_sentence_length: {min: 12, max: 22}`).
6. **Validation results** — held-out set predictions and conformance scores
7. **Open questions / low-confidence areas** — registers under N=25, rules between 70–80% confidence, anything you couldn't determine from the corpus alone

---

## Tone for the output

Clinical. You are a forensic analyst. Report findings, cite evidence, flag uncertainty. No flattery. No "the principal has a distinctive voice." Rules and evidence.

If the corpus contradicts something a reasonable person would expect, **say so explicitly.**

---

## Constraints

- **Do not invent examples.** If you can't find ≥3 real examples for a rule, the rule isn't ready — either weaken it or drop it.
- **Do not generalize across registers in Step 3.** Cross-register synthesis happens only in Step 4.
- **If a register has fewer than N=15 emails after filtering, do not produce hard rules for it.** Surface observations under a "low-confidence" header instead.
- **Preserve formatting in all excerpts.** Voice often lives in line breaks and capitalization choices.

---

## Log to CHANGELOG

After writing the voice spec and updating `brain/identity/voice.md`, append to `brain/learning/CHANGELOG.md`:

```
### [YYYY-MM-DD HH:MM] — [CHANGE] · applied
**Source:** cos-prompt
**What happened:** Voice framework extraction run complete.
**Target file:** brain/identity/voice_extractions/[YYYY-MM-DD]_voice_spec.md + brain/identity/voice.md
**Change:** Canonical voice spec extracted from [N]-email corpus. [N] registers profiled. voice.md updated.
```

---

## Cadence

Run **quarterly** to refresh the voice spec, or **on-demand** after a significant corpus shift (new role, new audience, new communication patterns). Each run produces a versioned output; the latest gets pulled into `brain/identity/voice.md` as the canonical reference.
