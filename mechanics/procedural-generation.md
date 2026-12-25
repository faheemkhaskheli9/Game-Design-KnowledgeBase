---
title: Procedural generation
category: mechanics
tags: [procedural, pcg, roguelike, generator, seed, spelunky, oatmeal-problem, constraints, validation]
use_cases:
  - "generated levels all feel the same"
  - "some generated maps are unfair or cannot be completed"
  - "should I generate content or make it by hand?"
  - "test a level generator automatically"
status: draft
last_verified: 2026-12-24
sources:
  - https://gamedeveloper.com/design/practical-procedural-generation-for-everyone-
  - https://arxiv.org/abs/2305.02131
  - https://www.pcgbook.com/
---

# Procedural generation

## Summary
Procedural generation makes content by rules instead of by hand. It pays off when players replay enough to need
variety, or when unknown layouts are the challenge. It does not create interest by itself: a generator multiplies the
quality of its parts and rules. The design work is deciding what must vary, what must never break, and how to check both.

## Key concepts
- **Oatmeal problem** (Kate Compton): you can make 10,000 bowls that are all unique, and the player sees oatmeal. Aim for differences people notice and that change how they play.
- **Constraints first**: list what must always hold (exit reachable, no unavoidable damage at the start) before adding variety.
- **Constructive vs generate-and-test**: build so that rules cannot be broken, or produce candidates and throw away failures. Most games mix them.
- **Authored chunks**: hand-made rooms joined by rules keep local quality; the generator supplies the order.
- **Critical path first**: guarantee a route, then decorate around it. *Spelunky* is the well-known example.
- **Seeds**: the same seed must give the same result, for bug reports, shared runs and daily challenges.
- **Expressive range**: measure many outputs on two or three axes to see what the generator can and cannot make.

## When to use / scenarios
- Run-based games where memorising the map would kill the challenge.
- Large worlds where exploration matters more than set pieces.
- Loot, quests or names, when the parts combine into different decisions.
- Not for tight teaching levels, authored drama or a short game played once: building the generator costs more than the levels.

## How it works / example
Pipeline: seed, layout, critical path, encounters and rewards from a budget, decoration, validation, then fallback to a
known good layout if validation keeps failing.

```python
import random
from collections import deque

W, H = 12, 8

def make(seed, wall=0.32):
    rng = random.Random(seed)
    g = [["#" if rng.random() < wall else "." for _ in range(W)] for _ in range(H)]
    g[0][0] = g[H - 1][W - 1] = "."
    return g

def path_len(g):
    """Steps from top-left to bottom-right, or None if unreachable."""
    dist, q = {(0, 0): 0}, deque([(0, 0)])
    while q:
        x, y = q.popleft()
        if (x, y) == (W - 1, H - 1):
            return dist[x, y]
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < W and 0 <= ny < H and g[ny][nx] == "." and (nx, ny) not in dist:
                dist[nx, ny] = dist[x, y] + 1
                q.append((nx, ny))
    return None

lengths = [path_len(make(s)) for s in range(2000)]
ok = [n for n in lengths if n is not None]
print(f"solvable: {len(ok) / len(lengths):.0%}")
print("path length min/median/max:", min(ok), sorted(ok)[len(ok) // 2], max(ok))
```

Two lessons from the output. Many random maps are unsolvable, so a check or a guaranteed path is required. And solvable
maps cluster near the shortest possible route, so they will *play* alike although each looks different. That is oatmeal,
measured. The remedy is a rule that changes play, such as a key off the main route or a room type that alters the goal, not more noise.

**Test at scale.** Run thousands of seeds in automated tests, fail on any broken constraint, log the seed, and look at the
extremes as well as the average.

## Trade-offs
- **Variety vs quality control**: wider rules make more surprises and more duds.
- **Hand-made chunks vs full generation**: chunks look better and are recognised sooner; add variants inside chunks.
- **Fair vs wild**: smoothing every bad layout also removes the stories players tell. Protect the start, loosen later.
- **Discard vs repair**: discarding is simple and can be slow; repairing is fast and can leave odd scars.

## Gotchas
- Building the generator before knowing what a good level is. Hand-make several first, then encode what made them good.
- Advertising a count of possible worlds. Players judge the tenth, not the total.
- One shared random stream: adding a decoration changes the whole map. Give each system its own seeded stream.
- Unbounded retry loops. Cap attempts and fall back.
- Ignoring rhythm: random intensity feels flat, so spend a budget along an intensity curve ([[level-design-and-pacing]]).

## Related
- [[randomness-and-luck]] - fairness, streaks and seeds.
- [[level-design-and-pacing]] - the qualities a generator has to encode.
- [[settlement-expansion-and-terrain]] - a worked case of site scoring and terrain fitting.
- [[generative-ai-in-games]] - how model-generated content differs from rule-based.
- [[playtesting-and-metrics]] - finding out whether players notice the variety.
- [[roguelike-design]] - the genre that depends most on generated runs.

## References
- Kate Compton, "Practical Procedural Generation for Everyone" (GDC 2017), covered by Game Developer.
- Rabii and Cook, "Why Oatmeal is Cheap: Kolmogorov Complexity and Procedural Generation" (FDG 2023).
- Shaker, Togelius, Nelson, "Procedural Content Generation in Games" (free online).
- Derek Yu, "Spelunky" (Boss Fight Books, 2016).
