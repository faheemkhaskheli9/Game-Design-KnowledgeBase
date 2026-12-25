---
title: Open worlds and exploration
category: experience
tags: [open-world, exploration, map-design, landmarks, points-of-interest, navigation, curiosity, traversal]
use_cases:
  - "my open world feels empty"
  - "the map is a checklist of icons"
  - "players do not explore, they only follow the marker"
  - "guide players without a minimap or waypoint"
status: draft
last_verified: 2026-12-25
sources:
  - https://www.pcgamer.com/games/action/players-dont-explore-former-grand-theft-auto-6-and-red-dead-online-designer-lays-out-the-perils-of-open-world-fatigue
  - https://www.pcgamer.com/its-time-for-open-world-games-to-ditch-the-question-marks
  - https://www.gameinformer.com/2021/05/20/more-than-just-dots-on-a-map-the-challenges-behind-open-world-game-creation
  - https://gist.github.com/idbrii/e39fe96279aa1670319bfa521d907399
  - https://gmtk.substack.com/p/how-nintendo-solved-zeldas-open-world
  - https://gamedeveloper.com/business/explaining-the-value-of-show-don-t-tell-storytelling-in-i-outer-wilds-i-
  - https://gamedeveloper.com/design/using-vorticles-to-simulate-wind-in-i-ghost-of-tsushima-i-
---

# Open worlds and exploration

## Summary
Exploration works when the player notices something, chooses to go there, and is glad they did. A big map does not create
that by itself, and icons can replace it with a to-do list. Design what is seen, how far it is, and what is learned on
arrival, then decide how large the world must be.

## Key concepts
- **The exploration loop**: notice, wonder, travel, find, and from there notice the next thing.
- **Pull, not push**: a tower on the horizon pulls. A marker pushes. Both move the player, but only one feels like their idea.
- **Points of interest**: places worth stopping at. Measure the travel time between them, not the distance.
- **Landmarks**: shapes that can be recognised from far away and used for orientation.
- **Occlusion**: hiding part of the world, so that something appears when the player rounds a hill.
- **Payoff**: item, view, story, shortcut, skill or knowledge. A place needs at least one.
- **Checklist fatigue**: many copies of one activity, shown in advance as icons, so nothing is left to discover.

## When to use / scenarios
- Freedom of route is part of the fantasy: survival, adventure, sandbox, large RPG.
- Testers say "empty", "copy and paste" or "I just followed the arrow".
- The team is choosing a map size, or adding a minimap to solve a navigation problem.
- Not when the story needs tight pacing. A chain of small open areas often gives enough freedom for far less work.

## How it works / example
**Why players do not explore.** A former Rockstar designer told PC Gamer that players often do not know how far away the
next interesting thing is, or what they gain by going. Answer both questions through the world itself: show the target,
and teach early that detours pay.

**How released games did it**
- ***Breath of the Wild***: at CEDEC 2017 its developers explained a "triangle" rule. Hills and rocks shaped like triangles hide what is behind them, and give a choice between climbing over and walking around. Large ones serve as landmarks, small ones change the walking rhythm.
- ***Outer Wilds***: curiosity was the first design pillar. The player gains only knowledge, there are no explicit missions, and nearly every place teaches something about the mystery.
- ***Ghost of Tsushima***: the wind blows toward the chosen goal, in place of a minimap arrow. The eye stays on the landscape.

**Build one square before the whole map**
1. Measure how far the player moves in 30 to 60 seconds. That sets the spacing, not a number of square kilometres.
2. In one small region, place one large landmark, a few medium places and many small surprises.
3. Stand at each place. Is at least one other interesting thing visible? If not, move or open something.
4. Give each place its own reason to exist. Write it in one sentence; if two sentences match, cut one.
5. Watch testers with all markers off. Fix what they cannot find with light, shape, roads or sound first.
6. Only then copy the process, not the content, to other regions.

This check finds long empty stretches and places with nothing in view. The numbers are examples to tune by testing.

```python
from math import dist

SPEED = 6.0            # metres per second on foot
MAX_GAP = 60           # seconds of travel before it feels empty
places = {             # name: (x, y, how far away it can be seen in metres)
    "camp": (0, 0, 80), "tower": (250, 100, 900), "cave": (330, 180, 30),
    "village": (600, 60, 400), "shrine": (1300, 400, 60),
}

for name, (x, y, _) in places.items():
    others = [(dist((x, y), (ox, oy)), o, seen)
              for o, (ox, oy, seen) in places.items() if o != name]
    metres, nearest, _ = min(others)
    visible = [o for d, o, seen in others if d <= seen]
    gap = metres / SPEED
    notes = ["EMPTY"] if gap > MAX_GAP else []
    if not visible:
        notes.append("NOTHING IN VIEW")
    print(f"{name:8} next: {nearest:8} {gap:4.0f}s  sees: {', '.join(visible) or '-':16} {' '.join(notes)}")
```

Output: the shrine is 130 seconds from anything and sees nothing, so a player there has no next step. The tower sees
only the village, because the cave next to it is hidden on purpose. That is fine, as a surprise should be rare and close
to a route.

**Placement sheet for one region**

| Layer | Example | Question |
|---|---|---|
| Horizon | Broken tower | Visible from the entry of the region? |
| Middle | Smoke, bridge, strange tree | Seen on the way to the tower? |
| Near | Footprints, a cave behind a waterfall | Found by people who wander? |
| Identity | Red soil, wind, one unique creature | Could a player name this region from a screenshot? |
| Payoff | View, tool, story, shortcut | Is it better than "20 coins"? |

**Use the map screen with care**
- Let the player place their own pins. A mark they made is a plan; a mark you made is a chore.
- Show icons after a place is found or heard about, not before.
- Offer directions in words ("north of the broken bridge") and make the bridge easy to recognise.
- Keep a stronger guide as an option for players who get lost or have little time.

## Trade-offs
- A larger world feels grand and costs more in travel, content and testing. Density usually matters more than size.
- Fewer markers mean more discovery and more lost players. Options solve part of this.
- Fast travel saves time and removes the space between places. Unlock it after a place was reached once.
- Free order means difficulty and story cannot assume a route. Use soft limits: tough enemies, weather, or missing knowledge.
- Generated land is cheap; reasons to visit it are not.

## Gotchas
- A reward that is useless by the time it is found. Knowledge, views and shortcuts do not go out of date.
- Towers that reveal a hundred icons at once turn curiosity into work.
- Traversal is dull, so the player skips the world. If moving is not fun, fix that before adding places.
- Every cave holds the same chest. After three, nobody enters a fourth.
- The story says "hurry" while the world says "look around".
- Testing only with the team, who already know where everything is.

## Related
- [[worldbuilding-and-environmental-storytelling]] - giving each region a history to find.
- [[level-design-and-pacing]] - guiding the eye and pacing inside each place.
- [[quests-and-objectives]] - side quests that are more than errands.
- [[procedural-generation]] - filling space with a generator, and its limits.
- [[player-motivation-and-player-types]] - what explorers want, compared with collectors.
- [[camera-and-controls]] - traversal must feel good before the map grows.
- [[systemic-design]] - rules that make the space between places interesting.
- [[metroidvania-design]] - a smaller world that unlocks piece by piece.
- [[predictive-world-streaming]] - keeping the world ready ahead of a fast player.

## References
- PC Gamer on open-world fatigue and on question-mark maps; Game Informer on building open worlds.
- Translated notes from the CEDEC 2017 *Breath of the Wild* talk, and Game Maker's Toolkit on the same subject.
- Game Developer on storytelling in *Outer Wilds* and on the wind in *Ghost of Tsushima*.
- These pages were checked through search extracts, not read in full.
