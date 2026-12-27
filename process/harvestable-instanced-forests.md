---
title: Harvestable trees in instanced forests
category: process
tags: [foliage, harvesting, instancing, multimesh, godot, open-world, survival]
use_cases:
  - "some trees can be chopped and others are only scenery"
  - "make every tree in a dense forest harvestable without losing instancing"
  - "removing one tree from a MultiMesh"
status: draft
last_verified: 2026-12-26
sources:
  - https://docs.godotengine.org/en/4.6/tutorials/3d/using_multi_mesh_instance.html
  - https://forum.godotengine.org/t/how-to-add-collision-detection-to-multimesh-instances/24822
  - https://forums.unrealengine.com/t/what-is-the-best-way-to-make-foliage-interactable-aka-chop-trees-for-resources-like-fortnite-with-multiplayer/562658.md
  - https://forums.unrealengine.com/t/survival-tree-cutting-system/81519/8
---

# Harvestable trees in instanced forests

## Summary
Players expect a tree that looks like a harvestable tree to be one. Draw the forest as instances, give every tree a stable id and a light body, and hide only that tree's instance when it is felled.

## Key concepts
- **One rule per look:** if two trees look the same, the axe works on both.
- **Drawing and identity are separate:** the instance set draws; a small record or body knows the id.
- **Stable ids:** derive the id from the placement seed's try number, so quality presets and saves agree.
- **Save the change, not the forest:** store only felled ids and when they were felled.

## When to use / scenarios
- Survival or crafting games with dense, streamed forests.
- Not for far trees nobody can reach: billboards need no body.

## How it works / example
Two common designs:

| Design | How | Fits |
|---|---|---|
| Swap on demand | Trace hits an instance, remove it, spawn an actor there | Very large forests, felling animations |
| Light body per near tree | Bodies only in the nearest chunks, sharing one shape; each holds its instance index | Forests streamed in chunks, a few hundred trees each |

Hiding instance `i` in Godot is one call, `multimesh.set_instance_transform(i, zero_scale)`; keep the original transform to bring it back on regrowth.

## Trade-offs
- Bodies per tree are simple but add nodes to stream in and free; add a few per frame.
- Swapping keeps the scene small but needs a hit-to-index lookup and care in multiplayer.

## Gotchas
- A reach check that loops over every loaded tree grows with the forest: skip chunks out of reach first.
- A regrowth pass should look only at trees that were felled.
- Distant stand-ins drawn from the seed alone show felled trees standing again.

## Related
- [[modular-world-buildings]] - the same idea for houses: what the world shows, the player can use.
- [[core-gameplay-loop]] - gathering as the start of the loop.

## References
- Godot documentation: using MultiMeshInstance3D.
- Godot forum, "How to add Collision Detection to MultiMesh Instances?".
- Unreal Engine forum threads on interactable foliage and tree cutting.
