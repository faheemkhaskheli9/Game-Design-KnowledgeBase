---
title: Management and simulation games
category: mechanics
tags: [management, tycoon, simulation, city-builder, colony-sim, systems, automation, bottleneck]
use_cases:
  - "my city builder has nothing left to do once it is stable"
  - "how much detail should a simulation have?"
  - "players do not understand why their business is failing"
status: draft
last_verified: 2026-12-25
sources:
  - https://gamedeveloper.com/design/what-developers-need-to-know-about-making-a-management-simulator
  - https://www.gamedeveloper.com/design/what-should-we-do-with-mediocre-gameplay-depth-in-management-games-
  - https://gamedeveloper.com/design/the-simulation-dream
  - https://gamedeveloper.com/design/constraining-the-space-of-possibility
---

# Management and simulation games

## Summary
Management games are about understanding a system and improving it. The pleasure is seeing a cause, changing it, and watching the result.
This topic covers how much to simulate, how to make causes visible, and how growth can keep creating new problems. It covers tycoon,
city, colony and factory games.

## Key concepts
- **Simulate what the player can notice.** Detail that produces no visible, interesting situation is cost without benefit. One Game Developer article advises dropping parameters that lead to none.
- **The player's model is the real game.** "The simulation dream" is the hope that a deep enough simulation will create stories by itself. Stories appear only when the player understands enough to tell them.
- **Bottlenecks are the content.** One limit is always the tightest. Solving it reveals the next.
- **Growth should cost something new.** Waste, traffic, noise or morale: success creates the next problem.
- **Delays make it hard.** Effects that arrive later than their causes lead players to over-correct.

## When to use / scenarios
- Players reach a stable state and stop.
- Failure arrives as a surprise, long after the mistake.
- Statistics screens are full and nobody reads them.
- When NOT to use it: if every situation has one right answer, you have a puzzle. Design it as one ([[puzzle-design]]).

## How it works / example
**A chain and its bottleneck.** Output is limited by the slowest step; growth moves the limit.

```python
def output(chain):
    step = min(chain, key=chain.get)
    return chain[step], step

bakery = {"flour": 30, "ovens": 18, "staff": 24, "customers": 40}
history = []
for upgrade in ("ovens", "staff", "flour"):
    rate, limit = output(bakery)
    history.append(limit)
    print(f"{rate} loaves per hour, limited by {limit}")
    bakery[upgrade] = round(bakery[upgrade] * 1.8)
print(output(bakery))
assert history == ["ovens", "staff", "flour"]
```

A good session is a string of these moves, where the player finds the limit without being told and each fix has a side effect.

**Make causes readable**
1. **On the object**: an icon or animation that says what is missing.
2. **On the map**: an overlay for one question at a time, such as "who cannot reach a shop?"
3. **In a log**: "Bakery closed: no flour since Tuesday".
4. **In charts**: only for people who already know what they are looking for.

**Does this parameter stay?** Keep it if the player can see it, can influence it by at least two routes, and it creates a situation someone
would describe to a friend. If only one is true, fold it into another value.

**Pressure without enemies**: seasons, loans with due dates, scenario goals, neighbours who want something, rising expectations.

## Trade-offs
- **Realism vs clarity**: real systems have dozens of causes; a player needs three that they can act on.
- **Sandbox vs scenario**: sandbox gives ownership; scenarios give goals and endings. Offering both reuses the same systems.
- **Automation**: moves players from doing to designing. Hand it over just as the manual version becomes dull.
- **Individuals vs statistics**: named people create attachment and cost performance and interface space.

## Gotchas
- Hidden modifiers that explain everything and appear nowhere.
- A death spiral where falling income raises costs, with no way to stop it.
- Optimal layouts that players copy from the web, because space and terrain do not matter. See [[settlement-expansion-and-terrain]].
- Tutorials that explain every panel. Teach the first bottleneck and stop.
- Events that only take things away at random.

## Related
- [[feedback-loops-and-snowballing]] - growth loops and spirals.
- [[game-economy-sources-and-sinks]] - flows, stocks and money.
- [[settlement-expansion-and-terrain]] - growth on real maps.
- [[systemic-design]] - systems that surprise in action games.
- [[hud-and-menu-ux]] - overlays, alerts and dense screens.
- [[cozy-and-life-sim-games]] - farms, shops and villages without pressure.

## References
- "What developers need to know about making a management simulator" (Game Developer): https://gamedeveloper.com/design/what-developers-need-to-know-about-making-a-management-simulator
- "What should we do with mediocre gameplay depth in management games?" (Game Developer): https://www.gamedeveloper.com/design/what-should-we-do-with-mediocre-gameplay-depth-in-management-games-
- "The simulation dream" (Game Developer): https://gamedeveloper.com/design/the-simulation-dream
- "Constraining the space of possibility" (Game Developer): https://gamedeveloper.com/design/constraining-the-space-of-possibility
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
