---
title: Survival game design
category: mechanics
tags: [survival, hunger, meters, crafting, exploration, subnautica, the-long-dark, scarcity]
use_cases:
  - "hunger and thirst meters feel like chores"
  - "survival game has no mid-game"
  - "how do I make scarcity interesting?"
status: draft
last_verified: 2026-12-25
sources:
  - https://www.pcgamer.com/uk/how-survival-games-get-hunger-and-thirst-wrong-and-how-to-fix-it
  - https://pcgamer.com/the-significance-of-subnauticas-cascading-failures
  - https://www.gamedeveloper.com/design/video-inside-the-design-of-i-subnautica-i-
  - https://kotaku.com/inside-the-long-dark-1840052958
  - https://gamedeveloper.com/design/long-dark-survival-game-hud-ui
---

# Survival game design

## Summary
Survival games create tension from needs: the player must leave safety to stay alive, and each trip is a small gamble. The usual
problem is meters that nag without creating decisions, and a game that ends in spirit once food is solved. This topic covers
needs that shape plans, chains of trouble, and what to offer after the first shelter.

## Key concepts
- **A need is a reason to move.** Hunger is worth having only if it changes where you go, what you carry or when you turn back.
- **Trouble should cascade.** The most memorable moments are chains: a small mistake uses the resource that would have fixed the next one. PC Gamer's piece on *Subnautica* singles out these cascading failures.
- **Safety must exist.** Fear of the outside needs a warm inside to compare it with.
- **Knowledge is the strongest upgrade.** Learning where, when and what is safe outlasts any tool.
- **The world can be the enemy.** *The Long Dark* builds a whole game on cold, distance and weather.

## When to use / scenarios
- Testers describe eating as an interruption.
- Players hoard everything and never feel threatened after the second hour.
- The first night is excellent, and day ten is empty.
- When NOT to use it: do not add meters to an adventure to make it longer. If removing the meter changes no plan, remove it.

## How it works / example
**Turn a chore into a decision**

| Chore version | Decision version |
|---|---|
| Bar empties every few minutes; eat anything | Slow need; food differs in weight, spoilage and smell that attracts animals |
| Starving takes health at a steady rate | Hunger reduces carrying and warmth, so trips change before death threatens |
| Water is everywhere, click ten times | Water is safe only near camp; carrying it costs room for loot |
| Sleep skips time | Sleep trades food and fuel for recovery and daylight |

**A trip as the unit of design.** Before: what do I carry, and what do I leave space for? During: go further, or go home? After: what did the
trip change? If the middle question has an obvious answer, tune distance, weight and weather until it does not.

**Mid-game plan**: write the player's worry for each stage, and make sure that it is a new one.

| Stage | Worry | New ability | New danger |
|---|---|---|---|
| First day | Shelter before dark | Fire | Cold |
| First week | Steady food | Traps, storage | Spoilage, predators |
| Settled | Reaching the far region | Vehicle or route markers | Being far from help |
| Late | A goal beyond living | Large project | A deadline or a rival |

*Subnautica* gives depth this role: each new layer is a place to want, to fear and to prepare for.

## Trade-offs
- **Harsh vs forgiving**: harsh rules produce stories and lose players. Separate settings for needs, enemies and loss serve both.
- **Permanent death vs keeping the base**: permadeath raises every decision and ends many playthroughs.
- **Minimal HUD vs information**: showing needs in the world is immersive; hiding numbers that decide life and death is not fair.
- **Solo vs group**: groups divide the work, so solo tuning becomes trivial in a team.

## Gotchas
- Several meters which all say "eat something".
- Starting with ten minutes of picking up sticks. Offer one early risk.
- Death from a cause that the player could not have learned about yet.
- Base building with no function, after which nothing threatens the base.
- Recipes found only in an outside wiki, when the discovery was the point.

## Related
- [[crafting-and-inventory]] - recipes, weight and storage.
- [[game-economy-sources-and-sinks]] - scarcity over time.
- [[open-world-and-exploration]] - making the trip itself worthwhile.
- [[horror-design]] - being hunted with few resources.
- [[progression-systems]] - goals after the basics are solved.

## References
- "How survival games get hunger and thirst wrong, and how to fix it" (PC Gamer): https://www.pcgamer.com/uk/how-survival-games-get-hunger-and-thirst-wrong-and-how-to-fix-it
- "The significance of Subnautica's cascading failures" (PC Gamer): https://pcgamer.com/the-significance-of-subnauticas-cascading-failures
- "Inside the design of Subnautica" (Game Developer): https://www.gamedeveloper.com/design/video-inside-the-design-of-i-subnautica-i-
- "Inside The Long Dark" (Kotaku): https://kotaku.com/inside-the-long-dark-1840052958
- The Long Dark: survival game HUD and UI (Game Developer): https://gamedeveloper.com/design/long-dark-survival-game-hud-ui
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
