---
title: Audio and music design
category: experience
tags: [audio, sound-design, music, adaptive-music, mixing, ducking, feedback, silence]
use_cases:
  - "the game sounds flat, noisy or repetitive"
  - "make music react to what happens in the game"
  - "players miss important sounds in busy fights"
  - "which sounds does my prototype need first?"
status: draft
last_verified: 2026-12-24
sources:
  - https://mitpress.mit.edu/9780262537773/game-sound/
  - https://www.gamedeveloper.com/game-platforms/pure-vertical-layering-for-game-music-composers-from-spyder-to-sackboy-gdc-2021-
  - https://www.gamedeveloper.com/game-platforms/hybrid-horizontal-vertical-structure-for-game-music-composers-from-spyder-to-sackboy-gdc-2021-
  - https://gameaccessibilityguidelines.com/
---

# Audio and music design

## Summary
Game audio does three jobs: it confirms what the player did, tells them what they cannot see, and sets the mood. Design
it as information first and atmosphere second. Use this topic to decide which sounds to make, which one wins when many
play at once, and how music follows play.

## Key concepts
- **Function before style**: for each sound, know what the player learns from it. If the answer is "nothing", it is ambience and should sit low.
- **Priority**: only a few sounds can be understood at once. Rank them, and let the mix enforce the ranking.
- **Ducking**: lowering music and ambience while speech or a danger cue plays.
- **Variation**: a repeated sound needs several takes plus small random pitch and volume changes, or it becomes irritating.
- **Vertical layering**: one piece of music in synchronised stems; layers fade in and out with intensity.
- **Horizontal resequencing**: music moves between segments (explore, combat, victory) at musical boundaries.
- **Silence**: a gap before or after a peak makes it louder than any volume setting.

## When to use / scenarios
- Hits feel weak though the visuals are right: add a sharp attack and low body to the sound ([[game-feel-and-juice]]).
- Playtesters are surprised by attacks from behind: the threat has no distinct, prioritised cue.
- Music is muted by most players: it loops too soon or fights the effects.
- Not a fix for missing visual cues; anything vital needs both ([[accessibility-design]]).

## How it works / example
**First sounds for a prototype**, in order: the core verb, its success, its failure, taking damage, picking something up,
a menu confirm. Six placeholder sounds change how a prototype plays more than another week of art.

**A priority table** decides conflicts before mixing starts:

| Rank | Group | Rule |
|---|---|---|
| 1 | Immediate danger to the player | Never dropped; ducks ranks 3 to 5 |
| 2 | Speech needed for the goal | Ducks music; never overlaps itself |
| 3 | The player's own actions | Always audible, short |
| 4 | Other characters and world events | Limited number of voices, nearest first |
| 5 | Music and ambience | Fills what is left |

```python
RANK = {"danger": 1, "speech": 2, "player": 3, "world": 4, "music": 5}

def audible(requests, max_voices=4):
    """requests: (group, distance). Keep the most important, then the nearest."""
    return sorted(requests, key=lambda r: (RANK[r[0]], r[1]))[:max_voices]

busy = [("world", 5), ("music", 0), ("world", 30), ("player", 0), ("danger", 12), ("world", 9)]
print(audible(busy))   # danger and player survive; far world sounds and music give way
```

In practice give music its own reserved voice and duck it rather than cutting it.

**Adaptive music for a stealth game.** Vertical: pads always, pulse when a guard is near, percussion when searching.
Horizontal: jump to the chase cue on the next bar when spotted, and return through a short outro. Let intensity rise
fast and fall slowly, so the music does not flicker when the player hovers at a threshold.

## Trade-offs
- **Layers vs segments**: layering changes smoothly but keeps one tempo and harmony; segments allow big shifts but need transitions written for them. Many games combine both.
- **Reactive vs steady**: music that tracks every change gives away hidden information and feels nervous; steadier music supports mood.
- **Realistic vs readable**: real gunfire masks everything; stylised, separated sounds let players tell sources apart.

## Gotchas
- Mixing on studio monitors only. Check phone speakers, cheap headphones and a television at low volume.
- Every sound at full volume. If everything is loud, nothing is urgent.
- Identical sounds stacked on the same frame, such as ten coins at once: merge them into one richer sound.
- Combat music starting before the player sees the enemy, unless you mean to spoil it.
- Music loops shorter than the time players spend in the area.

## Related
- [[game-feel-and-juice]] - sound as half of the impact.
- [[accessibility-design]] - volume groups, captions and visual equivalents.
- [[combat-and-encounter-design]] - audio telegraphs for attacks.
- [[level-design-and-pacing]] - music and silence shape the intensity curve.
- [[enemy-and-npc-behaviour]] - barks that tell players what enemies are doing.
- [[rhythm-game-design]] - when the music is the level and latency decides fairness.
- [[horror-design]] - sound as the main source of dread.

## References
- Karen Collins, "Game Sound" (MIT Press, 2008), the usual source for layering and resequencing terms.
- Game Developer, series on vertical, horizontal and hybrid music structure (GDC 2021 talk write-ups).
- Game Accessibility Guidelines, separate volume controls and captions.
