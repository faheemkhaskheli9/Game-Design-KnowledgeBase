---
title: Roguelike and roguelite design
category: mechanics
tags: [roguelike, roguelite, permadeath, runs, meta-progression, procedural, hades, replayability]
use_cases:
  - "how do I structure runs in a roguelite?"
  - "players win through upgrades and not through skill"
  - "losing a run feels like wasted time"
status: draft
last_verified: 2026-12-25
sources:
  - https://en.wikipedia.com/wiki/Roguelike
  - https://gamestudies.org/2403/articles/cartlidge
  - https://www.avclub.com/hades-and-failure
  - https://gdconf.com/news/roguelikes-and-narrative-design-hades-creative-director-greg-kasavin-gdc-podcast-ep-16
---

# Roguelike and roguelite design

## Summary
A roguelike makes you start again and gives you a reason to want to: a new situation, and a wiser player. This topic covers the
structure of a run, what may carry over between runs, and how to keep a loss worth having. It applies to dungeon crawlers and to any
genre borrowing the run format.

## Key concepts
- **Runs, loss, variation.** The Berlin Interpretation (2008) lists factors such as random generation, permadeath and turn-based play. It describes a tradition and is not a rule that you must follow.
- **Roguelike vs roguelite.** In the stricter form only the player's knowledge carries over. In the looser form the character also gains something.
- **The build is the story.** Each run should produce a sentence: "the poison run where I had no armour".
- **Loss must pay out.** Knowledge, an unlock, a scene, or a near miss. *Hades* is widely praised for making death move the story forward, so failing is also progress.
- **Decisions under uncertainty.** Routes, shops and offers matter because you do not know what comes next.

## When to use / scenarios
- You want replay value from a limited amount of content.
- Players enjoy the core action but have no reason to begin again.
- Testers restart until they get a good opening.
- When NOT to use it: long authored stories, or builds that need hours before they become interesting. Losing them hurts more than it teaches.

## How it works / example
**Run skeleton, thirty to forty minutes**

| Part | Purpose | Must contain |
|---|---|---|
| Opening | Give the run an identity fast | One strong offer in the first two minutes |
| Early | Shape the build | Three to five picks, cheap mistakes |
| Middle | Test the build against its weakness | A route choice between safe and rich |
| Peak | Let the build shine | A fight the finished build enjoys |
| End | Boss, then results | What was close, what is new, one button to restart |

**What may carry over**

| Kind | Effect | Risk |
|---|---|---|
| Knowledge | Player improves | Needs a readable game |
| New options | More variety next time | Weakens the pool if they are filler |
| Story and characters | Loss becomes a chapter | Costly to write |
| Permanent power | Everyone finishes eventually | The first runs feel rigged; skill is hidden |

Check for permanent power: could a skilled player win with no upgrades? If not, early losses are a toll, not a lesson. If you want
power as a safety net, make it an option that players switch on.

**Offer design.** At each choice give one that deepens the build, one that covers a weakness and one that suggests a new direction.
Track the runs abandoned in the first five minutes: that number measures how much the opening matters, and how boring it is.

## Trade-offs
- **Short vs long runs**: short runs lower the cost of losing; long ones allow deeper builds. Mid-run saving softens the choice.
- **Fair vs wild**: high variance makes stories and unfair losses. Guarantee a minimum (a shop, a healing spot) and leave the top open.
- **Unlocks**: they teach step by step, and annoy returning players who must re-earn them.
- **Difficulty tiers**: added modifiers after a win extend the game for experts at low cost.

## Gotchas
- Adding unlocks that make the average offer worse, so veterans have weaker runs than beginners.
- Random rooms that differ only in layout. Variation must change decisions ([[procedural-generation]]).
- Deaths from off-screen or unidentified causes at minute thirty-five.
- A results screen that lists numbers and hides the one thing that went wrong.
- Long unskippable openings, watched hundreds of times.

## Related
- [[procedural-generation]] - building rooms and maps that are always playable.
- [[randomness-and-luck]] - luck that players accept.
- [[deckbuilders-and-card-games]] - the most common hybrid.
- [[progression-systems]] - unlocks and meta-progression in general.
- [[saving-checkpoints-and-failure]] - what a loss should cost.

## References
- Roguelike, including the Berlin Interpretation (Wikipedia): https://en.wikipedia.com/wiki/Roguelike
- Cartlidge, article on roguelikes (Game Studies 24/3): https://gamestudies.org/2403/articles/cartlidge
- "Hades and failure" (The A.V. Club): https://www.avclub.com/hades-and-failure
- Greg Kasavin on roguelikes and narrative design (GDC Podcast): https://gdconf.com/news/roguelikes-and-narrative-design-hades-creative-director-greg-kasavin-gdc-podcast-ep-16
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
