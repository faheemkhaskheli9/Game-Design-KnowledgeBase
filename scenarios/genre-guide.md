---
title: Genre guide - what each genre needs first
category: scenarios
tags: [genre, platformer, roguelike, rpg, strategy, shooter, survival, puzzle, idle, city-builder, party, mobile]
use_cases:
  - "I am making a game in a known genre; what should I read first?"
  - "what usually goes wrong in this genre?"
  - "combine two genres without breaking both"
status: draft
last_verified: 2026-12-24
sources:
  - https://schellgames.com/art-of-game-design
  - https://gamebalanceconcepts.wordpress.com/
  - https://www.gamedeveloper.com/
---

# Genre guide - what each genre needs first

## Summary
A router from genre to topics. For each genre it names the thing that has to be right first, the trap that sinks most
attempts, and what to read in order. Use it at the start of a project, or to check advice from this base against the
genre you are working in. The entries are design judgement drawn from the linked topics, not measured rankings.

## Key concepts
- **Must be right first** is what to prototype before anything else. If it fails, the rest does not matter.
- **Genre conventions are free teaching.** Players arrive knowing them; break one at a time and on purpose.
- **Advice does not transfer blindly.** Variance is life in a roguelike and a complaint in a ranked shooter.

## When to use / scenarios

| Genre | Must be right first | Common trap | Read, in order |
|---|---|---|---|
| Platformer | Movement on an empty screen | Difficulty from unseen hazards | [[platforming-and-movement]], [[game-feel-and-juice]], [[camera-and-controls]], [[level-design-and-pacing]] |
| Metroidvania | Abilities that are fun to move and fight with | Locks nobody remembers, long empty walks back | [[metroidvania-design]], [[platforming-and-movement]], [[level-design-and-pacing]], [[boss-design]] |
| Action / hack and slash | One fight against one enemy | Enemies as health bars | [[melee-combat-and-frame-data]], [[boss-design]], [[combat-and-encounter-design]], [[enemy-and-npc-behaviour]], [[game-feel-and-juice]] |
| Shooter, competitive | Weapon feel and fair maps | Balancing only for experts | [[shooter-design]], [[matchmaking-and-ranking]], [[game-balance]], [[multiplayer-and-social-play]], [[game-feel-and-juice]] |
| Roguelike / roguelite | A run that is fun without unlocks | Meta-upgrades replace skill | [[roguelike-design]], [[randomness-and-luck]], [[procedural-generation]], [[meaningful-choices]], [[progression-systems]] |
| Deckbuilder / card | Interesting turns with starter cards | One combination beats everything | [[deckbuilders-and-card-games]], [[meaningful-choices]], [[game-balance]], [[randomness-and-luck]] |
| RPG | A build choice that changes play | Numbers grow, decisions do not | [[rpg-stats-and-character-builds]], [[progression-systems]], [[combat-and-encounter-design]], [[narrative-and-player-agency]] |
| Creature battler | Type matchups with real switches | Favourite team solves everything | [[combat-and-encounter-design]], [[game-balance]], [[progression-systems]] |
| Looter / ARPG | Killing things before any loot drops | Loot as inventory work | [[reward-schedules-and-loot]], [[rpg-stats-and-character-builds]], [[game-economy-sources-and-sinks]], [[game-feel-and-juice]] |
| Strategy / 4X | A tense first twenty turns | Decided early, played for hours | [[strategy-and-4x-design]], [[feedback-loops-and-snowballing]], [[meaningful-choices]], [[game-balance]] |
| City or colony builder | A visible problem that growth creates | Stable city, nothing left to do | [[management-and-simulation-games]], [[feedback-loops-and-snowballing]], [[game-economy-sources-and-sinks]], [[settlement-expansion-and-terrain]] |
| Survival / crafting | The first night | Meters as chores, no mid-game | [[survival-game-design]], [[core-gameplay-loop]], [[progression-systems]], [[game-economy-sources-and-sinks]] |
| Puzzle | One rule with surprising consequences | Obscure instead of clever | [[puzzle-design]], [[onboarding-and-tutorials]], [[flow-and-difficulty-curves]] |
| Narrative adventure | A character worth following | Choices that visibly do nothing | [[dialogue-systems]], [[worldbuilding-and-environmental-storytelling]], [[narrative-and-player-agency]], [[level-design-and-pacing]], [[audio-and-music-design]] |
| Stealth | Reading what guards know | Failure means reload | [[stealth-design]], [[enemy-and-npc-behaviour]], [[level-design-and-pacing]], [[audio-and-music-design]] |
| Horror | Dread before the threat appears | Repeated scares become routine | [[horror-design]], [[audio-and-music-design]], [[level-design-and-pacing]], [[camera-and-controls]] |
| Racing | Steering feel at speed | Obvious rubber-banding | [[racing-game-design]], [[game-feel-and-juice]], [[feedback-loops-and-snowballing]], [[camera-and-controls]] |
| Party / casual multiplayer | Fun while losing | Experts dominate the room | [[cooperative-game-design]], [[feedback-loops-and-snowballing]], [[multiplayer-and-social-play]], [[onboarding-and-tutorials]] |
| Idle / incremental | A new decision at each plateau | Waiting with a shop attached | [[idle-and-incremental-games]], [[progression-systems]], [[game-economy-sources-and-sinks]], [[retention-and-session-design]] |
| Cozy / life sim | A calm activity that is nice to repeat | Chores and timers under soft art | [[cozy-and-life-sim-games]], [[crafting-and-inventory]], [[quests-and-objectives]] |
| Mobile free-to-play | A complete, satisfying short session | Monetizing friction | [[mobile-and-touch-design]], [[live-service-and-seasons]], [[retention-and-session-design]], [[monetization-design]], [[onboarding-and-tutorials]] |
| Open world | One good thing to do between two places | Map full of identical icons | [[open-world-and-exploration]], [[level-design-and-pacing]], [[player-motivation-and-player-types]], [[procedural-generation]] |
| Fighting | Two characters with a real mind game | Long combos the loser only watches | [[melee-combat-and-frame-data]], [[game-balance]], [[matchmaking-and-ranking]] |
| Tower defence | Placement that matters on one map | One tower solves every wave | [[tower-defence-design]], [[game-balance]], [[game-economy-sources-and-sinks]] |
| Rhythm | Input that feels on the beat | Uncalibrated audio delay | [[rhythm-game-design]], [[audio-and-music-design]], [[flow-and-difficulty-curves]] |
| Immersive sim | A few rules that combine | Systems that never touch each other | [[systemic-design]], [[level-design-and-pacing]], [[stealth-design]] |
| VR | Comfortable movement and hands | A flat-screen camera on a headset | [[vr-comfort-and-interaction]], [[camera-and-controls]], [[accessibility-design]] |
| Board / tabletop | A turn that strangers can run from the rulebook | Only the designer can teach it | [[tabletop-and-board-game-design]], [[probability-and-game-math]], [[meaningful-choices]] |
| Educational / training | Play that uses the skill being taught | A quiz with points | [[educational-and-serious-games]], [[onboarding-and-tutorials]], [[player-motivation-and-player-types]] |

Any genre: add [[accessibility-design]] before the UI and input are built, and [[playtesting-and-metrics]] throughout.

## How it works / example
**Mixing genres.** Write each genre's loop, then ask which is the inner loop and what each gives the other. In a
city-builder roguelike, the run supplies an ending (which city builders lack) and building supplies the choices between
events. If the two only alternate, such as fight, then unrelated shop simulation, players will like one and endure the other.

Steps: pick the inner loop, name what crosses over each cycle, and drop conventions that serve neither. City builders like
permanence and roguelikes need loss, so decide what survives a run before building anything else.

## Trade-offs
- **Familiar vs fresh**: close to the genre is easier to explain and to compare unfavourably; far from it needs more teaching.
- **Depth in one loop vs breadth of modes**: small teams nearly always gain from the first.

## Gotchas
- Copying a leader's end state. A live game's shop, modes and meta were added over years to a loop that already worked.
- Listing features a genre "must have" without asking what each one does for the player.
- Treating genre as audience: people play the same genre for different reasons ([[player-motivation-and-player-types]]).

## Related
- [[scenario-chooser]] - start from a symptom instead of a genre.
- [[core-gameplay-loop]] - writing the loop the table refers to.
- [[prototyping-and-finding-the-fun]] - testing the "must be right first" column.
- [[design-review-checklist]] - reviewing the design once it exists.
- [[lessons-from-released-games]] - what released games learned the hard way.

## References
- Jesse Schell, "The Art of Game Design: A Book of Lenses".
- Ian Schreiber, "Game Balance Concepts".
- Game Developer, genre postmortems and design articles.
