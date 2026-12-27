---
title: NPC labour, seen and unseen
category: mechanics
tags: [npc, simulation-lod, colony-sim, settlement, resource-gathering, construction, reservation, open-world]
use_cases:
  - villagers should really gather wood and build houses, not mime it
  - an economy that runs as numbers off screen has to match what the player sees on screen
  - several workers walk to the same tree
status: draft
last_verified: 2026-12-27
sources:
  - https://bitqueststudio.itch.io/colony-sim/devlog/1018361/colony-sim-engine-devlog-2-skills-quotas-and-resource-management
  - https://www.answeroverflow.com/m/1046837083672694814
  - https://ojs.aaai.org/index.php/AIIDE/article/download/5219/5075/8317
  - https://publications.scss.tcd.ie/theses/diss/2016/TCD-SCSS-DISSERTATION-2016-055.pdf
---

# NPC labour, seen and unseen

## Summary
How to let villagers gather and build for real where the player looks, while every other settlement advances as
cheap numbers. One ledger holds the truth; visible trips are an early payment into it, so nothing counts twice.

## Key concepts
- **One ledger.** Stock, building progress and finished buildings are saved data. Figures and meshes only show it.
- **Seen work is subtracted from the abstract tick.** A load carried home counts at once, and the day's end adds
  only what is left of that day's quota.
- **Reservation.** A target belongs to one worker until the trip ends, so two never walk to the same tree.
- **Trips are transient.** Do not save them. A reload starts new trips; what was delivered stays delivered.

## When to use / scenarios
- Many settlements, one visible at a time, with an existing daily economy tick.
- Not for a colony sim where every worker is always on screen: simulate each of them directly.

## How it works / example
A village needs 30 wood and 16 builder trips for a cottage. Unseen, one daily step adds the wood and 18 trips.
Seen, a woodcutter walks out, chops, carries 2 wood home, and a builder adds 1 trip; if 6 trips were made by hand,
the day's end adds 12. The building is drawn in a few stages picked from trips done / trips needed.

## Trade-offs
- If hand work beats the daily quota, a watched village grows faster. Tune trip length and load, or cap it.
- More build stages look better but each needs a mesh; compose them off the main thread.

## Gotchas
- Credit work only if the figure really reached the spot, and avoid an unreachable target for a while.
- After sleep or a load, drop trips instead of crediting the skipped time.
- Keep trees off building lots, and keep lots clear of landmarks and of what the player built.
- Choose targets whose path does not cross a building site, or a worker gets walled in.
- Let a trip finish at dusk before the worker goes home, or a distant figure pops back.

## Related
- [[solid-npcs-on-routines]] - how the figures walk round what stands in the way.
- [[settlement-expansion-and-terrain]] - where the new buildings can go.

## References
- Bitquest devlog (colony sim engine): skills, quotas and resource management.
- Answer Overflow thread: reserving resources so workers do not collide.
- AIIDE paper and TCD dissertation (2016): levels of detail for simulated characters.
- The gotchas were observed while building a self-growing village in Godot 4.7.
