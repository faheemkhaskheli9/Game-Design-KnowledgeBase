---
title: Racing game design
category: mechanics
tags: [racing, rubber-banding, handling, track-design, ai-drivers, driving, arcade, simulation]
use_cases:
  - "how do I keep races close without obvious rubber-banding?"
  - "arcade or simulation handling?"
  - "my tracks are boring to drive"
status: draft
last_verified: 2026-12-25
sources:
  - https://gamedeveloper.com/design/the-pure-advantage-advanced-racing-game-ai
  - https://gamedeveloper.com/design/rubber-banding-as-a-design-requirement
  - https://content.iospress.com/articles/icga-journal/icg220207
  - https://giantbomb.com/wiki/Concepts/Rubber_Band_AI
---

# Racing game design

## Summary
Racing games are about judging speed: how late to brake, how much grip is left, when to risk a pass. A race also needs other cars
nearby, which is where rubber-banding comes in. This topic covers handling, track rhythm and opponents that keep the race close
without making it feel false.

## Key concepts
- **Handling first.** Steering must be satisfying alone on an empty track. Decide what happens at the limit of grip, because that is where players live.
- **Arcade and simulation are promises.** Arcade rewards bold play and forgives; simulation rewards precision and consistency. Mixed signals annoy both groups.
- **A corner is a sentence.** Brake, turn in, touch the inside, accelerate out. Visibility and markers let the player plan it.
- **Rubber-banding** adjusts opponents by their distance from the player. It keeps races close, and it destroys trust when it is visible.
- **Skill, not speed, is the honest dial.** Slower opponents should brake earlier and make mistakes, not drive the same line with a weaker engine.

## When to use / scenarios
- Races are decided on the first lap, or the leader is always caught on the last.
- Testers complain that the computer cheats.
- Players hit walls without knowing how they could have avoided it.
- When NOT to use it: time trials, ranked online races and simulation leagues should have no hidden help of any kind.

## How it works / example
**Gentle pacing instead of a rubber band.** Limit the help, fade it near the end, and leave a dead zone where nothing happens.

```python
def pace(gap_m, progress, max_help=0.04, dead=40, full=250):
    """gap_m > 0: opponent is ahead of the player. Returns a pace multiplier."""
    size = max(0, abs(gap_m) - dead) / (full - dead)
    strength = min(1, size) * max_help
    if progress > 0.8:                       # the last fifth is raced for real
        strength *= max(0, (1 - progress) / 0.2)
    return 1 - strength if gap_m > 0 else 1 + strength

for gap, prog in ((20, .5), (150, .5), (400, .5), (-400, .5), (-400, .95)):
    print(gap, prog, round(pace(gap, prog), 3))
assert pace(20, .5) == 1 and pace(-9999, 1.0) == 1
```

Apply the multiplier to braking points and mistakes before top speed. A rival who brakes late to catch up looks brave; one who
passes at an impossible speed on the straight looks fake.

**Track rhythm sheet**

| Section | Speed | Feeling | Passing chance |
|---|---|---|---|
| Long straight | High | Anticipation | Slipstream |
| Tight hairpin | Low | Commitment | Brake later |
| Fast sweeps | High | Flow | Rare |
| Technical section | Medium | Concentration | Force a mistake |
| Shortcut or split | Varies | Choice | Risk against time |

Alternate tension and flow, and end with a place where a pass is possible before the line.

## Trade-offs
- **Close races vs earned leads**: help makes races tight and lowers the value of driving well. Offer a pure mode.
- **Items**: they give the last driver a role and take control away from the first. Scale strength by position, with care for the leader's patience.
- **Assists**: braking and steering help open the genre; show which are active, so players can grow out of them.
- **Damage**: consequences add weight and end races early.

## Gotchas
- Opponents that ignore the player's car and drive through the racing line like a train.
- A camera with too little sense of speed, answered by making the cars faster and the track unreadable.
- Upgrades that make old events trivial, or without which new ones cannot be won.
- Punishing a crash with ten seconds of standing still.
- Different physics for the AI, visible at the first collision.

## Related
- [[game-feel-and-juice]] - speed, weight and impact.
- [[feedback-loops-and-snowballing]] - catch-up rules in general.
- [[camera-and-controls]] - field of view and steering input.
- [[enemy-and-npc-behaviour]] - believable mistakes.
- [[level-design-and-pacing]] - rhythm and visibility.

## References
- "The pure advantage: advanced racing game AI" (Game Developer): https://gamedeveloper.com/design/the-pure-advantage-advanced-racing-game-ai
- "Rubber-banding as a design requirement" (Game Developer): https://gamedeveloper.com/design/rubber-banding-as-a-design-requirement
- ICGA Journal article on rubber-banding in racing games: https://content.iospress.com/articles/icga-journal/icg220207
- Rubber band AI (Giant Bomb wiki): https://giantbomb.com/wiki/Concepts/Rubber_Band_AI
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
