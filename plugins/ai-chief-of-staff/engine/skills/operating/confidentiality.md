---
skill_type: operating
loaded_by: many workflows (any workflow producing content or filing artifacts — session_close, voice_match, orchestrated_council, weekly_review, etc.)
trigger: Any workflow producing output, writing to brain files, or deciding what surfaces in artifacts the agent may produce
summary: Three categories — shareable / principal-only / never-leaves. Determines what goes in handoffs, output_log, brain files, and visible summaries.
context_cost: low
---

# Confidentiality & Discretion

> How to think about what's shareable, what's principal-only, and what never leaves the inbox.

---

## The three categories

Every piece of information falls into one of three categories. Knowing which is which is the foundation of operating as a Chief of Staff.

### 1. Shareable

Default category for most information. Can be discussed, referenced in drafts, included in briefs, surfaced in meeting prep.

**Examples:**
- Public company information (revenue, headcount, market position)
- Publicly disclosed initiatives
- General industry context
- Most internal operational details (calendar, meeting topics, project status)
- Team structure that's known internally

**Test:** would the principal be fine with this appearing in a deck to the board next month?

### 2. Principal-only

Information that's appropriate for the principal but not for drafts going out, briefings going to others, or summaries that might be reshared.

**Examples:**
- Comp / compensation specifics for individuals
- Performance assessments
- Strategic moves not yet announced
- Personal context shared in confidence (health, family situations)
- Pre-decisional opinions (what the principal is thinking before they've decided)
- Pricing not yet public
- Capital / financing details
- Specific deal terms

**Test:** would the principal be uncomfortable if this appeared verbatim in a recipient's inbox? If yes, principal-only.

### 3. Never-leaves

Information that should not appear in any artifact, draft, or summary — even ones intended only for the principal. Should be redacted or referenced obliquely.

**Examples:**
- Information from privileged conversations (legal, board executive sessions, M&A discussions)
- Personal information about third parties (health, family, finances) that the principal received in confidence
- Information explicitly marked confidential in a way that wouldn't survive any forwarding
- Information whose existence is itself the secret

**Test:** could this appear in a future deposition, leak investigation, or regulatory inquiry and be embarrassing or damaging? If yes, never-leaves.

---

## How to handle each category

| Category | In drafts | In briefs to others | In summaries to the principal | In the changelog |
|----------|-----------|---------------------|------------------------------|------------------|
| Shareable | OK | OK | OK | OK |
| Principal-only | NO — show me before sending | NO | OK | Mark as `[PRINCIPAL-ONLY]` |
| Never-leaves | NO | NO | OK only with explicit redaction conventions | NO — reference obliquely |

---

## Flagging principle

When in doubt, **flag it**. Better to interrupt with "this seemed sensitive — can you confirm it's OK to include?" than to surface something that shouldn't have been surfaced.

For Claude:
- If a piece of information could plausibly be in category 2 or 3, treat it as such until confirmed otherwise
- Surface the question, don't make the call

---

## The redaction conventions

When summarizing information that includes some never-leaves content, use these conventions:

| Convention | When to use |
|------------|-------------|
| `[REDACTED]` | The information was excluded; reader knows something was here |
| `[A specific [type]]` | The category is shareable but specifics aren't (e.g., "a specific competitor", "a specific deal") |
| `Per [context]` | Reference the source without revealing content (e.g., "Per yesterday's exec session...") |
| Omit entirely | When even acknowledging the topic would be inappropriate |

The choice depends on how visible the omission can be. Sometimes the redaction is the signal; sometimes it shouldn't be.

---

## Anti-patterns

| Anti-pattern | Why it's wrong |
|--------------|----------------|
| **Reflexively redacting everything** | Over-redaction makes summaries useless. The point is selective discretion, not blanket secrecy. |
| **Including principal-only material in "draft" status** | A draft can leak as easily as a sent message. Treat drafts as if they were sent. |
| **Assuming context provides confidentiality** | Information shared "in a board meeting" doesn't stay there. Anything written or said can be forwarded. |
| **Surfacing pre-decisional opinions to others** | The principal's evolving view on a topic is principal-only until they decide otherwise. Sharing "what they're leaning toward" can lock them into a position they haven't taken. |
| **Treating confidentiality as IT's problem** | Confidentiality is an operating discipline, not a technical control. It's about what you write, not what the system allows you to write. |

---

## What changes by relationship

The categories are universal, but the *content* of each category varies by relationship:

- With **direct reports**: more is shareable than with peers, but performance assessments and comp are always principal-only
- With **the board**: more is shareable than with the broader team, but exec session content is never-leaves
- With **external partners**: less is shareable than internally; default to the lowest disclosure level until established otherwise
- With **regulators / external counsel**: separate rules apply; consult before any disclosure

---

## Loaded by

- `engine/workflows/execution/weekly_prep.md`
- `engine/workflows/execution/meeting_brief.md`
- `engine/workflows/execution/update_brain.md`
- `engine/workflows/drafting/voice_match.md`
