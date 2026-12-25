---
title: Platforming and movement
category: mechanics
tags: [platformer, jump, coyote-time, input-buffer, movement, forgiveness, controls, physics]
use_cases:
  - "how do I make a jump that feels good?"
  - "players say they pressed jump but nothing happened"
  - "how far apart should platforms be?"
status: draft
last_verified: 2026-12-25
sources:
  - https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html
---

# Platforming and movement

## Summary
In a platformer, movement is the game, so it has to be enjoyable on an empty screen before any level exists. This topic covers
the shape of a jump, the hidden forgiveness that makes strict challenges feel fair, and how to derive level measurements from
the movement values. Use it when controls feel unresponsive or gaps are placed by guesswork.

## Key concepts
- **Design the arc, then derive the physics.** Choose jump height and time to the top; gravity and launch speed follow from them.
- **Coyote time.** The jump still works for a moment after leaving a ledge.
- **Jump buffering.** A press just before landing is remembered and used on landing.
- **Corner correction.** If the head clips the edge of a ceiling, nudge the character sideways and keep the jump.
- **Softer gravity at the peak.** *Celeste* halves gravity near the top of the jump while the button is held, which gives extra time to aim the landing.
- **Generous both ways.** Hazards slightly smaller than drawn, pickups slightly larger. Maddy Thorson describes several such adjustments, each aimed at honouring what the player meant.

## When to use / scenarios
- Players report ignored inputs, or fall off ledges they thought they had jumped from.
- Levels are built by eye, and some jumps turn out to need perfect play.
- The character feels floaty (long hang, slow fall) or heavy (no control in the air).
- When NOT to use it: do not add heavy forgiveness where imprecision is the joke or the challenge, as in physics-comedy climbing games.

## How it works / example
**From feel to numbers.** Choose the height in tiles and the time to the peak. Level metrics follow:

```python
def jump(height, t_up, run_speed, fall_mult=1.6):
    """Return gravity, launch speed, air time and flat gap reach (tiles, seconds)."""
    g = 2 * height / t_up ** 2
    v0 = g * t_up
    t_down = (2 * height / (g * fall_mult)) ** 0.5
    air = t_up + t_down
    return round(g, 1), round(v0, 1), round(air, 2), round(run_speed * air, 1)

g, v0, air, reach = jump(height=3.2, t_up=0.38, run_speed=8)
print("gravity", g, "launch", v0, "air time", air, "reach", reach)
for name, share in [("easy", 0.6), ("normal", 0.8), ("hard", 0.95)]:
    print(name, "gap up to", round(reach * share, 1), "tiles")
assert air < 0.9 and reach > 4
```

The faster fall (`fall_mult`) is a common way to lose floatiness without making the jump lower. Letting go of the button early
should cut the rise, so that one button gives short and long hops.

**Order of work**
1. Empty room, one character, no art. Tune run acceleration, stopping and turning.
2. Add the jump, then the forgiveness windows one at a time. Log every use: how often did the buffer save a press?
3. Freeze the values and build a metrics room with the gap table painted on the floor.
4. Only then build levels. Changing jump height later breaks every one of them.

**Introducing a hazard**: show it where failing is harmless, use it alone, combine it with one known element, then test it at speed.

## Trade-offs
- **Instant vs weighted movement**: instant suits precision; acceleration suits momentum and speed. Both can be right, half-way rarely is.
- **Forgiveness vs mastery**: hidden help raises the floor and does not lower the ceiling, as long as the windows are short.
- **Air control**: full control allows tight levels; limited control makes commitment meaningful.
- **Many moves vs few**: every new move must be checked against all old levels, where it can break the intended route.

## Gotchas
- Tying movement to frame rate, so that jump height changes on a faster screen.
- Forgiveness windows so long that players see the character jump from thin air.
- A camera that hides the landing point. Blind jumps are guesses, not challenges.
- Blaming level design for a control problem, and adding tutorials for what a buffer would fix.
- Copying another game's values without its tile size, speed and camera.

## Related
- [[game-feel-and-juice]] - making the same movement feel strong with animation and sound.
- [[camera-and-controls]] - look-ahead, dead zones and input handling.
- [[level-design-and-pacing]] - arranging the challenges once the metrics are fixed.
- [[flow-and-difficulty-curves]] - ordering jumps from safe to demanding.
- [[accessibility-design]] - assists that go beyond hidden forgiveness.
- [[metroidvania-design]] - abilities that open the map.

## References
- Maddy Thorson, "Celeste & Forgiveness": https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
