---
title: Emergent systems and immersive sims
category: mechanics
tags: [emergence, immersive-sim, systemic, simulation, physics, player-expression, sandbox, problem-solving]
use_cases:
  - "how do I let players solve problems their own way?"
  - "how do systems interact without breaking the game?"
  - "what makes an immersive sim?"
status: draft
last_verified: 2026-12-25
sources:
  - https://requiem-for-games.blogspot.com/2008/02/systemic-level-design-for-emergent-play.html
  - https://www.gamedeveloper.com/design/spector-go-emergent---game-design-is-not-all-about-you
  - https://gamedeveloper.com/design/why-do-we-need-more-systemic-games-
  - https://gamestudies.org/1902/articles/soleradillon
---

# Emergent systems and immersive sims

## Summary
Emergent games give players consistent rules and let solutions arise that nobody scripted. Immersive sims apply this to believable places with
several ways through every problem. This topic covers building objects and rules that combine, levels that ask open questions,
and keeping surprise from turning into chaos.

## Key concepts
- **Rules over scripts.** "Fire burns wood" everywhere beats "this door can be burned". Consistency allows planning.
- **Few properties, many objects.** Interactions grow with the number of shared properties, such as wet, burning, heavy or loud, not with special cases.
- **Problems, not solutions.** Design a locked place and its inhabitants. Let the tools supply the answers. Warren Spector's advice is that the game is about the player's cleverness and not the designer's.
- **Intentional use.** Emergence is good when players meant it. They must be able to predict most of the result.
- **Mind the difference between depth and accident.** A bug that surprises once is a story; a system that surprises usefully is a game.

## When to use / scenarios
- Players try sensible things and the game refuses.
- Every level has one intended route, plus a vent.
- You want replay value and shareable stories without more content.
- When NOT to use it: tightly authored drama, competitive games that need tested outcomes, and small teams without time to test combinations.

## How it works / example
**An interaction table is the core document.** Write properties once, apply them to everything.

```python
RULES = {                       # (state on object, stimulus) -> new state
    ("dry", "fire"): "burning", ("oiled", "fire"): "burning",
    ("burning", "water"): "wet", ("dry", "water"): "wet",
    ("wet", "fire"): "dry",     ("dry", "oil"): "oiled",
}
world = {"crate": "dry", "door": "dry", "rope": "wet", "guard": "dry"}

def apply(target, stimulus):
    old = world[target]
    world[target] = RULES.get((old, stimulus), old)
    return f"{target}: {old} + {stimulus} -> {world[target]}"

for step in (("door", "oil"), ("door", "fire"), ("rope", "fire"), ("rope", "fire")):
    print(apply(*step))
assert world["door"] == "burning" and world["rope"] == "burning"
```

Six rules give every flammable or wettable thing in the game sensible behaviour, including the guard. Adding "metal conducts" affects all metal at once.

**Room test: three verbs.** For each obstacle, list solutions using force, stealth, talk, movement and environment. At least three should work, and
one should be something you did not plan. If all need the same tool, the room has one solution with three skins.

**Contain the risk**
- Define what may never break: main characters, exits, save points.
- Limit chains (fire dies out, alarms end).
- Give a way back: spare routes or respawning tools, so a creative failure is not a dead end.

## Trade-offs
- **Freedom vs balance**: some solution will be strongest. Make the strong ones loud, costly or situational.
- **Consistency vs realism**: players forgive unreal rules and not inconsistent ones.
- **Test cost**: each property multiplies the cases. Automated tests of the table pay for themselves.
- **Story vs freedom**: writers must react to outcomes, not to the exact way that they were reached.

## Gotchas
- Exceptions "just for this door". Each one teaches players to stop trying.
- Rewarding one style with more experience points, which decides the playstyle for them.
- Tools given in the last hour, with no room to play with them.
- Hidden interactions that nobody discovers. Let enemies or scenery demonstrate one early.
- Physics objects that solve every problem by being stacked.

## Related
- [[stealth-design]] - the most common way to approach these levels.
- [[puzzle-design]] - one intended insight instead of many solutions.
- [[meaningful-choices]] - when several routes are truly different.
- [[level-design-and-pacing]] - spaces with several ways through.
- [[qa-and-bug-triage]] - testing combinations.

## References
- Harvey Smith and Randy Smith, systemic level design for emergent play (GDC 2004, notes): https://requiem-for-games.blogspot.com/2008/02/systemic-level-design-for-emergent-play.html
- "Spector: Go emergent, game design is not all about you" (Game Developer): https://www.gamedeveloper.com/design/spector-go-emergent---game-design-is-not-all-about-you
- "Why do we need more systemic games?" (Game Developer): https://gamedeveloper.com/design/why-do-we-need-more-systemic-games-
- Soler-Adillon, on emergence and games (Game Studies 19/2): https://gamestudies.org/1902/articles/soleradillon
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
