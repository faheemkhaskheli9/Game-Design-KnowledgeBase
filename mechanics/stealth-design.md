---
title: Stealth design
category: mechanics
tags: [stealth, detection, guards, visibility, sound, hiding, patrol, alert-states, line-of-sight]
use_cases:
  - "players say stealth is unfair"
  - "stealth is trial and error, players reload after every mistake"
  - "how should guards see and hear the player?"
  - "add a stealth section to an action game"
status: draft
last_verified: 2026-12-25
sources:
  - https://gamedeveloper.com/design/-i-mark-of-the-ninja-i-s-five-stealth-design-rules
  - https://pcgamer.com/stealth-game-design-mark-of-the-ninja
  - https://gamedeveloper.com/design/the-4-required-elements-of-stealth-game-design
  - https://gamedeveloper.com/design/examining-the-essential-building-blocks-of-stealth-play
  - https://www.gamedeveloper.com/design/lesson-the-problems-of-modern-stealth-design-and-how-invisible-inc-solves-them
  - https://gdcvault.com/play/1013211/Level-Building-for-Stealth
  - https://www.blog.radiator.debacle.us/2011/07/dark-past-part-4-useful-post-or-randy.html
---

# Stealth design

## Summary
Stealth is a game about information: the player knows more than the guards and uses it. It feels fair when the player can
tell what guards see and hear, can plan before moving, and can recover after a mistake. Most "unfair" stealth is a
failure to show the rules.

## Key concepts
- **Information advantage**: watching first, acting second. Without safe places to watch from, there is no plan.
- **Visibility**: what makes the player seen, usually distance, light, angle, cover and movement.
- **Noise**: what makes the player heard, and how far it carries.
- **Soft detection**: a meter or delay between "in view" and "caught", which gives time to react.
- **Alert states**: unaware, curious, searching, alarmed, and back. Each needs its own look and sound.
- **Safe and dangerous areas**: dark and quiet against bright and noisy. The level is a path between safe spots.
- **Recovery**: escape, hide, distract or fight. This decides whether a mistake makes a story or a reload.

## When to use / scenarios
- The player is weaker than the enemy, and avoiding a fight should feel smart.
- Heist, horror, espionage, or an optional quiet route in an action game.
- Testers reload after every mistake, or wait a long time doing nothing.
- Avoid a forced stealth section with instant failure in a game whose controls, camera and levels were built for combat.

## How it works / example
**Lessons from *Mark of the Ninja*.** Lead designer Nels Anderson described choices that broke with habit:
- Light is on or off. The player is hidden or visible, with no half-lit state to guess about.
- The game shows its own logic. Sounds appear as circles, so their reach is seen before the step is made.
- Guards change behaviour only with a clear signal.
- Failure has limited cost, so players try bold plans and do not only play safe.

**Choose the detection model**

| Model | Feels like | Good for |
|---|---|---|
| Instant: seen means caught | Puzzle, exact | Short 2D or turn-based levels |
| Meter that fills with distance and light | Tension, close calls | Real-time 3D |
| Turn-based with visible sight areas | Planning | Tactics games |

**Tune the meter by time, not by feel.** Designers can agree on "about one second at ten metres in the light, never
when crouched in the dark". Then the numbers follow from that.

```python
def seconds_to_detect(metres, light, off_centre, crouched=False, max_range=20, half_angle=55):
    """Time in view before the guard is sure. None means never seen.
    light: 0 dark to 1 bright. off_centre: degrees from the guard's nose."""
    if metres > max_range or off_centre > half_angle:
        return None
    near = 1 - metres / max_range
    centre = 1 - 0.6 * off_centre / half_angle
    rate = 3.0 * near ** 1.5 * (0.1 + 0.9 * light) * centre * (0.6 if crouched else 1)
    return max(0.3, 1 / rate) if rate > 0.08 else None     # 0.3 s: time to react

cases = [("close, bright, front", 3, 1, 0, False), ("mid, bright, front", 10, 1, 0, False),
         ("mid, bright, side", 10, 1, 50, False), ("mid, dark, crouched", 10, 0, 0, True),
         ("far, bright, front", 16, 1, 0, False), ("behind", 2, 1, 120, False)]
for name, *args in cases:
    t = seconds_to_detect(*args)
    print(f"{name:22} {'never' if t is None else f'{t:.1f} s'}")
```

Output: 0.4 s when close, 0.9 s at mid range, 2.1 s at the edge of view, 3.7 s at a distance, and never when crouched
in the dark or behind the guard. Print this table for every guard type. If a new player cannot guess the order of the
rows, the rules are too hidden or too complex.

**Build the level**
1. Start with a safe spot where the player can watch the whole pattern.
2. Place the next safe spot within reach, and make the danger between them visible.
3. Offer at least two routes, such as a slow safe one and a quick risky one.
4. Give patrols a rhythm with real gaps. Watching should pay off within seconds, not minutes.
5. Add a tool that changes the pattern: a thrown stone, a light switch, an open door.
6. Leave a way out after detection: a vent, a crowd, a door that shuts.

**After detection.** Guards go to where they last saw the player, search there, then calm down. Show the last known
position, let them talk about what they are doing, and keep the search short enough that hiding is not boring.

**Two quick checks.** Is there a hiding place near every risky crossing? And ask a tester to say the plan aloud before
moving: if they cannot, the guards or the room are not readable yet.

## Trade-offs
- Clear indicators make stealth fair, but reduce tension and realism. Horror games may show less.
- Smart guards impress and frustrate. Predictable guards allow plans.
- Strong combat makes stealth optional; weak combat makes each mistake final.
- Free saving encourages perfect play by reloading. Rare saves raise tension and repeat more work.
- A "never seen" bonus pleases experts and teaches others to restart. Reward styles, not only perfection.

## Gotchas
- Guards see through thin cover, or the camera hides a guard who can see the player.
- Being seen by someone off screen. Add a direction indicator and a rising sound.
- One guard spots the player and the whole base knows at once. Let the alarm travel, so that it can be stopped.
- Waiting is the best plan. Shorten patrols, or let the player cause the gap.
- A knocked-out guard is never found, or always found. Decide the rule and show it.
- The meter relies on colour or sound alone. Add shape or vibration too.

## Related
- [[horror-design]] - hiding from something that you cannot fight.
- [[enemy-and-npc-behaviour]] - alert states and signals from the guard's side.
- [[level-design-and-pacing]] - safe spots, routes and sight lines.
- [[audio-and-music-design]] - footsteps and music that report danger.
- [[saving-checkpoints-and-failure]] - reloads, checkpoints and the cost of being caught.
- [[systemic-design]] - light, noise and distraction as general rules.
- [[flow-and-difficulty-curves]] - options for detection speed and guard numbers.

## References
- Game Developer and PC Gamer on Nels Anderson's *Mark of the Ninja* design talk.
- Game Developer on the elements and building blocks of stealth, and on *Invisible, Inc.*
- Randy Smith, "Level Building for Stealth Gameplay" (GDC 2006), and Robert Yang's summary of it.
- These pages were checked through search extracts, not read in full. The detection formula is an illustration.
