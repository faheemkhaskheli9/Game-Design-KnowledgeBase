---
title: Companion stances and orders
category: mechanics
tags: [companions, followers, pets, stances, orders, ally-ai, combat, rts]
use_cases:
  - "my followers run off after every monster and get lost or killed"
  - "players want their companions to attack first, or to never attack"
  - "what stances or orders should a pet, summon or follower have?"
  - "I want an ally to guard one spot"
status: draft
last_verified: 2026-12-25
sources:
  - "https://www.strayspark.studio/blog/companion-ai-ue5-orders-formation-assist"
  - "https://forum.lastepoch.com/t/pets-stances/25631"
  - "https://wildfiregames.com/forum/topic/13725-stances"
---

# Companion stances and orders

## Summary
A stance is a standing rule that tells an allied character when it may start a
fight and how far it may go to finish it. It solves the two common complaints
about companions: they pull fights the player did not want, or they stand by
while the player is hurt.

## Key concepts
- **Two separate questions.** Who may it attack, and how far may it move? Most
  stances are one answer to each.
- **Leash to the leader.** Measure the fighting range from the leader (or the
  guarded spot), not from the companion. Otherwise each new target can pull it
  further away.
- **Hold is about position, not peace.** A companion holding a spot still fights
  what comes into range.
- **Passive never starts a fight.** It keeps following.
- **Assist** means turning on whatever the leader fights or whatever hurts the
  leader.

## When to use / scenarios
- Allies act on their own and the player cannot micromanage each one.
- Playtesters say companions "ruined" stealth, or died far from the player.
- Not needed when the player controls every unit directly each turn, or when the
  ally cannot fight at all.

## How it works / example
An example set for a follower with a job and a home. The names and limits are a
design choice, not a standard:

| Stance | Attacks | Moves |
|---|---|---|
| Defend (default) | threats close to it or its leader | stays near its anchor |
| Assist | what the leader is fighting | walks to it, inside the leash |
| Aggressive | any hostile inside the hunting radius | walks to it, inside the leash |
| Hold | what comes into reach | stays on the ordered spot |
| Passive | nothing | follows |

The anchor is the ordered spot if there is one, else the leader or work post.
Check the leash against the anchor every time a target is picked and while the
companion walks, so it gives up a chase that leaves the area.

## Trade-offs
- **Few or many stances.** Fewer are easier to learn; add one only if it answers
  the two questions differently from the rest.
- **Safe or eager default.** A defensive default avoids unwanted fights but can
  look lazy. Show the current stance so the player knows why.
- **Per companion or for all.** Offer both once the player has more than a few.

## Gotchas
- Finishing the current action before reading a new order feels like lag. Check
  the order while acting, not only at the start.
- Reacting to all damage on the leader makes allies turn on the player after
  splash or fall damage, or on each other. Filter for hostile attackers first.
- Checking friend or foe only when targeting lets area attacks hurt allies. Check
  it when damage is dealt too.
- A stance hidden behind a chat command will not be found. Put it on the
  companion's own screen.

## Related
- [[companion-followers]] - keeping up, retreating, and showing what a follower is doing.
- [[combat-and-encounter-design]] - stances decide which encounters start and where.
- [[meaningful-choices]] - each stance should be the right pick in some situation.

## References
- StraySpark, "Companion AI in UE5: Orders, Formation, and Allies That Don't
  Shoot You" (2026-08-31; a vendor blog): orders, leader-based leash, assist
  filter. https://www.strayspark.studio/blog/companion-ai-ue5-orders-formation-assist
- Last Epoch forum, "Pets Stances", player discussion, seen as a search result
  only: https://forum.lastepoch.com/t/pets-stances/25631
- Wildfire Games forum, "Stances" (RTS units), seen as a search result only:
  https://wildfiregames.com/forum/topic/13725-stances
- The stance table is an example worked out for a Minecraft follower mod, not
  taken from these sources.
