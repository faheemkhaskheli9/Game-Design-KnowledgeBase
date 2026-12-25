---
title: Shooter design
category: mechanics
tags: [shooter, fps, weapons, gunplay, time-to-kill, maps, balance, halo]
use_cases:
  - "how do I make weapons feel different from each other?"
  - "one gun dominates my shooter"
  - "firefights are repetitive"
status: draft
last_verified: 2026-12-25
sources:
  - https://gdcvault.com/play/1012211
  - https://gamedeveloper.com/design/video-0-2-seconds-to-balancing-i-halo-3-i-s-sniper-rifle
  - https://www.engadget.com/2011-07-14-half-minute-halo-an-interview-with-jaime-griesemer.html
  - https://gamedeveloper.com/design/video-why-bungie-spent-so-long-fine-tuning-i-halo-i-s-plasma-rifle
---

# Shooter design

## Summary
A shooter is about where you stand, what you can see and which tool you hold. Weapons are roles over distance and time, and maps
decide which roles matter. This topic covers weapon identity, time to kill, tuning with small changes, and building encounters
or maps that make players use more than one gun.

## Key concepts
- **Weapons are answers to distance.** Give each a range where it wins and one where it clearly loses.
- **Time to kill (TTK) sets the genre.** A short TTK rewards positioning and first sight; a long TTK rewards tracking, teamwork and escape.
- **Small timing changes beat damage changes.** Jaime Griesemer's GDC 2010 talk is about one edit: the *Halo 3* sniper rifle's time between shots went from 0.5 to 0.7 seconds. The gun kept its identity and lost its use as a close-range answer.
- **The repeated loop needs a changing context.** "30 seconds of fun" is often quoted from *Halo*. Griesemer's fuller point was that those seconds are replayed against different enemies, places and weapons.
- **Recoil, spread and reload are decisions.** Each should give the player something to do, or the opponent a window.

## When to use / scenarios
- Telemetry or testers show one weapon used at every range.
- Deaths feel instant and unexplained, or fights drag without a finish.
- Single-player rooms are all "clear the arena from cover".
- When NOT to use it: if shooting is only a tool in a wider systemic game, spend the effort on the tools around it first.

## How it works / example
**Weapon sheet with time to kill by range** (100 health; invented numbers)

```python
import math
HEALTH = 100
# damage by range band (near, mid, far), seconds between shots
guns = {
    "shotgun": ((70, 20, 5), 0.8),
    "smg":     ((18, 13, 7), 0.07),
    "rifle":   ((26, 26, 22), 0.13),
    "sniper":  ((100, 100, 100), 1.2),
}
def ttk(dmg, gap, accuracy):
    shots = math.ceil(HEALTH / dmg / accuracy)
    return (shots - 1) * gap

accuracy = {"shotgun": (1, .8, .6), "smg": (.8, .5, .25), "rifle": (.6, .6, .45), "sniper": (.35, .7, .8)}
best = []
for band, label in enumerate(("near", "mid", "far")):
    row = {g: round(ttk(d[band], gap, accuracy[g][band]), 2) for g, (d, gap) in guns.items()}
    best.append(min(row, key=row.get))
    print(label, row, "best:", best[-1])
assert len(set(best)) == 3, "one weapon owns more than one range"
```

The sheet shows a different winner in each band, and also that this shotgun wins nowhere: it needs more damage up close or a new job.

Accuracy is the honest part of the table: take it from playtests, by skill group. A gun that is balanced on paper at full
accuracy can rule beginner matches and vanish among experts.

**Encounter questions for single player**: Which enemy pushes the player out of cover? Which one makes them stop and aim? What in
the room invites moving forward? If the answer to all three is "nothing", the player will peek and shoot until it is over.

**Map checks for multiplayer**: every strong position has at least two ways in; long and short sight lines meet; players can
name places in one word; spawns do not face a firing line.

## Trade-offs
- **Realism vs clarity**: heavy recoil and dark scenes look convincing and hide information.
- **Hitscan vs projectile**: hitscan is direct and readable on the network; projectiles add leading and dodging.
- **Loadouts vs map pickups**: loadouts give expression; pickups give shared goals and control of space.
- **Aim assist**: necessary on sticks, contentious in mixed lobbies. Tune it per input device and say what it does.

## Gotchas
- Buffing the weak gun until it is another copy of the strong one.
- Changing several values in one patch, so nobody can say which one worked.
- Tuning feel and power together: a louder, sharper sound can make a gun seem stronger with no change in numbers.
- Reload times as the only downside. Players simply reload behind cover.
- Ignoring how a death looks from the victim's side. Show who, from where and with what.

## Related
- [[game-balance]] - matrices, metrics and patch discipline.
- [[combat-and-encounter-design]] - mixing enemy roles.
- [[camera-and-controls]] - sensitivity, field of view and aiming.
- [[cheating-and-fair-play]] - what aim and wall cheats do to a shooter, and design defences.
- [[matchmaking-and-ranking]] - the skill gaps that make a TTK feel unfair.

## References
- Jaime Griesemer, GDC 2010, on changing the Halo 3 sniper rifle: https://gdcvault.com/play/1012211
- "0.2 seconds to balancing Halo 3's sniper rifle" (Game Developer): https://gamedeveloper.com/design/video-0-2-seconds-to-balancing-i-halo-3-i-s-sniper-rifle
- Interview with Jaime Griesemer on "30 seconds of fun" (Engadget, 2011): https://www.engadget.com/2011-07-14-half-minute-halo-an-interview-with-jaime-griesemer.html
- Why Bungie spent so long tuning Halo's plasma rifle (Game Developer): https://gamedeveloper.com/design/video-why-bungie-spent-so-long-fine-tuning-i-halo-i-s-plasma-rifle
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
