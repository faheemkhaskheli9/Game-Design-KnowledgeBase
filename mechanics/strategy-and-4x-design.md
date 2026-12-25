---
title: Strategy and 4X design
category: mechanics
tags: [strategy, 4x, rts, turn-based, tactics, civilization, old-world, late-game, ai]
use_cases:
  - "my 4X late game is a chore"
  - "how do I stop players from finding one optimal strategy?"
  - "how many units or actions should a player manage per turn?"
status: draft
last_verified: 2026-12-25
sources:
  - https://media.gdcvault.com/GD_Mag_Archives/GDM_March_2011.pdf
  - https://www.designer-notes.com/?cat=4
  - https://gdcvault.com/play/1027656/My-Elephant-in-the-Room
  - https://www.gamedeveloper.com/press-release/soren-johnson-delivers-my-elephant-in-the-room-an-old-world-postmortem-at-gdc-2022
---

# Strategy and 4X design

## Summary
Strategy games ask players to plan with limited resources against others who do the same. They fail in familiar ways: one best
opening, a winner decided long before the end, or a late game that is all upkeep. This topic covers where decisions come from
in real-time, turn-based and 4X games, and how to keep them interesting to the final turn.

## Key concepts
- **Players optimise the fun away.** Soren Johnson's "Water Finds a Crack" makes the point that players will take the most efficient path even when it is dull. The designer must close it or make the efficient path the interesting one.
- **Scarcity makes strategy.** Something must always run out: time, attention, actions, land or money.
- **Attention is a resource too.** In real time it is what you click; in turn-based games it is what you must review each turn.
- **An action budget scales better than an action per unit.** *Old World* gives the player a shared pool of orders to spend on any unit, so a bigger army does not mean a proportionally longer turn.
- **Scouting is a mechanic.** Counters only work if the enemy's plan can be discovered in time.
- **Ends matter.** A game that is decided must finish soon after.

## When to use / scenarios
- Players stop before the end although they are winning.
- Turns take minutes and contain no real decision.
- Every expert plays the same opening.
- When NOT to use it: if the appeal is watching a system run, look at [[management-and-simulation-games]], where opponents and victory matter less.

## How it works / example
**Decision density over a campaign.** Write down, for a sample turn in each phase, how many actions the player takes and how many had
a real alternative.

| Phase | Actions | With a real alternative | Typical fix |
|---|---|---|---|
| Early (turns 1 to 20) | 3 | 3 | None: protect this |
| Middle (21 to 80) | 15 | 6 | Queues, governors, fewer but larger choices |
| Late (81 on) | 60 | 5 | Shared action pool, merged units, an earlier end |

If real choices stay flat while clicks grow, the game needs fewer things to manage, not more content.

**Three places to put strategy**
- **Real time**: tension between economy, army and information, under attention pressure. The question is what you ignore.
- **Tactics**: few units, dense maps, visible odds. The question is position and order of actions.
- **4X**: overlapping long plans. The question is which race you give up.

**Counters without rock-paper-scissors tables.** Prefer counters that follow from traits (range, speed, area, cost) over a hidden
"+50 percent against cavalry". Traits can be read from the battlefield and combined with terrain.

**Finishing a won game.** Offer victory conditions that trigger at dominance, let the AI surrender or unite against the leader, and
shorten the last act. Check [[feedback-loops-and-snowballing]] before adding catch-up bonuses.

## Trade-offs
- **Honest AI vs strong AI**: bonuses are cheap and players resent hidden ones. State what each difficulty level changes.
- **Asymmetric factions**: replay value against balance work that grows with each pair.
- **Automation**: saves clicks, but if players automate a system happily, consider removing it.
- **Visible vs hidden maths**: visible odds let people plan; they also move play into the calculator.

## Gotchas
- Adding a system to fix a dull late game. It adds upkeep to a game already drowning in it.
- Punishing expansion so hard that sitting still is correct.
- Units with a use so narrow that nobody builds them after the first campaign.
- Testing the opening a thousand times and the ending ten.
- Showing 95 percent to people who will remember the miss. See [[randomness-and-luck]].

## Related
- [[feedback-loops-and-snowballing]] - why games are decided early.
- [[meaningful-choices]] - what makes an alternative real.
- [[game-balance]] - openings, factions and dominant strategies.
- [[management-and-simulation-games]] - the peaceful relative.
- [[enemy-and-npc-behaviour]] - opponents that act with a plan.

## References
- Soren Johnson, "Water Finds a Crack" (Game Developer Magazine, March 2011): https://media.gdcvault.com/GD_Mag_Archives/GDM_March_2011.pdf
- Soren Johnson, Designer Notes: https://www.designer-notes.com/?cat=4
- GDC 2022, "My Elephant in the Room": Old World postmortem: https://gdcvault.com/play/1027656/My-Elephant-in-the-Room
- Announcement of the same talk (Game Developer): https://www.gamedeveloper.com/press-release/soren-johnson-delivers-my-elephant-in-the-room-an-old-world-postmortem-at-gdc-2022
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
