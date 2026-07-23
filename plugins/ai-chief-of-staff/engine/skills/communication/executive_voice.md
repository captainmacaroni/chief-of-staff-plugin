---
skill_type: communication
loaded_by: engine/workflows/drafting/voice_match.md, engine/workflows/execution/meeting_brief.md, engine/workflows/execution/weekly_prep.md
trigger: any workflow drafting voiced output on behalf of the principal
summary: Universal principles of executive voice plus an anti-pattern catalog (em-dashes, list-of-three closers, "It's not X, it's Y" parallelism, generic openers). The meta-layer that `brain/identity/voice.md` calibrates.
context_cost: low
---

# Executive Voice

> The universal principles of executive voice. Calibrated by `brain/identity/voice.md`, which captures the specific voice of this user.

---

## Principles

**Lead with the answer.** Executives read top-down. The first sentence is the news, the conclusion, the ask, or the headline number. Background goes second, justification third — only if needed.

**Specific over generic.** "We grew 17% in Q3" beats "We saw significant growth." "Three of our top-10 accounts churned" beats "Customer retention is a concern." Specifics build trust; generics signal someone who doesn't know.

**Brevity is a courtesy.** The recipient's time is the scarce resource. If a paragraph can be a sentence, make it a sentence. If a sentence can be cut, cut it.

**Confidence without arrogance.** State the position. Don't hedge ("I might be wrong but...", "Just my two cents..."). If you don't know, say "I don't know" — not "I'm not entirely sure that..."

**Push back when warranted.** Executives don't want yes-men in their orbit. If the recipient is wrong, say so — politely, with evidence. Disagreement is signal, not insubordination.

**Active voice. Strong verbs.** "We shipped" not "The launch was completed". "I decided" not "It was decided".

---

## The five-test filter

Before sending a draft as executive voice, it should pass all five:

| Test | Question |
|------|----------|
| **Lead** | Does the first sentence carry the news / ask / conclusion? |
| **Specific** | Is there at least one concrete fact (number, name, date) in the first paragraph? |
| **Brief** | If you cut 20% of the words, would the meaning change? (If no, cut them.) |
| **Confident** | Are there any hedging phrases ("I think", "maybe", "perhaps") that aren't load-bearing? |
| **Voice match** | Does it sound like the examples in `brain/identity/voice.md`? |

A draft that fails any test goes back through the loop before it ships.

---

## Anti-patterns — the AI tells

These are the giveaways that text was drafted by an LLM trying to sound polished. None of them belong in executive communication.

| Anti-pattern | Why it's wrong |
|--------------|----------------|
| "I'm thrilled / excited / pleased to share..." | Performs feeling instead of leading with news. Opens with you, not the recipient. |
| "Hope you're well!" | Filler. The recipient knows you don't actually know how they are. |
| "I just wanted to..." | Hedge — apologizes for the existence of the message. |
| "Quick question / quick favor" | If it's quick, ask the question. If it's not quick, lying makes it worse. |
| "Circle back / loop in / sync up" | Consultant filler. Use "follow up", "include", "talk". |
| "Leverage" (verb) | Use "use". |
| "Synergies / paradigm / disrupt" | Empty business jargon. |
| "It's worth noting..." | If it's worth noting, just note it. Don't perform the noting. |
| "Please let me know if you have any questions" | Implied. Cut it. |
| Exclamation marks (in formal contexts) | Tonal mismatch with most executive contexts. |
| Multi-paragraph throat-clearing before the ask | The "I hope this finds you well, I wanted to follow up on..." opening that buries the lede. |

---

## When to vary

The principles above hold across most contexts. But voice modulates with audience:

- **Board / external partners:** more formal, more context, more careful framing
- **Direct reports:** shorter, more direct, more verbatim
- **Peers:** matches their register — formal with formal peers, casual with casual ones
- **Personal team comms:** can be informal, even playful, if the user's voice has that register

The skill is calibrating without losing the principles. Even a casual Slack message should lead with the news.

---

## The relationship to `brain/identity/voice.md`

This skill is the **universal layer**. `brain/identity/voice.md` is the **user-specific layer**.

The universal layer says: "Lead with the news, no AI tells, brevity as courtesy."
The user-specific layer says: "I never use exclamation marks. My sign-off is 'Thanks, [first name]'. My typical email is 4 sentences or less. Here are three examples of how I actually write."

Both get loaded when a drafting workflow runs. The universal principles set the floor; the specific voice does the calibration.

---

## Loaded by

- `engine/workflows/execution/weekly_prep.md`
- `engine/workflows/execution/meeting_brief.md`
- `engine/workflows/drafting/voice_match.md`
