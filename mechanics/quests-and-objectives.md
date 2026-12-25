---
title: Quests and objectives
category: mechanics
tags: [quests, objectives, missions, side-quests, fetch-quest, quest-log, open-world, rpg, journal]
use_cases:
  - "my side quests feel like chores"
  - "design quests that are not fetch ten items"
  - "players do not know what to do next"
  - "quests break when done in the wrong order"
status: draft
last_verified: 2026-12-24
sources:
  - https://www.gamedeveloper.com/marketing/10-key-takeaways-from-the-quest-design-of-cyberpunk-2077-and-the-witcher-3
  - https://www.pcgamer.com/games/rpg/fallout-co-creator-tim-cain-boils-rpgs-down-into-9-different-types-of-quests-but-warns-more-of-one-thing-means-less-of-another/
  - https://www.gamesradar.com/games/the-witcher/the-witcher-4s-narrative-lead-is-holding-onto-some-of-his-earliest-witcher-3-feedback-for-the-rpgs-sequel-we-dont-do-fetch-quests
  - https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/109
---

# Quests and objectives

## Summary
A quest is a goal with a reason, an obstacle and a change at the end. Objectives point the player at the fun; they do not
replace it. This topic covers building quests from situations rather than task lists, making objectives clear without
leading the player by the hand, and keeping quest logic from breaking when players do things out of order.

## Key concepts
- **Goal, reason, obstacle, change.** If nothing is different afterwards (world, character, knowledge, options), it was an errand.
- **The task is not the quest.** "Collect five herbs" can be dull or tense. What matters is what stands in the way and what the player decides.
- **Nine basic types.** Tim Cain lists murder, kill, fetch, collect, delivery, escort, talk, puzzle and timed. Useful for checking variety, not as a recipe.
- **Several solutions**: strong when they come from systems that already exist (stealth, talk, force), expensive when each is scripted.
- **Objective clarity**: the player can always answer "what am I trying to do, where, and why?", also after a two-week break.
- **Quest state**: a quest is a small state machine. Most quest bugs are states nobody wrote down.

## When to use / scenarios
- RPGs, open worlds, survival and life sims, live games with daily tasks.
- Testers click through dialogue and follow the marker without knowing why.
- Every side quest has the same shape.
- Not needed when the core loop already sets goals (a roguelike run, a match). Extra quests there can pull players away from good play.

## How it works / example
**Turn an errand into a quest**

| Step | Errand | Quest |
|---|---|---|
| Ask | "Bring five herbs" | The healer has medicine for one of two patients |
| Obstacle | Walk there | The herbs grow in a rival's garden |
| Decision | None | Steal, bargain, or ask the rival's sick brother to help |
| Change | 50 gold | One patient lives, one family remembers it, a new trader or a new enemy appears |

The second version uses the same places and characters. What it adds is a decision with a visible result ([[meaningful-choices]]).

**Principles from CD Projekt Red.** Its designers describe an early rule of "we don't do fetch quests". In a 2023 GDC talk,
quest director Pawel Sasko advised giving story threads room to breathe, holding back some information so that players want
the story, cutting repeated explanations, and making consequences visible, since players miss subtle ones.

**Objective text**: verb, target, place. "Find out who poisoned the well (ask in the tavern)" beats "Investigate". Keep a
one-line recap of why in the log. Offer guidance in layers: natural landmarks, then directions in dialogue, then an optional marker.

**Check the quest graph.** Write what each quest needs and what it gives, then test that everything can be reached and that
no choice locks the main path:

```python
def reachable(quests, start=frozenset()):
    """quests: name -> (needs, gives, blocks). Tries every order; returns (seen quests, dead-end states)."""
    seen, ends, stack, visited = set(), [], [(frozenset(start), frozenset())], set()
    while stack:
        facts, done = stack.pop()
        if (facts, done) in visited:
            continue
        visited.add((facts, done))
        options = [q for q, (needs, _, blocks) in quests.items()
                   if q not in done and needs <= facts and not (blocks & facts)]
        if not options:
            ends.append(done)
        for q in options:
            seen.add(q)
            stack.append((facts | quests[q][1], done | {q}))
    return seen, ends

Q = {   # needs, gives, blocked by
    "meet healer":    (set(), {"healer"}, set()),
    "steal herbs":    ({"healer"}, {"herbs", "rival angry"}, {"herbs"}),
    "bargain":        ({"healer"}, {"herbs", "trader"}, {"herbs", "rival angry"}),
    "cure patient":   ({"herbs"}, {"cured"}, set()),
    "rival's secret": ({"trader"}, {"key"}, set()),
    "finale":         ({"cured", "key"}, {"end"}, set()),
    "lost letter":    ({"mayor"}, {"letter"}, set()),
}
seen, ends = reachable(Q)
print("never available:", sorted(set(Q) - seen))
print("endings without the finale:", [sorted(e) for e in ends if "finale" not in e])
```

It finds two real bugs: "lost letter" needs a fact nothing provides, and stealing the herbs locks the finale, because only
the trader gives the key. The search tries every order, so run it on one quest line at a time.

**Failure**: prefer outcomes over failure. If the player is late or loses, let the story continue with a cost. CD Projekt's
quest team has described not failing quests because of main story choices.

## Trade-offs
- **Markers vs discovery**: markers respect time and make players stare at the map; no markers reward attention and lose some players. Make guidance a setting.
- **Many short vs few deep quests**: Cain's warning is that budgets are fixed, so more of one thing means less of another.
- **Handmade vs generated**: generated tasks fill time and support systems; handmade ones are remembered. Label repeatable tasks honestly.
- **Freedom vs urgency**: "Hurry, the city is burning" clashes with thirty side quests. Lower the urgency or let the clock be real.

## Gotchas
- Rewarding quests so well that players do ones they dislike ([[reward-schedules-and-loot]]).
- Items or characters that are needed later but can be sold, killed or skipped.
- Players who already did it: accept the wolf pelts collected before the quest was given.
- Escort characters who walk at a different speed from the player and cannot defend themselves.
- A log with forty open entries and no way to sort, hide or track one.
- Backtracking as length. If the walk is empty, skip it or put something on the way back.

## Related
- [[narrative-and-player-agency]] - choices, consequences and branching cost.
- [[meaningful-choices]] - what turns a task into a decision.
- [[level-design-and-pacing]] - landmarks and guidance without markers.
- [[progression-systems]] - what quests unlock.
- [[retention-and-session-design]] - daily and weekly tasks without pressure.
- [[saving-checkpoints-and-failure]] - storing quest state safely.
- [[open-world-and-exploration]] - places that give a reason to visit without a quest.

## References
- Game Developer, "Key takeaways from the quest design of Cyberpunk 2077 and The Witcher 3" (Pawel Sasko, GDC 2023), and "From The Witcher 3 to Cyberpunk: The evolution of CD Projekt's quest design".
- PC Gamer, Tim Cain on nine types of RPG quest.
- GamesRadar, Philipp Weber on "we don't do fetch quests".
- Xbox Accessibility Guideline 109, Objective clarity.
- Jeff Howard, "Quests: Design, Theory, and History in Games and Narratives" (2nd edition, Routledge).
