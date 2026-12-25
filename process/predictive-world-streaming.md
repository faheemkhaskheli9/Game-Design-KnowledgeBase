---
title: Predictive world streaming
category: process
tags: [streaming, open-world, chunks, lod, pop-in, prefetch, traversal, performance, godot]
use_cases:
  - "The player sees low-detail ground or empty terrain when moving fast"
  - "Terrain and objects pop in right in front of the player"
  - "Decide whether to load chunks ahead of the player's movement"
  - "Fast travel, mounts or flying outrun the world streamer"
status: draft
last_verified: 2026-12-25
sources:
  - https://app.cinevva.com/blog/2026-02-25-open-world-browser-part-04-streaming-before-fancy.html
  - https://arxiv.org/pdf/2610.28827
  - https://codeberg.org/LucasTHCR/ViewDistanceTweaks/wiki/Predictive-Preloading
---

# Predictive world streaming

## Summary
A streamed world loads chunks around the player. Basic streaming loads by distance
alone, so a fast player can reach a chunk before its detail is ready and sees
pop-in or coarse ground. Predictive streaming shifts the load point ahead along
the player's movement, scaled by speed, and cancels requests the player has
turned away from. Only add it once you have measured that the player outruns
the streamer.

## Key concepts
- **Speed-scaled lead.** Load around a point ahead of the player:
  `center = position + velocity * lead_seconds`, capped to a maximum distance.
  Standing still, it falls back to plain distance streaming.
- **Priority, not just inclusion.** Rank queued chunks by distance to the predicted
  point, so the chunks the player is heading into build first.
- **Cancel stale work.** When the player turns, drop queued builds that are now
  behind them instead of finishing them.
- **Evidence first.** Count frames where the player stands on a chunk whose
  detail is not ready (coarse-underfoot frames). If that count is zero, prediction
  adds complexity for no visible gain.

## When to use / scenarios
- Mounts, sprinting, gliding, flying or vehicles move the player faster than
  chunks build.
- Playtest captures show pop-in or low-detail ground ahead of the player.
- Not when chunk builds take a small fraction of the time the player needs to
  cross a chunk. Then plain distance streaming is enough.
- Not as a fix for hitches. It changes what loads, not how long each step takes.
  See [[hitch-attribution-and-frame-budgets]].

## How it works / example
Case from a streamed action-RPG in Godot 4: the plan had predictive streaming
as a likely win. The check came first. Chunk builds took 70-100 ms of work against
about 10 seconds for the player to cross a chunk on foot, and a world walk
recorded zero coarse-underfoot frames and no pop-in. So the feature was put on
hold, and the effort went into splitting the spawn steps that caused hitches.
It comes back if a faster traversal mode (flying, mounts) produces
coarse-underfoot frames.

Minimal predicted center (pseudo-GDScript):

```
func stream_center(pos: Vector3, vel: Vector3) -> Vector3:
    var lead := vel * LEAD_SECONDS
    if lead.length() > MAX_LEAD_M:
        lead = lead.normalized() * MAX_LEAD_M
    return pos + lead
```

## Trade-offs
- **Lead time.** A long lead loads further ahead but wastes work when the player
  turns. A short lead wastes little but helps only a little.
- **Memory vs. readiness.** Loading a wider cone ahead keeps more chunks in
  memory. Fine on PC, tight on consoles and mobile.
- **Cancel cost.** Cancelling half-built chunks wastes the work done so far, while
  finishing them delays the chunks that matter.

## Gotchas
- Predicting from raw velocity during a dodge or knockback makes the center jump
  around. Smooth the velocity or use the movement input.
- Teleports and fast travel need an explicit load at the destination. Prediction
  cannot cover a jump.
- Adding prediction without a coarse-underfoot or pop-in metric. You cannot tell
  whether it helped.

## Related
- [[hitch-attribution-and-frame-budgets]] - measuring and splitting the work the streamer queues.
- [[open-world-and-exploration]] - traversal speed sets how far ahead the world must be ready.
- [[playtesting-and-metrics]] - adding pop-in and coarse-ground counts to playtest telemetry.

## References
- Cinevva, open-world streaming article (2026-02-25): speed-scaled lead along the
  movement path, cancelling stale requests. https://app.cinevva.com/blog/2026-02-25-open-world-browser-part-04-streaming-before-fancy.html
- WorldStream (arXiv 2610.28827): streaming large worlds by predicted demand.
  https://arxiv.org/pdf/2610.28827
- ViewDistanceTweaks wiki (Codeberg), Predictive Preloading: loading ahead of the
  player's heading in a view-distance mod. https://codeberg.org/LucasTHCR/ViewDistanceTweaks/wiki/Predictive-Preloading
