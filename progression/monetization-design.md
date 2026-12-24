---
title: Monetization design and current rules
category: progression
tags: [monetization, free-to-play, gacha, legal, europe, battle-pass, loot-boxes, premium-currency, pay-to-win, regulation, pegi, dark-patterns, dlc]
use_cases:
  - "choose a business model: premium, DLC, free-to-play, battle pass or ads"
  - "sell loot boxes, passes or premium currency without breaking rules or trust"
  - "check what age rating or law a monetization feature triggers"
  - "players call the game pay to win"
status: draft
last_verified: 2026-12-24
review_days: 90
sources:
  - https://www.reedsmith.com/articles/pegi-launches-interactive-risk-categories-overhauls-age-ratings-for-loot-boxes-in-game-spending-and-communication-features/
  - https://commission.europa.eu/document/download/0575d59f-554f-4a9e-b54b-e6b717175809_en?filename=Proposal+for+a+Digital+Fairness+Act_0.pdf
  - https://www.reedsmith.com/articles/qas-on-the-eu-consumer-protection-authorities-joint-guidance-paper/
  - https://www.mayerbrown.com/en/insights/publications/2026/04/enforcement-of-brazils-eca-digital-introduces-new-obligations-for-companies
  - https://ftc.gov/business-guidance/blog/2025/01/level-tips-businesses-ftcs-settlement-genshin-impact-developer-hoyoverse
  - https://www.classification.gov.au/about-us/media-and-news/news/new-classifications-for-gambling-content-video-games
  - https://www.raadvanstate.nl/actueel/nieuws/@130206/dwangsom-onterecht-opgelegd-loot-boxes/
---

# Monetization design and current rules

## Summary
Monetization is a design system: what you sell shapes the loop, the economy and how much players trust you. This topic
covers choosing a model, deciding what money may buy, and the rules on paid randomness, premium currency and return
pressure as of December 2026. The rules move fast and this is design guidance, not legal advice: re-check the table before release.

## Key concepts
- **Model follows loop.** A finite authored game suits a price plus expansions. A game people replay for months can carry
  cosmetics or a pass. A free game needs a reason to spend that does not damage the reason to play.
- **What money may buy**, from safest to riskiest: new content, cosmetics, convenience, time skips, power, random power.
- **Pay-to-win** is judged by players, not by you: if a paid advantage decides matches or cannot reasonably be earned, it counts.
- **Paid random items**: any purchase, direct or through a bought currency, whose content is unknown. Card packs, gacha and
  spins are treated the same as loot boxes.
- **Price legibility**: a player should know the real-money cost of what they are about to buy without doing arithmetic.
- **Return pressure**: daily quests, streaks and expiring rewards are now assessed by regulators along with spending.

## When to use / scenarios
- Before the economy is built: the currency structure is hard to change later.
- Adding a shop, pass, bundle, ad placement or random item to an existing game.
- Targeting several countries, or any audience that includes children.
- Not for tuning earned currency; use [[game-economy-sources-and-sinks]].

## How it works / example
**Pick a model**

| Model | Fits | Main risk |
|---|---|---|
| Premium, one price | Authored, finite, single-player | Discovery; one chance to earn |
| Premium plus expansions | Strong systems or world players want more of | Base game seen as cut up |
| Free with direct-sale cosmetics | Social games where looks are seen by others | Needs a large, returning audience |
| Battle pass | Regular content cadence | Turns play into a chore; expiry pressure |
| Rewarded ads | Short-session mobile | Breaks pacing if tied to failure |
| Paid random items | (Avoid as a default) | Law, age rating, trust, harm to vulnerable players |

**Rules snapshot, December 2026**

| Where | Status | What it means for design |
|---|---|---|
| PEGI (Europe) | In force for games submitted from June 2026; already rated games are generally not re-rated | Paid random items: PEGI 16 by default. Time- or quantity-limited offers: at least PEGI 12. NFT or blockchain trading: PEGI 18. Daily quests, streaks and unrestricted chat are also assessed |
| EU consumer authorities | Key principles, March 2025; not binding, but they show how existing law is read | Show the real-money price; do not hide cost behind several currencies; do not force buying unwanted currency; respect withdrawal rights; protect children |
| EU Digital Fairness Act | **Proposal only**, COM(2026) 1100, 11 November 2026 | Would ban paid loot boxes and pay-to-win for minors, turn paid currency off by default for them, require odds for adults, and let adults switch off compulsive-use features such as streaks. May change in Parliament and Council |
| Belgium | Regulator position since 2018 | Paid loot boxes are treated as gambling; many publishers remove them there |
| Netherlands | Council of State, 9 March 2022 | The penalty against EA over FIFA packs was overturned: the packs were part of a wider game of skill |
| Brazil | Law 15.211/2025, in force since 17 March 2026 | Loot boxes prohibited in games aimed at, or likely to be used by, minors; age checks or a version without them |
| Australia | Since 22 September 2024 | Paid chance-based purchases: at least M. Simulated gambling: R 18+ |
| United States | FTC settlement with the Genshin Impact publisher, January 2025 ($20 million) | One company's order, but a clear signal: disclose odds and real cost; no loot box sales to under-16s without parental consent |

**App stores.** Commission and external-payment rules are changing too. Google announced lower Play fees with a staggered
regional rollout from June 2026, and the US Supreme Court is due to hear Apple v. Epic, on external-link fees, in January
2027. Read the current store terms before building a web shop into the revenue plan.

**Redesign example.** A free action game plans a gem currency sold in packs of 500, a 450-gem weapon crate and a pass whose
rewards vanish after 30 days.
1. Crate becomes a direct purchase of a chosen skin. No paid randomness, no power for sale.
2. The price tag shows money beside gems, and packs match item prices so nothing is stranded.
3. The pass stays available after the season and can be finished later.
4. Spending is off by default on child accounts, with a cap players can set themselves.

The game loses some peak spending pressure, keeps a lower age rating within reach, and has little to rework if the EU proposal passes.

## Trade-offs
- **Direct sale vs random**: random items can earn more per item from few players, at the cost of rating, legal exposure and goodwill.
- **Cosmetic vs power**: cosmetics protect balance but need visibility; power sells in any game and corrodes competitive ones.
- **One global build vs regional variants**: one build designed for the strictest market is simpler; variants keep revenue but need testing and age checks.
- **Expiring vs permanent rewards**: expiry raises short-term activity; permanence builds trust and avoids return-pressure rules.

## Gotchas
- Selling the cure for friction you added on purpose. Players notice, and it poisons the base game.
- Assuming "no real-money loot boxes" when players buy gems and gems buy crates. That counts as paid.
- Copying a competitor's shop: older games may keep a rating a new submission would not get.
- A pity system that makes the real odds differ from the displayed odds; publish the effective rate ([[reward-schedules-and-loot]]).
- Treating revenue per user as success without watching refunds, reviews and how concentrated spending is.

## Related
- [[reward-schedules-and-loot]] - why variable rewards are strong, and the ethics of selling them.
- [[game-economy-sources-and-sinks]] - keeping earned and bought currency apart.
- [[retention-and-session-design]] - passes, streaks and daily goals without pressure.
- [[game-balance]] - checking whether a paid item is a paid advantage.
- [[design-review-checklist]] - the ethics questions to run before building.

## References
- Reed Smith on the PEGI interactive risk categories (2026) and on the EU in-game currency principles (2025).
- European Commission, proposal for a Digital Fairness Act, COM(2026) 1100 final.
- Mayer Brown on enforcement of Brazil's ECA Digital (2026).
- US FTC business guidance on the Genshin Impact settlement (2025).
- Australian Classification, gambling-like content in games (2024).
- Raad van State, case 202005769/1, 9 March 2022 (in Dutch).
- Android Developers Blog, "A new era for choice and openness" (March 2026): https://android-developers.googleblog.com/2026/03/a-new-era-for-choice-and-openness.html
- US Supreme Court docket 25-1311, Apple Inc. v. Epic Games, Inc.
