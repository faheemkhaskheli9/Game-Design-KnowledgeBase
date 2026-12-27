---
title: Settlement expansion and terrain adaptation
category: mechanics
tags: [settlement, colony, npc-village, terrain, site-selection, leveling, minecraft, gdmc, city-builder]
use_cases:
  - NPC villages fill up and then stop growing
  - AI settlers need to choose where to found a new village
  - buildings only fit on flat ground, or auto-leveling leaves cliffs and ugly plateaus
status: draft
last_verified: 2026-12-24
sources:
  - https://arxiv.org/pdf/1803.09853
  - https://arxiv.org/pdf/2103.14950
  - https://arxiv.org/pdf/2307.09777
---

# Settlement expansion and terrain adaptation

## Summary
How a simulated village decides it is full, picks a site for a daughter village and shapes the land to fit. It solves
growth that stalls at a cap, and generated towns that either need perfectly flat land or bulldoze the map.

## Key concepts
- **Full is a sustained state.** Trigger on no housing plot left for a while, not on one full tick.
- **Score, then verify.** Rank many sites with a cheap height sample; run the costly path and plot checks on the best few.
- **Local grading.** Level one building plot at a time and blend its edge, instead of flattening the whole area.
- **Provenance.** Edit only wild terrain, never what the player built.

## When to use / scenarios
- Villages stop growing at a population or housing cap and the player has to place every new one by hand.
- Auto-placed buildings fail on hills, or sit on a plateau people cannot walk off.
- Not for fixed, hand-made maps: author the sites there.

## How it works / example
The Generative Design in Minecraft (GDMC) competition judges how well a generated settlement adapts to its terrain; its
paper criticizes generators that flatten large areas and ignore the map. A 2023 entry clears vegetation, then reshapes
terrain toward the mean height of the build area.

A grading rule that keeps ground walkable: at distance `d` from the flat plot, clamp the ground to one block per step.

```python
def graded(height, plot_level, d):
    return max(plot_level - d, min(plot_level + d, height))

assert [graded(5, 0, d) for d in range(7)] == [0, 1, 2, 3, 4, 5, 5]
```

Ground that was already walkable stays walkable after the clamp, and neighbors on the same level are untouched.

## Trade-offs
- Deeper cut and fill opens more sites but looks less natural; a small limit (about 3 blocks) keeps the map's shape.
- Fully automatic founding feels alive but spends the player's land; offer a hold switch and a manual site choice.

## Gotchas
- A full village that keeps trading or upgrading never saves enough for its settlers: reserve their supplies.
- If settlers walk before the road exists, they must be able to clear their own way or they get stuck.
- Without a status line saying what is missing, a blocked expansion looks like a bug.

## Related
- [[procedural-generation]] - the general generate-and-test method this applies.
- [[enemy-and-npc-behaviour]] - scoring options, used here to pick sites.
- [[companion-followers]] - villagers that follow and work beside the player.
- [[feedback-loops-and-snowballing]] - daughter villages compound growth, so cap them with land or population.
- [[game-economy-sources-and-sinks]] - founding supplies are a sink for a full village's surplus.
- [[management-and-simulation-games]] - the loop around the growing settlement.
- [[solid-npcs-on-routines]] - how the people who live there walk without passing through it.
- [[modular-world-buildings]] - build the houses themselves from the player's pieces.
- [[city-plans-and-building-clearance]] - what each plot is for, and the clear ground kept round it.

## References
- Salge et al., "Generative Design in Minecraft (GDMC), Settlement Generation Competition", 2018.
- "The AI Settlement Generation Challenge in Minecraft: First Year Report", 2021.
- "Generating Redstone Style Cities in Minecraft", 2023.
