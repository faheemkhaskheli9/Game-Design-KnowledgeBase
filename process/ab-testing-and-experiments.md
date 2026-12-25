---
title: A/B testing and experiments
category: process
tags: [ab-testing, experiment, statistics, retention, cookie-cats, significance, analytics, power]
use_cases:
  - "did this change really improve retention?"
  - "how many players do I need for an A/B test?"
  - "which experiments are fair to players?"
status: draft
last_verified: 2026-12-25
sources:
  - https://datacamp.com/projects/184
  - https://medium.com/analytics-vidhya/ab-testing-in-game-analyze-using-pty-cb82927d8422
  - https://virtualworldseconomies.substack.com/p/ab-testing-cookie-cats-mobile-game
  - https://towardsdatascience.com/ab-testing-explained-three-methods-one-082-point-retention-drop/
---

# A/B testing and experiments

## Summary
An A/B test shows two versions to random groups at the same time, so that the difference between them can be blamed on the change. It answers narrow questions very well and cannot tell you what to make. This topic covers planning a
test, reading it honestly with a public example, and staying fair to players.

## Key concepts
- **Random and simultaneous.** Comparing this week with last week mixes your change with holidays, news and updates.
- **One main metric, chosen before.** With twenty metrics, one will look good by luck.
- **Size decides what you can see.** Small effects need many thousands of players. Small games should test big changes, or watch people play instead.
- **Significant is not important.** It means unlikely to be luck. Ask also how large, and at what cost.
- **Late effects matter.** First-day results can point one way, and day seven or thirty another.

## When to use / scenarios
- Live games with many new players per day and a specific question: a gate, a tutorial step, a price.
- The team argues about something measurable.
- When NOT to use it: early design, small audiences, questions of taste or ethics. If both answers are acceptable to players, test. If one is manipulative, do not test it to see whether it pays.

## How it works / example
**Worked example: Cookie Cats.** A mobile puzzle game moved its first gate, a forced wait, from level 30 to level 40. In the public data set of 90,189 players, one-day retention was 44.8 percent with the gate at 30 and 44.2 with it at 40;
seven-day retention was 19.0 against 18.2.

```python
from math import sqrt, erfc

def compare(n_a, p_a, n_b, p_b):
    pooled = (n_a * p_a + n_b * p_b) / (n_a + n_b)
    z = (p_a - p_b) / sqrt(pooled * (1 - pooled) * (1 / n_a + 1 / n_b))
    margin = 1.96 * sqrt(p_a * (1 - p_a) / n_a + p_b * (1 - p_b) / n_b)
    return z, erfc(abs(z) / sqrt(2)), (p_a - p_b - margin, p_a - p_b + margin)

def players_per_group(base, change):      # 80 percent power, 5 percent significance
    return round(2 * (1.96 + 0.84) ** 2 * base * (1 - base) / change ** 2)

for day, a, b in (("day 1", .448, .442), ("day 7", .190, .182)):
    z, p, (lo, hi) = compare(44_700, a, 45_489, b)
    print(f"{day}: z {z:.2f}  p {p:.4f}  difference {lo:+.2%} to {hi:+.2%}")
print("players per group to see 1 point at 19%:", players_per_group(.19, .01))
assert compare(44_700, .190, 45_489, .182)[1] < 0.01
```

The day-seven result is clear and the day-one result is not at the usual threshold, so the usual reading is to leave the gate at 30. The lesson is modest: a later barrier did not help, against intuition. It does not prove that waiting is good.

**Plan on one page**: question, change, who is included, main metric, metrics that must not get worse (crashes, refunds, complaints), smallest difference worth acting on, group size, end date, and what you will do for each outcome.

**Before reading results** check that the groups have the expected sizes. A skewed split means that something is wrong with the assignment, and the result cannot be used. Then look once, at the planned end.

## Trade-offs
- **Speed vs certainty**: stopping early saves time and invents winners.
- **Many small tests vs few bold ones**: small tests polish; bold ones teach.
- **Local vs global best**: testing step by step climbs the nearest hill, and never finds another.
- **Privacy vs detail**: collect what the question needs, with consent where the law asks for it.

## Gotchas
- Checking every morning and stopping on the first good day.
- Cutting data into segments until something is significant.
- Testing on new players and applying the change to veterans.
- Different prices for the same item: legal and reputational risk, and players talk.
- Friends in different groups who compare, or affect each other in multiplayer.

## Related
- [[playtesting-and-metrics]] - funnels, telemetry and observation.
- [[player-research-methods]] - finding the why behind the number.
- [[retention-and-session-design]] - what retention measures.
- [[probability-and-game-math]] - the statistics underneath.
- [[live-service-and-seasons]] - where most tests are run.

## References
- Cookie Cats A/B test project (DataCamp): https://datacamp.com/projects/184
- Analysis of the Cookie Cats data (Analytics Vidhya): https://medium.com/analytics-vidhya/ab-testing-in-game-analyze-using-pty-cb82927d8422
- "A/B testing Cookie Cats" (Virtual World Economies): https://virtualworldseconomies.substack.com/p/ab-testing-cookie-cats-mobile-game
- "A/B testing explained", on sample-ratio checks, bootstrap and power (Towards Data Science): https://towardsdatascience.com/ab-testing-explained-three-methods-one-082-point-retention-drop/
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
