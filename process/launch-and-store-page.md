---
title: Launch and store page
category: process
tags: [launch, steam, store-page, wishlists, demo, next-fest, trailer, capsule, marketing, indie]
use_cases:
  - "how do I launch my game on Steam?"
  - "nobody is wishlisting or finding my game"
  - "when should the store page and demo go live?"
  - "what should the trailer and capsule show?"
status: draft
last_verified: 2026-12-25
review_days: 90
sources:
  - https://partner.steamgames.com/doc/store/coming_soon
  - https://partner.steamgames.com/doc/marketing/visibility
  - https://partner.steamgames.com/doc/marketing/visibility/personalcalendar
  - https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest
  - https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest/feb_2027
  - https://partner.steamgames.com/doc/marketing/discounts
  - https://partner.steamgames.com/doc/store/assets/rules
  - https://store.steampowered.com/steam_refunds/
  - https://howtomarketagame.com/2026/06/25/how-the-steam-personal-calendar-affects-your-launch/
---

# Launch and store page

## Summary
A launch is won or lost before release day, by whether the right players could find the game and understand it in seconds.
This topic covers the store page, demo, festival, date and first weeks, using Steam as the worked example. Store rules
change often: the dated table below was checked in December 2026.

## Key concepts
- **The promise**: genre, what you do, and what is different, readable from one image and one sentence. If that is hard to write, the design may be unclear, not the marketing.
- **Funnel**: seen, clicked, wishlisted, bought, kept. Fix the first weak step; more traffic does not repair a page that does not convert.
- **Wishlists** are permission to email people on release day and at discounts. Valve says they are generally not a visibility factor, with exceptions such as the Popular Upcoming list.
- **Tags are placement**: they decide which pages and similar games you appear beside. Specific tags say more than "Action".
- **One-time moments**: release, Next Fest and leaving Early Access each happen once. Do not spend them on an unready build.
- **Genre fit**: players must want this kind of game. Look at whether recent, similar games by small teams found an audience before production, not after.

## When to use / scenarios
- At the vertical slice: write the store text and mock the capsule to test the promise.
- Choosing a release date, a demo or a festival.
- Traffic is fine but wishlists are low (page problem), or wishlists are fine but reviews are bad (promise and game do not match).
- Not a fix for an unproven core; see [[prototyping-and-finding-the-fun]].

## How it works / example
**Steam rules that shape the schedule (December 2026)**

| Rule | Effect on the plan |
|---|---|
| A new product's Coming Soon page must be up for at least two weeks before release | That is Steam's minimum, not a plan; months are better |
| Valve reviews the store page, typically 3 to 5 business days; submit at least 7 days ahead | Never plan a page launch for tomorrow |
| Personal Calendar needs a visible page and a specific date; moving the date by more than 24 hours in the last two weeks removes the game | Set the date about 60 days ahead and keep it |
| A game may appear in one Next Fest only, before release, with a public demo | Go when the demo is good, usually in the last fest before release |
| Next fests: the February 2027 edition was **cancelled** by Valve, with no replacement. The next one is 14 to 21 June 2027 (registration closes 25 April), then one in October 2027 with dates to be announced | Work backwards from June; if you planned on February, use another demo event or move release |
| Seasonal sales: Winter Sale runs to 4 January 2027, Summer Sale 24 June to 8 July 2027 | Avoid releasing into a sale unless you have a reason |
| Launch discount: 7 to 14 days, at most 40 percent; other discounts wait 30 days after release | Decide the launch price and discount together |
| Capsules may show only artwork, the game name and official subtitle; no scores, awards or discount text | Make the art say the genre |
| At least one trailer marked as gameplay, which is shown first | Cut the gameplay trailer first |
| Refunds: within 14 days of purchase and under 2 hours played | The first two hours must show what the game is |

**Page order of work**
1. **Capsule**: readable name, one clear subject, the mood of the genre. Shrink it to thumbnail size and ask someone what kind of game it is.
2. **Short description**: "You [verb] in [setting] to [goal], but [twist]." Verbs before lore.
3. **Trailer**: play in the first seconds, logos last. Show the loop, then variety, then the date.
4. **Screenshots**: real play with the interface visible, each showing a different thing.
5. **Tags, languages and features**: only what is true in the build.

**Backward schedule from a release date**

```python
from datetime import date, timedelta

def schedule(release, today):
    steps = [
        ("store page submitted for review", 190),
        ("store page public, start collecting wishlists", 180),
        ("demo tested by strangers", 120),
        ("public demo live", 100),
        ("exact release date set (calendar eligibility)", 60),
        ("build and page final, keys to press and creators", 21),
        ("last safe day to move the date", 15),
        ("release: launch discount starts", 0),
        ("first patch from player reports", -7),
        ("launch discount ends at the latest", -14),
    ]
    for name, before in steps:
        day = release - timedelta(days=before)
        print(f"{day}  {'LATE' if day < today else 'ok  '}  {name}")

schedule(release=date(2027, 9, 14), today=date(2026, 12, 24))
```

The two-week, 60-day and 14-day figures are Steam's; the other intervals are planning suggestions to adjust.

**How many wishlists?** Valve gives no magic number. Marketing writer Chris Zukowski long suggested around 7,000 as a
rough target for reaching Popular Upcoming, and in June 2026 reported that Valve's changes had raised the bar and that the
Personal Calendar now matters more. Treat any figure as an estimate that ages quickly, and watch the trend instead:
which event, video or post actually moved your count?

**First two weeks**: read every review, fix crashes first, answer calmly, post what changed. Keep new content for later;
stability is what early buyers are judging.

## Trade-offs
- **Early page vs polished page**: early collects interest for longer; a weak first page wastes the first visitors. Publish when the art and one gameplay clip are honest.
- **Demo vs no demo**: a demo proves the game and builds an audience, and it exposes a weak opening. It costs separate testing and saves work ([[saving-checkpoints-and-failure]]).
- **Early Access vs full release**: Early Access brings money and feedback for systemic games that can grow; it spends attention and expects regular updates. It suits story games poorly.
- **Big sale week vs quiet week**: more shoppers against more competition.

## Gotchas
- Announcing a date to create pressure, then moving it.
- A trailer that opens with thirty seconds of story text.
- Buying traffic or chasing every social network before the page converts.
- Copying the pitch of a famous game without its budget. Say what yours does.
- Fake reviews, paid upvotes or undisclosed sponsorship. They break store rules and consumer law in many places.
- Launching the same week as the biggest game in your genre because the date was never checked.

## Related
- [[scope-and-production-planning]] - keeping room for this work.
- [[onboarding-and-tutorials]] - the first minutes that demos and refund windows judge.
- [[monetization-design]] - price model and store fee changes.
- [[generative-ai-in-games]] - AI disclosure on the store page.
- [[playtesting-and-metrics]] - testing the demo and reading the funnel.
- [[community-and-post-launch-support]] - what happens after launch day.
- [[localization]] - choosing languages for the store page and the game.
- [[pricing-and-regional-prices]] - choosing the price, regions and later discounts.

## References
- Valve, Steamworks documentation: Coming Soon, Wishlists, Visibility on Steam, Personal Calendar, Next Fest, Discounting, Graphical Asset Rules, Early Access.
- Next Fest dates: https://partner.steamgames.com/doc/marketing/upcoming_events/nextfest/june_2027 ; the February 2027 cancellation: https://www.ggrecon.com/articles/steam-next-fest-february-2027-cancelled/
- Steam sale dates, first half of 2027: https://www.pcgamer.com/games/steam-reveals-all-the-sale-dates-and-themed-events-for-the-first-half-of-2027/
- Steam Refunds policy.
- Chris Zukowski, How To Market A Game: "How the Steam Personal Calendar affects your launch" (June 2026) and "How many wishlists should I have when I launch my game?" (2022).
- Checked through search extracts of these pages; confirm on the live page before you schedule.
