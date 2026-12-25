---
title: Idle and incremental games
category: mechanics
tags: [idle, incremental, clicker, prestige, offline-progress, exponential, generators, big-numbers]
use_cases:
  - "design an idle or clicker game"
  - "how fast should costs grow in an incremental game?"
  - "when and how should prestige reset the player?"
  - "how should offline progress work?"
status: draft
last_verified: 2026-12-25
sources:
  - https://gamedeveloper.com/design/the-math-of-idle-games-part-i
  - https://gamedeveloper.com/disciplines/the-math-of-idle-games-part-ii
  - https://gamedeveloper.com/design/the-math-of-idle-games-part-iii
  - https://www.slideshare.net/slideshow/quest-for-progress-gdc-europe-2016/65405507
  - https://ericguan.substack.com/p/idle-game-design-principles
  - https://par.nsf.gov/servlets/purl/10174274
---

# Idle and incremental games

## Summary
An idle game is about choosing what to grow next while the numbers climb on their own. Costs grow faster than income, so
progress slows, and a new layer or a reset (prestige) speeds it up again. The design work is to put a fresh decision at
each slow point, not only a longer wait.

## Key concepts
- **Generator**: something bought that produces currency over time.
- **Growth rate**: how much each copy raises the price of the next. Cost = base × rate ^ owned.
- **Plateau (wall)**: the point where waiting takes too long. It should push the player to a new choice.
- **Milestone**: a jump in output at a set count, such as double at 25 owned.
- **Prestige**: give up progress for a permanent bonus, then climb faster.
- **Offline progress**: what is earned while the game is closed.
- **Active and idle play**: clicking and planning against leaving it alone. Decide what each one earns.

## When to use / scenarios
- Short visits many times a day, on a phone or in a second window.
- A side system in a larger game, such as a base that earns while the player is away.
- Fixing a prototype where the only decision is "buy the most expensive thing".
- Avoid it when the fun should come from skill in the moment; numbers that rise alone will make that skill feel useless.

## How it works / example
**Why it slows down.** Cost is exponential, but the income of one generator only grows in a straight line. The cost
always wins in the end. In Anthony Pecorella's articles, the lemonade stand of *AdVenture Capitalist* has a rate of 1.07.

This shows the wait for the next copy, and the total price of buying many at once:

```python
import math

BASE, RATE, OUTPUT = 4, 1.07, 1.67          # price of the first, growth, income per second for each

def bulk_cost(owned, n):                     # price of the next n copies
    return BASE * RATE ** owned * (RATE ** n - 1) / (RATE - 1)

def max_buy(owned, cash):                    # the most copies that this cash buys
    return math.floor(math.log(cash * (RATE - 1) / (BASE * RATE ** owned) + 1, RATE))

def wait(owned, milestones):                 # seconds of income to pay for the next copy
    boost = 2 ** (owned // 25) if milestones else 1
    return bulk_cost(owned, 1) / (owned * OUTPUT * boost)

print("owned  plain wait  with x2 at every 25")
for owned in (10, 24, 25, 50, 75, 100, 150):
    print(f"{owned:5} {wait(owned, False):9.1f} s {wait(owned, True):9.1f} s")
print("next 10 from 25 cost", round(bulk_cost(25, 10)), "| 1000 cash buys", max_buy(25, 1000))
```

Without milestones the wait goes from half a second at 25 copies to 21 seconds at 100 and almost 7 minutes at 150. With
output doubled at every 25, it is about 6 seconds at 150. Milestones do not remove the wall, they move it. The bulk
formulas give 300 for the next 10 copies, and 21 copies for 1000 cash.

**Add decisions, not only numbers**
1. Several generators with different growth, so the best buy changes over time.
2. Milestones, so that "one more cheap one" is sometimes better than the big one.
3. Upgrades that change how things work together, not just "+10%".
4. Choices that exclude each other within a run, opened again by prestige.
5. A new system at each plateau. Remove or automate the old clicking at the same moment.

**Prestige.** Reset when the climb slows, and make the next climb clearly faster. Show the bonus before the player
confirms. A common shape gives points for the square root of lifetime earnings, so four times the earnings gives twice the
points. Test the first reset with care: it is the moment where new players feel robbed or hooked.

**Offline progress**

| Rule | Effect |
|---|---|
| Same as online | Fair and simple; big jumps on return |
| Full, up to a time limit | A reason to return; a short limit feels like a job |
| Lower rate offline | Rewards being there; can feel like a penalty |
| Player chooses an offline plan | A decision before leaving |

Pecorella notes that timers and limits push players to come back, and also that well-made games without them keep players
well. If there is a cap, let it cover a night's sleep. On return, show what was earned and then give something to do.

## Trade-offs
- Faster growth of cost gives shorter runs and more resets. Slower growth gives a long, calm climb.
- Strong active bonuses reward attention and make idle players feel behind. Automation later on can balance this.
- More layers keep long-time players and confuse new ones. Show each layer only when it is needed.
- Very large numbers are fun, then unreadable. Use short names or scientific notation, as an option.

## Gotchas
- The best move is always the same button. Then it is a chore, not a choice.
- A wall that only a payment removes.
- Rounding and overflow with huge numbers. Plan the number type early.
- Offline time read from the device clock can be changed by the player. Decide if that matters.
- Prestige that takes away more than it gives, or whose bonus is unclear.
- Tuning by hand. Simulate a simple player that buys the cheapest thing, and plot the time between purchases.

## Related
- [[progression-systems]] - curves, layers and unlocks in other genres.
- [[game-economy-sources-and-sinks]] - generators as sources, prices as sinks.
- [[retention-and-session-design]] - return visits without pressure.
- [[mobile-and-touch-design]] - short sessions, touch and notifications.
- [[probability-and-game-math]] - more formulas for tuning.
- [[feedback-loops-and-snowballing]] - growth that feeds itself.
- [[monetization-design]] - paid boosts and their limits.

## References
- Anthony Pecorella, "The Math of Idle Games", parts I to III, and "Quest for Progress" (GDC Europe 2016).
- Eric Guan, "Idle Game Design Principles".
- Spiel and others, interviews with six idle game designers.
- These pages were checked through search extracts, not read in full. The milestones and the square-root prestige are
  illustrations.
