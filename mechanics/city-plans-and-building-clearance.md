---
title: City plans and building clearance
category: mechanics
tags: [settlement, city-builder, zoning, streets, clearance, npc-village, minecraft, gdmc]
use_cases:
  - NPC towns look random because each building takes the first free spot
  - doors and streets end up blocked by trees, hills or other builds
  - a zoning plan must guide AI builders without ever stopping them
status: draft
last_verified: 2026-12-25
sources:
  - https://arxiv.org/pdf/1803.09853
  - https://arxiv.org/pdf/2307.09777
---

# City plans and building clearance

## Summary
How a simulated town decides in advance what each plot is for, and keeps walking room around what it builds. It solves
towns that grow in a random order and buildings whose doors open onto a tree or a wall.

## Key concepts
- **Plan as preference.** A saved map of plot to purpose. Builders try the planned plots first, then any other.
- **Fixed street grid.** Plots sit on a grid, so whatever is not a plot is a street and never needs routing.
- **Yard.** A ring of clear ground around each building, checked when the site is chosen and kept clear afterwards.
- **Zones by distance.** Homes and workplaces near the center, farms and mines at the edge.

## When to use / scenarios
- Towns built one building at a time by NPCs, on land the player can change at any moment.
- Not for one-shot generators, which can place everything and route roads afterwards.

## How it works / example
One 2023 entry to the Generative Design in Minecraft (GDMC) competition clears vegetation first and connects buildings
with roads after placing them. A town that grows over hours cannot wait for that, so the order is reversed: grid, plan,
then buildings.

```python
def site(kind, plan, plots, fits):
    planned = [p for p in plots if plan.get(p) == kind]
    others = sorted((p for p in plots if plan.get(p) != kind), key=lambda p: plan.get(p) is not None)
    return next((p for p in planned + others if fits(kind, p)), None)

assert site("farm", {1: "home", 2: "farm"}, [1, 2, 3], lambda k, p: True) == 2
assert site("farm", {1: "home", 2: "farm"}, [1, 2, 3], lambda k, p: p != 2) == 3
```

Check the plan against the land now and then: drop plots that became unusable, keep the rest, fill the gaps.

## Trade-offs
- A strict plan looks tidier but deadlocks when a reserved plot goes bad; a preference bends instead.
- A strict yard refuses more sites. Let builders clear wild obstacles, and refuse only what the player placed.

## Gotchas
- Clearing a yard once is not enough: trees grow back, and foresters may replant in it.
- Give large landmarks their site early, or small plots fill the space.
- Show the plan on a map, or players cannot tell a planned gap from a bug.

## Related
- [[settlement-expansion-and-terrain]] - choosing the town's site and leveling each plot.
- [[npc-labour-seen-and-unseen]] - how villagers gather for and raise the planned buildings.
- [[modular-world-buildings]] - what the houses on those plots are made of.

## References
- Salge et al., "Generative Design in Minecraft (GDMC), Settlement Generation Competition", 2018.
- "Generating Redstone Style Cities in Minecraft", 2023.
