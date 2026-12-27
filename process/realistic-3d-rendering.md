---
title: Realistic look in 3D games
category: process
tags: [rendering, realism, pbr, normal-map, roughness, soft-shadows, ambient-occlusion, volumetric-fog, bloom, tone-mapping, agx, aces, godot]
use_cases:
  - "make the game look realistic"
  - "the 3D scene looks flat, plastic or like a prototype"
  - "which rendering features matter most for a realistic outdoor scene"
  - "choose between AgX and ACES tone mapping"
status: draft
last_verified: 2026-12-25
sources:
  - https://docs.godotengine.org/en/4.7/tutorials/3d/environment_and_post_processing.html
  - https://docs.godotengine.org/en/4.7/tutorials/3d/standard_material_3d.html
  - https://docs.godotengine.org/en/4.7/tutorials/3d/lights_and_shadows.html
  - https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2
  - https://codingquests.io/blog/how-to-make-godot-3d-look-better
  - https://www.instagram.com/reel/DhVpJ4YObnr/
  - https://forums.unrealengine.com/t/trim-sheets-vs-tileable-materials/135221
  - https://docs.godotengine.org/en/4.7/tutorials/3d/occlusion_culling.html
  - https://www.instagram.com/reel/Dg71DbWtb4q/
  - https://documentation.beamng.com/modding/materials/vehicle/common-detail/
  - https://raw.githubusercontent.com/godotengine/godot/4.7-stable/scene/resources/material.cpp
  - https://80.lv/articles/realistic-environment-look-with-ue4-speedtree
---

# Realistic look in 3D games

## Summary
"Make it realistic" is not one switch. It is a short list of separate techniques, and a scene looks fake when any of them is missing. Use this topic to audit a scene against that list and fix the weakest item first. Materials and light come before post-processing.

## Key concepts
- **Normal map:** surface detail without geometry. Godot expects the OpenGL (Y+) form.
- **Roughness map:** decides what shines. Two materials with the same roughness read as the same material.
- **Soft shadows:** sharp at the contact, softer further away. The sun is about 0.5 degrees wide seen from Earth.
- **Ambient occlusion:** darkens corners. Screen-space AO only sees what is on screen; the Godot docs prefer baked AO maps where possible.
- **Volumetric light:** thin fog that catches light shafts.
- **Emissive bloom:** glow only from values brighter than white.
- **Tone mapping:** squeezes bright light into the screen's range.

## When to use / scenarios
- A scene has good models but looks flat or plastic.
- Before buying new assets: many cheap-looking models only lack surface maps.
- NOT for a deliberately stylized game; see [[art-style-cohesion]].

## How it works / example
Audit in this order, comparing the same camera view before and after each step:

1. **Materials.** Every visible surface has normal and roughness maps. Base colour holds no painted light or shadow, stays above roughly 30-50 sRGB for dark materials and below 240 for bright ones. Metal is either on or off.
2. **Sun and sky.** A low warm sun with cool sky fill gives shape. One 2026 Godot write-up uses a sun about 30 degrees up.
3. **Indirect light.** SDFGI, reflection probes or baked light, so shade is not one flat colour.
4. **Shadows.** Sun angular size near 0.5; raise normal bias before plain bias.
5. **AO, fog, bloom.** Keep each subtle. If a player notices it, it is too strong.
6. **Tone map and grade last.** Set exposure and white, then a light colour grade.

AgX or ACES: the Godot 4.7 docs say ACES desaturates bright values for a more realistic look, and AgX keeps hues better but is the slowest option. The docs do not name a winner. Compare both on the real scene.

Two ways to afford the detail:

- **Trim sheets.** One texture holds strips (edges, mouldings, carved bands) that tile along one axis; each piece's UVs sit on the strip it needs. Plain walls, floors and beams stay on ordinary tiling textures. Two posters on the Unreal forum (2019) would use a plain tiling material for a wooden beam and make a sheet only when carvings or worked detail need one.
- **Skip what hills hide.** Grass behind a ridge is still drawn unless something culls it. One Three.js author tests every blade against the terrain horizon in a compute pass and reports over 300,000 blades skipped in a hilly scene, and no gain on flat ground. Godot's built-in route is occlusion culling with the terrain as an occluder; it runs on the CPU and tests an object's whole bounding box, so grass must be split into tiles.

Clothes on a shared texture atlas (tested on one Godot 4.7 project, 2026-12-25):

- Hand-painted garments look like toys because colour, folds and material are one flat paint. Give each garment one plain dye, keep the painted folds as shading, and put the material in roughness and a weave.
- Tile the weave as a detail layer instead of raising the atlas resolution. BeamNG's docs recommend a small tiled detail normal for fabric weave.
- In Godot's StandardMaterial3D the detail layer can tile on UV2 with its own scale, while its mask always reads UV1. The detail texture's alpha sets how much of the base normal it replaces. In a glTF, UV2 can point at the same accessor as UV1, so no mesh data is added.
- Triplanar mapping is a poor fit for a weave on skinned meshes: the pattern can slide as the body moves.

Cottages from modular building pieces (tested on the same project, 2026-12-25):

- Thatch drawn as boxes reads as planks. Use one thick layer with its grain running down the slope, loose straw tips over it, and hanging straws at the eave and gable edge. The ragged outline does more than the texture. Artists on 80.lv likewise model or card the straw and control its density.
- One triangle per straw tip keeps it affordable: the small cottage went from about 8,500 to 24,000 triangles, with a far version that keeps a thin fringe.
- A stone base belongs on ground-floor walls only, so the wall piece must know its level.
- A wall piece in a snap grid does not know which side is outdoors. Shutters on both faces are always right and need no extra data.
- Look for one-off features in a scanned texture (a mossy ridge, a stain). They repeat with every tile and show at once on a large roof.
- Ship a shallow and a steep roof piece side by side, as [Valheim](https://game8.co/games/Valheim/archives/322481) does with 26 and 45 degrees. Players' saved bases keep their shape and the world's houses get the tall period outline.
- A half-gable piece cannot roof a building one cell wide. A small chapel with a central door needs its own whole-gable piece.
- Tiny steps between thatch courses draw as thin black seams in low light. Keep the courses flush and let the loose straw give the relief.
- An industrial scan can be repainted into a period prop: a ribbed steel drum became a staved barrel by painting wood between the ribs and iron on them, in the colour, normal and roughness/metal maps together.

## Trade-offs
- **Sun shadows are costly.** The same write-up measured them as its largest cost and cut map size, filter quality and distance to pay for the rest.
- **SDFGI or screen-space only:** SDFGI lights from off-screen objects but is too heavy for low presets. Scale by graphics preset.

## Gotchas
- Post effects on flat, single-colour materials do not look realistic; they look like a filter.
- Auditing model files alone misleads when code adds maps at load time. Check what the running game shows.
- A rim light on every character material turns dark hair grey.
- SSAO and SSIL disappear at screen edges and behind objects.
- Emission lights nearby objects only when global illumination is on.

## Related
- [[art-style-cohesion]] - realistic light does not hide mixed asset styles.
- [[game-feel-and-juice]] - bloom and shake as feedback, a different job from realism.

## References
- Godot 4.7 documentation, Adobe's PBR Guide part 2, and "How to Make Godot 3D Look Better" (2026-10-22); links under `sources`. The last is one author's test on a high-end card, not official advice.
