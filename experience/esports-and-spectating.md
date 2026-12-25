---
title: Esports and spectating
category: experience
tags: [esports, spectator, broadcast, tournament, observer, competitive, streaming, readability]
use_cases:
  - "how do I make my game fun to watch?"
  - "what does an esport need?"
  - "designing a spectator mode"
status: draft
last_verified: 2026-12-25
sources:
  - https://www.gamedeveloper.com/design/designing-a-new-esport
  - https://www.pcgamer.com/the-full-breakdown-on-league-of-legends-spectator-mode
  - https://gdcvault.com/play/1021444/StarCraft-II-and-GameHeart-Evolving
  - https://gdcvault.com/play/1025825/Tackling-Audience-Experiences-in
  - https://publications.lib.chalmers.se/records/fulltext/224247/224247.pdf
---

# Esports and spectating

## Summary
People watch games that they can follow, that stay uncertain, and that show skill they can recognise. These qualities come from design, long before a
tournament is organised. This topic covers readability for viewers, match structure, observer tools and community competition.

## Key concepts
- **Read the score at a glance.** A newcomer should know within seconds who is ahead and what each side wants.
- **Uncertainty to the end.** Comebacks must be possible and earned. A match decided at minute ten has twenty minutes of nothing.
- **Visible skill.** The audience should be able to see why something was hard.
- **Dramatic irony.** Viewers may know more than players: the ambush, both hands of cards, the hidden bomb. That is suspense for free.
- **Rhythm.** Quiet phases let commentators explain; peaks give them something to shout about.

## When to use / scenarios
- The game is competitive and people already stream it.
- Friends wait for their turn, or eliminated players have nothing to do.
- Organisers ask for features that you do not have.
- When NOT to use it: planning for a professional scene before anyone plays for fun. Esports grow on top of a healthy game.

## How it works / example
**Mute test.** Show a stranger two minutes of a match with no sound or commentary. Ask: who is winning, what just happened, what may happen next? Each wrong answer is a design task.

| Problem for viewers | Design help |
|---|---|
| Too many places at once | Automatic camera hints, picture-in-picture, minimap events |
| Effects hide the action | Reduced-effects view for observers |
| Unknown players and roles | Strong silhouettes, team colours, large names |
| Hidden information | Toggle between one team's view and everything |
| Unclear advantage | Simple economy, score or map-control display |

*League of Legends* launched its spectator mode with a fog-of-war switch and shared statistics. *StarCraft II*'s GameHeart shows the other route: an interface for observers built by the community through the game's own tools.

**Observer kit**: free and player cameras, instant replay, slow motion, hotkeys for people and places, interface on and off, a delay against stream sniping, stable replay files, and a data feed
for overlays.

**Rules and structure**
- Matches with a predictable length, and series that reduce the effect of one lucky moment.
- Lobby tools: private matches, pause, restart from a round, fixed settings.
- A competitive ruleset that stays close to the ordinary one, so that viewers watch the game they play.
- No large balance patches just before an event.

**Start small**: a weekly community cup shows which tools are missing, and costs very little.

## Trade-offs
- **Depth vs readability**: complexity delights experts and loses newcomers. Put it in decisions, not in effects.
- **Comeback rules**: they hold the audience, and can feel unjust to the leader. Tie them to risk.
- **Random elements**: drama for viewers, doubt over results. Prefer randomness that players react to.
- **Official leagues vs open community**: control and brand against variety and lower cost.

## Gotchas
- Skins that hide who is who.
- Long pauses with nothing to show, because the interface has no summary.
- Building a stage show for a game with a small player base.
- Prize pools paid from in-game sales with no plan for the year after.
- Ignoring legal basics: ages, contracts, prize and gambling law differ by country.

## Related
- [[multiplayer-and-social-play]] - competition and community.
- [[character-design-and-readability]] - recognising characters at a distance.
- [[matchmaking-and-ranking]] - the ladder below the stage.
- [[feedback-loops-and-snowballing]] - comebacks.
- [[cheating-and-fair-play]] - trust in results.

## References
- "Designing a new esport" (Game Developer): https://www.gamedeveloper.com/design/designing-a-new-esport
- League of Legends spectator mode breakdown (PC Gamer): https://www.pcgamer.com/the-full-breakdown-on-league-of-legends-spectator-mode
- GDC Vault, StarCraft II and GameHeart: https://gdcvault.com/play/1021444/StarCraft-II-and-GameHeart-Evolving
- GDC Vault, tackling audience experiences: https://gdcvault.com/play/1025825/Tackling-Audience-Experiences-in
- Chalmers thesis on spectating: https://publications.lib.chalmers.se/records/fulltext/224247/224247.pdf
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
