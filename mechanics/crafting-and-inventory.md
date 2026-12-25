---
title: Crafting and inventory
category: mechanics
tags: [crafting, inventory, recipes, survival, bag-limit, encumbrance, stacking, hoarding, resources]
use_cases:
  - "crafting feels like busywork"
  - "should inventory have a limit, and which kind?"
  - "players hoard everything and never use it"
  - "check recipes for exploits and useless items"
status: draft
last_verified: 2026-12-24
sources:
  - https://dhq.digitalhumanities.org/vol/11/4/000339/000339.html
  - https://www.gamedeveloper.com/design/7-crafting-systems-game-designers-should-study
  - https://www.gamesradar.com/from-trash-to-treasure-the-seven-laws-of-good-in-game-crafting
  - https://www.pcgamer.com/stop-putting-crafting-in-games-that-dont-need-it
---

# Crafting and inventory

## Summary
Crafting turns gathered things into chosen things; inventory limits decide what is worth carrying. Together they can create
planning, discovery and expression, or a stream of menus. This topic covers when crafting earns its place, how to choose an
inventory limit, and how to test recipes for loops and dead ends.

## Key concepts
- **Crafting needs a decision.** If there is one obvious thing to make and materials for all of it, it is a shop with extra clicks.
- **Seven dimensions** (Grow and others, 2017): recipe definition, fidelity of action, completion constraints, variable outcome, recognition of the outcome by the game, player expressiveness, and progression. The authors do not rank them; use them to describe what yours is for.
- **Competing uses**: the same iron makes a sword, a pick or a repair. This is where the choice lives.
- **The limit is a question**: "what matters for the next trip?" A limit that never forces that question is only friction.
- **Limit types**: slots (simple), stacks (volume), weight (trade speed for loot), grid shape (packing as play, as in *Resident Evil 4*).
- **Transaction cost**: clicks, walks and waiting per item made. Players repeat it hundreds of times.

## When to use / scenarios
- Survival, building, farming and RPG games where gathering is already part of the loop.
- Testers say "inventory full" more than they say anything about the world.
- Players finish with hundreds of unused potions.
- Not as a default feature. If the game does not need gathering, sell or grant the item instead.

## How it works / example
**Choose a purpose first**

| Purpose | Recipe style | Example |
|---|---|---|
| Discovery | Hidden or hinted, cheap failures | Shape grid in early *Minecraft* |
| Planning | Known recipes, scarce shared materials | Survival games before nightfall |
| Expression | Many valid results, visible in the world | Furniture, outfits, custom weapons |
| Production | Automated chains | Factory games, where the layout is the craft |

**Reduce the chores, keep the choice**
1. Craft from nearby storage, so that nobody carries wood from chest to bench.
2. Batch crafting, and one click to craft missing parts.
3. Pin a recipe and mark its materials in the world.
4. Sort, filter, stack, compare and "store all matching".
5. Give junk one action: sell, recycle or drop all.
6. Raise the limit as a reward, but keep the question alive for the current tier.

**Test the recipe graph.** Expand every recipe to raw materials, then look for three faults: items nobody needs, items
nobody can make, and recipes that create money.

```python
from collections import Counter

raw = {"wood": 1, "ore": 3, "herb": 2}                      # raw material -> buy price
recipes = {                                                 # item -> (amount made, ingredients)
    "plank":  (4, {"wood": 1}),
    "ingot":  (1, {"ore": 2, "wood": 1}),
    "sword":  (1, {"ingot": 2, "plank": 1}),
    "potion": (2, {"herb": 3}),
    "charm":  (1, {"feather": 1, "ingot": 1}),
    "chair":  (1, {"plank": 3}),
}
sells = {"plank": 0.5, "ingot": 5, "sword": 18, "potion": 2, "charm": 30, "chair": 0.5}
used_by_player = {"sword", "potion", "charm"}               # has a use outside crafting

def cost(item):
    """Raw cost for one item, or None if something in it cannot be obtained."""
    if item in raw:
        return raw[item]
    if item not in recipes:
        return None
    made, parts = recipes[item]
    costs = [cost(p) for p in parts]
    if None in costs:
        return None
    return sum(c * n for c, n in zip(costs, parts.values())) / made

demand = Counter(p for _, parts in recipes.values() for p in parts)
for item in recipes:
    c = cost(item)
    if c is None:
        print(f"{item:7s} cannot be made")
        continue
    notes = []
    if sells[item] > c:
        notes.append("MONEY LOOP: sells above raw cost")
    if not demand[item] and item not in used_by_player:
        notes.append("no use")
    print(f"{item:7s} raw cost {c:5.2f}  sells {sells[item]:5.2f}  {', '.join(notes) or 'ok'}")
```

The run flags the plank and the sword as endless money if raw materials can be bought, the chair as pointless, and the charm
as impossible because nothing gives feathers. A profit is fine when the time or risk of gathering pays for it; the check
matters most where shops sell the materials ([[game-economy-sources-and-sinks]]). It assumes no recipe needs itself.

**Against hoarding**: make consumables refill at rest, cap them low, let them compete for slots, or put the need in plain
sight ("weak to fire" beside a fire bomb). Players hoard when they cannot tell whether a worse moment is coming.

## Trade-offs
- **Known vs hidden recipes**: hidden rewards curiosity and sends many players to a wiki; known supports planning. Hinting (show the outline, hide one part) sits between.
- **Tight vs loose limits**: tight makes trips tense and menus frequent; loose is relaxed and drains meaning from loot.
- **Grid vs list**: a grid is tactile and costs attention, especially on a gamepad; a list is faster to read and sort.
- **Random vs fixed results**: rolls keep players crafting and can feel like gambling; fixed results let them plan ([[randomness-and-luck]]).
- **Durability**: breaking tools keeps materials useful and annoys players who grow attached. Repair is a gentler sink.

## Gotchas
- Crafted gear that is always worse than found gear, or always better. Either one kills the other system.
- Waiting timers with nothing to do in the meantime, or a paid skip.
- Selling bag space after making the bag painful ([[monetization-design]]).
- Twelve materials that differ only by colour.
- Quest items that take up space.
- Unlocking new recipes by crafting forty daggers nobody wants.

## Related
- [[game-economy-sources-and-sinks]] - materials are currencies too.
- [[hud-and-menu-ux]] - lists, comparison and gamepad navigation.
- [[progression-systems]] - recipe tiers and use-based skill gains.
- [[meaningful-choices]] - competing uses for one resource.
- [[settlement-expansion-and-terrain]] - materials and buildings at village scale.
- [[core-gameplay-loop]] - where gathering and making fit.
- [[survival-game-design]] - what crafting is for when the world wants the player dead.
- [[cozy-and-life-sim-games]] - gathering and making as a calm activity.

## References
- April Grow, Melanie Dickinson, Johnathan Pagnutti, Noah Wardrip-Fruin, Michael Mateas, "Crafting in Games", Digital Humanities Quarterly 11.4 (2017), covering 64 systems in 47 games.
- Game Developer, "7 crafting systems game designers should study" and "How we unbroke our crafting system".
- GamesRadar, "The seven laws of cooking and crafting".
- PC Gamer, "Stop putting crafting in games that don't need it" (opinion).
