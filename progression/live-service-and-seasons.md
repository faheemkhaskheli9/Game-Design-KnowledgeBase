---
title: Live service and seasons
category: progression
tags: [live-service, seasons, battle-pass, live-ops, content-cadence, shutdown, end-of-life, sunset]
use_cases:
  - "should my game be a live service?"
  - "how often should I release seasons or updates?"
  - "players finish new content faster than we can make it"
  - "how do I shut down an online game fairly?"
status: draft
last_verified: 2026-12-25
review_days: 90
sources:
  - https://www.techradar.com/gaming/highguard-will-shut-down-just-45-days-after-launch-we-are-witnessing-the-era-of-two-month-lifespan-shooters
  - https://gamesradar.com/games/fps/despite-more-than-usd60-million-in-investments-shroud-backed-fps-spectre-divide-and-its-dev-are-shutting-down-after-the-first-season-failed-to-cover-day-to-day-costs
  - https://www.pcgamer.com/games/fps/deep-rock-galactic-is-rolling-out-a-feature-to-let-you-play-old-seasons
  - https://www.pcgamer.com/knockout-city-sunset-gdc-talk
  - https://create.roblox.com/docs/production/game-design/liveops-essentials
  - https://www.pocketgamer.biz/live-ops-should-not-be-killing-your-team-heres-how-to-create-a-successful-live-event
  - https://www.slideshare.net/slideshow/lean-live-ops-free-your-devs-annotated-edition-joe-raeburn/72853966
  - https://calmatters.digitaldemocracy.org/bills/ca_202520260ab1921
  - https://allthings.how/eu-commission-rejects-stop-killing-games-demand-backs-voluntary-code-instead/
---

# Live service and seasons

## Summary
A live service game keeps changing after release and needs enough players and money to pay for that every month. Seasons
give the changes a rhythm. Decide early whether the game needs this at all, pick a pace the team can hold, and plan how
the game will end.

## Key concepts
- **The promise**: a live game sells its future. Players join partly because they believe it will still be there.
- **Season**: a period with a theme, a goal and rewards. It gives lapsed players a clear moment to return.
- **Cadence**: how often something new arrives. A steady small rhythm is worth more than one large update and silence.
- **Content gap**: players use up content faster than teams make it. Hand-made content alone cannot close this gap.
- **Renewable play**: matches, builds, runs, co-op and player-made content, which stay fresh without new assets.
- **Break-even players**: the number of active players whose spending covers servers, staff and support.
- **End of life**: the plan for the day support stops: notice, refunds, offline mode or private servers.

## When to use / scenarios
- The core loop is still fun after the content is known, as in versus, co-op or run-based games.
- There is money for many months after launch, even if the launch is weak.
- Not when the game is a story with an end. Paid expansions or free updates suit it better.
- Not as a rescue for weak first-week retention. Seasons bring people back to a game they already liked.

## How it works / example
**What happened to real games**

| Game | What happened | Lesson |
|---|---|---|
| *Highguard* | Launched on 26 January 2026 and shut down on 12 March, 45 days later | A launch crowd is not a player base |
| *Spectre Divide* | The studio said its first season did not cover day-to-day costs | Know the break-even number before launch |
| *Knockout City* | Servers closed in June 2023, about two years after launch. The small team could not make deep changes while running the live game. It released a version with private servers | Keep time for deep fixes, and plan an ending |
| *Deep Rock Galactic* | Free season pass. Missed cosmetics return to the game later, and players can switch old seasons back on | Seasons do not need fear of missing out |

**Estimate the two dangers before building.** The numbers below are invented; use your own.

```python
def break_even_players(monthly_cost, payer_share, spend_per_payer, store_cut=0.30):
    """Active players needed each month to cover the cost."""
    return round(monthly_cost / (payer_share * spend_per_payer * (1 - store_cut)))

def dry_weeks(season_weeks, new_hours, hours_per_week, replay=1.0):
    """Weeks of a season with nothing new left. replay = times content stays fun."""
    return max(0, season_weeks - new_hours * replay / hours_per_week)

print("players needed:", break_even_players(120_000, 0.04, 12))
for name, replay in [("story missions", 1), ("co-op missions", 3), ("versus map", 10)]:
    print(f"{name:15} dry weeks: {dry_weeks(12, 10, 6, replay):.1f}")
```

Output: 357143 players, and dry weeks of 10.3, 7.0 and 0.0. The same ten hours of new work last two weeks or a whole
season, depending on how well they replay. Improve replay before adding staff.

**Choose a cadence**
1. Measure how long one update really takes, including testing and rest.
2. Promise less than that. Roblox's guide says each game has its own rhythm, typically weekly to monthly for updates.
3. Mix sizes: small events often, a season sometimes, a deep change rarely.
4. Keep part of every season for fixes and old problems, not only new content.
5. Stay at least one update ahead, so that a sick week does not become a missed season.

**A four-week rotation.** Joe Raeburn's "lean live ops" talk describes cycling events on a four-week loop, so that they
can be improved each time round. An example:

| Week | Event frame | New work | Player who benefits |
|---|---|---|---|
| 1 | Collection hunt | Theme and rewards | Explorers |
| 2 | Community goal | Target number | Casual, social |
| 3 | Time trial ladder | Map choice | Competitive |
| 4 | Rest week, double rewards | None | Returning players, and the team |

**Judge an event** against similar weeks: participation, completion, activity one and two weeks later, support tickets
and economy balance. A peak followed by a deeper dip has only moved play around.

**Season checklist**
- A new player can start in the middle of it and understand the goal.
- A normal week of play finishes the main rewards. No daily duty.
- Old rewards come back in some way, and the game says so.
- The reset, if there is one, takes away rank and not memories.

**Plan the ending on day one.** Keep server addresses changeable, keep single-player parts offline, and check that
licences allow a final version. When the day comes: stop sales first, give a clear date, explain refunds, and leave
something playable if possible.

**The law, as checked on 25 December 2026.** Rules on ending online games are under debate:
- EU: on 16 June 2026 the Commission declined to propose a binding law after the Stop Killing Games petition. It plans talks toward a voluntary code.
- California: bill AB 1921 would require 60 days' notice plus an offline version, a patch or a refund. It passed the Assembly but failed in a Senate committee on 29 June 2026, with reconsideration allowed. It was not law at that point.
- Consumer and refund law may already apply where you sell. Check the current text or ask a lawyer.

## Trade-offs
- Live updates can grow a game for years, but the team can no longer move fully to the next one.
- Limited-time rewards raise short-term play and also raise stress and regret.
- Seasonal resets keep competition fresh, but can make old effort feel wasted.
- Private servers keep a game alive after the end. They also give up control over safety and cheating.

## Gotchas
- Counting launch-week players as the normal level. Plan with the number that remains a month later.
- The first season starts too late, after most of the launch players have left.
- Content pressure pushes out bug fixing, then quality drops, then players leave.
- Too many currencies and passes at once. Returning players cannot tell what matters.
- Selling items shortly before announcing the shutdown. It breaks trust in the next game too.
- A matchmaking game with few players dies faster, because waits grow as people leave. Merge queues or add bots early.

## Related
- [[ab-testing-and-experiments]] - testing an event before trusting it.
- [[community-and-post-launch-support]] - telling players what comes next.
- [[retention-and-session-design]] - why players come back, and streaks and daily goals without pressure.
- [[monetization-design]] - passes, stores and the rules on selling to players.
- [[multiplayer-and-social-play]] - queues and groups that must survive low player counts.
- [[scope-and-production-planning]] - judging what the team can deliver again and again.
- [[playtesting-and-metrics]] - the retention numbers to read before scaling up.
- [[lessons-from-released-games]] - more cases of what worked and failed.

## References
- TechRadar on *Highguard*; GamesRadar on *Spectre Divide*; PC Gamer on *Deep Rock Galactic* seasons and on the *Knockout City* GDC talk.
- Roblox Creator documentation, "LiveOps essentials"; PocketGamer.biz on live events and team health.
- Joe Raeburn, "Lean Live Ops: Free Your Devs" (slides).
- CalMatters Digital Democracy page for California AB 1921; press reports on the European Commission's answer.
- These pages were checked through search extracts, not read in full. The table's lessons are this page's reading, not quotes.
