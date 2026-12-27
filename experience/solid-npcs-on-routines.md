---
title: Solid NPCs on scheduled routines
category: experience
tags: [npc, crowd, collision, avoidance, steering, navmesh, routine, open-world, immersion, godot]
use_cases:
  - NPCs walk through buildings, each other or the player
  - townsfolk follow a daily schedule but look like ghosts
  - choose between a navmesh, grid A* and local steering for villagers in a streamed or buildable world
status: draft
last_verified: 2026-12-25
sources:
  - https://docs.godotengine.org/en/4.7/tutorials/navigation/navigation_introduction_2d.html
  - https://docs.godotengine.org/en/4.2/tutorials/navigation/navigation_using_navigationmeshes.html
  - https://www.arxiv.org/pdf/2602.04130
---

# Solid NPCs on scheduled routines

## Summary
How to make ambient townsfolk respect walls, one another and the player without giving up a cheap, time-driven
schedule. A figure placed on a timetable passes through whatever is in the way, which breaks the illusion at once.

## Key concepts
- **Routine gives the goal, body does the walking.** Keep the schedule a pure function of time, and let the figure
  chase that point with collision, a little faster than its pace so it catches up after a detour.
- **Avoidance is not pathfinding.** In Godot, avoidance obstacles only change an agent's velocity; its path ignores them.
- **People on their own layer.** Camera, aim and interaction rays can then ignore a crowd that still blocks bodies.
- **Give way to the player.** A solid crowd needs a rule that it steps aside, or it can shut the player in.

## When to use / scenarios
- Villagers, guards and caravans that move on a clock in a world that streams or that the player builds in.
- Not for enemies that must find a way through a maze: use a navmesh or grid path there.

## How it works / example
| Method | Good at | Weak at |
|---|---|---|
| Navmesh | long routes, concave buildings | rebakes when the world changes; geometry parsing runs on the main thread |
| Grid A* | small fixed towns | memory and upkeep over a large streamed map |
| Local steering | any world, no upkeep | dead ends |

Local steering that holds up in a village: test the next step with a capsule; if blocked, try turns of 35, 70, 105 and
140 degrees on one remembered side, then the other. Remembering the side stops dithering at a corner.

## Trade-offs
- Solid people cost physics queries. Query only for figures that move, and less often with distance.
- Stopping short of a taken spot looks natural; insisting on the exact point makes figures orbit it.

## Gotchas
- Hand-placed homes and work spots often lie inside a building. Resolve them to the nearest free ground.
- Several NPCs given one work spot stack up on arrival: spread them on a ring round it.
- A shape sweep can ignore bodies it already overlaps, so a figure once inside a wall never notices. Test the end
  position of a short step instead.
- After sleeping or loading, place figures directly; otherwise the whole town is seen walking to catch up.
- A 2026 crowd paper reports that reciprocal velocity obstacles become unstable at high density.

## Related
- [[settlement-expansion-and-terrain]] - where the houses these people walk round come from.
- [[game-feel-and-juice]] - the player's side of contact and response.

## References
- Godot docs, navigation overview: avoidance obstacles do not affect pathfinding.
- Godot docs, using navigation meshes: runtime bakes parse geometry on the main thread.
- arXiv 2602.04130 (2026): crowd pathfinding, RVO instability at high density.
- The gotchas on home spots, shared work spots and shape sweeps were observed while fixing a village in Godot 4.7.
