---
title: World buildings from the player's building pieces
category: process
tags: [modular, building, base-building, crafting, lod, hlod, occlusion, godot, cities]
use_cases:
  - "make towns out of the same pieces the player can craft"
  - "modular buildings cost too many draw calls"
  - "players want to build what they see in the world"
  - "town houses are solid blocks nobody can enter"
status: draft
last_verified: 2026-12-25
sources:
  - https://docs.godotengine.org/en/4.4/tutorials/3d/mesh_lod.html
  - https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html
  - https://docs.godotengine.org/en/4.6/tutorials/performance/optimizing_3d_performance.html
  - https://forums.unrealengine.com/t/optimization-for-cities-with-modular-static-meshes/2586553
  - https://dev.epicgames.com/documentation/unreal-engine/world-partition---hierarchical-level-of-detail-in-unreal-engine
---

# World buildings from the player's building pieces

## Summary
Write every town house as a list of the same grid pieces a player crafts, then merge each house into one mesh to draw it. The world becomes a catalogue of things the player can build, houses can be entered, and one set of piece models is maintained.

## Key concepts
- **Blueprint:** a building as data: rooms, a letter per wall cell, a roof kind, furniture.
- **Same rules:** a test runs each blueprint through the player's placement rules, so nothing in the world is unbuildable.
- **Merge per building:** author in pieces, draw as one mesh with one surface per material.
- **Far look per piece:** a simple version of each piece, merged the same way, is the building's level of detail.
- **True size:** never scale a building; a stretched house is not made of the player's pieces.

## When to use / scenarios
- The game has crafting and base building, and towns the player walks through.
- Not when landmarks need unique sculpted shapes: keep those as set pieces.

## How it works / example
One floor of a cottage two cells wide, front wall with a window and a door:

```python
floor = {"front": "WD", "back": "#W", "left": "W#", "right": "#W"}
pieces = {"#": ["wall"], "W": ["window_frame", "window"], "D": ["door_frame", "door"]}
placed = [p for side in floor.values() for cell in side for p in pieces[cell]]
assert placed.count("door") == 1 and placed.count("window") == 4
```

Steps that worked in one Godot project:

1. Expand the blueprint to the same records a player's base is saved as.
2. Append each piece's cached vertices, turned and moved, into one array per material.
3. Append the far looks after them and register their indices as the mesh's level of detail.
4. Collide with the pieces' own boxes, minus open doors, so doorways are open.
5. Do steps 1-3 on a worker thread; only the upload happens on the main thread.

## Trade-offs
- Detailed pieces make heavy houses: one two-room house went from about 300 triangles to over 20,000, so the far look is not optional.
- A MultiMesh is culled, and picks its level of detail, as a whole; split a city into tiles.
- Grid pieces give up odd angles and unique silhouettes; vary tier, roof and height instead.

## Gotchas
- A worker that holds a lock must not ask the renderer for anything, or it can deadlock with a main thread waiting on that lock.
- Old layouts were spaced for smaller houses: check overlaps with doors, stalls and walking paths.
- Grass grows through real floors; clear it under each one.
- Slopes show under a floor: stand the house on the highest ground below it and let foundations reach down.

## Related
- [[settlement-expansion-and-terrain]] - where such houses are placed.
- [[realistic-3d-rendering]] - materials and light for the piece models.
- [[art-style-cohesion]] - one kit keeps world and player buildings alike.
- [[harvestable-instanced-forests]] - the same promise for trees.

## References
- Godot documentation: mesh level of detail, visibility ranges, optimizing 3D performance.
- Epic Games, "World Partition - Hierarchical Level of Detail".
- Unreal Engine forum, "Optimization for cities with modular static meshes".
