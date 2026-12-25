---
title: Children, wellbeing and dark patterns
category: experience
tags: [children, wellbeing, dark-patterns, ethics, coppa, ritec, consent, age-appropriate, fairness]
use_cases:
  - "designing a game that children will play"
  - "is this feature a dark pattern?"
  - "what does COPPA require from my game?"
status: draft
last_verified: 2026-12-25
review_days: 90
sources:
  - https://www.unicef.org/childrightsandbusiness/workstreams/responsible-technology/online-gaming/ritec-design-toolbox
  - https://www.unicef.org/innocenti/press-releases/unicef-unveils-design-toolkit-digital-creators
  - https://research.chalmers.se/en/publication/177148
  - https://eprints.whiterose.ac.uk/156460/1/DiGRA_2020_paper_189.pdf
  - https://arxiv.org/pdf/2412.05039
  - https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule
  - https://www.hunton.com/privacy-and-cybersecurity-law-blog/coppa-rule-amendment-compliance-deadline-approaches
---

# Children, wellbeing and dark patterns

## Summary
Games can support people, and they can also work against them. This topic gives a practical test for manipulative design, a positive framework for children's wellbeing
from UNICEF, and the basics of the US children's privacy rule. Use it before adding timers, streaks, shops or data collection, and whenever children may play.
It is not legal advice.

## Key concepts
- **Dark pattern.** Zagal, Björk and Lewis (2013) describe patterns that work against players' interests and without their consent, in three groups: temporal, monetary and social capital. A later study of mobile games adds psychological ones.
- **The label is debated.** Deterding and colleagues argue that the idea needs better evidence and definitions. Use it to raise questions, not as a verdict.
- **Wellbeing can be designed for.** UNICEF's RITEC framework names eight areas: autonomy, competence, emotions, relationships, creativity, identities, safety and security, and diversity, equity and inclusion.
- **Children are a different audience.** They understand persuasion, money, odds and permanence later than adults.
- **Actual audience beats intended audience.** Cartoon art, popular characters and friends bring children to games "for adults".

## When to use / scenarios
- A feature relies on fear of missing out, guilt towards friends, or confusion about price.
- The game appeals to under-13s, or data shows they are there.
- Players say they play because they must.
- When NOT to use it: challenge, scarcity and waiting are not wrong in themselves. Ask who benefits and whether the player would agree if it were explained.

## How it works / example
**Six questions for a feature review**
1. **Explain it**: could we describe the purpose honestly in the patch notes?
2. **Regret**: do players wish afterwards that they had not spent the time or money?
3. **Exit**: is leaving, declining or cancelling as easy as joining?
4. **Clarity**: is the real price, the chance and the deadline visible before the choice?
5. **Pressure**: does it use other people as the lever?
6. **The vulnerable case**: what happens to a child, or a person who cannot stop?

| Pattern | Kinder version |
|---|---|
| Daily streak that resets to zero | Weekly goal with any three days |
| Energy timer with paid refill | Natural chapter end, or rest bonus |
| Several currencies hiding the price | Price in real money next to the item |
| "Your friends need you!" message | Friends choose to send an invitation |
| Countdown offer to newcomers | Offer that remains |

**The RITEC areas as a workshop.** Pick one feature and one or two areas, and ask how the feature supports or harms them. UNICEF built the framework with research that included
787 children in 18 countries, mostly aged 8 to 12. It says that the toolbox is not a checklist to complete, and that safety is not optional.

**COPPA, in outline** (United States, children under 13; read 25 December 2026 through search extracts)
- Verifiable parental consent before collecting personal information, and a clear notice.
- The amended rule asks for separate consent before disclosing children's data to third parties, unless the disclosure is integral to the service. This touches ad networks and analytics.
- The date for complying with most amendments was 22 April 2026.
- Collect less: data you never had needs no consent, storage or deletion.

Other countries have their own ages and rules; see [[monetization-design]] and [[player-toxicity-and-safety]].

## Trade-offs
- **Engagement metrics vs wellbeing**: time played can rise while satisfaction falls. Track both, for example with a short survey.
- **Protection vs autonomy**: heavy locks push children to lie about their age. Offer good defaults and parental tools that families understand.
- **Age checks**: stronger checks protect and collect more data.
- **Short-term income**: some gentler designs earn less at first. Decide in the open, with the numbers.

## Gotchas
- "We are not for children" in the terms while the store page says otherwise.
- An age gate that invites a second try with another birth year.
- Copying a harmful pattern because a successful game has it.
- Loot boxes and shops shown to minors without checking local law and age ratings.
- Parental controls that no parent can find.

## Related
- [[monetization-design]] - spending rules, loot boxes and ratings.
- [[retention-and-session-design]] - returning without coercion.
- [[player-toxicity-and-safety]] - contact risks between players.
- [[player-motivation-and-player-types]] - needs behind healthy motivation.
- [[educational-and-serious-games]] - games made for learners.

## References
- UNICEF, RITEC Design Toolbox: https://www.unicef.org/childrightsandbusiness/workstreams/responsible-technology/online-gaming/ritec-design-toolbox
- UNICEF press release on the toolkit: https://www.unicef.org/innocenti/press-releases/unicef-unveils-design-toolkit-digital-creators
- Zagal, Bjork and Lewis, Dark Patterns in the Design of Games (FDG 2013): https://research.chalmers.se/en/publication/177148
- Deterding et al., critique of dark game patterns (DiGRA 2020): https://eprints.whiterose.ac.uk/156460/1/DiGRA_2020_paper_189.pdf
- Study of dark patterns in mobile games (arXiv 2412.05039): https://arxiv.org/pdf/2412.05039
- COPPA rule amendments (Federal Register, 22 April 2025): https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule
- COPPA compliance deadline (Hunton): https://www.hunton.com/privacy-and-cybersecurity-law-blog/coppa-rule-amendment-compliance-deadline-approaches
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
