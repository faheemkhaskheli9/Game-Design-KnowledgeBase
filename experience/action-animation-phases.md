---
title: Action animation phases
category: experience
tags: [animation, anticipation, follow-through, recovery, attack-timing, cancel-window, root-motion, inverse-kinematics, melee, godot]
use_cases:
  - "attacks look weak, stiff or snap back to idle after the hit"
  - "a swing clip is longer than the attack and looks sped up when squeezed in"
  - "the character slides off its collider or snaps back during an attack"
  - "the free hand floats next to a two-handed weapon"
  - "review the animations of every player action"
  - "the player stutters or lags while running although the frame rate is steady"
  - "many enemies have no attack, hit or death animation"
status: draft
last_verified: 2026-12-28
sources:
  - https://aztez.com/?p=1365
  - https://www.gamedeveloper.com/programming/common-mistakes-in-game-animation
  - https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games
  - https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design
  - https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3
  - https://godotengine.org/article/inverse-kinematics-returns-to-godot-4-6/
  - https://opengameart.org/content/universal-animation-library-2
  - https://docs.godotengine.org/en/stable/tutorials/physics/interpolation/advanced_physics_interpolation.html
---

# Action animation phases

## Summary
A player action reads well when it has three visible phases: anticipation (wind-up), the active swing, and recovery (follow-through back to idle). The game decides how long the player is locked in; the animation should not be squeezed to that same length. Use this topic when attacks or tool swings look weak or robotic, or when auditing a whole set of player animations.

## Key concepts
- **Short anticipation, quick swing, long recovery.** The Aztez developers describe player attacks with roughly 6-7 frames of anticipation, about 10 frames of swing (about 5 of them active) and the rest recovery, in a 60-frame animation (2012).
- **Cancel the recovery, do not delete it.** In the same example the player may act again from about frame 30. The recovery still plays when the player does nothing.
- **Blends eat anticipation.** A long cross-fade into an attack hides its wind-up; every phase has to be seen to do its job (Common Mistakes in Game Animation, 2016).
- **Enemies are the opposite.** Their wind-up is long because it is the player's warning; a player's own wind-up is short because it is input delay.
- **The whole body swings.** Hips and shoulders lead, the arm follows. A clip where only the wrist moves looks weak at any speed.

## When to use / scenarios
- A swing "snaps back": the follow-through is cut or played too fast.
- A 1.5 s clip has to fit a 0.5 s attack.
- The body leaves its collider in a lunge and pops back.
- NOT the fix when the input itself is late; see [[game-feel-and-juice]].

## How it works / example
Fit a clip in two parts, around the frame where the blow lands:

```python
def fit(clip_len, contact, action_len, hit_at, max_follow=1.8):
    """Playback rates before and after contact, and how long the tail outlives the action."""
    before = clip_len * contact / hit_at
    left = clip_len * (1.0 - contact)
    after = min(left / (action_len - hit_at), max_follow)
    return before, after, max(0.0, hit_at + left / after - action_len)

# 1.5 s clip, blow at 40%, 0.5 s attack that hits at 0.2 s:
before, after, tail = fit(1.5, 0.4, 0.5, 0.2)
assert abs(after - 1.8) < 1e-9 and 0.1 < tail < 0.3
```

The tail plays only while the player stands still. Movement, a dodge or the next attack cuts it, so control returns on time.

Audit method: render each action as a strip of evenly spaced frames, and measure when the hand is fastest, how far the hips travel and how low the feet go. Weak clips (hand hardly moves) and wrong contact times show at once.

Hands on a two-handed weapon: solve the off hand with two-bone IK to a point on the shaft held by the main hand, faded in only for clips that use both hands. One solver then fixes every clip. Godot has built-in IK modifiers again since 4.6.

Creatures with no attack clip: tilt the whole body about the hind feet through the wind-up (22-26 degrees), snap it forward past level in 0.1 s on the hit, then settle over 0.35 s. It gives a readable tell without new clips, but suits four-legged bodies only.

For any body, write each move once (claw, bite, dive, recoil, collapse) as degrees on named parts (`arm_r`, `neck`, `wing`) in the figure's own frame, and give each creature a list of its bones per part. One set of about nine moves then fills the missing attack, hit and death clips of a whole bestiary; keep the wingbeat loop playing under a flyer's move. Combine it with the whole-body tilt.

## Trade-offs
- **Root motion or in place:** root motion keeps feet planted but gives movement to the clip. If code moves the body, hold the clip's root still. To do that, subtract the root's straight-line drift (end minus start, scaled by time) from every root key. Then set the play rate to code speed ÷ clip speed: a Rocketbox walk travels 1.15 m per 1.2 s loop (0.96 m/s), so a 1.2 m/s crowd plays it at 1.25×. Judge foot slide by the planted foot's median world speed (near 0), not its mean, which includes the loop's snap-back.
- **Ready-made or custom clips:** free CC0 packs (Universal Animation Library 2, January 2026) have sword combos with separate recovery clips; they still need retargeting and measured contact times.

## Gotchas
- A figure moved on fixed physics ticks but drawn every frame looks laggy at a low or uneven frame rate: 2, 3 or 4 ticks fall in each frame. Draw the figure and its camera together between the last two ticks; keep aim and hits on the tick, and skip it for a teleport.
- An importer may drop tracks for bones a clip never turns. A generated clip has to add them itself, and the bones have to be put back to rest when it ends.
- Swapping a clip without re-measuring its contact time makes the hit land before or after the visible blow.
- A clip with travel on a separate root bone is not fixed by pinning the hips.
- A shared contact time is wrong for a model that overrides the clip with its own.
- For a shot, the hand is fastest while raising the weapon, not when it fires. Take the contact at the recoil, not at the hand's top speed.
- A held weapon can point the wrong way in one clip pack and look fine in another. Measure the muzzle axis in the shooting pose and store the correction on the weapon.
- glTF allows a node either a `matrix` or scale/rotation/translation, not both. Godot 4.7 used the matrix and dropped the scale, which drew creatures 100-1000x too big. Check the drawn (skinned) height and the head-to-tail direction of every creature in a test.

## Related
- [[game-feel-and-juice]] - hit-stop, shake and input response on top of these phases.
- [[combat-and-encounter-design]] - enemy telegraphs, where the long wind-up belongs.

## References
- Aztez developers, "The Amalur Problem" (2012): https://aztez.com/?p=1365 - the source of the frame counts, which are one team's example and not a standard.
- "Common Mistakes in Game Animation" (2016), on cross-fades that hide anticipation; the remaining links are under `sources` above.
