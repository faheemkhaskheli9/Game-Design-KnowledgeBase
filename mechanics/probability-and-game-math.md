---
title: Probability and game math
category: mechanics
tags: [probability, dice, expected-value, distribution, simulation, monte-carlo, critical-hit, prd, math]
use_cases:
  - "how do I calculate expected damage or drop chances?"
  - "what is the difference between one die and several dice?"
  - "how do I check balance numbers with a simulation?"
status: draft
last_verified: 2026-12-25
sources:
  - https://www.redblobgames.com/articles/probability/damage-rolls.html
  - https://gamedeveloper.com/design/statistically-speaking-it-s-probably-a-good-game-part-1-probability-for-game-designers
  - https://dota2.fandom.com/wiki/Pseudo-random_distribution
  - https://itch.io/blog/882292/how-to-design-better-randomness-in-video-games
---

# Probability and game math

## Summary
A handful of calculations answers most balance questions: expected value, spread, the chance of at least one success, and streaks. When the
formula is hard, simulate. This topic is the toolbox; how randomness feels to players is covered in [[randomness-and-luck]].

## Key concepts
- **Expected value (EV)**: the average over many tries, chance times size. It describes the long run and not one fight.
- **Spread matters as much as the average.** One 12-sided die and two 6-sided dice have close averages and very different play: two dice cluster in the middle.
- **At least one success** in n tries is `1 - (1 - p)^n`. A 1 percent drop has about a 63 percent chance to appear in 100 tries, so more than a third of players still have nothing.
- **Multiplied bonuses explode.** Added ones do not. Decide which it is for each stat.
- **Pseudo-random distribution (PRD).** The chance starts low and rises after each failure. In *Dota 2* a nominal 25 percent starts near 8.5 percent and grows by that amount per miss, so long streaks almost vanish.

## When to use / scenarios
- You are about to choose a number by feel for the third time.
- Players report "impossible" streaks, and you need to know whether they are.
- Two weapons or cards must be compared across situations.
- When NOT to use it: mathematics cannot tell you if a decision is interesting. Use it to clear out broken numbers, then playtest.

## How it works / example
**The toolbox in one script**

```python
import random
from statistics import mean, pstdev

rng = random.Random(7)
N = 40_000

# 1. Same average, different spread
one = [rng.randint(1, 12) for _ in range(N)]
two = [rng.randint(1, 6) + rng.randint(1, 6) for _ in range(N)]
print("1d12", round(mean(one), 1), round(pstdev(one), 1), "| 2d6", round(mean(two), 1), round(pstdev(two), 1))

# 2. Chance of at least one drop
print("1% drop after 100 tries:", round(1 - 0.99 ** 100, 2))

# 3. True random against pseudo-random at the same average rate
def longest_dry(step, first, n=N):
    p, dry, worst, hits = first, 0, 0, 0
    for _ in range(n):
        if rng.random() < p:
            hits += 1; dry = 0; p = first
        else:
            dry += 1; worst = max(worst, dry); p += step
    return round(hits / n, 2), worst

true, prd = longest_dry(0, 0.25), longest_dry(0.085, 0.085)
print("true (rate, worst streak):", true, " PRD:", prd)
assert abs(prd[0] - 0.25) < 0.01 and prd[1] < true[1]
```

**Damage per second with criticals**: `base x (1 + crit chance x (crit multiplier - 1)) x attacks per second x hit chance`. Put it in a
sheet with one row per weapon and compare at three stages of the game, not one.

**Hits to kill beats raw damage.** Against 100 health, 34 and 49 damage both need three hits. Balance around these steps: small number changes
often do nothing, then one point changes everything.

**Shape a distribution**
- Add dice for a bell; use one for a flat spread.
- Roll twice and keep the higher for a skew to good results.
- Draw from a shuffled bag when every result must appear.

**When you simulate**: fix the seed, run enough trials that the answer stops moving, and check one simple case by hand.

## Trade-offs
- **Exact formula vs simulation**: formulas are quick and explain; simulations handle messy rules and hide mistakes.
- **Predictable vs swingy**: low spread rewards planning; high spread gives drama and upsets.
- **PRD vs true randomness**: PRD feels fairer, can be exploited by counting, and must match the displayed rate.

## Gotchas
- Averaging over all players. Look at the unlucky tenth: they write the reviews.
- Treating 95 percent as certain. Over 20 shots, at least one miss is more likely than not.
- Percentages that stack to 100: "10 percent less damage" ten times becomes immunity if added.
- Comparing averages where one weapon wastes most of its damage on overkill.
- Forgetting that a duplicate-filled loot table makes the last item much harder to get than the first.

## Related
- [[randomness-and-luck]] - how players experience chance.
- [[game-balance]] - using the numbers.
- [[reward-schedules-and-loot]] - drop tables, pity and duplicates.
- [[deckbuilders-and-card-games]] - drawing without replacement.
- [[ab-testing-and-experiments]] - statistics on real player data.

## References
- Red Blob Games, damage rolls: https://www.redblobgames.com/articles/probability/damage-rolls.html
- "Statistically speaking, it's probably a good game, part 1" (Game Developer): https://gamedeveloper.com/design/statistically-speaking-it-s-probably-a-good-game-part-1-probability-for-game-designers
- Pseudo-random distribution (Dota 2 wiki): https://dota2.fandom.com/wiki/Pseudo-random_distribution
- "How to design better randomness in video games" (itch.io): https://itch.io/blog/882292/how-to-design-better-randomness-in-video-games
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
