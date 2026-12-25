---
title: Dialogue systems
category: experience
tags: [dialogue, barks, storylets, branching, quality-based-narrative, writing, localisation, npc]
use_cases:
  - "how do I structure dialogue without an exploding tree?"
  - "characters should react to what the player did"
  - "NPCs repeat the same line"
status: draft
last_verified: 2026-12-25
sources:
  - https://cdn.fastly.steamstatic.com/apps/valve/2012/GDC2012_Ruskin_Elan_DynamicDialog.pdf
  - https://gdcvault.com/play/1015528/AI-driven-Dynamic-Dialog-through
  - https://emshort.blog/2019/11/29/storylets-you-want-them/
  - https://emshort.blog/2016/04/12/beyond-branching-quality-based-and-salience-based-narrative-structures/
  - https://mkremins.github.io/publications/Storylets_SketchingAMap.pdf
---

# Dialogue systems

## Summary
A dialogue system decides who says what, when and why. Hand-drawn trees suit a few important conversations; reactive worlds need lines that are chosen by the current state. This topic
compares the main structures, shows a small rule matcher, and lists the production habits that keep writing editable and translatable.

## Key concepts
- **Tree with fold-back.** Branches separate and return. Clear and dramatic, and expensive as it grows.
- **Hub.** A list of topics around a neutral point. Good for questions, weak for drama.
- **Storylets.** Self-contained pieces with conditions and effects. The term comes from Failbetter Games (*Fallen London*). Content can be added without redrawing a tree.
- **Quality-based or salience-based.** In the first the player picks from pieces unlocked by their qualities; in the second the system picks the most relevant one.
- **Barks.** Short lines in play. Elan Ruskin's talk on Valve's system describes matching facts about the world against thousands of lines, where the most specific match wins.

## When to use / scenarios
- The dialogue graph no longer fits on a screen.
- Players do something remarkable and nobody mentions it.
- Writers wait for programmers to add each condition.
- When NOT to use it: a linear story with a dozen scenes. Plain scripts are faster and better directed.

## How it works / example
**Most specific rule wins**

```python
RULES = [
    ({"event": "see_enemy"}, "Contact!"),
    ({"event": "see_enemy", "place": "bridge"}, "On the bridge!"),
    ({"event": "see_enemy", "place": "bridge", "ally_down": True}, "They're on the bridge, and Mira is down!"),
    ({"event": "see_enemy", "met_before": True}, "Them again."),
]
used = {}

def say(facts):
    fits = [(len(cond), -used.get(i, 0), -i, i) for i, (cond, _) in enumerate(RULES)
            if all(facts.get(k) == v for k, v in cond.items())]
    if not fits:
        return None                       # silence is a valid answer
    i = max(fits)[-1]
    used[i] = used.get(i, 0) + 1
    return RULES[i][1]

now = {"event": "see_enemy", "place": "bridge", "met_before": True}
print(say(now), "|", say(now), "|", say({**now, "ally_down": True}), "|", say({"event": "reload"}))
assert say({"event": "see_enemy"}) == "Contact!"
```

The general line is always a safe fallback, and writers add special cases without touching old ones. Equal matches take turns, so repeats are rarer. A real system adds cooldowns, priorities and "say once".

**A storylet card**: title; needs (`trust >= 3`, `not told_secret`); text; choices; effects (`told_secret = yes`); once or repeatable. Show players why a locked option is locked where a goal helps them.

**Choice wording.** The button must predict the line. If the character will shout, the button should not say "Disagree". A small hint of tone prevents most complaints.

**Production habits**
- One text source with stable line IDs, speaker, context note and maximum length.
- A tool in which writers can play a conversation without the game.
- Automatic checks: missing lines, dead ends, conditions that can never be true, variables set and never read.
- Never build sentences from fragments. Other languages have different word order and grammar ([[localisation-and-culturalisation]]).

## Trade-offs
- **Authored vs reactive**: authored scenes have rhythm; reactive lines have relevance. Use both, in different places.
- **Voiced vs text**: voice adds emotion and fixes the script early.
- **Many small reactions vs few large branches**: reactions are cheap and make the world feel attentive.
- **Free text or generated speech**: flexible, and hard to control and test. See [[generative-ai-in-games]].

## Gotchas
- Barks during important dialogue. Give speech a queue and priorities.
- A joke that is funny once and plays forty times.
- Choices that all lead to the same answer, one after another.
- Flags named `flag_17`, understood by one person who has left.
- Unskippable text on the second visit.

## Related
- [[narrative-and-player-agency]] - what choices should mean.
- [[quests-and-objectives]] - giving and tracking goals in talk.
- [[enemy-and-npc-behaviour]] - barks that explain what characters think.
- [[localisation-and-culturalisation]] - text that survives translation.
- [[worldbuilding-and-environmental-storytelling]] - saying it without words.

## References
- Elan Ruskin, AI-driven dynamic dialog (Valve, GDC 2012): https://cdn.fastly.steamstatic.com/apps/valve/2012/GDC2012_Ruskin_Elan_DynamicDialog.pdf
- GDC Vault, the same talk: https://gdcvault.com/play/1015528/AI-driven-Dynamic-Dialog-through
- Emily Short, "Storylets: you want them": https://emshort.blog/2019/11/29/storylets-you-want-them/
- Emily Short, quality-based and salience-based narrative: https://emshort.blog/2016/04/12/beyond-branching-quality-based-and-salience-based-narrative-structures/
- Kreminski and Wardrip-Fruin, Sketching a map of the storylets design space: https://mkremins.github.io/publications/Storylets_SketchingAMap.pdf
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
