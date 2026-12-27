---
title: Scenario chooser - what to read for this design problem
category: scenarios
tags: [chooser, router, symptoms, diagnosis, design-problems]
use_cases:
  - "my game is boring and I do not know why"
  - "players quit early or do not come back"
  - "map a playtest complaint to the design topic that fixes it"
  - "starting a new game and want to know what to design first"
status: stable
last_verified: 2026-12-24
sources:
  - https://schellgames.com/art-of-game-design
  - https://users.cs.northwestern.edu/~hunicke/MDA.pdf
  - https://www.theoryoffun.com/
---

# Scenario chooser - what to read for this design problem

## Summary
A router from symptoms (playtest complaints, metrics, design goals) to the topic files that address them. Find the row closest to the problem, read the linked topics in order, and apply them to the game's genre and audience. Playtest feedback usually names a symptom, not a cause; this table maps the common symptoms to their usual causes.

## Key concepts
- Diagnose before prescribing. "Combat is boring" can mean no meaningful choices, no feedback, wrong difficulty or no reason to fight. Check what players actually do in [[playtesting-and-metrics]] before changing anything.
- Fix the innermost loop first. If the moment-to-moment action is not satisfying, no progression system or reward will save it ([[core-gameplay-loop]], [[game-feel-and-juice]]).
- One change per playtest round where possible, so you can tell what worked.
- Rows list 2-4 topics: the first is the main answer, the rest are what you will need next.

## When to use / scenarios

| Symptom or goal | Read, in order |
|---|---|
| Starting a new game from an idea | [[what-makes-a-game-fun]], [[core-gameplay-loop]], [[prototyping-and-finding-the-fun]] |
| "It's boring" / players feel nothing | [[core-gameplay-loop]], [[meaningful-choices]], [[game-feel-and-juice]], [[what-makes-a-game-fun]] |
| Controls feel floaty, hits feel weak | [[game-feel-and-juice]], [[action-animation-phases]], [[combat-and-encounter-design]], [[platforming-and-movement]] |
| Too hard / too easy / players stuck at one spot | [[flow-and-difficulty-curves]], [[level-design-and-pacing]], [[playtesting-and-metrics]] |
| Players quit in the first minutes | [[onboarding-and-tutorials]], [[core-gameplay-loop]], [[playtesting-and-metrics]] |
| Players do not come back the next day | [[retention-and-session-design]], [[progression-systems]], [[player-motivation-and-player-types]] |
| "Too grindy" | [[progression-systems]], [[reward-schedules-and-loot]], [[game-economy-sources-and-sinks]] |
| Everyone uses the same build/unit/monster | [[game-balance]], [[meaningful-choices]], [[combat-and-encounter-design]] |
| The leader always wins, games are decided early | [[feedback-loops-and-snowballing]], [[game-balance]] |
| "It's unfair" / RNG complaints | [[randomness-and-luck]], [[feedback-loops-and-snowballing]], [[probability-and-game-math]] |
| Loot or rewards feel worthless | [[reward-schedules-and-loot]], [[game-economy-sources-and-sinks]], [[progression-systems]] |
| Currency inflation, everything is cheap or unaffordable | [[game-economy-sources-and-sinks]] |
| Fights are repetitive | [[combat-and-encounter-design]], [[level-design-and-pacing]], [[meaningful-choices]], [[melee-combat-and-frame-data]] |
| Players get lost or skip content | [[level-design-and-pacing]], [[onboarding-and-tutorials]] |
| Cluttered HUD, unreadable or confusing menus | [[hud-and-menu-ux]], [[onboarding-and-tutorials]], [[playtesting-and-metrics]] |
| Story does not land, players skip it | [[narrative-and-player-agency]], [[level-design-and-pacing]], [[worldbuilding-and-environmental-storytelling]] |
| Adding PvP, co-op or social features | [[multiplayer-and-social-play]], [[game-balance]], [[player-motivation-and-player-types]], [[cooperative-game-design]], [[matchmaking-and-ranking]] |
| Monetization or live-ops without dark patterns | [[monetization-design]], [[retention-and-session-design]], [[live-service-and-seasons]], [[reward-schedules-and-loot]], [[game-economy-sources-and-sinks]] |
| Selling loot boxes, passes or premium currency; which rules apply | [[monetization-design]], [[reward-schedules-and-loot]] |
| Some players cannot see, hear, read or press what the game needs | [[accessibility-design]], [[hud-and-menu-ux]], [[camera-and-controls]] |
| Camera fights the player, motion sickness, awkward controls | [[camera-and-controls]], [[game-feel-and-juice]], [[vr-comfort-and-interaction]] |
| The game sounds flat, noisy or repetitive | [[audio-and-music-design]], [[game-feel-and-juice]] |
| Enemies or NPCs seem stupid, robotic or unfair | [[enemy-and-npc-behaviour]], [[combat-and-encounter-design]] |
| Puzzles are guessed, brute-forced or stall players | [[puzzle-design]], [[onboarding-and-tutorials]], [[playtesting-and-metrics]] |
| Generated levels all feel the same or are sometimes unwinnable | [[procedural-generation]], [[randomness-and-luck]] |
| Villages or colonies stop growing, buildings fail on hills | [[settlement-expansion-and-terrain]], [[procedural-generation]] |
| Art looks mismatched or like an asset pack | [[art-style-cohesion]] |
| Companions or workers get lost, stuck, or seem to do nothing | [[companion-followers]], [[enemy-and-npc-behaviour]] |
| Companions start unwanted fights, or stand by while the player is hurt | [[companion-stances]], [[companion-followers]] |
| Using generative AI for assets, dialogue or NPCs | [[generative-ai-in-games]], [[art-style-cohesion]], [[narrative-and-player-agency]] |
| Writing a design doc, or a spec an agent or teammate can build from | [[design-docs-and-specs]], [[design-review-checklist]] |
| The project keeps growing, or the finish date keeps moving | [[scope-and-production-planning]], [[design-docs-and-specs]], [[prototyping-and-finding-the-fun]] |
| Nobody finds or wishlists the game; planning a Steam launch or demo | [[launch-and-store-page]], [[scope-and-production-planning]] |
| Side quests feel like chores, or players do not know what to do next | [[quests-and-objectives]], [[meaningful-choices]], [[narrative-and-player-agency]] |
| Players quit after dying, or lose progress when they stop | [[saving-checkpoints-and-failure]], [[flow-and-difficulty-curves]] |
| Crafting is busywork, inventory is always full, players hoard | [[crafting-and-inventory]], [[game-economy-sources-and-sinks]], [[hud-and-menu-ux]] |
| The boss is a damage sponge, or players call it cheap | [[boss-design]], [[combat-and-encounter-design]], [[flow-and-difficulty-curves]] |
| The game drops inputs, or jumps miss when the player pressed in time | [[platforming-and-movement]], [[game-feel-and-juice]], [[camera-and-controls]] |
| The horror stops being scary | [[horror-design]], [[audio-and-music-design]] |
| Working out dice, crit or drop odds | [[probability-and-game-math]], [[randomness-and-luck]] |
| In co-op one player does everything | [[cooperative-game-design]], [[multiplayer-and-social-play]] |
| Matches are one-sided, or queues are too long | [[matchmaking-and-ranking]], [[game-balance]] |
| Abusive chat, griefing, reports; duties under online safety law | [[player-toxicity-and-safety]], [[multiplayer-and-social-play]] |
| Cheaters, bots or exploits | [[cheating-and-fair-play]], [[matchmaking-and-ranking]] |
| Children may play, or a feature may be a dark pattern | [[children-and-player-wellbeing]], [[monetization-design]] |
| Making matches watchable, or running a tournament | [[esports-and-spectating]], [[character-design-and-readability]] |
| Supporting mods or a level editor | [[user-generated-content-and-modding]], [[player-toxicity-and-safety]] |
| Players feel sick in VR | [[vr-comfort-and-interaction]], [[camera-and-controls]] |
| Touch controls are clumsy, or thumbs hide the action | [[mobile-and-touch-design]], [[hud-and-menu-ux]] |
| Characters cannot be told apart in play | [[character-design-and-readability]], [[art-style-cohesion]] |
| Telling the story without cutscenes | [[worldbuilding-and-environmental-storytelling]], [[narrative-and-player-agency]] |
| The dialogue tree is exploding, or NPCs repeat themselves | [[dialogue-systems]], [[narrative-and-player-agency]] |
| Did the change work? Comparing two versions | [[ab-testing-and-experiments]], [[playtesting-and-metrics]] |
| Choosing between a survey, interview and playtest | [[player-research-methods]], [[playtesting-and-metrics]] |
| Finding money, or pitching to a publisher | [[publishers-funding-and-pitching]], [[scope-and-production-planning]] |
| Too many bugs to fix before release | [[qa-and-bug-triage]], [[scope-and-production-planning]] |
| Bad reviews, noisy Discord, what to patch first | [[community-and-post-launch-support]], [[qa-and-bug-triage]] |
| Unity, Unreal, Godot or something else | [[engine-choice]], [[prototyping-and-finding-the-fun]] |
| Entering a game jam | [[game-jams]], [[prototyping-and-finding-the-fun]] |
| Translating the game, choosing languages, or text that does not fit | [[localization]], [[hud-and-menu-ux]], [[launch-and-store-page]] |
| Deciding on a live service, a season rhythm, or how to shut a game down | [[live-service-and-seasons]], [[retention-and-session-design]], [[monetization-design]] |
| The open world feels empty, or is a checklist of map icons | [[open-world-and-exploration]], [[level-design-and-pacing]], [[quests-and-objectives]] |
| Features do not affect each other; players want to solve problems their own way | [[systemic-design]], [[meaningful-choices]], [[puzzle-design]] |
| Stealth feels unfair, or is trial and error | [[stealth-design]], [[enemy-and-npc-behaviour]], [[saving-checkpoints-and-failure]] |
| Cozy or farming game feels like chores, or has nothing to do | [[cozy-and-life-sim-games]], [[management-and-simulation-games]], [[retention-and-session-design]] |
| Idle game stalls, or prestige and offline progress feel wrong | [[idle-and-incremental-games]], [[progression-systems]], [[game-economy-sources-and-sinks]] |
| Everyone uses the same build, or fears spending a skill point | [[rpg-stats-and-character-builds]], [[game-balance]], [[meaningful-choices]] |
| Players get lost, hate backtracking, or get stuck without an ability | [[metroidvania-design]], [[level-design-and-pacing]] |
| How much should the game cost, and what about other countries | [[pricing-and-regional-prices]], [[launch-and-store-page]] |
| Know the genre, want its loop and known traps | [[genre-guide]], [[core-gameplay-loop]] |
| Gamifying a non-game app (learning, fitness, finance) | [[player-motivation-and-player-types]], [[progression-systems]], [[reward-schedules-and-loot]], [[educational-and-serious-games]] |
| Want real examples of what worked or failed in other games | [[lessons-from-released-games]], [[genre-guide]] |
| Players are angry about a patch, or ask for a feature that breaks the vision | [[lessons-from-released-games]], [[game-balance]], [[playtesting-and-metrics]], [[community-and-post-launch-support]] |
| Reviewing a design doc or feature before building | [[design-review-checklist]] |

## How it works / example
A creature-battler playtest reports "battles get boring after an hour". Diagnosis path: [[core-gameplay-loop]] asks whether a single turn involves a decision; the playtest shows players spam their strongest move. That is a [[meaningful-choices]] problem (one dominant option) and a [[game-balance]] problem (move cost curve). Fixes: give moves real costs or cooldowns, add type matchups that change the best move per enemy ([[combat-and-encounter-design]]), then re-run the playtest and watch whether move usage spreads out.

A learning app with streaks reports high day-1 usage but a cliff after a missed day. Path: [[retention-and-session-design]] (streak loss is a punishing loss-aversion mechanic; add streak freezes or soft streaks), then [[player-motivation-and-player-types]] (shift from extrinsic streak pressure to intrinsic competence feedback).

## Trade-offs
- Quick fix vs root cause: adding rewards to a boring loop raises short-term engagement but hides the real problem and can trigger the overjustification effect. Prefer fixing the loop.
- Data vs feel: metrics show where players leave, not why. Pair telemetry with observed playtests.
- Genre conventions vs novelty: conventions lower onboarding cost; novelty is the reason to play. Break one convention at a time.

## Gotchas
- Players are good at reporting problems and bad at proposing fixes. Treat their suggestions as evidence of the symptom, not as the design.
- Several rows can share one cause. A weak core loop shows up as boredom, poor retention and "grindy" complaints all at once.
- Designing for yourself: the designer has mastered the game and cannot feel its difficulty or confusion. Always test with fresh players.

## Related
- [[genre-guide]] - start from a genre instead of a symptom.
- [[lessons-from-released-games]] - start from a real example.
- [[design-review-checklist]] - question list for reviewing a design before building it.
- [[what-makes-a-game-fun]] - the lens most rows start from.
- [[playtesting-and-metrics]] - how to find out which symptom you actually have.

## References
- Jesse Schell, The Art of Game Design: A Book of Lenses - lens-based diagnosis.
- Hunicke, LeBlanc, Zubek, "MDA: A Formal Approach to Game Design and Game Research" (2004).
- Raph Koster, A Theory of Fun for Game Design.
