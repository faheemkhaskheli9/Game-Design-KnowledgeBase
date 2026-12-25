---
title: Character design and readability
category: experience
tags: [character-design, silhouette, readability, colour, visual-hierarchy, team-fortress, identity, animation]
use_cases:
  - "players cannot tell characters or enemies apart"
  - "how do I design a memorable game character?"
  - "how do skins affect gameplay clarity?"
status: draft
last_verified: 2026-12-25
sources:
  - https://www.cs.princeton.edu/courses/archive/fall07/cos597B/papers/mitchell-team-fortress.pdf
  - https://cdn.fastly.steamstatic.com/apps/valve/2008/GDC2008_StylizationWithAPurpose_TF2.pdf
  - https://cdn.fastly.steamstatic.com/apps/valve/2008/MIGS08_ConnectingVisualsToGameplay.pdf
  - https://www.pcgamer.com/valorants-boring-characters-are-a-feature-not-a-bug
---

# Character design and readability

## Summary
A game character is a tool before it is a picture: players must recognise who it is, what it is doing and what it can do, often in a fraction of a second and
at a small size. Personality is built on top of that. This topic covers silhouette, value and colour, motion, and keeping clarity when
cosmetics arrive.

## Key concepts
- **Order of reading.** First what it is, then whose side it is on, then what it is about to do. Design for that order.
- **Silhouette first.** Valve's *Team Fortress 2* team built nine classes that can be identified by outline alone, with no inner detail.
- **Use contrast to aim the eye.** The same characters run from dark at the feet to light at the chest, which pulls attention to the upper body and the weapon.
- **Reserve colours.** If red means enemy, nothing friendly or decorative should be that red.
- **Shape suggests role.** Wide and low reads as sturdy, thin and tilted as fast. Use the expectation, or break it for a reason.
- **Personality is in motion.** Idle pose, walk and how someone fails say more than a biography.

## When to use / scenarios
- Players shoot allies or ignore the dangerous enemy.
- A cast looks fine on a poster and blurs together in play.
- You plan to sell costumes.
- When NOT to use it: a story game with close cameras can afford subtlety. A horror game may want confusion.

## How it works / example
**The four-step readability test**
1. **Black shape** at in-game size. Ask people who have never seen it to name or sort the cast.
2. **Greyscale**. Does the important part still stand out from the background of the darkest and brightest level?
3. **Colour-vision check**. Can teams be told apart without hue, by shape, outline or icon?
4. **Motion at speed**. Show half a second of an attack. Which one was it?

**Design sheet**

| Question | Example: "Marsh Warden", heavy healer |
|---|---|
| Role in one word | Shelter |
| Main shape | Wide bell, lantern on a pole |
| One feature to draw from memory | The lantern |
| Colour budget | Moss, brass, one warm light |
| Idle | Leans on the pole, lamp swings |
| Attack tell | Lantern lifted high for the full startup |
| What it is not | Not hooded: the assassin has the hood |
| Want and flaw | Wants everybody home; cannot let go |

The "not" row prevents overlap as the cast grows. Keep one page with all silhouettes side by side and add each newcomer there first.

**Clarity can mean restraint.** *Valorant* was called plain by some; its team's position is that calm visuals serve a game where one glance decides a round.

**Cosmetics rule set**: keep height, silhouette, main tell and sound; allow material, pattern and small accessories; test each skin with step 1; offer a setting to show default looks for others.

## Trade-offs
- **Distinct vs believable**: exaggeration reads well and may clash with a realistic world.
- **Detail vs budget**: detail that is invisible at play distance costs time and performance. Save it for menus.
- **Familiar types vs surprise**: archetypes are understood at once; pure stereotypes are lazy and can hurt people.
- **Large cast vs clarity**: every addition takes recognisable space from the others.

## Gotchas
- Approving concept art at full screen when the character will be two centimetres tall.
- Effects that cover the tell.
- Enemies with the same outline as the player.
- Cultural or religious dress used as decoration without research ([[localisation-and-culturalisation]]).
- Relying on colour alone.

## Related
- [[art-style-cohesion]] - one style for characters, world and interface.
- [[combat-and-encounter-design]] - enemy roles that the look must announce.
- [[accessibility-design]] - colour vision and visual load.
- [[worldbuilding-and-environmental-storytelling]] - characters who belong to a place.
- [[esports-and-spectating]] - clarity for viewers.

## References
- Mitchell, Francke and Eng, Illustrative Rendering in Team Fortress 2 (Valve): https://www.cs.princeton.edu/courses/archive/fall07/cos597B/papers/mitchell-team-fortress.pdf
- Valve, Stylization with a Purpose (GDC 2008): https://cdn.fastly.steamstatic.com/apps/valve/2008/GDC2008_StylizationWithAPurpose_TF2.pdf
- Valve, Connecting Visuals to Gameplay (MIGS 2008): https://cdn.fastly.steamstatic.com/apps/valve/2008/MIGS08_ConnectingVisualsToGameplay.pdf
- "Valorant's boring characters are a feature, not a bug" (PC Gamer): https://www.pcgamer.com/valorants-boring-characters-are-a-feature-not-a-bug
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
