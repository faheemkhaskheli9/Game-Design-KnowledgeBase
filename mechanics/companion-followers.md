---
title: Companion and follower behaviour
category: mechanics
tags: [companion, follower, ally, escort, npc, ai, catch-up, retreat, status, pathfinding, minecraft]
use_cases:
  - "followers get lost or stuck and players have to go back for them"
  - "players cannot tell what their companions or workers are doing, or why they stopped"
  - "allies get in the way, die too easily during an escort, or chase work and fights away from the player"
status: draft
last_verified: 2026-12-24
sources:
  - https://bugnet.io/blog/how-to-fix-companion-or-follower-ai-getting-stuck
  - https://www.strayspark.studio/blog/companion-ai-ue5-orders-formation-assist
  - https://gamedeveloper.com/design/a-good-companion---balancing-emotions-and-practicality-when-designing-companion-characters
---

# Companion and follower behaviour

## Summary
How followers that walk, work and fight beside the player should keep up, choose
work, retreat and explain themselves. It solves the most common complaint about
companions: that they are a chore to look after.

## Key concepts
- **Follow and idle radius.** One distance starts the follower moving, a smaller
  one lets it rest, so it does not jitter.
- **Recovery teleport.** A fallback for a follower that is too far, stuck, or cut
  off by a load boundary. Walking stays the default.
- **Leash on work.** Past a set distance from the player, keeping up beats the
  current job or fight.
- **Reason, not state.** "No ore in reach" helps; "working" does not.

## When to use / scenarios
- Players press a recall button often, or lose followers for good.
- A worker looks broken when it only has nothing to do.
- Not for units the player commands as an army: use orders and formations there.

## How it works / example
Rules used for villager followers in a Minecraft mod (design choices from that
project, not measured optima):

| Situation | Rule |
|---|---|
| More than 24 blocks behind | Teleport to walkable ground near or below the owner |
| No ground there (sea, void) | Keep the follower loaded and wait |
| Work without a fixed post | Only targets within 12 blocks of the owner |
| Target cannot be reached | Skip it for 30 seconds, try the next nearest |
| Below 30% health | Fall back and heal until 60%; the gap stops flip-flopping |
| Enemy within 4 blocks while hurt | Fight: it is cornered |

## Trade-offs
- **Walking to work or working at range.** Walking reads as alive but is slower
  and needs path checks; range is reliable but looks like magic.
- **Automatic retreat or fighting to the death.** Retreat suits permanent death;
  disposable summons can fight on.

## Gotchas
- A single retreat threshold makes a follower step in and out of the fight. Use two.
- Retrying a lost follower forever reloads the same area again and again. Remember
  the ones that are tied up or gone.
- Moving a worker's output somewhere hidden looks like a bug to a player who has
  not unlocked that storage yet. Leave it on the ground until they have.

## Related
- [[companion-stances]] - when a companion may start a fight and how far it may chase.
- [[enemy-and-npc-behaviour]] - how NPCs pick and signal actions.
- [[settlement-expansion-and-terrain]] - villagers that live and build on their own.

## References
- [How to fix companion or follower AI getting stuck](https://bugnet.io/blog/how-to-fix-companion-or-follower-ai-getting-stuck) - recovery teleport near the player, off-screen if possible.
- [Companion AI in UE5](https://www.strayspark.studio/blog/companion-ai-ue5-orders-formation-assist) - past a set distance the companion breaks off combat and catches up.
- [A Good Companion](https://gamedeveloper.com/design/a-good-companion---balancing-emotions-and-practicality-when-designing-companion-characters) - poor combat behaviour as a common player complaint.
