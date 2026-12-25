---
title: Lessons from released games
category: scenarios
tags: [postmortem, case-study, lessons, examples, feedback, early-access, scope, playtesting]
use_cases:
  - "what went wrong in other games, and what can I learn from it?"
  - "real examples of design decisions that worked or failed"
  - "players are angry about a balance patch or a change"
  - "players ask for a feature that does not fit the game"
  - "should I release in early access?"
status: draft
last_verified: 2026-12-25
sources:
  - https://www.gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder
  - https://www.gamedeveloper.com/design/classic-postmortem-klei-entertainment-s-i-mark-of-the-ninja-i-
  - https://www.gamedeveloper.com/business/reflections-on-an-indie-failure-starlicker-postmortem
  - https://gamedeveloper.com/production/how-darkest-dungeon-ii-s-developers-evolved-their-early-access-process
  - https://www.pcgamer.com/diablo-iii-interview-lead-designers-reflect-on-their-mistakes-look-ahead-to-reaper-of-souls/
  - https://kotaku.com/the-creators-of-into-the-breach-came-very-close-to-givi-1833498295
---

# Lessons from released games

## Summary
What developers of released games said worked, failed or surprised them, taken from postmortems and interviews. Each entry
gives what happened, the lesson, and the topic that explains the principle. Use it to find a real example close to your own
decision before you commit to it.

## Key concepts
- **Five patterns repeat** across these games: test earlier, cut more, look for the problem behind a request, protect the core
  loop, and prepare players for big changes.
- **A complaint is evidence of a problem, not a design.** The fix players ask for is often not the fix that works.
- **Numbers and opinions answer different questions.** Data shows what players do; players tell you what feels bad.
- **Survivorship bias**: we mostly hear from games that succeeded or failed loudly. One story is an example, not proof.

## When to use / scenarios
- Before a costly decision: a new system, early access, a store, a large balance change.
- When a playtest or review wave says something is wrong and the team disagrees about what.
- When writing a design doc and you need a precedent for a cut or a risk.
- Not as a recipe. Check that the game's genre, team size and audience are close to yours ([[genre-guide]]).

## How it works / example

**Find an example by decision**

| Your decision | Look at |
|---|---|
| When to start testing, and with whom | *Mark of the Ninja*, *StarLicker*, *Flick Buddies*, *TOEM* |
| What to cut | *Into the Breach*, *StarLicker* |
| How to balance with data | *Slay the Spire* |
| How to ship an unpopular change | *Slay the Spire 2*, *Darkest Dungeon* |
| Players ask for something against the vision | *Subnautica 2* |
| Early access | *Hades*, *Subnautica*, *Darkest Dungeon* |
| Trading, stores and loot | *Diablo III* |
| Difficulty options | *Celeste* |

**Testing**
- ***Mark of the Ninja***: tests ran twice a week with recruited strangers, and the team looked for the reason behind each complaint
  instead of building the request. They started about eight months in and wished they had started sooner. Months had already gone
  into elaborate systems that were not fun. *Lesson:* test the rough version. [[playtesting-and-metrics]]
  ([postmortem](https://www.gamedeveloper.com/design/classic-postmortem-klei-entertainment-s-i-mark-of-the-ninja-i-))
- ***Flick Buddies***: testers had already seen the abilities explained, which hid that a core mechanic was confusing.
  *Lesson:* a first-time test needs someone who knows nothing. [[onboarding-and-tutorials]]
  ([postmortem](https://www.gamedeveloper.com/design/postmortem-bane-games-i-flick-buddies-i-))
- ***TOEM***: a final playtest was pushed back near release, and bugs shipped, including an autosave that could lock a player in
  a wall. *Lesson:* book the last full playthrough first. [[saving-checkpoints-and-failure]]
  ([postmortem](https://www.gamedeveloper.com/production/postmortem-toem))
- ***A Kingdom for Keflings***: the middle and late game got too little testing. *Lesson:* give testers late saves, or
  only the first hour gets good. ([postmortem](https://www.gamedeveloper.com/audio/postmortem-ninjabee-s-a-kingdom-for-keflings))

**Scope and cutting**
- ***Into the Breach***: the creators cut more than half of the original plan, including city building and tech trees, and came
  close to giving up. Their rule for features was to sacrifice cool ideas for clarity every time. *Lesson:* if players
  cannot read a mechanic, cut it. [[scope-and-production-planning]], [[hud-and-menu-ux]]
  ([Kotaku](https://kotaku.com/the-creators-of-into-the-breach-came-very-close-to-givi-1833498295),
  [PC Gamer](https://pcgamer.com/into-the-breach-originally-had-city-building-and-tech-trees-creators-reveal),
  [interview](https://gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time-))
- ***StarLicker***: a planned three-month game gained multiplayer, then more units and power-ups. The team dismissed festival judges'
  feedback. A late playtest showed 6.8% of matches ending normally and almost 65% ending in automatic forfeit, when money was short
  and nobody dared change the design. *Lesson:* test while you can still afford to act on it. [[prototyping-and-finding-the-fun]]
  ([postmortem](https://www.gamedeveloper.com/business/reflections-on-an-indie-failure-starlicker-postmortem))

**Balance and angry players**
- ***Slay the Spire***: the team watched how often a card is picked when offered and how often it is in winning decks. A buff to
  *Dual Wield* looked right until the data showed it was too strong. They also found that players judge whether a card is satisfying
  better than whether it is good. *Lesson:* use data for strength and players for feel. [[game-balance]]
  ([article](https://www.gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder))
- ***Slay the Spire 2***: the first beta balance patch drew thousands of negative reviews, and one nerf was later walked back.
  A co-founder noted that players find it hard to judge balance while still learning a system. *Lesson:* call changes
  trials, explain the reason, and be ready to undo them.
  ([PC Gamer](https://www.pcgamer.com/games/card-games/mega-crit-responds-to-the-panic-over-slay-the-spire-2s-1st-balance-pass-saying-these-changes-are-the-first-of-many-no-change-is-necessarily-permanent/),
  [GamesRadar](https://www.gamesradar.com/games/roguelike/slay-the-spire-2-devs-walk-back-the-nerf-that-sparked-10-000-negative-steam-reviews-and-shovel-buffs-at-the-regent-after-fans-determine-hes-the-worst-class-by-a-mile/))
- ***Darkest Dungeon***: corpses and heart attacks, added during early access, caused a hostile backlash. The co-founder later called it
  mainly a community management failure. For the sequel the studio used private test groups and an experimental branch, and phased
  in large changes. *Lesson:* a harsh change needs a slower rollout. [[flow-and-difficulty-curves]]
  ([article](https://gamedeveloper.com/production/how-darkest-dungeon-ii-s-developers-evolved-their-early-access-process))
- ***Subnautica 2***: many players asked for weapons. The studio kept its no-killing pillar, later apologised for its tone, and accepted
  that players were unsure how to respond when attacked because the defensive tools felt unclear or weak.
  *Lesson:* keep the pillar and fix the problem under the request. [[combat-and-encounter-design]]
  ([PC Gamer](https://pcgamer.com/games/survival-crafting/subnautica-2-devs-have-heard-your-strong-request-for-combat-but-its-not-going-to-happen-subnautica-has-always-been-built-around-vulnerability-exploration-and-survival),
  [follow-up](https://www.gosugamers.net/entertainment/news/78467-subnautica-2-devs-respond-to-no-killing-backlash-with-an-apology-and-some-changes-to-the-game))

**Early access**
- ***Hades***: early access was chosen before the game itself, so it was planned from the start: ship a small version, then build
  the rest with players. *Hades II* spent about half as long there because the team already knew what had to be in it.
  *Lesson:* plan the updates before you open the doors. [[launch-and-store-page]]
  ([PC Gamer](https://www.pcgamer.com/a-journey-through-early-access-helped-make-hades-a-masterpiece),
  [GamesRadar](https://www.gamesradar.com/games/hades/despite-being-twice-the-size-of-hades-hades-2-spent-half-as-long-in-steam-early-access-because-its-devs-already-knew-what-needed-to-be-in-it))
- ***Subnautica***: a feedback tool inside the game brought in hundreds of thousands of tickets. The team noticed how strongly players
  reacted to darkness, depth and large creatures. *Lesson:* make feedback one key press away, and look for emotions, not only bugs.
  ([interview](https://www.fandom.com/articles/subnautica-charlie-cleveland-interview))

**Rewards and difficulty**
- ***Diablo III***: the auction house was meant to make trading safe, but it became the easiest way to get gear, so playing for
  loot lost its point. Stingy drops and harsh late difficulty pushed players towards it. It closed in March 2014, and drops were
  reworked. *Lesson:* never sell or trade away the reward your loop is built on. [[reward-schedules-and-loot]], [[monetization-design]]
  ([PC Gamer](https://www.pcgamer.com/diablo-iii-interview-lead-designers-reflect-on-their-mistakes-look-ahead-to-reaper-of-souls/),
  [PCGamesN](https://www.pcgamesn.com/diablo-iii/it-took-20-minutes-for-blizzard-to-decide-to-kill-the-diablo-3-auction-house),
  [Blizzard](https://news.blizzard.com/en-us/article/10974978/diablo-iii-auction-house-update))
- ***Celeste***: Assist Mode was praised, but some disabled players said its text about how the game was "intended" to be played
  made them feel like outsiders. The text was changed. *Lesson:* describe options without judging who uses them.
  [[accessibility-design]] ([Vice](https://www.vice.com/en/article/celeste-assist-mode-change-and-accessibility))

**Using this in your own project**
1. Pick the row in the table closest to your decision and read the linked source.
2. Write one sentence: "We risk the same because ...". If you cannot finish it, the example does not apply.
3. Turn the lesson into a check with a date, for example "a stranger plays the full game six weeks before release".

## Trade-offs
- **Listening vs vision**: following every request blurs the game; ignoring them hides real problems. Decide the pillars first,
  then treat everything else as open.
- **Early access vs finished launch**: more feedback and earlier income, against public mistakes and a first impression spent early.
- **Undoing a change vs standing firm**: undoing rebuilds trust, but doing it before players adapt teaches you nothing.

## Gotchas
- Copying the feature instead of the reason. Enemy previews suit *Into the Breach* because the whole game is about answering them.
- Trusting hindsight. Developers explain results after the fact, and luck is easy to leave out.
- Reading only success stories. The failures here say more about testing and scope.
- Treating review scores after a patch as a verdict on the patch. Check whether players stopped playing too.

## Related
- [[playtesting-and-metrics]] - how to run the tests these teams wished they had run earlier.
- [[scope-and-production-planning]] - sizing and cutting before it hurts.
- [[game-balance]] - using pick rates and win rates.
- [[scenario-chooser]] - start from a symptom instead of an example.
- [[genre-guide]] - known traps per genre.

## References
- Links stand beside each entry. Further reading:
- Anthony Giovannetti, "Slay the Spire: Metrics Driven Design and Balance", GDC 2019: https://gdcvault.com/play/1025731
- *Into the Breach* design postmortem, GDC 2019: https://www.gdcvault.com/play/1026333
- "Darkest Dungeon: A Design Postmortem", GDC: https://gdcvault.com/play/1023089
- Politowski and others, a study of 200 game postmortems: https://arxiv.org/abs/2009.02440
