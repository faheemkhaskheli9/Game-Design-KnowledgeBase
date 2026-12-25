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
last_verified: 2026-12-25
review_days: 90
sources:
  - https://pegi.info/news/pegi-expands-age-rating-criteria-interactive-risk-categories
  - https://pegi.info/news/pegi-updates-age-ratings-existing-games-paid-random-items
  - https://commission.europa.eu/document/download/8af13e88-6540-436c-b137-9853e7fe866a_en?filename=Key+principles+on+in-game+virtual+currencies.pdf
  - https://commission.europa.eu/document/download/0575d59f-554f-4a9e-b54b-e6b717175809_en?filename=Proposal+for+a+Digital+Fairness+Act_0.pdf
  - https://digital-strategy.ec.europa.eu/en/faqs/kids-act-explained
  - https://www.gamingcommission.be/sites/default/files/2024-12/Workshop%2020240130%20-%20Report%20(EN).pdf
  - https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15211.htm
  - https://ftc.gov/business-guidance/blog/2025/01/level-tips-businesses-ftcs-settlement-genshin-impact-developer-hoyoverse
  - https://www.classification.gov.au/about-us/media-and-news/news/new-classifications-for-gambling-content-video-games
  - https://www.raadvanstate.nl/actueel/nieuws/@130206/dwangsom-onterecht-opgelegd-loot-boxes/
  - https://support.google.com/googleplay/android-developer/answer/16954621
  - https://www.esrb.org/ratings-guide/in-game-purchases
  - https://store.epicgames.com/distribution/revenue-programs/revenue-share
  - https://www.apple.com/uk/newsroom/2026/08/apple-announces-changes-for-apps-in-the-european-union/
  - https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule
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
| PEGI (Europe) | In force for games submitted from June 2026. Since October 2026 PEGI is also re-rating some existing digital-only games | Paid random items: PEGI 16, or 18 for social casino games; existing games rated 3, 7 or 12 that have them move to 16. Time- or quantity-limited offers: PEGI 12, or 7 if spending is off by default. Daily quests and streaks: PEGI 7, or 12 if players lose something by not returning. NFT trading, or chat with no block, mute or moderation: PEGI 18 |
| ESRB (North America) | In March 2026 the ESRB said it would not follow PEGI's change | Paid random items do not raise the age category by themselves; they add the notice "In-Game Purchases (Includes Random Items)". One game can carry very different ratings on two continents |
| EU consumer authorities | Key principles, March 2025; not binding, but they show how existing law is read. In 2026 the authorities opened coordinated action against nine game companies | Show the real-money price; do not hide cost behind several currencies; do not force buying unwanted currency; respect withdrawal rights; protect children |
| EU Digital Fairness Act | **Proposal only**, COM(2026) 1100, 11 November 2026 | For minors: no paid random items (Art. 15), no pay-to-win or pay-to-progress (Art. 16), paid currency off by default (Art. 14). For everyone: odds shown and a way to switch paid random items off. Adults can switch off addictive features (Art. 17). May change in Parliament and Council |
| EU KIDS Act | **Proposal only**, COM(2026) 681, 17 September 2026 | Would keep minors away from loot boxes and similar items, and add age recommendations and parental controls for online games. May change |
| Belgium | Regulator position since 2018; enforcement has proved difficult | Paid loot boxes are treated as gambling. A January 2024 regulator workshop did not favour a general ban, so check the current position before release |
| Netherlands | Council of State, 9 March 2022 | The penalty against EA over FIFA packs was overturned: the packs were part of a wider game of skill |
| Brazil | Law 15.211/2025, Art. 20, in force since 17 March 2026 | Loot boxes prohibited in games aimed at, or likely to be used by, minors. Decree 12.880/2026 requires age checks, unless loot boxes are absent or restricted by default. Law-firm readings expect formal enforcement by the data authority from January 2027 |
| Australia | Since 22 September 2024 | Paid chance-based purchases: at least M. Simulated gambling: R 18+ |
| United States | FTC settlement with the Genshin Impact publisher, January 2025 ($20 million) | One company's order, but a clear signal: disclose odds and exchange rates; no loot box sales to under-16s without parental consent; if loot boxes sell for virtual currency, also offer a direct real-money price |

**Store fees and payment rules, December 2026** (the most volatile part of this page: read the store's current terms before
building them into a revenue plan)

| Store | Standard terms | Watch |
|---|---|---|
| Steam | 30% to $10 million of a game's revenue, 25% from there to $50 million, 20% above; in place since October 2018 | Counted per game, so most games only ever see 30% |
| Epic Games Store | 0% on the first $1 million a product earns each year, then 12%. Six months of exclusivity can be traded for 0% | The yearly allowance resets on 1 January |
| Google Play | Since 30 June 2026 in the US, EEA and UK: 10% on the first $1 million and on subscriptions, about 20% on new installs, plus 5% if Play billing is used | Australia followed on 30 September 2026; Korea and Japan are due by 31 December 2026 and the rest by 30 September 2027 |
| Apple, EU | From 1 October 2026 a 5% Core Technology Commission on sales outside the App Store replaces the per-install fee. Press reports put App Store sales with Apple's own payment at 26%, or 15% for small businesses | The rates depend on which terms you signed |
| Apple, US | Links to outside payment are allowed and carry no commission for now | The Supreme Court hears Apple v. Epic on 11 January 2027; a commission may return |

**Children's data (United States).** The amended COPPA rule has applied in full since 22 April 2026. If a game is aimed at under-13s,
sharing a child's data with third parties, for example for targeted ads, needs its own parental consent, separate from
consent to play. That affects the ad model as much as the shop; see
[[children-and-player-wellbeing]].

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
- Copying a competitor's shop: an older game may not have been re-rated yet, and yours will be rated under the new rules.
- A pity system that makes the real odds differ from the displayed odds; publish the effective rate ([[reward-schedules-and-loot]]).
- Treating revenue per user as success without watching refunds, reviews and how concentrated spending is.

## Related
- [[reward-schedules-and-loot]] - why variable rewards are strong, and the ethics of selling them.
- [[game-economy-sources-and-sinks]] - keeping earned and bought currency apart.
- [[retention-and-session-design]] - passes, streaks and daily goals without pressure.
- [[game-balance]] - checking whether a paid item is a paid advantage.
- [[launch-and-store-page]] - launch price, discounts and refunds.
- [[design-review-checklist]] - the ethics questions to run before building.
- [[children-and-player-wellbeing]] - designing for young players and avoiding dark patterns.
- [[live-service-and-seasons]] - whether ongoing spending can pay for ongoing updates.
- [[pricing-and-regional-prices]] - what a paid game should cost.

## References
- PEGI, "PEGI expands age rating criteria with interactive risk categories" and "PEGI Updates Age Ratings of Existing Games with Paid Random Items" (2026).
- EU consumer authorities, Key principles on in-game virtual currencies (March 2025), and the later action against game companies: https://ec.europa.eu/commission/presscorner/detail/en/ip_26_2018
- European Commission, proposal for a Digital Fairness Act, COM(2026) 1100 final, and "The KIDS Act explained".
- Belgian Gaming Commission, loot box workshop report (January 2024).
- Brazil, Law 15.211/2025 and Decree 12.880/2026 (in Portuguese): https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12880.htm
- US FTC business guidance on the Genshin Impact settlement (2025).
- Australian Classification, gambling-like content in games (2024).
- Raad van State, case 202005769/1, 9 March 2022 (in Dutch).
- Google Play Console Help, service fee changes (2026).
- US Supreme Court, Apple Inc. v. Epic Games, Inc., No. 25-1311, January 2027 calendar: https://www.supremecourt.gov/oral_arguments/argument_calendars/MonthlyArgumentCalJanuary2027.pdf
- ESRB on PEGI's change: https://wccftech.com/the-esrb-wont-follow-pegi-in-new-ratings-rules-over-loot-boxes-it-could-be-confusing/
- Steam revenue tiers: https://techcrunch.com/?p=1753729 . Google Play schedule: https://android-developers.googleblog.com/2026/03/a-new-era-for-choice-and-openness.html
- Apple in the EU and US: https://thenextweb.com/news/apple-eu-app-store-fees-dma-core-technology-commission and https://thenextweb.com/news/supreme-court-apple-epic-contempt-app-store-commission
- Brazil enforcement timing: https://www.mayerbrown.com/en/insights/publications/2026/04/enforcement-of-brazils-eca-digital-introduces-new-obligations-for-companies
- COPPA deadline: https://www.hunton.com/privacy-and-cybersecurity-law-blog/coppa-rule-amendment-compliance-deadline-approaches
- Not rechecked on 25 December 2026: the KIDS Act, Belgium, Netherlands and Australia rows, last checked 24 December.
- How this was checked: official pages read through search extracts, not opened in full.
