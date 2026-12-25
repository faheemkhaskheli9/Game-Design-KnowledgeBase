---
title: Metroidvania design
category: mechanics
tags: [metroidvania, ability-gating, backtracking, interconnected-map, exploration, softlock, shortcuts, lock-and-key]
use_cases:
  - "design a metroidvania map"
  - "players get lost or hate backtracking"
  - "how do I gate areas with abilities?"
  - "check that the player cannot get stuck without a needed ability"
status: draft
last_verified: 2026-12-25
sources:
  - https://www.gamedeveloper.com/design/the-foundation-of-metroidvania-design
  - https://www.pcgamer.com/uk/how-to-design-a-great-metroidvania-map
  - https://gamedeveloper.com/design/how-the-i-hollow-knight-i-devs-mapped-out-their-metroidvania-
  - https://itch.io/devlog/87273/the-pacing-of-metroidvania-games.amp
  - https://amara.org/subtitles/Aci4iDbgsAtY/en/1/download/Why%20You%20Didnt%20Get%20Lost%20in%20Metroid%20Dread.en.txt
  - https://allthings.how/metroidvania-explained-design-pillars-history-scope/
---

# Metroidvania design

## Summary
A metroidvania is one connected world that opens up as the player gains abilities. The joy is remembering a blocked path
and coming back with the answer. It works when locks are memorable, abilities are useful everywhere, and the way back is
short or has changed.

## Key concepts
- **Lock and key**: a high ledge is a lock, the double jump is its key.
- **Hard gate**: cannot pass without the ability. **Soft gate**: possible, but hard, so experts can go early.
- **Knowledge gate**: the player could always pass, but did not know how.
- **Critical path**: the shortest order of rooms and abilities that finishes the game.
- **Backtracking**: going through known rooms again. Good when they play differently, dull when they do not.
- **Shortcut**: a door or lift that opens from the far side and ties the map together.
- **Softlock**: the player can still move but can no longer finish.

## When to use / scenarios
- A 2D or 3D action or exploration game where one place should grow familiar.
- Players say "I do not know where to go" or "I walked for ten minutes for nothing".
- Adding ability gates to a platformer or action game.
- Avoid it for a small team without time to retest. Each new ability touches every room that already exists.

## How it works / example
**Design abilities first.** A good one is three things: a way to move, a tool in fights, and a key for several kinds of
lock. An ability that only opens doors of one colour is just a key card.

**Order of work**
1. List the abilities and what each one opens.
2. Draw the map as a graph: rooms, links, and the ability that each link needs.
3. Show a lock before its key, and make it look special so that it is remembered.
4. After the player finds an ability, ask for it at once in a safe room. A room that can be left only with the new
   ability makes sure that it was found and understood.
5. Place locks for it near the way back, then further away.
6. Loop each area back to a hub or save point with a shortcut.
7. Check the graph with a script, then with players.

**Check for softlocks.** This tries every order in which a player could move and collect, and reports states from which
the goal can no longer be reached:

```python
ITEMS = {"cave": "dash", "tower": "double jump"}
LINKS = [                                    # from, to, ability needed
    ("hub", "cave", None), ("cave", "hub", "dash"),
    ("hub", "tower", "dash"), ("tower", "hub", None),
    ("hub", "pit", None), ("pit", "hub", "double jump"),
    ("hub", "gate", "double jump"),
]

def enter(room, have):
    return room, have | ({ITEMS[room]} if room in ITEMS else set())

def reachable(start):
    seen, todo = {start}, [start]
    while todo:
        room, have = todo.pop()
        for a, b, need in LINKS:
            if a == room and (need is None or need in have):
                state = enter(b, have)
                if state not in seen:
                    seen.add(state)
                    todo.append(state)
    return seen

def stuck(goal):
    states = reachable(enter("hub", frozenset()))
    return [s for s in states if all(room != goal for room, _ in reachable(s))]

for room, have in sorted(stuck("gate"), key=lambda s: len(s[1])):
    print("stuck in", room, "with", sorted(have) or "nothing")
```

Output:

```
stuck in pit with nothing
stuck in pit with ['dash']
```

The cave is safe even though its exit needs the dash, because the dash lies inside. The pit is a trap: give it a way out
that needs nothing, or put the lock at its entrance.

**Help players without a marker on everything**
- *Metroid Dread*, in one analysis, keeps many locks near their keys, and gives a teleporter close by when the lock is far.
- The makers of *Hollow Knight* tried linking rooms at random and dropped it. They planned areas around a central
  crossroads. They called a useful map that still leaves discovery one of their biggest challenges.
- Mark blocked paths on the map automatically, or let players place their own pins.
- Give areas strong shapes, colours and music, so that "the green place with the bell" is a direction.

**Make the way back worth it.** New enemies, a faster route with the new ability, a secret that was visible before, or
fast travel once an area is known.

## Trade-offs
- A strict order is easy to balance and feels like a corridor. A free order feels like discovery and is harder to test.
- Showing the goal saves time and removes the search that some players came for. Make hints an option.
- Early fast travel cuts dull walks and stops players from learning the map.
- Soft gates please experts and make beginners think they must do the hard jump.

## Gotchas
- The lock is forgotten because it was seen once, hours ago. Show it more than once.
- A gate looks like a hard challenge, so players try for twenty minutes. Make "not yet" clear.
- Two abilities whose locks look alike.
- One ability makes older ones useless.
- Save points inside a one-way area, which turn a softlock into a lost save.
- Testing only the planned route. Players will do the areas in every order that the map allows.

## Related
- [[level-design-and-pacing]] - gating, landmarks and rhythm inside an area.
- [[platforming-and-movement]] - movement that stays fun on the tenth visit.
- [[open-world-and-exploration]] - pulling players with curiosity.
- [[boss-design]] - bosses as tests of a new ability.
- [[puzzle-design]] - teaching a rule before testing it.
- [[saving-checkpoints-and-failure]] - save rooms and the walk back after death.
- [[scope-and-production-planning]] - why a connected map costs more to change.

## References
- Game Developer, "The Foundation of Metroidvania Design"; itch.io devlog on metroidvania pacing.
- PC Gamer and Game Developer interviews about the map of *Hollow Knight*.
- "Why You Didn't Get Lost in *Metroid Dread*" (video transcript).
- These pages were checked through search extracts, not read in full. The map in the code is an illustration.
