---
skill_type: operating
loaded_by: session_close.md, update_brain.md, meeting_debrief.md, inbox_triage.md — and any session where a gate trigger fires ambiguously
trigger: A capture gate fires and the compact table in CLAUDE.md isn't enough to resolve an edge case (quoted speech, does-not-fire conditions, Gate D thresholds)
summary: Full specification of capture Gates A–D — concrete triggers, exclusions, and actions. The compact trigger table lives in CLAUDE.md; this file is the authority for edge cases.
context_cost: medium
tier: warm
---

# Capture Gates — Full Specification (Gates A–D)

> Moved from CLAUDE.md in v3.0.0. The compact trigger table in CLAUDE.md is what makes gates fire; load this file when an edge case needs resolving.

These four gates fire automatically whenever context appears. They are the engine that keeps the brain current. Never batch to session end — unfiled context is lost on compaction. Triggers are **concrete** (specific markers, not vibes) so gates fire the same way every session.

## Gate A — Real-time capture

**Fires when any of these concrete triggers appear in conversation:**

| Trigger pattern | Example | Where to file |
|---|---|---|
| Principal commits a decision | "decided to", "going with X", "the plan is to" | `brain/knowledge/decisions/raw_log.md` (with [BIG/MEDIUM/SMALL] tag) — plus the relevant `brain/workspaces/<slug>/CHANGELOG.md` if it belongs to an active objective |
| Principal takes a commitment | "I'll [do X] by [date]", "I owe [person] [thing]" | `brain/knowledge/commitments.md` |
| New framework or mental model articulated | "the way I'm thinking about this is…" | Appropriate `brain/knowledge/` file |
| Specific verifiable claim about facts/numbers | "[company] has [N] customers" | Relevant `brain/knowledge/` file with `[FACT]` or `[VERIFY]` tag |
| Standing rule or constraint stated | "we never do X", "the rule is Z" | `brain/knowledge/rules.md` |
| Sensitivity / loaded word surfaced | Principal flags something as sensitive or off-limits | `brain/knowledge/sensitivities.md` |

**Override test (no trigger matches but you're unsure):** *"Would the next session have to re-derive this?"* If yes, file. If no, skip.

**Anti-pattern:** filing every conversational aside. Casual asides, hypotheticals, and unconfirmed musings are below the threshold.

**Quoted speech exclusion:** triggers fire on the principal's own statements, not quoted third-party speech. "She decided to leave" (quoting someone else) does NOT fire. "I've decided to back the sale" does. If you can't tell asserting from quoting, ask: "is this your decision or are you reporting someone else's?"

## Gate B — Compile gate (fires after every write)

**Fires:** immediately after any write to a `brain/knowledge/`, `brain/identity/`, `brain/connectors/`, or `brain/workspaces/` file. No exceptions.

**Checklist (run in order, file all that fire):**

1. **Status/overview impact** — Does the new content change a status or summary in another file? (A new commitment may update `priorities.md`; a new decision may update `company.md` or a workspace `STATUS.md`.) If yes → update in the same write batch.
2. **Cross-linking** — Does it mention a person, project, or entity with its own file? If yes → link; update the linked file if intel surfaced.
3. **Commitment touch** — Created, resolved, or updated a commitment? If yes → reflect in `brain/knowledge/commitments.md`.
4. **New-entity check** — New person, company, or initiative without a file? If yes → create a stub with `quality: candidate`, then link.

## Gate C — Person gate (fires when a person surfaces)

**Fires on:** a named person as subject of discussion · a described interaction ("I met with X", "X pushed back on Z") · new intel about a person (promotion, departure, stance shift) · a named person owning a commitment.

**Does NOT fire when** the person is mentioned incidentally (e.g., quoted author in research) without substantive content.

**Actions:**
1. No entry in `brain/knowledge/people.md` → add stub (name + one-line context). Don't fabricate fields.
2. Append one interaction log line: `[YYYY-MM-DD] — [what happened, what was decided, what you learned]`.
3. New intel → update their profile section.

## Gate D — File-back gate (fires after research or synthesis)

**Fires when any is true of an answer just produced:**

| Condition | Example |
|---|---|
| 2+ tool calls used (search, fetch, grep, kb_index_query) | Composite answer from multiple searches |
| 2+ documents consulted | Comparing brain file vs. 10-K vs. earnings call |
| Answer is a *synthesis* (new framing), not direct retrieval | New conclusion from existing facts |
| Answer took ≥3 turns of chained reasoning | Multi-step analysis |

**Does NOT fire on:** single-lookup answers, casual paraphrasing of existing brain content, quick clarifications.

**Actions:**
1. Identify the right knowledge folder (where would the agent look next session?). If the research belongs to an active objective, file it under `brain/workspaces/<slug>/influences/` and add one line to that workspace's `DIGEST.md`.
2. Draft a note in the brain's format with claim status tags (`[FACT]`, `[DECISION]`, `[HYPOTHESIS]`, `[SPECULATION]`, `[VERIFY]`).
3. Assign `quality: candidate` unless the principal validates higher.
4. Confirm before filing anything non-obvious (one-liners OK silently; multi-paragraph synthesis warrants confirmation).
