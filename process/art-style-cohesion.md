---
title: Art style cohesion with mixed asset sources
category: process
tags: [art-direction, asset-packs, pbr, visual-identity, style-guide]
use_cases:
  - "the game looks like a mix of different asset packs"
  - "players say the graphics look cheap or generic"
  - "choosing which free or bought assets to keep in a 3D game"
status: draft
last_verified: 2026-12-23
sources:
  - https://www.wayline.io/blog/unity-asset-pack-visual-consistency
  - https://www.wayline.io/blog/troubleshooting-asset-pack-style-clashes-solutions
  - https://www.wayline.io/blog/avoid-pitfalls-mixing-game-art-styles
  - https://unity.com/blog/game-art-styles-guide
  - https://bugnet.io/blog/how-to-avoid-the-asset-store-look
---

# Art style cohesion with mixed asset sources

## Summary
A game built from several asset packs often reads as a collage. The packs use
different proportions, palettes, texel densities and shading models, for
example hand-painted stylized assets next to photo-scanned PBR ones. The fix
has two parts. Write down one target style. Then remove or rework every asset
that breaks it, usually by keeping the shape and replacing the surface.

## Key concepts
- **One written target:** an art bible names the style (e.g. semi-realistic
  PBR), proportions, palette range, texel density and level of detail.
- **Surface beats shape:** a mesh with stylized textures can often be saved
  with scanned PBR materials. A mesh with stylized proportions usually can't.
- **Detail parity:** mixing high-poly assets with low-poly ones, or 4K textures
  with 256-px textures, is the clash players notice first.
- **Shared lighting and grade:** one lighting setup and one colour grade over
  everything pull assets closer together. They hide small mismatches, not a
  stylized-versus-realistic split.

## When to use / scenarios
- Playtesters call the look "asset store", "AI slop" or "mismatched".
- You are about to add a new pack: vet it against the art bible first.
- Not when the game's style is intentionally mixed (collage, paper-cutout,
  diegetic contrast). Then the mix itself is the art bible.

## How it works / example
An audit pass, from cheapest to most expensive:
1. List each asset by source and style (grep the asset folders, read the credits).
2. **Unused:** delete it. Fallback-only assets also leave the far-LOD load list.
3. **Wrong surface, fitting shape:** keep the mesh and swap in scanned PBR
   materials (stone, wood, plaster).
4. **Wrong shape:** replace it with a procedural or scanned asset in the target style.
5. **No in-style replacement yet:** log it as a known gap with its owner
   decision. Shipping a fake fix hides it.

Worked case (a semi-realistic 3D action RPG, 2026):
- **Pine and oak packs:** only far-LOD fallbacks, never placed. Deleted them,
  which saved 22 MB and some far-chunk loads.
- **Camp shelter:** built from stylized kit pieces. It now uses the
  procedural PBR building kit.
- **Stylized pillars and crystals:** kept, with scanned PBR materials.

## Trade-offs
- Replace versus re-texture: re-texturing is fast, but proportions still clash.
- Fewer assets versus variety: a smaller set in one style beats a larger mixed set.
- Free stylized packs versus paid or scanned realistic ones: the budget sets the style, so pick a style you can fill.

## Gotchas
- A colour grade does not fix a style split. It only tints the collage.
- Fallback and LOD assets count too: a stylized far impostor shows at the horizon.
- Characters and creatures are the hardest to replace. Free rigged realistic
  humans and animals are scarce, so plan budget or a generator pipeline.

## Related
- [[generative-ai-in-games]] - generated assets need the same art bible check, plus disclosure.
- [[prototyping-and-finding-the-fun]] - placeholder art is fine while prototyping; cohesion matters once the look is judged.

## References
- Wayline, "Unity asset pack visual consistency" and "Troubleshooting asset pack style clashes".
- Wayline, "Avoid pitfalls mixing game art styles".
- Unity blog, "Finding a visual style for your game".
- Bugnet, "How to avoid the asset store look".
