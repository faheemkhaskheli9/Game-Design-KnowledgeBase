---
title: Stealth design
category: mechanics
tags: [stealth, ai, detection, vision-cone, light, sound, infiltration, level-design]
use_cases:
  - "how do I make sneaking fun and fair?"
  - "players get spotted and do not understand why"
  - "every failed stealth attempt ends in a reload"
status: draft
last_verified: 2026-12-25
sources:
  - https://www.pcgamer.com/uk/stealth-game-design-mark-of-the-ninja/
  - https://gamedeveloper.com/design/-i-mark-of-the-ninja-i-s-five-stealth-design-rules
  - https://www.gamedeveloper.com/design/reinventing-stealth-in-2d-with-i-mark-of-the-ninja-i-
  - https://www.gdcvault.com/play/1017791/
---

# Stealth design

## Summary
Stealth is a planning game about information: the player watches, forms a plan, and acts while the guards know less than they
do. It works when players can read exactly what guards perceive and can recover when a plan slips. This topic covers detection
rules, feedback, recovery from mistakes, and level layout for sneaking.

## Key concepts
- **Show the simulation.** Players can only plan around rules they can see. *Mark of the Ninja* made light binary: you are hidden or you are not, with no guessing about half-shadow.
- **Do not fight player intent.** Another of Nels Anderson's points about that game: controls and rules should help the player do what they meant to. A slip caused by sticky cover feels like the game cheating.
- **States, not a switch.** Unaware, suspicious, searching, alert. Suspicion is the most interesting state, because the player can still act.
- **Sound is a tool.** Noise should be something the player spends, by throwing, knocking or running, and not only a penalty.
- **Getting out is part of the game.** If being seen always means failure, players learn to reload and never improvise.

## When to use / scenarios
- The game is about infiltration, hunting, or being weaker than the enemies.
- Testers say "how did he see me?" or save before every guard.
- Players clear every room the same way, usually by knocking out everyone.
- When NOT to use it: a single forced stealth level in an action game, where none of the tools or feedback exist. Make it optional or drop instant failure.

## How it works / example
**Detection model that players can learn**

| Input | Rule | What the player sees |
|---|---|---|
| Sight | Cone with a near zone (instant) and a far zone (fills a meter) | Cone on demand; meter over the guard that shows direction |
| Light | Lit or hidden, no percentage | Character visibly changes when hidden |
| Noise | Each action has a radius | Ring drawn at the real radius |
| Memory | Guard walks to the last place it noticed something | Ghost or marker at that place |
| Decay | Suspicion drops after a search ends | Guard speaks and returns to its route |

The marker for "where they think you are" does the most work: it turns a mistake into a new plan, because the player can lead
guards to a place and leave.

**Room checklist**
1. A safe spot at the entrance from which most of the room can be observed.
2. Two routes at least, each favouring a different tool.
3. Patrols that overlap for a short, readable gap.
4. A hiding place near every risky crossing, so that a slip has an answer.
5. Something optional in the hardest corner.

**Test**: ask a tester to say their plan aloud before moving. If they cannot, the room hides information. If the plan is
always the same, the room lacks options.

## Trade-offs
- **Clarity vs tension**: full information makes a puzzle; less makes fear. Horror wants less ([[horror-design]]).
- **Forgiving vs strict detection**: a forgiving meter helps improvisation; experts want strict. A difficulty option can change the far zone and leave the rules alone.
- **Combat as fallback**: strong combat makes stealth optional; weak combat makes detection feel fatal. Let players escape more easily than win.

## Gotchas
- Guards that see through cover the player believed was solid, or behind their own backs in an alerted state.
- Scoring only "never seen": it rewards reloading.
- Waiting as the main activity. If players stand still for a full patrol cycle, shorten the route or add a way to change it.
- Alert states that never end, so the only sensible answer is to restart.
- Bodies nobody ever finds, which removes the cost of clearing the level.

## Related
- [[enemy-and-npc-behaviour]] - perception, memory and searching.
- [[level-design-and-pacing]] - sight lines, routes and rest points.
- [[emergent-systems-and-immersive-sims]] - tools that combine for more than one solution.
- [[horror-design]] - hiding when the aim is fear and not control.
- [[saving-checkpoints-and-failure]] - keeping failure from becoming a reload habit.

## References
- Nels Anderson on stealth and Mark of the Ninja (PC Gamer): https://www.pcgamer.com/uk/stealth-game-design-mark-of-the-ninja/
- "Mark of the Ninja's five stealth design rules" (Game Developer): https://gamedeveloper.com/design/-i-mark-of-the-ninja-i-s-five-stealth-design-rules
- "Reinventing stealth in 2D with Mark of the Ninja" (Game Developer): https://www.gamedeveloper.com/design/reinventing-stealth-in-2d-with-i-mark-of-the-ninja-i-
- GDC Vault, Mark of the Ninja session: https://www.gdcvault.com/play/1017791/
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
