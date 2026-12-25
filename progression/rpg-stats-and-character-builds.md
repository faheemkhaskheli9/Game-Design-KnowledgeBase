---
title: RPG stats and character builds
category: progression
tags: [rpg, stats, attributes, builds, skill-tree, respec, armor, damage-formula, soft-cap, classes]
use_cases:
  - "design character stats and damage formulas for an RPG"
  - "everyone picks the same build"
  - "should players be able to respec?"
  - "design a skill tree with real choices"
status: draft
last_verified: 2026-12-25
sources:
  - https://gamedeveloper.com/design/the-craft-of-game-systems-practical-examples
  - https://jmargaris.substack.com/p/you-smack-the-rat-for-damage
  - https://predecessor.wiki.gg/wiki/Armor
  - https://pcgamer.com/diablo-4-boss-has-reassuring-words-for-buildcrafters-respeccing-wont-be-prohibitively-expensive
  - https://de.pathofexile.com/forum/view-thread/3893124
---

# RPG stats and character builds

## Summary
A build is a set of choices that changes how a character plays. Good stats are few, clear and different from each other,
and the formula behind them stays predictable at every level. Players experiment only when a wrong choice can be undone
at a fair price.

## Key concepts
- **Attribute**: a number the player raises, such as strength. Each one needs a job that players can say in one sentence.
- **Derived stat**: what the game computes from it, such as health, damage or critical chance.
- **Effective health**: health and defence together, measured as the raw damage needed to win.
- **Hits to kill**: the number that players feel. Tune this, then work back to damage and health.
- **Soft cap**: a point after which each step gives less.
- **Respec**: taking points back to spend them again.
- **Build-defining choice**: a skill or item that changes the actions, not only the size of the numbers.

## When to use / scenarios
- RPGs, action RPGs, looters, MMOs, and any game with levels and skill points.
- One stat or skill is in every winning build, or several are in none.
- Players look up a guide before spending a point, because they fear a mistake.
- Do not add attributes to a game where gear or skill already gives enough choice. More numbers are not more depth.

## How it works / example
**Pick the defence formula early.** Everything else is balanced on it.

| Formula | Behaviour | Good for |
|---|---|---|
| Attack − defence, at least 1 | Small changes matter a lot; sudden cliffs | Small numbers, tactics games |
| Attack × 100 / (100 + defence) | Smooth; each point adds 1% of base health in effective health | Long games with growing numbers |
| Flat percent, such as 30% less | Easy to read; dangerous when it stacks to 100% | Short lists of effects, with a cap |

```python
import math

def subtract(attack, defence):
    return max(1, attack - defence)

def ratio(attack, defence):
    return attack * 100 / (100 + defence)

def soft_cap(points, cap=40, after=0.4):     # full value up to the cap, then 40% value
    return points if points <= cap else cap + (points - cap) * after

HEALTH, ATTACK = 200, 50
print("defence  hits (subtract)  hits (ratio)")
for defence in (0, 20, 40, 48, 60):
    hits = [math.ceil(HEALTH / f(ATTACK, defence)) for f in (subtract, ratio)]
    print(f"{defence:7} {hits[0]:16} {hits[1]:13}")
print("points 20, 40, 60, 80 are worth", [soft_cap(p) for p in (20, 40, 60, 80)])
```

With no defence both need 4 hits. At 40 defence, subtraction needs 20 hits and the ratio 6. At 48, subtraction jumps to
100 hits, while the ratio still needs 6. The soft cap makes 80 points worth 56, so mixed builds become attractive.

**Keep one base.** A designer of *Dungeon Siege 2* described one base damage formula for all classes, kept simple and
linear because monster health and item bonuses were built from it. Classes then differ by what they do with it.

**Make a choice a choice**
1. Write three or more play styles first, such as "traps", "never stops moving", "pets". Then make the skills.
2. For each style, list what it is bad at. Without a weakness there is no reason to pick another.
3. Give each branch of the skill tree one early skill that shows how it plays, not twenty points of "+2%".
4. Mix kinds of power: add, multiply, trigger, change the rules. Watch what multiplies with what.
5. Let every attribute give something to every class, or do not show it to that class.

**Respec.** Free while learning, then a small cost, then never so high that people stop trying. *Diablo 4* was announced
with free respec early and a gold cost that rises with level, with the promise that it would not be too expensive. In
*Path of Exile 2*, players wrote on the forum that the gold cost stopped them from testing skills.

**Check the balance.** Compute hits to kill and hits to die for each build at levels 1, 10, 20 and so on. Then track
which skills winning players take. A skill in nearly all builds is too strong or simply required, and both need a change.

## Trade-offs
- Free respec invites tests and weakens the feeling of "my character". A small cost, or saved loadouts, sits between.
- Many stats give experts depth and confuse beginners. Offer a suggested build.
- Soft caps push toward mixed builds. Without them, putting all points in one stat is often best.
- Enemies that level with the player keep fights fair and can make growth feel pointless.

## Gotchas
- Trap choices: skills that look fine and never work.
- A stat that is always best because it multiplies everything else.
- Percent bonuses that do not say what they are a percent of, or if they add or multiply.
- Resistance that reaches 100%. Set a cap.
- Hidden soft caps. Show them, or players must read a wiki.
- New gear so strong that the build no longer matters.

## Related
- [[progression-systems]] - level curves and the pace of unlocks.
- [[meaningful-choices]] - what makes one option different from another.
- [[game-balance]] - finding and fixing dominant builds.
- [[reward-schedules-and-loot]] - items that support or start a build.
- [[combat-and-encounter-design]] - enemies that ask for different answers.
- [[probability-and-game-math]] - critical hits and averages.
- [[onboarding-and-tutorials]] - teaching stats a few at a time.

## References
- Game Developer, "The Craft of Game Systems: Practical Examples" (*Dungeon Siege 2*).
- J. Margaris, "You Smack the Rat for ... Damage"; *Predecessor* wiki on armour.
- PC Gamer on *Diablo 4* respec costs (before release); *Path of Exile 2* forum thread, which is player opinion.
- These pages were checked through search extracts, not read in full. Costs in live games change with updates. The numbers
  in the code are illustrations.
