---
title: Horror design
category: experience
tags: [horror, fear, tension, pacing, alien-isolation, ai-director, vulnerability, dread]
use_cases:
  - "my horror game stops being scary after an hour"
  - "how do I pace tension and relief?"
  - "how should the monster find the player?"
status: draft
last_verified: 2026-12-25
sources:
  - https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation
  - https://www.gamedeveloper.com/design/revisiting-the-ai-of-alien-isolation
  - https://www.gamedeveloper.com/design/fear-in-unpredictability-i-alien-isolation-i-s-brand-of-survival-horror
  - https://gamedeveloper.com/design/how-creative-assembly-brought-fear-to-i-alien-isolation-i-
---

# Horror design

## Summary
Horror works on expectation: the player imagines what may come, and the game decides how long to leave them imagining. Constant
threat wears off, so tension must rise and fall. This topic covers vulnerability, pacing with an unseen threat, a hunter that feels
alive, and how to avoid routine.

## Key concepts
- **Dread, scare, relief.** Dread is waiting, a scare is the release. Without relief there is nothing to lose again.
- **Vulnerability with agency.** The player needs weak tools, not none. Fear needs a choice that could be wrong.
- **Two brains for the hunter.** *Alien: Isolation* separates a director, which knows where the player is, from the alien, which has to find them with its own senses. The director hints at an area and never at the exact spot.
- **Measured pressure.** Its director tracks a "menace gauge" that fills with nearness and time, and pulls the creature away when it is full, because unbroken dread becomes tiring.
- **Unpredictable, not random.** A threat that learns or changes habits keeps its meaning; one that appears from nowhere is noise.

## When to use / scenarios
- Testers laugh, or run straight past the monster in the second hour.
- Every scare is a loud noise.
- Players find a hiding place that always works.
- When NOT to use it: do not add horror tension to a game that asks for relaxed creativity. A single tense chapter can work if players can see it coming.

## How it works / example
**A menace gauge in a few lines**

```python
def simulate(distances, fill=0.25, drain=0.15, close=10):
    menace, retreating, log = 0.0, False, []
    for d in distances:
        if retreating:
            menace = max(0, menace - drain)
            retreating = menace > 0.2
        else:
            menace = min(1, menace + (fill if d < close else 0.02))
            retreating = menace >= 1
        log.append(("retreat" if retreating else "hunt", round(menace, 2)))
    return log

log = simulate([20, 12, 8, 6, 5, 4, 4, 20, 25, 25, 25, 25, 25, 15])
for step, entry in enumerate(log):
    print(step, *entry)
assert ("retreat", 1) in [(s, int(m)) for s, m in log] and log[-1][0] == "hunt"
```

While retreating, the creature should still leave signs: a sound in the ceiling, a door that was closed before. The player rests but does not feel safe.

**Pacing chart for a chapter**

| Minutes | State | Means |
|---|---|---|
| 0-4 | Curious | Clues, small wrong details |
| 4-9 | Uneasy | Sounds, one glimpse |
| 9-13 | Hunted | Direct threat, limited tools |
| 13-15 | Relief | Light, safe room, music |
| 15-20 | Uneasy, new rule | The safe thing is no longer safe |

**Spend scares like money.** List every loud scare in the game. If more than one in three uses the same method, replace some with a quiet event: an
object that has moved, a familiar voice in the wrong place.

## Trade-offs
- **Combat vs helplessness**: weapons give control and end fear; scarce ammunition keeps both.
- **Hiding**: tense the first time, dull when it is waiting in a cupboard. Give hiding a risk or a cost.
- **Difficulty**: dying often turns a monster into a chore. Prefer near misses, injuries and lost resources.
- **Showing the monster**: each clear look makes it smaller.

## Gotchas
- Volume in place of tension. It startles, and players turn the sound down.
- Darkness so deep that players raise the brightness and lose the mood.
- Saving before every corridor, which removes all risk. See [[saving-checkpoints-and-failure]].
- Themes such as self-harm, abuse or illness used as decoration. Give a content warning and treat them with care.
- Testing only on the team, who know where everything is.

## Related
- [[audio-and-music-design]] - the strongest tool for dread.
- [[enemy-and-npc-behaviour]] - senses, searching and memory.
- [[stealth-design]] - hiding when players should feel in control.
- [[level-design-and-pacing]] - alternating tight and open spaces.
- [[survival-game-design]] - scarcity that forces risk.

## References
- "The perfect organism: the AI of Alien: Isolation" (Game Developer): https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation
- "Revisiting the AI of Alien: Isolation" (Game Developer): https://www.gamedeveloper.com/design/revisiting-the-ai-of-alien-isolation
- "Fear in unpredictability: Alien: Isolation's brand of survival horror" (Game Developer): https://www.gamedeveloper.com/design/fear-in-unpredictability-i-alien-isolation-i-s-brand-of-survival-horror
- "How Creative Assembly brought fear to Alien: Isolation" (Game Developer): https://gamedeveloper.com/design/how-creative-assembly-brought-fear-to-i-alien-isolation-i-
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
