---
skill_type: review
objectives: [your_objective]
topics: [bias, decision_making, review, insurance]
related_skills: [judgment_debiasing, probabilistic_thinking]
---

# Deep Dive: Base Rate Neglect

*Parent reference: `engine/skills/judgment_debiasing.md` #4*

### Origin & Key Thinkers

Kahneman and Tversky demonstrated base rate neglect through the "lawyer-engineer" experiment (1973). Participants were told a group was 70% engineers and 30% lawyers. They were given personality descriptions and asked to estimate whether each person was a lawyer or engineer. When descriptions were stereotypically "lawyer-like," participants said "lawyer" regardless of the 70/30 base rate. They ignored the most statistically relevant information (the base rate) in favor of a vivid but less reliable signal (the personality description).

Kahneman calls this "the most significant departure from Bayes' rule" in human judgment. Base rates are the single most predictive piece of information for most forecasts, yet humans systematically underweight them in favor of case-specific information.

Philip Tetlock's research on forecasting ("Superforecasting," 2015) found that the best forecasters ("superforecasters") start with base rates and adjust from there. Average forecasters start with their intuition about the specific case and ignore base rates entirely. This single difference explains a large portion of the accuracy gap.

### How It Works

**Base rate**: The general probability of an outcome in a reference class. Before knowing anything specific about your case, what's the historical success rate for similar cases?

**The procedure for using base rates:**

1. **Identify the reference class.** What category does this decision belong to? M&A deal? New product launch? New state entry? Tech spinoff?

2. **Find the base rate.** What percentage of similar cases succeeded? For M&A: ~50-70% of acquisitions fail to create value (depending on the study). For startups: ~90% fail. For new product launches: ~70-80% fail.

3. **Start there.** Before considering any case-specific information, your prior probability should be anchored to the base rate.

4. **Adjust for case-specific factors.** Now layer in what makes your case different. If the M&A base rate is 50% success, and you have strong integration capability, adjust upward. If you have no M&A experience, adjust downward.

5. **Don't adjust too far.** The most common error is over-adjusting. Your case-specific factors should move the probability modestly from the base rate, not replace it entirely.

**Example: new-venture base rate analysis**

What is the new venture? A carrier spinning off an internal technology capability as a B2B product for other carriers.

Reference class options:
- "Insurance technology startups" -- base rate of success: ~10-15%
- "Corporate technology spinoffs" -- base rate: ~25-30%
- "B2B SaaS companies" -- base rate of reaching $10M ARR: ~5-10%

Case-specific adjustments:
- (+) We have a working product in production (reduces technical risk)
- (+) We have insider knowledge of the buyer (reduces product-market fit risk)
- (+) We have the CEO's network and credibility (reduces sales risk)
- (-) We have no dedicated sales team for the venture yet (increases go-to-market risk)
- (-) Carriers are slow to adopt new vendors (increases timeline risk)

Starting from ~25% base rate (corporate tech spinoff), adjust modestly upward for the positives and modestly downward for the negatives. Landing somewhere around 30-40% confidence of meaningful success. This is a very different number than the "of course this will work" confidence that enthusiasm generates.

### Why Humans Neglect Base Rates

1. **The inside view vs. outside view.** Kahneman's terminology. The "inside view" looks at the specific case: our team, our product, our market. It's detailed and feels informed. The "outside view" looks at the reference class: how often do projects like this succeed? It feels generic and impersonal. Humans strongly prefer the inside view because it feels more relevant, even though the outside view is statistically more predictive.

2. **Narrative displacement.** A compelling story about why your case is different displaces statistical thinking. "We're different because..." is the most dangerous phrase in strategy.

3. **Optimism bias.** Humans are systematically optimistic about their own projects. Combined with base rate neglect, this creates a double whammy: you ignore the base rate AND you overestimate your case-specific advantages.

### Common Mistakes

1. **Choosing a flattering reference class.** If the venture's base rate looks bad using "tech spinoffs," the temptation is to redefine the reference class to something more favorable ("AI companies" or "insurtech with product-market fit"). Be honest about which reference class is most analogous.
2. **Over-adjusting from the base rate.** "Yes, 50% of acquisitions destroy value, but our case is completely different." Everyone says this. The base rate exists because everyone thinks they're different.
3. **Using base rates as arguments against action.** A 30% success rate doesn't mean don't try. It means plan for the 70% failure scenario, allocate resources accordingly, and set realistic expectations.
4. **Not tracking your own base rates.** Lakeside Mutual has its own history: state entry ramp times, agent appointment-to-production rates, technology project timelines. These internal base rates are more relevant than industry averages. Build and maintain them.

### Related Models
- Probabilistic Thinking (strategic_thinking/probabilistic_thinking.md): base rates are the foundation of good probabilistic reasoning
- Survivorship Bias (judgment_debiasing/survivorship_bias.md): you can't compute base rates accurately if your data only includes survivors
- Overconfidence (judgment_debiasing/overconfidence.md): neglecting base rates feeds overconfidence in specific predictions
