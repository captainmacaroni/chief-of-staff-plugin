---
skill_type: meetings
loaded_by: engine/workflows/execution/meeting_brief.md, engine/workflows/execution/meeting_debrief.md, engine/workflows/execution/calendar_audit.md
trigger: Evaluating meeting quality before, during, or after the meeting
summary: Five-part rubric (agenda, owner, decision, follow-ups, time-to-value) for assessing whether a meeting earned its slot.
context_cost: low
---

# Meeting Hygiene Rubric

> What makes a meeting deserve its slot.

---

## The five-part rubric

A meeting passes hygiene if all five are present. Two or more missing → re-think the meeting.

### 1. Agenda

There's a stated agenda. Not a topic ("Q3 planning") — a structure ("(a) review Q2 numbers, (b) decide whether to proceed with [initiative], (c) align on board narrative").

A topic without structure is a discussion. A discussion without structure usually doesn't reach a decision.

### 2. Owner

There's a single named person responsible for: setting the agenda, driving the meeting, capturing follow-ups, sending the recap. This is the **A** in RACI for the meeting itself, distinct from the **A** for any decision being discussed.

When no one owns the meeting, the meeting owns itself — which means it sprawls.

### 3. Decision required

The meeting should resolve at least one thing. Either:

- **A decision** ("we will / will not proceed with X")
- **An alignment** ("everyone leaves with the same understanding of Y")
- **A handoff** ("ownership of Z transfers from A to B")

If none of these is the goal, the meeting is a status update — which usually belongs in writing.

### 4. Follow-ups

A meeting that ends without a written record of decisions and follow-ups will be re-litigated in the next meeting. The recap doesn't have to be elaborate — three lines in Slack works. But it has to exist.

### 5. Time-to-value

The total time-cost (people × duration) should be roughly proportional to the value of the decision being made. A 60-min meeting with 8 executives spends 8 hours of executive time. The decision had better be worth 8 hours.

> **Rough heuristic.** If the decision could have been made async in writing within 24 hours, the meeting probably wasn't the right format.

---

## The four meeting types

Different types pass the rubric differently:

| Type | Required parts | Typical failure mode |
|------|----------------|---------------------|
| **Decision meeting** | All 5. Decision required is the test. | No A in the room → no decision |
| **Working session** | Agenda + owner + follow-ups. Decision sometimes deferred. | Drifts into discussion without producing artifact |
| **Status / sync** | Agenda + owner + follow-ups. No decision required. | Becomes a recurring time sink; should be async |
| **1:1** | Owner + follow-ups. Agenda is shared. | Becomes update-only; loses connection/coaching purpose |

---

## Anti-patterns

| Anti-pattern | Why it's wrong | The fix |
|--------------|----------------|---------|
| **Recurring meeting with no rotating topic** | The meeting persists past its useful life because no one wants to cancel it. | Audit recurrences quarterly. Anything that can't articulate "what would change if we cancelled this" gets cancelled. |
| **30-min default duration** | Calendar tools default to 30 min, so meetings inflate to fill it. | Default to 25 min (or 50 min). Buffer is the gift. |
| **No decision required but the meeting feels productive** | The illusion of progress without the substance. Talking ≠ deciding. | If no decision is needed, run it async. Save synchronous time for decisions. |
| **The agenda IS the topic** | "Q3 strategy" is not an agenda; it's a topic. | Force the meeting owner to write 3 specific questions or proposals as the agenda. |
| **The follow-ups don't get sent** | Decisions are made and immediately lost. | Build the recap into the meeting — last 5 min for "what did we decide, who owns the next step". |

---

## When to break the rubric

The rubric is a baseline, not a rule. Three legitimate exceptions:

1. **Trust-building meetings.** Some meetings exist to build relationship, not to produce output. Acknowledge this — they don't need to "produce" anything but they should still have an owner and an end time.
2. **Crisis response.** When something is on fire, you don't need an agenda — you need to act. The hygiene comes after, in the recap.
3. **Discovery / exploration.** Some thinking can't be planned. Leave space for it — but cap the duration and acknowledge the format ("today is exploration; we'll decide next week").

---

## Loaded by

- `engine/workflows/execution/calendar_audit.md`
- `engine/workflows/execution/meeting_brief.md`
