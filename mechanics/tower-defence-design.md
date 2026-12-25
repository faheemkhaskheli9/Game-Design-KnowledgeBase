---
title: Tower defence design
category: mechanics
tags: [tower-defence, waves, lanes, placement, plants-vs-zombies, kingdom-rush, strategy]
use_cases:
  - "how do I balance towers and waves?"
  - "players build and then just wait"
  - "which enemies force players to vary their towers?"
status: draft
last_verified: 2026-12-25
sources:
  - https://gamedeveloper.com/design/optimizing-tower-defense-for-focus-and-thinking---defender-s-quest
  - https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design
  - https://www.pcgamer.com/plants-vs-zombies-turns-10-creator-shows-original-designs
  - https://gamedeveloper.com/design/tower-defense-game-rules-part-1-
---

# Tower defence design

## Summary
Tower defence turns strategy into one readable question: can this layout stop what is coming down that path? It is easy to learn and
quick to build, and its usual failure is that the player decides early and then watches. This topic covers paths, tower roles,
wave composition, the economy, and keeping hands busy during a wave.

## Key concepts
- **The path is the board.** Bends, crossings and long straights give each spot a different value. A flat path makes every spot equal.
- **Few towers with clear jobs.** *Kingdom Rush* builds its whole campaign on four basic tower types and gets variety from levels, upgrades and enemies.
- **Enemies ask questions.** Fast, armoured, flying, swarming, healing: each one breaks a layout that ignored it.
- **Structure can be simplified late.** The *Plants vs. Zombies* prototypes went from no lanes, to six, to the five that shipped. Lanes made threats readable at a glance.
- **The economy is a bet.** Spend now to be safe, or invest and risk a leak.

## When to use / scenarios
- Making a defence game, or adding a defence phase to a survival or strategy game.
- Players use the fast-forward button during the whole wave.
- One tower, spammed, beats most levels.
- When NOT to use it: if you want the player to embody a character, start with the action and treat the towers as support.

## How it works / example
**Budget a wave against a layout.** Damage an enemy takes is the sum of (damage per second x time in range).

```python
def damage_taken(towers, speed):
    """towers: (dps, metres of path in range)."""
    return sum(dps * length / speed for dps, length in towers)

layout = [(12, 8), (12, 6), (30, 4)]           # two archers, one cannon
wave = {"walker": (150, 1.5), "runner": (110, 3.0), "brute": (420, 1.0)}
result = {}
for name, (hp, speed) in wave.items():
    dealt = damage_taken(layout, speed)
    result[name] = dealt >= hp
    print(f"{name:7} hp {hp:3}  takes {dealt:5.0f}  {'stopped' if dealt >= hp else 'LEAKS'}")
assert result["walker"] and not result["runner"] and not result["brute"]
```

This ignores overkill, splash and targeting, so it is an upper limit for single targets. It is good enough to place the first draft
of forty waves; playtests do the rest.

**Wave plan**

| Wave | Content | Purpose |
|---|---|---|
| 1-2 | Walkers | Teach placing; cannot be lost |
| 3 | First runners, few | Ask for slowing or longer coverage |
| 4 | Runners and walkers | Ask the question for real |
| 5 | One brute, announced | Save up, or upgrade? |
| 6 | Breather with bonus money | A moment to rebuild |
| 7 | All together, from two sides | The exam |

**Give the player something to do in a wave**: a hero to move, an ability with a cooldown, money to collect, a switch that changes the
path. The *Defender's Quest* developer argues for spending the player's attention on thinking and not on busywork, so allow
pausing and speed control as well.

## Trade-offs
- **Fixed path vs maze building**: mazes give freedom and need strict rules against blocking and endless loops.
- **Upgrade vs build**: cheap new towers favour wide layouts; strong upgrades favour one good spot.
- **Refund on selling**: full refunds invite experiments and constant rebuilding; none punishes learning.
- **Perfect vs passed**: grading leaks with stars gives beginners progress and experts a goal.

## Gotchas
- Hiding the content of the next wave. Without it, the player guesses and calls the loss unfair.
- Losing at wave 29 because of a mistake at wave 3 and discovering it 20 minutes later. Give early signals, or shorter levels.
- Flying enemies in a level where nothing available can hit them.
- Range circles that do not match real reach.
- Health that grows faster than any income, turning late waves into arithmetic.

## Related
- [[strategy-and-4x-design]] - wider planning and economy.
- [[game-balance]] - cost curves and dominant options.
- [[level-design-and-pacing]] - wave rhythm and breathers.
- [[hud-and-menu-ux]] - showing range, targets and upcoming waves.
- [[combat-and-encounter-design]] - enemy roles.

## References
- "Optimizing tower defense for focus and thinking: Defender's Quest" (Game Developer): https://gamedeveloper.com/design/optimizing-tower-defense-for-focus-and-thinking---defender-s-quest
- "Kingdom Rush: the wonderful campaign level design" (Game Developer): https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design
- Plants vs. Zombies original designs (PC Gamer): https://www.pcgamer.com/plants-vs-zombies-turns-10-creator-shows-original-designs
- "Tower defense game rules, part 1" (Game Developer): https://gamedeveloper.com/design/tower-defense-game-rules-part-1-
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
