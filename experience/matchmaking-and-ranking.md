---
title: Matchmaking and ranking
category: experience
tags: [matchmaking, ranked, elo, trueskill, mmr, queue-time, smurfing, rating, competitive]
use_cases:
  - "how do I match players of similar skill?"
  - "queue times are too long"
  - "players say the ranked system is unfair"
status: draft
last_verified: 2026-12-25
sources:
  - https://www.microsoft.com/en-us/research/publication/trueskill-2-improved-bayesian-skill-rating-system/
  - https://arxiv.org/pdf/2410.02831
---

# Matchmaking and ranking

## Summary
Matchmaking decides how every online match feels before it starts. It balances four things that pull against each other: even skill, short waits, good connection and
playing with friends. This topic covers ratings, queue rules, visible ranks and small populations. Basic rating maths is introduced
in [[multiplayer-and-social-play]].

## Key concepts
- **Hidden rating and visible rank are different tools.** The rating (often called MMR) predicts results. The rank motivates. Problems start when they disagree without explanation.
- **Uncertainty matters.** Good systems store how sure they are. New players should move fast, settled ones slowly.
- **More signals help.** TrueSkill 2 adds experience, squad membership, individual kills, quitting and results in other modes. Its paper reports 68 percent of *Halo 5* matches predicted correctly, against 52 percent for the original system.
- **Groups are stronger than their average.** Premade teams coordinate, so match them with other groups or adjust.
- **An even match is not automatically a fun one.** Always playing at the limit is tiring. Some variety is healthy.

## When to use / scenarios
- Launching any online versus mode.
- Lopsided results are common, or newcomers lose their first ten matches.
- The player base is shrinking and queues grow.
- When NOT to use it: party games among friends, or a population of a few hundred. A server list, scheduled sessions or bots will serve better than strict rating.

## How it works / example
**Widen the search with waiting time**

```python
def window(wait_s, start=50, step=25, every=10, limit=400):
    return min(limit, start + step * (wait_s // every))

def acceptable(a, b):
    """Both players must accept the gap: (rating, seconds waited)."""
    gap = abs(a[0] - b[0])
    return gap <= window(a[1]) and gap <= window(b[1])

def expected(a, b):                       # Elo win chance
    return 1 / (1 + 10 ** ((b - a) / 400))

for wait in (0, 30, 60, 180):
    w = window(wait)
    print(f"{wait:3}s: gap up to {w}, favourite wins {expected(1500 + w, 1500):.0%}")
assert not acceptable((1500, 60), (1650, 0)) and acceptable((1500, 60), (1650, 60))
```

The last line shows a policy choice: a player who has just arrived is not forced into a bad match by someone who has waited a long time.

**Choose your limits on paper first.** What is the worst win chance you will allow? The longest wait? The highest ping? Which one gives way
first at 4 a.m.? Write the order down; it is a design decision, not a server setting.

**Visible ranks**
- Show progress in steps players can reach within a session or two.
- Explain gains and losses: opponent strength, streak, expected result.
- Reset gently between seasons. Full resets put experts in beginners' matches.

**Metrics**: share of close matches, wait at the 90th percentile, results of players' first ten matches, quit rate after a heavy loss. Read
them by skill band and region, because averages hide the edges.

## Trade-offs
- **Quality vs speed**: more modes and stricter rules divide the pool. Every new queue makes all others slower.
- **Individual vs team rating**: rewarding personal numbers makes people chase numbers and not the win.
- **Transparency vs gaming the system**: explain principles in public; exact formulas invite optimisation.
- **Crossplay**: a bigger pool and different input strengths. Offer input-based matching.

## Gotchas
- Deciding results in advance to hold everyone at 50 percent. Matching is fine; secretly changing strength inside a match destroys trust.
- Ignoring smurfs (skilled players on new accounts). Move accounts quickly when the results are extreme.
- Rank decay that feels like a punishment for going on holiday.
- Bots presented as people. Say so when a match has bots.
- Rewards for rank that push players to stop playing once they reach it.

## Related
- [[multiplayer-and-social-play]] - rating basics and social design.
- [[esports-and-spectating]] - the competitive top.
- [[player-toxicity-and-safety]] - uneven matches make angry players.
- [[cheating-and-fair-play]] - trust in results.
- [[flow-and-difficulty-curves]] - opponents as difficulty.

## References
- TrueSkill 2: an improved Bayesian skill rating system (Microsoft Research): https://www.microsoft.com/en-us/research/publication/trueskill-2-improved-bayesian-skill-rating-system/
- Analysis of rating systems on Counter-Strike data (arXiv 2410.02831): https://arxiv.org/pdf/2410.02831
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
