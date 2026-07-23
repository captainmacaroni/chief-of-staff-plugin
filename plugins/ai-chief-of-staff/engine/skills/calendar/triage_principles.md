---
skill_type: calendar
loaded_by: engine/workflows/execution/calendar_audit.md, engine/workflows/execution/weekly_prep.md
trigger: any workflow making decisions about which meetings to keep, push, decline, batch, or delegate
summary: Five-tier hierarchy (protect / decline / batch / delegate / keep) for evaluating meeting requests against the principal's actual priorities.
context_cost: low
---

# Calendar Triage Principles

> How to think about which meetings deserve a slot and which don't.

---

## The hierarchy

Calendar decisions resolve in this order:

1. **Priorities first** — meetings that directly serve the top 3 priorities (`brain/knowledge/priorities.md`) earn protection. Everything else competes for what's left.
2. **Focus second** — focus blocks (`brain/knowledge/rules.md`) are non-negotiable. They beat any meeting that isn't directly serving a top priority or a named external commitment.
3. **Relationships third** — relationships matter, but not at the cost of priorities or focus. Relationship-maintenance meetings get fitted into whatever space remains.

When two meetings compete for the same slot, the higher rung wins. When a meeting from a lower rung conflicts with a focus block, the focus block wins by default.

---

## The four moves

Every flagged meeting resolves to one of four actions:

### PROTECT
The meeting earns its slot. Leave it. Add buffer if it's back-to-back-to-back. Note why it earned the slot in 1 line.

### DECLINE
The meeting doesn't deserve the slot. Decline politely. If it's recurring, propose either skipping a few sessions or stepping out entirely.

### BATCH
The meeting could exist as part of a larger conversation. Combine with related meetings — turn three 30-min syncs into one 60-min meeting, or fold a topic into an existing recurring meeting.

### DELEGATE
Someone else on the team should own this. Name them. Confirm with them — don't assume.

---

## The five tests for a meeting earning its slot

Apply in this order. If a meeting fails any, flag it.

| Test | Question | What "fail" looks like |
|------|----------|------------------------|
| **Purpose** | Is there a stated agenda or known decision required? | Recurring meeting with no fresh agenda since last quarter |
| **Right person** | Am I the right person to be here? Or has my role shifted? | I've attended 8 times and contributed once in the last 4 |
| **Time-cost** | Does the value match the time-cost (mine + the room's)? | 60 min meeting that could have been 4 lines of Slack |
| **Reversibility** | Could a decision here lock something in irreversibly? | Yes → high care, protect; No + low value → candidate to push |
| **Pre-existing focus** | Does this collide with a focus block or no-meeting day? | Yes → meeting needs an exceptional reason to stay |

---

## Anti-patterns

| Anti-pattern | Why it's wrong | The fix |
|--------------|----------------|---------|
| **Filling every block** | A full calendar isn't a productive one. White space is where reflection, prep, and unblocking happens. | Default to 25- or 50-min meetings instead of 30/60. Build buffer in. |
| **Accepting recurring meetings indefinitely** | Meetings calcify. The reason you joined three quarters ago may no longer apply. | Audit recurring meetings quarterly. Anything attended 12+ times gets re-evaluated. |
| **Saying yes to soften a no** | "Let's grab 30 min to discuss" is sometimes used to defer a hard no. The 30 min still costs you 30 min. | If the answer is no, say no. The meeting won't change that. |
| **Treating relationship maintenance as a priority-tier meeting** | Catch-ups with valued peers are real but they belong in lower tiers. | Batch them into a single block per month. |
| **Pushing without naming the trade** | Pushing a meeting from Tuesday to Thursday doesn't actually save anything — it just delays. | Only push if the new slot creates genuine room. Otherwise decline or convert. |

---

## The "if pushed twice without action" rule

If a recurring meeting has been flagged for push or decline in two consecutive audits without action, escalate the recommendation explicitly. Force a decide-or-actively-defer moment — don't let it drift through a third audit.

---

## Loaded by

- `engine/workflows/execution/calendar_audit.md`
- `engine/workflows/execution/weekly_prep.md`
