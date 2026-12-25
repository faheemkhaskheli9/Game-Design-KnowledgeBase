---
title: Cooperative game design
category: experience
tags: [co-op, cooperation, teamwork, roles, communication, overcooked, it-takes-two, asymmetric]
use_cases:
  - "how do I make players really cooperate?"
  - "one player does everything in my co-op game"
  - "designing for a couple or family with different skill"
status: draft
last_verified: 2026-12-25
sources:
  - https://medium.com/super-jump/overcooked-how-design-creates-teamwork-ed55215261b2
  - https://gamedeveloper.com/design/tagalong-trap-part-2-creating-co-op-experiences
  - https://www.unrealengine.com/developer-interviews/it-takes-two-lovingly-marries-story-and-gameplay-together?lang=en-US
  - https://odr.chalmers.se/bitstreams/93a94a8e-f8ee-4827-a2e5-d960aee3a0cf/download
  - https://oldmario.itch.io/game-design-coop
---

# Cooperative game design

## Summary
Two people in the same level are not yet cooperating. Cooperation appears when each has something the other needs and they must talk about it. This topic
covers interdependence, roles, communication, uneven skill and shared failure. Competitive play and social features are in
[[multiplayer-and-social-play]].

## Key concepts
- **Interdependence.** Remove one player: if the other can finish almost as well, it is parallel play. That can be pleasant, but do not expect teamwork from it.
- **Fixed or changing roles.** Fixed roles give identity; changing ones force talk. *Overcooked* splits its kitchens so that players keep swapping jobs.
- **Information gaps** make conversation: one sees the map, the other holds the wheel.
- **Avoid the tagalong.** A weaker second role is a polite form of watching.
- **Mechanics can carry the relationship.** *It Takes Two* gives each partner a different half of a tool, changing with each chapter, so that they need each other throughout.

## When to use / scenarios
- Co-op was added to a single-player game and one person leads.
- Friends of different skill want to play together.
- Players do not talk, even with voice available.
- When NOT to use it: strict interdependence with strangers and no way to communicate. Give strangers looser teamwork and good signals.

## How it works / example
**Four patterns from loose to tight**

| Pattern | Example of a task | Talk needed | Risk |
|---|---|---|---|
| Shared goal | Both collect wood | Little | Parallel play |
| Complementary | One holds the shield, one attacks | Some | Fixed boredom |
| Concurrent | Turn both keys together | Countdown | Repetitive |
| Dependent | One describes, one acts | Constant | One waits |

Mix them within a level. A thesis at Chalmers that tested mechanics with groups of three found asymmetric roles and simultaneous actions effective,
and advised caution with gates that separate the group.

**Three questions per room**
1. What does each player do in the first ten seconds?
2. When does one *need* to say something?
3. What does the faster player do while the slower one struggles?

**Uneven skill**
- Give roles with different demands: timing for one, planning for the other.
- Let help be an action (pull up, carry, revive), so that being behind creates play.
- Let assists be set per player, not per game.

**Shared failure.** Restart quickly and show what went wrong for the team, not who. A named culprit on the result screen is funny among
friends and poisonous among strangers. Let the group laugh at the disaster: physical, visible mistakes help.

## Trade-offs
- **Tight vs loose**: tight teamwork creates the best memories and needs a reliable partner.
- **Split screen vs shared screen vs online**: a shared screen keeps people together and limits levels; online needs signals for pointing.
- **Scaling to group size**: scaling health is simple and dull; scaling the number of tasks keeps everyone busy.
- **Drop-in play**: welcoming, but no puzzle may then require exactly two.

## Gotchas
- Making every puzzle "two buttons at once".
- One player's inventory holding the key that the other one needs after leaving.
- Revive loops that never let a lost fight end.
- Loot that players compete for in a game about helping.
- Testing with two designers who already know the answer and stay silent.

## Related
- [[multiplayer-and-social-play]] - social systems, competition and strangers.
- [[puzzle-design]] - puzzles shared between two heads.
- [[player-toxicity-and-safety]] - when team-mates do not behave.
- [[boss-design]] - giving each player a job in a big fight.
- [[playtesting-and-metrics]] - watching groups.

## References
- "Overcooked: how design creates teamwork" (Super Jump): https://medium.com/super-jump/overcooked-how-design-creates-teamwork-ed55215261b2
- "Tagalong trap, part 2: creating co-op experiences" (Game Developer): https://gamedeveloper.com/design/tagalong-trap-part-2-creating-co-op-experiences
- "It Takes Two lovingly marries story and gameplay" (Unreal Engine interview): https://www.unrealengine.com/developer-interviews/it-takes-two-lovingly-marries-story-and-gameplay-together?lang=en-US
- Chalmers thesis on three-player cooperative mechanics: https://odr.chalmers.se/bitstreams/93a94a8e-f8ee-4827-a2e5-d960aee3a0cf/download
- Static and dynamic roles in co-op: https://oldmario.itch.io/game-design-coop
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
