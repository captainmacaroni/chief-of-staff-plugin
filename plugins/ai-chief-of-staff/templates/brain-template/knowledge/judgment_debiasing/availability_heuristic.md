---
skill_type: review
objectives: [your_objective]
topics: [bias, decision_making, review]
related_skills: [judgment_debiasing, probabilistic_thinking]
---

# Deep Dive: Availability Heuristic

*Parent reference: `engine/skills/judgment_debiasing.md` #3*

### Origin & Key Thinkers

Tversky and Kahneman identified the availability heuristic in 1973. Their key finding: people estimate the probability of events based on how easily examples come to mind. Things that are recent, vivid, emotional, or personally experienced feel more probable than they actually are. Things that are statistical, abstract, or happened long ago feel less probable than they are.

Their classic experiment: people judge that more English words start with "K" than have "K" as the third letter. The opposite is true, but words starting with K (king, kitchen) come to mind more easily than words with K in the third position (ask, ink).

The availability heuristic is an efficiency mechanism -- estimating frequency by ease of recall is usually a reasonable shortcut. The problem is when ease of recall diverges from actual frequency, which happens systematically with vivid, recent, or emotionally charged events.

### How It Works

**The mechanism:** When assessing how likely or important something is, your brain substitutes a hard question ("How frequent is X?") with an easy question ("How easily can I think of examples of X?"). This substitution is automatic and unconscious.

**What makes things "available" (easy to recall):**
- **Recency**: Something that happened last week feels more probable than something that happened a year ago.
- **Vividness**: A dramatic agent complaint feels more representative than 100 quiet successes.
- **Emotional charge**: A claims lawsuit that caused stress feels like a bigger risk than statistical claims trends suggest.
- **Personal experience**: Something that happened to you feels more common than something you read about.
- **Media exposure**: Risks covered heavily in media (AI replacing jobs) feel more probable than risks that aren't covered (gradual competitive erosion).

**The executive danger:**
CEOs are especially vulnerable because they're exposed to a non-representative sample of information. The emails that reach the CEO are the extremes -- escalated complaints, big wins, crisis situations. The calm middle (agents quietly writing business, claims processing normally) doesn't generate emails. This creates a perpetual availability distortion where problems feel bigger and more frequent than they are.

### Insurance-Specific Distortions

- **CAT events**: After a major hailstorm, catastrophic loss risk feels enormous. Before the hailstorm, it felt manageable. The actual risk is the same -- your perception changes based on availability.

- **Competitor moves**: A competitor's press release announcing a new AI product feels threatening because it's vivid and recent. Their quiet struggles with implementation, customer retention, and profitability aren't in the press release. Your availability-weighted perception of the competitor is distorted toward their strengths.

- **Agent feedback**: The agent who called to complain occupies more mental space than the 50 agents who quietly renewed their appointments. Aggregate data (renewal rates, satisfaction surveys) is a more accurate map than any single agent interaction.

- **Fraud cases**: A dramatic fraud case that got attention at the leadership meeting feels like fraud is rampant. The actual fraud rate (a statistic) may tell a very different story.

### The Antidotes

1. **Always check the data.** When you feel strongly that something is a big problem or a big opportunity, check the aggregate data before acting. Feelings of importance are availability-driven; data is not.

2. **Wait 48 hours.** The availability of recent events fades quickly. Before making decisions in response to vivid recent events, wait 48 hours and reassess. Does it still feel as urgent/important?

3. **Create decision journals.** Record the information that drove a decision at the time you made it. In retrospect, you can evaluate whether you were responding to data or to availability.

4. **Counterweight with base rates.** When a vivid anecdote drives your thinking, force yourself to state the base rate. "This agent complaint is concerning, AND 94% of agents rate us 4/5 or above."

### Common Mistakes

1. **Reactive strategy based on available information.** Redesigning the claims process because of one dramatic failure. Changing pricing strategy because of one competitor's press release. Strategy should be driven by patterns and data, not by the most available recent event.
2. **Availability cascades in organizations.** One person shares a vivid anecdote in a meeting. Others repeat it. Soon it becomes "everybody knows that X is a problem" even though the data doesn't support it. Organizational availability cascades can drive entire strategic pivots based on anecdotes.
3. **Ignoring slow-moving important trends.** Gradual competitive erosion, slow-building regulatory risk, or incrementally declining agent satisfaction don't generate vivid available memories. They're invisible until they become crises. Build systems that surface slow trends.
4. **Over-correcting.** Knowing about availability bias doesn't mean ignoring vivid information. Sometimes the dramatic complaint IS signaling a real problem. The correction is to check it against data, not to dismiss it entirely.

### Related Models
- Base Rate Neglect (judgment_debiasing/base_rate_neglect.md): the availability heuristic is one of the main mechanisms by which people neglect base rates
- Seeing the Front (competitive_models/seeing_the_front.md): front-line visits create vivid available memories -- powerful but potentially distorting
- Probabilistic Thinking (strategic_thinking/probabilistic_thinking.md): probabilistic thinking is the antidote to availability-driven probability estimation
