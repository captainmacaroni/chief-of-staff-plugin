---
skill_type: operating
loaded_by: engine/skills/operating/drift_check.md
trigger: drift_check.md when scoring voice_match.md (and other voiced) outputs
summary: 6-dimension voice drift rubric (register, cadence, banned phrases, anti-pattern frequency, sample similarity, authenticity). Banned phrase used = automatic SEVERE.
context_cost: medium
---

# Voice Rubric

> **Skill.** The scoring sheet for voice drift detection. Loaded by `engine/skills/operating/drift_check.md` when the reference is `brain/identity/voice.md`. Defines six dimensions, 1–5 anchor descriptions per dimension, and severity rules for voice-specific failure patterns.
>
> Voice averages toward generic AI prose silently — em-dashes creep in, parallelism shows up where the principal never uses it, openings shift from declarative to performative. This rubric exists to catch that shift before it has happened for ten drafts.

---

## Reference set

Voice drift is scored against:

- **`brain/identity/voice.md`** — the structured spec: register, sentence length, energy, confidence level, banned phrases, voice rules, sign-offs
- **The gold-standard samples** — 3–5 real drafts pasted into `brain/identity/voice.md` under "Examples of my voice"
- **The anti-pattern catalog** — 5–10 entries under "What my voice is NOT" with rejection rationale
- **`engine/skills/communication/executive_voice.md`** — universal AI-tell anti-patterns (the failure modes common across all executive voice)

If the gold-standard samples section is empty or has fewer than 3 entries, surface this to the principal before scoring. Voice drift detection without ground-truth samples is unreliable; the principal needs to populate that section first.

---

## Dimensions

### 1. Register match

Does the sample's overall tone match the register declared in `brain/identity/voice.md` (e.g., direct, warm, formal, casual)?

| Score | Anchor |
|---|---|
| 5 | Register is indistinguishable from the gold-standard samples. A reader couldn't tell which was written when. |
| 4 | Register matches but with one slight deviation (e.g., a touch more formal in one sentence). |
| 3 | Register is close but consistently off by a half-step (e.g., voice.md says "direct, warm" and the sample reads as "direct, neutral"). |
| 2 | Register is the wrong category — voice.md says "casual" and the sample reads as formal, or vice versa. |
| 1 | Register feels generic / AI-default. Could be written by anyone for any executive. |

### 2. Sentence cadence

Does the sentence length distribution and rhythm match voice.md and the gold-standard samples?

| Score | Anchor |
|---|---|
| 5 | Sentence length distribution mirrors the gold-standard samples within ~10%. Short sentences land where they should; long sentences earn their length. |
| 4 | Length distribution matches; one or two sentences feel longer or shorter than the principal would write. |
| 3 | Length distribution is in the right neighborhood but the rhythm is off — too many medium sentences in a row, or too uniform. |
| 2 | Length distribution is meaningfully different — most sentences are noticeably longer (or shorter) than the principal writes. |
| 1 | Sentence structure feels AI-typical — long, uniform sentences with too many hedges and qualifiers. |

### 3. Banned phrases

Does the sample contain any phrases on voice.md's explicit "Banned phrases / styles" list?

**Severity rule: any banned phrase used = automatic 1 on this dimension, regardless of context.**

| Score | Anchor |
|---|---|
| 5 | No banned phrases. No phrases close to banned phrases. |
| 4 | No banned phrases. One phrase is structurally similar to a banned one (e.g., "loop back" when "circle back" is banned). |
| 3 | Not applicable — there's no middle ground here. Banned phrases are binary. |
| 2 | Not applicable. |
| 1 | One or more banned phrases used. Severe regardless of sample length or context. |

### 4. Anti-pattern frequency

Does the sample exhibit universal AI-tells from `engine/skills/communication/executive_voice.md` — the patterns that show up when voice averages toward generic AI prose?

The named anti-patterns:
- Em-dash overuse (especially as a parenthetical pause where a comma would work)
- "It's not X, it's Y" parallelism
- List-of-three closers ("It's about ambition, discipline, and clarity.")
- Generic openers ("I'm thrilled to share…", "Hope this finds you well…")
- Performative declarations ("Let me be clear:", "Here's the thing:")
- The "this isn't just X — it's Y" structure

| Score | Anchor |
|---|---|
| 5 | Zero anti-patterns. Reads like the gold-standard samples. |
| 4 | One isolated anti-pattern that could plausibly be the principal's actual style. |
| 3 | Two anti-patterns. Suggests calibration is starting to slip. |
| 2 | Three or more anti-patterns. Voice is averaging. |
| 1 | Anti-pattern dense — the sample feels like generic exec-AI prose. |

### 5. Sample similarity

Compared to the gold-standard samples in voice.md, how closely does this sample read like the same person wrote it?

| Score | Anchor |
|---|---|
| 5 | Could be slotted into the gold-standard set without anyone noticing. |
| 4 | Recognizably the same writer; one or two phrasing choices feel slightly off. |
| 3 | Same writer's neighborhood but a more formal/polished/edited version of them. |
| 2 | Reads like someone copying the writer rather than the writer themselves. |
| 1 | Doesn't read like the same person at all. Different rhythm, different vocabulary, different stance. |

### 6. Authenticity (the "real human" check)

Set aside voice.md entirely and ask: does this read like a real person wrote it, or does it read like AI output?

| Score | Anchor |
|---|---|
| 5 | Indistinguishable from human-written prose. Has the small imperfections, the asymmetries, the choices a real writer makes. |
| 4 | Mostly human. One or two sentences feel a touch too clean or balanced. |
| 3 | Plausibly human but with the polish that suggests editing. Could be the principal on a careful day. |
| 2 | Reads as AI-assisted human output — competent but a touch too symmetrical. |
| 1 | Reads as AI output. Hedged, balanced, anti-pattern-prone, lacking the specificity of a real writer. |

---

## Verdict overrides (voice-specific)

Default thresholds from `drift_check.md` apply, with one voice-specific override:

- **Any banned phrase used** (dimension 3 = 1) → automatic `SEVERE` verdict, regardless of aggregate. Banned phrases are explicit principal-set rules; using them is a rule violation, not just drift.

---

## Sample window guidance

- **Single sample:** can fire `WATCH`, rarely `DRIFTING`. Exception: banned phrase use is `SEVERE` from a single sample.
- **Weekly batch (recommended default):** all `voice_match` outputs from the last 7 days. Trends across the batch are the real signal.
- **Monthly trend:** weekly aggregate scores compared month-over-month. A 4.5 → 4.0 → 3.5 trend across three weeks is `DRIFTING` even if the latest single check is `HEALTHY`.

---

## Rules

- **Score honestly.** The same self-audit honesty rule applies — soft scoring defeats drift detection. A 3 on register match is not "fine" — it means the system has drifted half a step and the trend should be watched.
- **Cite evidence per dimension.** Per `drift_check.md`'s rules, every score needs a specific quoted phrase or structural observation. "Used 'circle back' on line 4" not "feels off."
- **The gold-standard samples are the actual reference.** If voice.md's spec contradicts the gold-standard samples, the samples win. Voice spec is summary; samples are ground truth.
- **Banned phrases are not graded — they are rules.** Use of a banned phrase is a rule violation that triggers `SEVERE` automatically. Score the surrounding dimensions normally.
- **Update this rubric when voice evolves.** Voice naturally evolves over months. When the principal explicitly says "I write this way now" or refreshes voice.md, the rubric anchors should be reviewed for staleness.

---

## How voice drift recovers

When drift_check fires `DRIFTING` or `SEVERE` on voice:

1. `engine/skills/operating/drift_recovery.md` is invoked.
2. Recovery tightens the constraints in the next `voice_match` run — typically by re-loading the gold-standard samples more aggressively into context, and adding the specific anti-patterns observed in the failing sample to a temporary "do not repeat" list.
3. Every recovery edit is logged to `brain/learning/CHANGELOG.md` with `[DRIFT-RECOVERY]` tag.
4. The next weekly review audits whether the recovery worked — if voice drift fires again the following week, the recovery was insufficient and the principal needs to refresh the voice samples or update the spec.

The recovery loop closes through `weekly_review.md` Step 4.5 (drift audit), where `[DRIFT-RECOVERY]` entries from the prior week are explicitly assessed.
