---
title: Live ops, events and seasons
category: progression
tags: [live-ops, seasons, events, battle-pass, calendar, content-cadence, live-service, sustainability]
use_cases:
  - "how do I plan events for a live game?"
  - "the team burns out keeping up with content"
  - "should my game have seasons?"
status: draft
last_verified: 2026-12-25
review_days: 180
sources:
  - https://www.pocketgamer.biz/live-ops-should-not-be-killing-your-team-heres-how-to-create-a-successful-live-event
  - https://gamedeveloper.com/production/a-dev-s-guide-to-sustainably-supporting-live-games-without-crunching
  - https://www.slideshare.net/slideshow/lean-live-ops-free-your-devs-annotated-edition-joe-raeburn/72853966
  - https://gdcvault.com/play/1024072/contactUs
---

# Live ops, events and seasons

## Summary
Live ops is everything that changes in a released game on purpose: events, seasons, offers, balance and news. It succeeds through a rhythm that players can rely on and the team
can sustain. This topic covers event types, calendars, reuse and measuring results. How to sell is covered in [[monetization-design]].

## Key concepts
- **Consistency beats volume.** A modest event every week that arrives on time does more than a huge one that is late.
- **Reuse is the business model.** Design event frames (a race, a collection, a boss) that take a new theme without new code.
- **Layers of time.** Daily goals, weekly events, seasons of some weeks, yearly holidays. Each needs a different size of reason.
- **Events must fit the core loop.** Good ones give a new angle on what players like already.
- **Absence must be allowed.** A system that punishes a two-week holiday teaches people to leave for good.

## When to use / scenarios
- The game has a returning audience and a team that will stay on it.
- Activity drops between major updates.
- Every event is an emergency.
- When NOT to use it: a finished single-player game, or a team that wants to make its next one. An honest "complete" is a feature.

## How it works / example
**A four-week rotation.** Joe Raeburn's "lean live ops" talk describes cycling events on a four-week loop, so that they can be improved each time round. An example:

| Week | Event frame | New work | Player who benefits |
|---|---|---|---|
| 1 | Collection hunt | Theme and rewards | Explorers |
| 2 | Community goal | Target number | Casual, social |
| 3 | Time trial ladder | Map choice | Competitive |
| 4 | Rest week, double rewards | None | Returning players, and the team |

**Event sheet**: goal (which behaviour or feeling), who it is for, start and end in the players' time zones, rules in two sentences, rewards and their effect on the economy, how to switch it off, and how success is judged.

**Lead times.** Work backwards from the date: idea, build, test, store or platform review, translation, news. If tests begin the day before, the calendar is too full. Keep one finished event in reserve for bad weeks.

**Season design**
1. One theme that changes how people play, not just the menu colour.
2. A track that an ordinary player can finish at their normal pace, with room to miss days.
3. An ending: a result, a farewell, a short pause.
4. Something that remains afterwards, so that the time was not rented.

**Judge an event** by comparison with similar weeks: participation, completion, activity one and two weeks later, support tickets, and economy balance. A peak followed by a deeper dip has only moved play around.

## Trade-offs
- **Exclusive vs returning rewards**: exclusivity motivates now and shuts out later players. Saying "may return" keeps both options.
- **Fixed calendar vs surprise**: predictability builds habit; an occasional surprise builds talk.
- **Server-driven content vs client updates**: configurable events are quick to change and need careful tests, because errors go live at once.
- **Personalised offers vs fairness**: players compare. Assume that every difference will be posted.

## Gotchas
- Three events at once that ask for the same evening.
- Event currency that expires with no conversion.
- Rewards so strong that the main game becomes pointless for a month.
- Ending at midnight in the studio's time zone, on a Sunday, with nobody on duty.
- Promising a schedule in public before one full cycle has been produced.

## Related
- [[retention-and-session-design]] - reasons to return.
- [[monetization-design]] - passes, offers and rules.
- [[game-economy-sources-and-sinks]] - what event rewards do to prices.
- [[community-and-post-launch-support]] - announcing and listening.
- [[ab-testing-and-experiments]] - testing changes safely.

## References
- "Live ops should not be killing your team" (PocketGamer.biz): https://www.pocketgamer.biz/live-ops-should-not-be-killing-your-team-heres-how-to-create-a-successful-live-event
- "Sustainably supporting live games without crunching" (Game Developer): https://gamedeveloper.com/production/a-dev-s-guide-to-sustainably-supporting-live-games-without-crunching
- Joe Raeburn, Lean live ops (annotated slides): https://www.slideshare.net/slideshow/lean-live-ops-free-your-devs-annotated-edition-joe-raeburn/72853966
- GDC Vault, The Design of Time: https://gdcvault.com/play/1024072/contactUs
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
