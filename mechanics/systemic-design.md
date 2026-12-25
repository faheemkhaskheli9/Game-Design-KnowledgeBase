---
title: Systemic design
category: mechanics
tags: [systemic, emergence, immersive-sim, interactions, chemistry-system, sandbox, physics, simulation]
use_cases:
  - "make game systems interact with each other"
  - "players should solve problems in their own way"
  - "the game has many features but they feel separate"
  - "get more variety without making more content"
status: draft
last_verified: 2026-12-25
sources:
  - https://gamesbeat.com/the-legend-of-zelda-breath-of-the-wild-makes-chemistry-just-as-important-as-physics/
  - https://gamedeveloper.com/design/forging-i-zelda-i-s-future-by-revisiting-its-past
  - https://gamedeveloper.com/design/explorer-gmk-an-excerpt-from-the-spelunky-book
  - https://gamedeveloper.com/design/how-i-spelunky-i-s-designer-set-out-to-create-complexity-with-simplicity
  - https://amara.org/videos/9nZEAcMokr8o/en/3100892
  - https://core.ac.uk/download/219838867.pdf
---

# Systemic design

## Summary
A systemic game is built from general rules that apply to everything, so objects affect each other without a designer
scripting each case. Fire burns grass whether the player, an enemy or lightning started it. This gives players room to
invent solutions, at the price of less control and more testing.

## Key concepts
- **Rule instead of script**: "fire burns wood" is a rule. "This torch opens this door" is a script.
- **Shared language**: objects talk through common properties (wet, hot, heavy, loud), not through special cases for each pair.
- **Emergence**: situations nobody wrote, which still make sense from the rules.
- **Multiplicative play**: Nintendo's term for *Breath of the Wild*. Each new thing combines with the old ones, so it adds many uses and not one.
- **Symmetry**: rules treat player, enemies and items alike. If enemies can fall into traps, the player can plan with it.
- **Readable rules**: a surprise is good only if the player can say afterwards why it happened.
- **Fault tolerance**: a plan that goes wrong leads to a new situation, not straight to the reload screen.

## When to use / scenarios
- The fantasy is being clever: immersive sims, survival, roguelikes, stealth, sandbox games.
- A small team needs variety and cannot make hundreds of unique scenes.
- Existing features sit side by side: weather that only looks nice, or fire that only hurts enemies.
- Not when a scene must play exactly one way, such as a tightly directed story moment or a pure logic puzzle.

## How it works / example
**How released games did it**
- ***Breath of the Wild***: next to the physics engine, which calculates movement by rules, the team built what it called a chemistry engine, which calculates states by rules. Elements such as fire, water and ice meet materials such as trees, rocks and the player.
- ***Spelunky***: the player, monsters and items are all versions of one kind of object and follow the same rules. A thrown item can hit an enemy or set off a trap.
- ***Deus Ex***: some enemies explode when they die, and that blast can be used to open doors.

**Build it in this order**
1. List the things the player already meets. Give each a few properties, not a unique script.
2. Choose two or three forces that change properties, such as fire, water and electricity.
3. Write each rule once, between a force and a property.
4. Let every object follow the rules, including the player and enemies.
5. Show each state clearly: wet things shine, hot things smoke.
6. Teach one rule alone, then two together, then step back.

The sketch stores a few rules, spreads the results through a line of objects, and lists objects that react to nothing.

```python
RULES = {                       # (force, property) -> (force passed on, new state)
    ("fire", "flammable"): ("fire", "burning"),
    ("fire", "frozen"): ("water", "melted"),
    ("fire", "explosive"): ("blast", "exploded"),
    ("spark", "metal"): ("spark", "charged"),
    ("spark", "wet"): ("spark", "charged"),
    ("spark", "explosive"): ("blast", "exploded"),
    ("blast", "fragile"): (None, "broken"),
    ("water", "flammable"): (None, "wet through"),
}
THINGS = {
    "grass": {"flammable"}, "crate": {"flammable", "fragile"}, "barrel": {"explosive", "metal"},
    "ice wall": {"frozen"}, "door": {"fragile", "metal"}, "puddle": {"wet"}, "statue": {"heavy"},
}

def react(force, thing):
    for (f, prop), result in RULES.items():
        if f == force and prop in THINGS[thing]:
            return result
    return None

def chain(force, row):
    log = []
    for thing in row:
        result = react(force, thing) if force else None
        if not result:
            break
        force, state = result
        log.append(f"{thing} {state}")
    return log

print(chain("fire", ["grass", "crate", "barrel", "door"]))
print(chain("spark", ["puddle", "door", "barrel", "crate"]))
forces = sorted({f for f, _ in RULES})
live = [(f, t) for f in forces for t in THINGS if react(f, t)]
print(len(RULES), "rules give", len(live), "working pairs")
print("inert:", [t for t in THINGS if not any(react(f, t) for f in forces)])
```

Output: burning grass lights the crate, the barrel explodes and the door breaks, though no rule mentions a grass-to-door
plan. In the second row the barrel is charged and does not explode, because its metal rule comes
first: decide on purpose what happens when two rules match. Eight rules give 11 working pairs. The statue is inert: give it a property that something uses, or accept that it
is scenery and make it look like scenery.

**Leave room in the level.** Rules need space to meet. Put several useful things near each problem, offer more than one
way in, and do not lock the clever solution because it was not the planned one.

**Room test: three verbs.** For each obstacle, list solutions using force, stealth, talk, movement and environment. At
least three should work. If all need the same tool, the room has one solution with three skins.

**Contain the risk.** Define what may never break (main characters, exits, save points), and leave a spare route or a
respawning tool, so that a creative failure is not a dead end.

## Trade-offs
- Variety grows from few rules, but so do bugs. Test rules with automatic pair checks, not only by hand.
- Freedom weakens story control. Protect only the few objects that the story really needs.
- Simulation costs performance and time. Players value effects they can see and use, not hidden accuracy.
- Deep rules reward experts. New players need a simple solution that always works too.

## Gotchas
- One best tool beats all combinations. Limit it, or make other tools better in certain places.
- Exceptions without a reason: this wood burns, that wood does not. Players stop trusting the rules.
- Chain reactions that kill the player from off screen. Add a sound, a delay or a limit.
- Loops that never end, such as fire that spreads for ever. Give each state a duration or fuel.
- Systems that only enemies notice, or that nobody notices. If players never use it, cut it.
- Adding objects before the rules are fun with five of them.

## Related
- [[meaningful-choices]] - many solutions matter only if they differ in cost and risk.
- [[puzzle-design]] - puzzles with several valid answers.
- [[enemy-and-npc-behaviour]] - enemies that notice and use the same rules.
- [[stealth-design]] - noise, light and distraction as systems.
- [[procedural-generation]] - new layouts give the rules new situations.
- [[game-balance]] - finding the one combination that beats all others.

## References
- GamesBeat and Game Developer on the *Breath of the Wild* GDC 2017 talk.
- Game Developer: an excerpt from Derek Yu's *Spelunky* book, and an interview about the design.
- Game Maker's Toolkit, "The Rise of the Systemic Game" (transcript), for the *Deus Ex* example.
- Aalto University thesis on level design and emergence.
- These pages were checked through search extracts, not read in full. The code is an illustration, not taken from any game.
