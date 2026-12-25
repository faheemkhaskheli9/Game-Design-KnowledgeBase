---
title: Enemy and NPC behaviour
category: mechanics
tags: [enemy-ai, npc, state-machine, behaviour-tree, goap, utility-ai, barks, stealth, companions, fear]
use_cases:
  - "enemies seem stupid, robotic or unfairly good"
  - "choose between a state machine, behaviour tree, planner or utility AI"
  - "make a group of enemies attack without overwhelming the player"
  - "companions get in the way or feel useless"
status: draft
last_verified: 2026-12-24
sources:
  - https://pages.cs.wisc.edu/~dyer/cs540/handouts/gdc2006_orkin_jeff_fear.pdf
  - https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf
  - https://www.gameaipro.com/
---

# Enemy and NPC behaviour

## Summary
Game AI exists to give the player an interesting time, not to win. Enemies look intelligent when players can read what
they notice, intend and react to. This topic covers designing that behaviour, picking the simplest technique that
supports it, and tuning groups and companions.

## Key concepts
- **Readable beats clever.** An unseen flanking plan looks like bad luck. A shouted "going left!" makes the same plan look smart.
- **Sense, decide, act, show.** Give each step a design: what they can see and hear, what they want, what they do, how the player can tell.
- **Useful flaws**: reaction delay, limited sight, a first shot that misses. Flaws are where the player's skill fits.
- **Barks**: short lines that reveal state ("must have been the wind").
- **Memory**: searching the last known position feels far smarter than knowing or forgetting instantly.
- **Attack tokens**: only a few enemies may attack at once; the rest reposition or threaten.
- **Techniques**: state machine, behaviour tree, planner (GOAP), utility scoring. They organise decisions; none adds personality.

## When to use / scenarios
- Players call enemies dumb, psychic or unfair.
- A state machine has grown so many transitions that each change breaks another.
- Escort or companion characters annoy players.
- Not for composing a fight from enemy roles; see [[combat-and-encounter-design]].

## How it works / example
**Choose a technique**

| Technique | Good for | Trouble |
|---|---|---|
| State machine | Few clear modes: patrol, chase, attack | Transitions multiply |
| Behaviour tree | Priorities with interrupts; designer-friendly tools | Deep trees hide why something happened |
| Utility scoring | Many competing options: needs, targets, abilities | Curves need tuning and debug views |
| Planner (GOAP) | Combining actions towards goals in varied spaces | Harder to predict and direct |

*F.E.A.R.* is the classic planner example. Jeff Orkin's 2006 talk describes a state machine with only three states, with a
planner choosing the action sequences. Its apparent teamwork still depended on squad behaviour the player could see and hear.

**Utility scoring** in a few lines, with a small bonus for the current action so the enemy does not dither:

```python
def choose(state, current=None, stick=0.1):
    hp, ammo, dist = state["hp"], state["ammo"], state["dist"]   # all scaled 0..1
    scores = {
        "retreat": (1 - hp) ** 2,
        "reload":  (1 - ammo) ** 2 * (0.5 + 0.5 * dist),   # safer when far away
        "shoot":   ammo * (1 - abs(dist - 0.5)),           # prefers middle range
        "advance": dist * hp * 0.8,
    }
    if current:
        scores[current] += stick
    return max(scores, key=scores.get), {k: round(v, 2) for k, v in scores.items()}

print(choose({"hp": 1.0, "ammo": 1.0, "dist": 0.5}))
print(choose({"hp": 0.9, "ammo": 0.1, "dist": 0.9}))
print(choose({"hp": 0.1, "ammo": 0.6, "dist": 0.4}))
```

Show the scores above each enemy in a debug view. Most tuning problems become obvious within a minute.

**Stealth guard, designed from the player's side.** Unaware, then curious (stops, turns, bark, meter fills), then
searching (goes to the last known spot), then alert (calls others). Each step has a sound, a pose and enough time to
react. After a search the guard returns to patrol slightly more watchful, so the player's action had a consequence.

**Companions**: stay out of doorways and firing lines, keep up without being told, do visible useful things, and never fail
the mission by themselves.

## Trade-offs
- **Predictable vs surprising**: predictable enemies can be mastered; surprise keeps replays fresh. Vary the choice of action, keep the tell constant.
- **Systemic vs scripted**: systems create stories nobody wrote; scripts guarantee the moment. Script the introduction, let systems run after.
- **Honest vs cheating**: AI that uses hidden information is cheap to build and feels unfair when noticed. If it cheats, let it cheat in the player's favour.

## Gotchas
- Perfect aim and instant reaction are the default for code. Add delay and error on purpose.
- All enemies thinking on the same frame look like a chorus line, and cost a spike. Stagger them.
- Difficulty raised only through health and damage. Better perception, aggression or coordination changes play more.
- Barks repeated every few seconds. Add cooldowns and variants.
- NPCs stuck on geometry undo every other impression of intelligence. Test navigation first.

## Related
- [[combat-and-encounter-design]] - roles, telegraphs and how enemies combine.
- [[flow-and-difficulty-curves]] - scaling behaviour with player skill.
- [[audio-and-music-design]] - barks and cues in the mix.
- [[settlement-expansion-and-terrain]] - scoring and long-term goals for settlers.
- [[generative-ai-in-games]] - language models as NPC dialogue, and their limits.
- [[stealth-design]] - detection, noise and recovery from the player's side.
- [[horror-design]] - a threat that hunts without cheating visibly.
- [[systemic-design]] - enemies that follow the same rules as the world.

## References
- Jeff Orkin, "Three States and a Plan: The A.I. of F.E.A.R." (GDC 2006).
- Michael Booth, "The AI Systems of Left 4 Dead" (2009).
- Game AI Pro series (free chapters on behaviour trees and utility systems): https://www.gameaipro.com/
- Dave Mark, "Behavioral Mathematics for Game AI" (2009).
