---
title: Camera and controls
category: experience
tags: [camera, controls, input, side-scroller, third-person, look-ahead, dead-zone, motion-sickness, touch, gamepad, finisher, kill-cam, cinematic-blend]
use_cases:
  - "how should a finisher or kill camera frame the final blow?"
  - "the camera fights the player or hides what matters"
  - "players feel motion sick"
  - "how should a 2D side-scroller camera follow the character?"
  - "map actions to gamepad, keyboard or touch"
status: draft
last_verified: 2026-12-26
sources:
  - https://creativebloq.com/3d/video-game-design/creating-spines-cinematic-gameplay-is-like-making-an-action-movie-within-a-game
  - https://www.animationmentor.com/?p=101654
  - https://twinfinite.net/guides/red-dead-redemption-2-change-camera-angles-turn-off-killcam-slow-motion-how/
  - https://forums.nexusmods.com/topic/1320908-better-kill-cam
  - https://thegameswiki.com/fatekeeper/wiki/finishers-and-dismemberment
  - https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers
  - https://gdcvault.com/play/1020460/50-Camera
  - https://gameaccessibilityguidelines.com/
---

# Camera and controls

## Summary
The camera decides what the player knows and the controls decide what they can do about it. Both are good when nobody
mentions them. Use this topic when players complain of losing sight of things, feeling sick, or fighting the scheme;
those complaints often arrive disguised as "too hard".

## Key concepts
- **Show the next decision**, not the character. The character is only the reference point.
- **Camera window (dead zone)**: the character moves freely inside it; the camera moves only when they push its edge. Removes jitter.
- **Look-ahead**: shift the view toward where the player is moving or aiming.
- **Platform snapping**: move vertically only when the character lands, so jumps do not bounce the screen.
- **Smoothing**: ease toward the target, quickly enough that the player never outruns the view.
- **Player intent wins**: when the player turns the camera, automatic correction must stop.
- **Control budget**: the most frequent verbs belong on the most comfortable inputs, and actions used together must be reachable together.

## When to use / scenarios
- Leaps of faith, off-screen hits, or walls blocking the view.
- Motion sickness reports, mostly in first person and at narrow field of view.
- Porting between mouse, gamepad and touch.
- Not for making responsive input feel powerful; see [[game-feel-and-juice]].

## How it works / example
**2D follow camera** with a window, look-ahead and frame-rate independent smoothing:

```python
import math

def follow(cam_x, player_x, facing, dt, window=40, lead=80, speed=6.0):
    """One horizontal camera step, in pixels. facing is -1, 0 or 1."""
    target = player_x + facing * lead
    gap = target - cam_x
    if abs(gap) <= window:
        return cam_x                                   # inside the window: hold still
    goal = target - math.copysign(window, gap)         # move only to the window's edge
    return cam_x + (goal - cam_x) * (1 - math.exp(-speed * dt))

cam = 0.0
for frame in range(90):
    cam = follow(cam, player_x=300, facing=1, dt=1 / 60)
print(round(cam))   # settles near 340 = 300 + 80 lead - 40 window
```

**Pick by situation**

| Game | Usual start | Watch for |
|---|---|---|
| Precision platformer | Window, platform snapping, small rooms fixed on screen | Falling: look down early |
| Fast runner | Strong look-ahead, zoom out with speed | Reaction time at top speed |
| Third person | Player-controlled orbit, gentle auto-align after idle | Walls, tight rooms, large bosses |
| Top-down shooter | Offset toward the aim point | Cursor and camera feeding back |
| Local co-op | Frame everyone, limit zoom | Players at opposite edges |

**Finisher (kill) camera.** A short cut-away that frames a riposte or killing blow, as in action games and
Red Dead Redemption 2's kill cam. What keeps it from fighting the player:
- **A separate shot, blended in and out.** Never rotate the gameplay camera itself; afterwards "forward" and the aim
  must be exactly as before. Blend from the gameplay camera's real pose and back to it.
- **Beside the line, not behind it.** Place the shot off the attacker-to-target line, on the side the camera already
  sits (no flip across the line). Distance out = the largest of a fixed minimum, a fraction of the gap and a multiple
  of the target's height, so a towering boss and the player both stay in frame. Pull in when a wall is in the way.
- **Short and at full speed.** About 0.2 s in, 0.6-0.7 s hold, 0.3-0.4 s out. Slow motion is optional, not required;
  the framing alone sells the hit.
- **Rationed.** A cooldown between non-lethal triggers (a few seconds) so it stays special; the kill always plays.
- **Clean frame.** Hide the HUD for the shot and bring it back on the way out.
- **Switchable.** Off under a reduced-motion setting; RDR2 lets players turn the kill cam off entirely, and players
  mod kill cams for shorter or rarer shots when they repeat too often.

**Control mapping pass.** List verbs by how often they are used and which must overlap. On a gamepad, jumping while
aiming with the right stick fails if jump is on a face button and the thumb has to leave the stick; offer a shoulder button.
On touch, prefer direct manipulation and few on-screen buttons, keep them near the thumbs, and make targets forgiving.

## Trade-offs
- **Automatic vs manual camera**: automatic frames better for new players and set pieces; manual gives control and needs a free hand.
- **Smooth vs tight**: smoothing looks good and adds a sense of lag; precision games want less.
- **Context button vs dedicated buttons**: one button for many actions is simple until it opens a door instead of reviving a friend.

## Gotchas
- Moving the camera with no player input is the most common cause of discomfort: keep bob, shake and forced turns small and switchable.
- Narrow field of view on a monitor at desk distance. Offer a slider.
- Changing camera angle mid-run so "forward" means a new direction: keep the old mapping until the stick is released.
- Smoothing per frame instead of by time: the camera behaves differently at 30 and 144 fps.
- Inversion, sensitivity and dead-zone settings missing or not saved per device.
- Cinematic blends that start from the wrong pose: a virtual camera that records its first output before it is
  placed eases in from the world origin (under the ground) for its first frames. Place it, then add it to the scene.

## Related
- [[game-feel-and-juice]] - responsiveness, buffering and camera shake.
- [[level-design-and-pacing]] - sightlines and landmarks depend on the camera.
- [[accessibility-design]] - remapping, hold/toggle and motion options.
- [[combat-and-encounter-design]] - off-screen attacks and target framing.
- [[onboarding-and-tutorials]] - teaching a control scheme by use.
- [[mobile-and-touch-design]] - thumbs, gestures and covered screens.
- [[vr-comfort-and-interaction]] - when the camera is the player's head.

## References
- Itay Keren, "Scroll Back: The Theory and Practice of Cameras in Side-Scrollers" (GDC 2015).
- John Nesky, "50 Camera Mistakes" (GDC 2014).
- Game Accessibility Guidelines, motor and vision sections.
- Creative Bloq, "Creating SPINE's cinematic gameplay is like making an action movie within a game".
- Animation Mentor, on blending gameplay cameras into cinematic shots.
- Twinfinite, Red Dead Redemption 2 guide to camera angles and turning off the kill cam.
- Nexus Mods forums, "Better Kill Cam" thread (what players change about repeated kill cams).
- Fatekeeper wiki, "Finishers and dismemberment".
