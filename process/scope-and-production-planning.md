---
title: Scope and production planning
category: process
tags: [scope, feature-creep, planning, estimate, milestones, cutting, small-team, solo-dev]
use_cases:
  - "how big should my first game be?"
  - "my project keeps growing and never gets finished"
  - "what should we cut, and when?"
  - "estimate how long a game will take"
status: draft
last_verified: 2026-12-24
sources:
  - https://arxiv.org/abs/2009.02440
  - https://www.gamedeveloper.com/business/what-went-wrong-learning-from-past-postmortems
  - https://www.gamedeveloper.com/production/postmortem-project-island
  - https://www.gamedeveloper.com/production/year-of-hue-postmortem
  - https://www.pmi.org/learning/library/planning-fallacy-causes-solutions-project-expectations-6374
---

# Scope and production planning

## Summary
Scope is everything the game promises to contain, multiplied by the quality each piece needs. Most plans fail because the
promise grows while time does not. This topic covers sizing a game to a team, estimating honestly, ordering work so that a
smaller version is always shippable, and cutting early without breaking the design.

## Key concepts
- **Time, team, scope, quality**: fix two or three, let scope move. If scope is fixed too, quality moves without anyone deciding it.
- **Core, supporting, optional**: every feature gets one label before production. Core means the loop fails without it ([[core-gameplay-loop]]).
- **Content cost is unit cost times count.** One level is a design question; forty levels are a budget.
- **Outside view**: ask how long similar finished games took similar teams, not how long yours feels like it should take. People
  tend to underestimate their own tasks, which psychologists call the planning fallacy.
- **Shippable slices**: order the work so that stopping at any milestone leaves a smaller complete game, not half of a large one.
- **Feature creep**: small additions that each look cheap. The cost is in the interactions, testing, UI, saving and translation.

## When to use / scenarios
- Before production starts, and again at each milestone.
- The finish date has moved twice, or "almost done" has lasted for months.
- Someone proposes a feature after the plan is set.
- Choosing a first project: pick one core verb and a length you could finish even if you are wrong by a factor of two.
- Not for deciding whether an idea is fun. Prove that first with [[prototyping-and-finding-the-fun]].

## How it works / example
**Sizing in five steps**
1. Build one finished example of each content type (one level, one enemy, one quest) to final quality. Time it.
2. Multiply by the count. Add the work people forget: menus, saving, settings, accessibility, audio, bug fixing, store page, builds.
3. Estimate each item as best, likely and worst case, then simulate the total instead of adding up the likely values.
4. Compare with the time you really have (hours per week you worked last month, not the hours you hope for).
5. Cut whole optional features until a cautious result fits, then write down what was cut so that it stops coming back.

```python
import random

def finish_weeks(tasks, hours_per_week, runs=20000, seed=1):
    """tasks: name -> (count, best, likely, worst) hours per item. Returns P50 and P80 in weeks."""
    rng = random.Random(seed)
    totals = []
    for _ in range(runs):
        hours = 0.0
        for count, best, likely, worst in tasks.values():
            hours += count * rng.triangular(best, worst, likely)   # one draw: errors repeat per type
        totals.append(hours / hours_per_week)
    totals.sort()
    return totals[runs // 2], totals[int(runs * 0.8)]

plan = {
    "levels":        (20, 10, 16, 40),
    "enemies":       (8, 12, 20, 45),
    "bosses":        (3, 30, 50, 120),
    "menus + saves": (1, 40, 80, 200),
    "audio":         (1, 40, 60, 120),
    "bugs + polish": (1, 120, 200, 500),
    "store + launch":(1, 40, 60, 120),
}
naive = sum(c * likely for c, _, likely, _ in plan.values()) / 15
p50, p80 = finish_weeks(plan, hours_per_week=15)
print(f"likely values added up: {naive:.0f} weeks; P50 {p50:.0f}; P80 {p80:.0f}")
small = {**plan, "levels": (10, 10, 16, 40), "bosses": (1, 30, 50, 120)}
print("half the levels, one boss: P50 %.0f, P80 %.0f" % finish_weeks(small, 15))
```

Adding up the likely values gives a date you will probably miss, because bad surprises are larger than good ones. Promise
the P80 date. The hours above are invented; replace them with your own timed examples.

**Milestones that protect you**

| Milestone | Question it answers | Decision |
|---|---|---|
| Prototype | Is the core verb fun? | Continue, change or stop |
| Vertical slice | What does one finished piece cost? | Set the real content count |
| All features in, rough | Does the whole game work together? | Freeze features |
| All content in | Is it complete from start to end? | Only fixes from here |
| Release candidate | Can we ship this build? | Ship |

**A rule for new ideas**: after the feature freeze, an idea either replaces something of equal cost or goes on the list for the next version.

**Evidence.** A study of 200 postmortems from 1997 to 2019 found management and production problems in about equal share,
and an earlier study of 20 postmortems named scope, feature creep and cut features as the most common problems. Game
Developer's review of past postmortems describes *Stranglehold* keeping every feature for about a year before vehicles were
cut; the team judged that an earlier cut would have left more time for polish.

## Trade-offs
- **Cut features vs cut content**: cutting content is safe and predictable; cutting a feature saves more, and can force rebalancing if other systems depend on it.
- **Fixed date vs fixed scope**: a date forces decisions and suits small games; fixed scope suits work with an outside promise, at the cost of an open end.
- **Buffer vs ambition**: slack looks like waste until the first bad week. Hide it from nobody; label it.
- **Small finished game vs long dream project**: finishing teaches shipping, store work and support, which a prototype never does.

## Gotchas
- Cutting late. *Project Island* found that removing one system meant many hours of rebalancing, so cut while systems are still separate.
- Leaving out unglamorous work. The *Year of Hue* team had not estimated documentation, internal testing and design reviews.
- Shaving quality from everything instead of removing something. Players notice ten weak features more than one missing one.
- Treating the first 90 percent as proof of the last 10. Finishing work is a different kind of work.
- Multiplayer, open worlds and procedural content added "to save on levels". Each is a project of its own.
- Planning on crunch. It borrows from later weeks and hides that the plan is wrong.

## Related
- [[design-docs-and-specs]] - must, should, could lists and one-feature specs.
- [[prototyping-and-finding-the-fun]] - proving the core before sizing it.
- [[launch-and-store-page]] - work that has to be in the plan from the start.
- [[procedural-generation]] - when generated content does and does not save time.
- [[playtesting-and-metrics]] - evidence for what to cut.
- [[lessons-from-released-games]] - real cuts, and projects that grew too far.
- [[publishers-funding-and-pitching]] - paying for the plan.
- [[qa-and-bug-triage]] - time that plans forget.
- [[engine-choice]] - a decision that is costly to reverse.

## References
- Politowski, Petrillo, Ullmann, Guéhéneuc, "Game industry problems: An extensive analysis of the gray literature" (200 postmortems): https://arxiv.org/abs/2009.02440
- Petrillo and others, "What went wrong? A survey of problems in game development" (2009, 20 postmortems).
- Game Developer, "What Went Wrong? Learning From Past Postmortems"; postmortems of *Project Island* and *Year of Hue*.
- Buehler, Griffin, Ross, "Exploring the planning fallacy" (1994), summarised by the Project Management Institute.
