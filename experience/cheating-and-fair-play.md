---
title: Cheating and fair play
category: experience
tags: [cheating, anti-cheat, wallhack, aimbot, server-authority, fog-of-war, exploits, fairness, bots, trust]
use_cases:
  - "how can game design reduce cheating?"
  - "players accuse each other of cheating"
  - "which information should the server hide from clients?"
status: draft
last_verified: 2026-12-25
sources:
  - https://technology.riotgames.com/node/108
  - https://playvalorant.com/en-us/news/dev/valorant-anti-cheat-what-why-and-how
  - https://bungie.net/7/en/News/Article/marathonsecurity
  - https://doc.photonengine.com/bolt/current/troubleshooting/authoritative-server-faq
---

# Cheating and fair play

## Summary
Cheating harms a game twice: through what cheaters do, and through what honest players start to believe about each other. Anti-cheat software is one layer. Design decides
how much a cheat can gain, what information it can read, and how a match feels afterwards. This topic covers those design choices.

## Key concepts
- **Never trust the client.** The server should decide positions, damage, inventory and results. The player's machine only asks.
- **Do not send what the player must not know.** Riot's fog of war work withholds hidden enemies' positions until they could be seen, so that a wall cheat has nothing to show.
- **Defence in depth.** Riot and Bungie both describe several layers: server authority, detection, hardware or account cost, and review.
- **Suspicion is a design problem.** Replays, kill views and clear results answer "how did they do that?"
- **Exploits are not cheats.** Players using the rules in unexpected ways may have found a bug or a feature. Decide which, quickly and in public.

## When to use / scenarios
- Before choosing the network model of any competitive or trading game.
- Accusations fill the chat, with or without proof.
- Rewards have real value: ranks, items, prizes.
- When NOT to use it: in single-player games, let people cheat. Offering the options yourself is often a kindness.

## How it works / example
**Threat table for a team shooter**

| Cheat | Needs | Design answer | Technical answer |
|---|---|---|---|
| Seeing through walls | Hidden positions | Shorter outlines, more sound for everyone | Send only what could be visible |
| Aim assistance | Precise targets | Value position and teamwork over flicks | Statistical detection, review |
| Speed or teleport | Client movement | None | Server simulation, limits |
| Item duplication | Client inventory | Log and trace valuable items | Server transactions |
| Bots for farming | Repetitive reward | Rewards for varied play | Behaviour analysis |
| Boosting friends | Fixed opponents | Less reward for repeats | Pattern checks |

**Do the arithmetic of motive.** Cheating pays when gain is high, cost low and detection slow. Lower the gain (no advantage carried between matches), raise the cost
(rank needs an established account), and shorten the time to detection.

**After detection**
- Restore what honest players lost: rating, items, time.
- Tell reporters that action was taken.
- Ban in waves if instant bans would show cheat makers what was noticed, and act at once in live events.
- Offer an appeal, because false positives happen and are remembered.

**Fairness that is not cheating**: hardware, connection, region and paid power create the same feeling. Say what is equalised and what is not.

## Trade-offs
- **Responsiveness vs authority**: clients predict movement so that play feels immediate; the server corrects. Too strict, and honest players on poor connections get punished.
- **Deep system access vs privacy**: some anti-cheat runs with high privileges. It is stronger, and it costs trust, compatibility and accountability.
- **Peer-to-peer vs dedicated servers**: cheaper, and one player's machine becomes the referee.
- **Modding vs protection**: allow mods in separate or private lobbies.

## Gotchas
- Planning anti-cheat after the network code is finished.
- Leaderboards that accept any number the client sends.
- Public accusations by staff, or streamers deciding guilt.
- Reward design that makes boring repetition the best income, and then punishing people who automate it.
- Debug commands left in the released build.

## Related
- [[multiplayer-and-social-play]] - competition and trust between players.
- [[shooter-design]] - the genre with the most at stake.
- [[matchmaking-and-ranking]] - ratings, smurfs and boosting.
- [[game-economy-sources-and-sinks]] - duplication and inflation.
- [[user-generated-content-and-modding]] - keeping mods and ranked play apart.

## References
- Riot Games, fog of war against wallhacks: https://technology.riotgames.com/node/108
- Riot Games, VALORANT anti-cheat: what, why and how: https://playvalorant.com/en-us/news/dev/valorant-anti-cheat-what-why-and-how
- Bungie, Marathon security: https://bungie.net/7/en/News/Article/marathonsecurity
- Photon, authoritative server FAQ: https://doc.photonengine.com/bolt/current/troubleshooting/authoritative-server-faq
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
