---
title: Open world design
category: mechanics
tags: [open-world, exploration, landmarks, points-of-interest, density, navigation, breath-of-the-wild, map]
use_cases:
  - "my open world feels empty"
  - "players follow map icons and do not explore"
  - "how do I guide players without markers?"
status: draft
last_verified: 2026-12-25
sources:
  - https://gist.github.com/idbrii/e39fe96279aa1670319bfa521d907399
  - https://gamedeveloper.com/design/breath-of-the-wild-open-world-analysis-gravity-to-go-forward
  - https://gmtk.substack.com/p/how-nintendo-solved-zeldas-open-world
  - https://www.blog.radiator.debacle.us/2017/10/open-world-level-design-spatial.html
  - https://gamedeveloper.com/design/realism-and-legibility-in-open-world-level-design
---

# Open world design

## Summary
An open world lets the player choose where to go, so the design job is to make choosing pleasant: something visible to want, something
unplanned on the way, and a reason to look up from the map. This topic covers landmarks, spacing, guidance through terrain,
and filling a world without a checklist of identical icons.

## Key concepts
- **Seeing creates wanting.** A landmark on the horizon is a quest that the player gave themselves.
- **Hide and reveal.** Published notes on *Breath of the Wild* describe a triangle rule: hills and structures block part of the view, so new things appear as you go round or over them.
- **Several sizes of landmark.** Large ones orient, medium ones tempt, small ones reward a detour.
- **The journey is the content.** If players fast-travel everywhere, travel has no content.
- **Markers replace looking.** A map full of icons turns a landscape into a to-do list.

## When to use / scenarios
- Testers look at the minimap more than at the world.
- Regions are pretty and players cannot tell them apart.
- The same five activities repeat in every zone.
- When NOT to use it: a story with tight pacing, or a small team. A few dense connected areas give much of the feeling at a fraction of the cost.

## How it works / example
**Plan distance in seconds, not metres.** Decide how long a player should travel before meeting something: a view, a sound, an encounter, a
resource. Walk the routes with a stopwatch and note each event. Long gaps are fine if they are chosen, for example a lonely desert.

**Placement sheet for one region**

| Layer | Example | Question |
|---|---|---|
| Horizon | Broken tower | Visible from the entry of the region? |
| Middle | Smoke, bridge, strange tree | Seen on the way to the tower? |
| Near | Footprints, a cave behind a waterfall | Found by people who wander? |
| Identity | Red soil, wind, one unique creature | Could a player name this region from a screenshot? |
| Payoff | View, tool, story, shortcut | Is it better than "20 coins"? |

**Guide with the world**: roads, light, birds, slope, sound, and views framed from the top of a climb. Then remove your markers and test. What
testers find without them tells you which markers are needed.

**Content without copy and paste.** Vary the question, not only the place: a camp to sneak past, a camp that asks for help, a camp already destroyed. Three
kinds of activity with different contexts last longer than ten kinds repeated.

**Order in an open structure.** Players will arrive in the wrong order. Use terrain and enemy strength as soft gates, tell stories in pieces that
survive any order, and let the main plot wait plausibly.

## Trade-offs
- **Size vs density**: bigger is easier to advertise and costs more to fill.
- **Freedom vs difficulty curve**: scaling enemies keeps fights fair and removes the pleasure of outgrowing a place.
- **Markers on or off**: optional markers and good directions in dialogue serve both kinds of player.
- **Fast travel**: respects time, removes encounters. Unlock points by visiting them.

## Gotchas
- Building the map before the movement. Travel speed decides the scale of everything.
- An urgent main quest in a world that asks you to pick flowers.
- Climbing a tower to reveal icons, which replaces discovery with bookkeeping.
- Invisible walls after teaching that everything can be climbed.
- Rewards that are always loot, so that a beautiful dead end feels like a mistake.

## Related
- [[level-design-and-pacing]] - guidance and rhythm in smaller spaces.
- [[quests-and-objectives]] - giving reasons to travel.
- [[procedural-generation]] - filling space without repeating it.
- [[worldbuilding-and-environmental-storytelling]] - places that tell their own past.
- [[survival-game-design]] - travel with needs and risk.

## References
- Notes on Breath of the Wild's field design, including the triangle rule: https://gist.github.com/idbrii/e39fe96279aa1670319bfa521d907399
- "Breath of the Wild open world analysis: gravity to go forward" (Game Developer): https://gamedeveloper.com/design/breath-of-the-wild-open-world-analysis-gravity-to-go-forward
- "How Nintendo solved Zelda's open world problem" (GMTK): https://gmtk.substack.com/p/how-nintendo-solved-zeldas-open-world
- Robert Yang on open world level design (Radiator Blog): https://www.blog.radiator.debacle.us/2017/10/open-world-level-design-spatial.html
- "Realism and legibility in open world level design" (Game Developer): https://gamedeveloper.com/design/realism-and-legibility-in-open-world-level-design
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
