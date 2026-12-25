---
title: Boss design
category: mechanics
tags: [boss, encounter, phases, telegraph, difficulty, climax, action, mastery]
use_cases:
  - "how do I design a boss fight that feels earned?"
  - "my boss is just a big enemy with a lot of health"
  - "players call a boss cheap or give up on it"
status: draft
last_verified: 2026-12-25
sources:
  - https://www.gamedeveloper.com/design/boss-battle-design-and-structure
  - https://www.gamedeveloper.com/design/7-memorable-boss-fights-that-every-developer-should-study
  - https://www.gamedeveloper.com/design/3-elements-that-every-great-boss-fight-needs
  - https://gamedeveloper.com/design/opinion-boss-design---tips-from-a-combat-designer
---

# Boss design

## Summary
A boss is an exam with a story attached. It asks the player to use what the last stretch of the game taught, under more
pressure, and lets them feel how much they have improved. This topic covers what a boss should test, how to structure its
phases, and how to tell a hard boss from an unfair one.

## Key concepts
- **Test taught skills.** Mike Stout frames the boss as a test of mastery over skills the player already has. A boss that needs a brand-new skill is a tutorial with a health bar.
- **One idea per boss.** Name it in a sentence: "the arena shrinks", "it copies your last move". Everything else in the fight supports that sentence.
- **Phases change the question.** A new phase should make an old answer incomplete, not just raise damage and speed.
- **Readable, then fast.** Every attack needs a tell, a danger window and a recovery the player can use. Difficulty comes from combining known attacks, not from hiding them.
- **Pacing is part of the design.** Introduction, escalation, a moment of relief, a finish. A flat fight feels long whatever its length.
- **The retry is content.** Most players will see the first phase many times, so it must be quick to reach and still engaging the tenth time.

## When to use / scenarios
- The end of a world, chapter or skill arc needs a peak.
- Playtesters win without understanding how, or lose without knowing why.
- A fight drags: the player has solved it, and the health bar has not noticed.
- When NOT to use it: if the game teaches no combat or timing skills, end on a hard puzzle, chase or choice instead. A combat boss in a stealth or social game tests something players did not sign up for.

## How it works / example
**Design sheet for one boss: the Bell Warden** (the area taught dodging, and hitting switches while under fire)

| Beat | What happens | What it tests |
|---|---|---|
| Entrance | Rings a bell; the shockwave breaks a pillar | Nothing yet: it shows the main attack safely |
| Phase 1 | Shockwave, then a slow overhead swing | Dodge timing, one attack at a time |
| Turn | The player's hit knocks the bell loose | Reward: the player causes the change |
| Phase 2 | Bell swings across the arena; same two attacks | Position and timing together |
| Relief | Warden stunned while reattaching the bell | Free damage, time to heal |
| Phase 3 | Shockwaves in pairs, fewer pillars left | The whole skill, with less safety |
| Finish | Player rings the bell using the switch skill | The other taught skill, as the payoff |

**Tuning order.** Fix readability first, then recovery windows, then damage, and health last. Set health so that a player who
has understood the fight finishes soon after, because the rest is repetition.

**What to log**: attempts per player, the phase they died in, the attack that killed them, and attempts until they quit. One
attack causing most deaths is usually a missing tell. Deaths spread evenly mean the fight is honestly hard.

**Reference fights.** Ganon in the *Zelda* series and GLaDOS in *Portal* are commonly studied because the finale reuses the
game's own verbs: sword and items in one, portals in the other.

## Trade-offs
- **Spectacle vs control**: scripted moments impress once and get in the way on the tenth try. Make them skippable or interactive.
- **Checkpoints between phases vs one run**: checkpoints cut frustration; a single run gives a bigger release. Decide by how long phase 1 takes.
- **Puzzle boss vs endurance boss**: a puzzle boss is memorable and weak on replay; an endurance boss replays well and may feel generic.
- **Optional vs mandatory**: optional bosses can be far harder, because nobody is stuck behind them.

## Gotchas
- Immunity that ignores the player's build: hours of investment in poison, then a boss that cannot be poisoned.
- Adding small enemies to cover for a boss with too little to do.
- A long walk, cutscene or loading screen before every attempt. It turns difficulty into punishment.
- Balancing on the team's own skill after months of practice on that fight.
- A final phase that introduces an instant kill nobody has seen, ending the best attempt of the evening.

## Related
- [[combat-and-encounter-design]] - tells, roles and arena basics that a boss builds on.
- [[melee-combat-and-frame-data]] - startup and recovery windows for boss attacks.
- [[flow-and-difficulty-curves]] - where the peak belongs in the curve.
- [[saving-checkpoints-and-failure]] - how far back a defeat should send the player.
- [[enemy-and-npc-behaviour]] - choosing the next attack without looking random or robotic.

## References
- Mike Stout, "Boss Battle Design and Structure" (Game Developer, 2010): https://www.gamedeveloper.com/design/boss-battle-design-and-structure
- "7 memorable boss fights that every developer should study" (Game Developer): https://www.gamedeveloper.com/design/7-memorable-boss-fights-that-every-developer-should-study
- "3 elements that every great boss fight needs" (Game Developer): https://www.gamedeveloper.com/design/3-elements-that-every-great-boss-fight-needs
- "Boss design: tips from a combat designer" (Game Developer): https://gamedeveloper.com/design/opinion-boss-design---tips-from-a-combat-designer
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
