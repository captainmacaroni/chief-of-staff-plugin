---
skill_type: review
objectives: [your_objective]
topics: [bias, decision_making, review]
related_skills: [judgment_debiasing, base_rate_neglect]
---

# Deep Dive: Survivorship Bias

*Parent reference: `engine/skills/judgment_debiasing.md` #2*

### Origin & Key Thinkers

The most famous example comes from Abraham Wald's work during World War II. The military analyzed returning bombers and found bullet holes concentrated on the fuselage and wings. They planned to add armor there. Wald pointed out the fatal flaw: they were only looking at planes that *survived*. The planes hit in the engines and cockpit didn't come back. The armor should go where the bullet holes *weren't* -- on the parts where hits were fatal.

Nassim Taleb calls survivorship bias "the cemetery of evidence." We see the survivors (successful companies, winning strategies, bestselling authors) and study their characteristics. We don't see the cemetery (failed companies with the same characteristics, losing strategies that looked identical, unpublished authors who followed the same playbook). The cemetery is invisible, which makes survivorship bias insidious.

In investing, survivorship bias is well-documented in mutual fund performance. Historical fund performance databases only include surviving funds. Funds that perform badly get closed or merged, disappearing from the record. This makes average historical fund performance look better than it actually was.

### How It Works

**The mechanism:**
1. A large population attempts something (start a company, launch a product, enter a market).
2. Some succeed, many fail.
3. The failures disappear from view (go bankrupt, get acquired, quietly shut down).
4. We study the survivors and conclude: "Successful companies did X, Y, and Z."
5. The fallacy: we don't check whether the failures ALSO did X, Y, and Z.

**The critical question:** "Is this characteristic truly predictive of success, or is it common to both winners and losers?"

Example: "Successful insurtechs raised large Series A rounds." But if you checked the cemetery, you'd find many failed insurtechs that also raised large Series A rounds. The large round wasn't what caused success -- it was necessary but not sufficient.

### Insurance-Specific Applications

- **Agent success stories**: The star agent writing $2M with the carrier is visible and celebrated. The 50 agents who were appointed and wrote nothing are invisible. If you only study the star, you'll misunderstand what drives agent success. Study the zeros too.

- **Carrier technology spinoffs**: When evaluating a new venture, the reference cases will naturally be carriers that successfully launched tech businesses (Verisk spinning out of ISO, for example). But how many carriers attempted tech spinoffs and failed quietly? The failures aren't in conference presentations. Actively seek them out.

- **M&A track records**: Investment bankers will present case studies of successful insurance M&A deals. They will not present the deals that destroyed value. For every deal study presented, ask: "For every deal like this that worked, how many similar deals failed? What was different?"

- **Strategy retrospectives**: "We expanded to a new state and it's growing." What about the states where expansion didn't work? (Direct-to-consumer, for example.) Learning from the failures is more valuable than celebrating the successes, because the failures reveal what actually matters.

### The Antidotes

1. **Always ask about the denominator.** When someone cites a success rate or shows you winners, ask: "How many total attempts were there? What happened to the ones that didn't work?"

2. **Study failures deliberately.** For any major decision, research examples of similar initiatives that failed. What went wrong? Was it predictable? Are we at risk of the same failure mode?

3. **Base rates over anecdotes.** (Connects to Base Rate Neglect, judgment_debiasing/base_rate_neglect.md.) One successful carrier tech spinoff is an anecdote. The success rate of carrier tech spinoffs is a base rate. Decisions should be anchored to base rates, not anecdotes.

4. **Track your own failures.** The regressions system in the KB is explicitly designed to combat survivorship bias internally -- it ensures failures get documented and studied, not just forgotten.

### Common Mistakes

1. **"But our case is different."** Maybe it is. But that's exactly what every entry in the cemetery said. The burden of proof is on you to show why your case is genuinely different, not just to assert it.
2. **Only benchmarking against successful companies.** When building a new venture's plan, reference both successful tech spinoffs AND failed ones. The failures are harder to find (they don't write blog posts) but more instructive.
3. **Dismissing base rates because you found a compelling success story.** A vivid example of success is emotionally powerful but statistically weak. One data point tells you almost nothing about probability.
4. **Not accounting for survivorship bias in your own data.** The carrier's agent data only includes currently active agents. Agents who churned are absent. If you only study active agents to understand what drives agent success, you're committing survivorship bias.

### Related Models
- Base Rate Neglect (judgment_debiasing/base_rate_neglect.md): survivorship bias is one of the main causes of base rate neglect -- you can't compute the base rate if you're only looking at survivors
- Availability Heuristic (judgment_debiasing/availability_heuristic.md): survivors are "available" (visible, memorable); failures are not
- Narrative Bias (judgment_debiasing/narrative_bias.md): we construct narratives from survivor data that feel explanatory but are incomplete
