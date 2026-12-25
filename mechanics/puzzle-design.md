---
title: Puzzle design
category: mechanics
tags: [puzzle, insight, aha, hints, red-herring, portal, the-witness, baba-is-you, teaching]
use_cases:
  - "design puzzles that feel clever instead of obscure"
  - "players brute-force or guess the solution"
  - "players get stuck and quit; should I add hints?"
  - "order puzzles so each one teaches the next"
status: draft
last_verified: 2026-12-24
sources:
  - https://gamedeveloper.com/design/indiecade-inside-jonathan-blow-s-puzzle-design-process
  - https://gamedeveloper.com/design/against-orgasmic-puzzle-design
  - https://schellgames.com/art-of-game-design
---

# Puzzle design

## Summary
A puzzle is a problem with an answer that the player finds by understanding something. The pleasure is the change in
understanding, not the opened door. Good puzzles come from the consequences of simple rules; bad ones hide information
or ask the player to read the designer's mind.

## Key concepts
- **One insight per puzzle.** Write it as a sentence: "a portal keeps your speed". If you cannot, it is probably a chore.
- **The catch**: the obvious approach fails for a reason the player can see, and that reason points to the insight.
- **Explore the rules, then curate.** Jonathan Blow describes finding puzzles by asking what a mechanic's rules imply, rather than deciding on puzzles first.
- **Small possibility space**: few objects, all visible. Difficulty should come from thinking, not searching.
- **Fair knowledge**: every fact needed has been shown and used before.
- **Verification**: the player can tell the solution is right, and why.

## When to use / scenarios
- Puzzle games, and puzzle rooms inside action or adventure games.
- Players solve rooms without being able to explain how.
- One room stops most testers.
- Not when several answers should compete on merit; that is a decision, see [[meaningful-choices]].

## How it works / example
**Workflow**
1. List the consequences of the rules, including odd ones. Play with the toy, not the level editor.
2. Pick one consequence and build the smallest room where it is the only way through.
3. Remove everything that does not serve the insight.
4. Look for unintended solutions. Keep the ones that show understanding; block the ones that skip it.
5. Watch someone new, silently. Note their first wrong idea; the room should answer it.
6. Order rooms so each insight is introduced alone, then combined, then turned around.

**Check solvability and length by search.** For grid or state puzzles a breadth-first search finds the shortest solution
and exposes shortcuts. This jug puzzle (3 and 5 litres, measure 4) shows the pattern:

```python
from collections import deque

def solve(caps, goal):
    start = (0,) * len(caps)
    prev, queue = {start: None}, deque([start])
    while queue:
        s = queue.popleft()
        if goal in s:
            path = []
            while s is not None:
                path.append(s)
                s = prev[s]
            return path[::-1], len(prev)
        nxt = []
        for i, c in enumerate(caps):
            nxt += [s[:i] + (c,) + s[i + 1:], s[:i] + (0,) + s[i + 1:]]      # fill, empty
            for j, d in enumerate(caps):
                if i != j:
                    m = min(s[i], d - s[j])                                  # pour i into j
                    t = list(s); t[i] -= m; t[j] += m
                    nxt.append(tuple(t))
        for n in nxt:
            if n not in prev:
                prev[n] = s
                queue.append(n)
    return None, len(prev)

path, seen = solve((3, 5), 4)
print(len(path) - 1, "moves,", seen, "states seen:", path)
```

Move count is not difficulty: a two-move puzzle with a hidden insight can be harder than a thirty-move one. Use the search
to prove it can be solved, find shortcuts and catch dead ends; use people to judge difficulty.

**Hints in steps**: first restate the goal, then point at the part that matters, then give the insight, then the answer.
Let the player ask, and never interrupt someone who is thinking.

## Trade-offs
- **Linear vs open order**: a fixed order teaches cleanly but one hard room blocks everything; several open puzzles let a stuck player leave and return.
- **One vs many solutions**: one is easier to teach with; many feel creative and are harder to test.
- **Teaching by play vs text**: wordless teaching is elegant and slower to design; one short line can save a room.

## Gotchas
- Red herrings: false leads add time, not depth.
- Solutions known but tedious to carry out. Once it is understood, let it be finished quickly.
- Resets that cost a long walk, or states that can never be won and do not say so. Give undo and instant restart.
- Clues that rely on one language, culture, colour or sound ([[accessibility-design]]).
- Judging difficulty yourself. You can never unknow the answer.

## Related
- [[level-design-and-pacing]] - introduce, develop, twist, conclude.
- [[onboarding-and-tutorials]] - teaching rules without lectures.
- [[flow-and-difficulty-curves]] - spacing hard rooms and rests.
- [[playtesting-and-metrics]] - finding where people really stop.
- [[meaningful-choices]] - the counterpart: problems with no single answer.
- [[systemic-design]] - problems with solutions the designer did not plan.

## References
- Game Developer, "IndieCade: Inside Jonathan Blow's Puzzle Design Process" (talk with Marc ten Bosch, 2011).
- Hamish Todd, "Against Orgasmic Puzzle Design" (2013), an argument that the content of the insight matters more than the thrill.
- Jesse Schell, "The Art of Game Design", chapter on puzzles.
