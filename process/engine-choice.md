---
title: Choosing a game engine
category: process
tags: [engine, unity, unreal, godot, licensing, royalty, technology, tools]
use_cases:
  - "Unity, Unreal or Godot?"
  - "what do game engines cost?"
  - "should I write my own engine?"
status: draft
last_verified: 2026-12-25
review_days: 90
sources:
  - https://www.unrealengine.com/en-US/news/whats-changing-in-the-unreal-engine-eula-with-5-9
  - https://www.unrealengine.com/en-US/eula-change-log/unreal
  - https://unity.com/products/pricing-updates
  - https://unity.com/legal/editor-terms-of-service/software
  - https://unity.com/blog/unity-is-canceling-the-runtime-fee
  - https://80.lv/articles/unity-announces-its-upcoming-2026-price-changes
  - https://blog.promise.legal/game-engine-license-agreements-unreal-unity-godot/
---

# Choosing a game engine

## Summary
The best engine is usually the one in which your team can finish this game. Features matter less than people think, and licence terms matter more than they expect. This topic gives a way to decide, the licence facts as read on 25 December 2026, and the cost
of changing later. Check the official pages before you commit.

## Key concepts
- **Experience first.** A team that knows an engine saves months. That beats most feature lists.
- **Test the riskiest part.** Hundreds of units, a huge map, online play, or your oldest target device: build that, not a menu.
- **Platforms.** Consoles need approved developer accounts and engine support. Open-source engines generally rely on third parties for console ports.
- **Licence terms change.** Unity announced a fee per install in 2023 and cancelled it in September 2024. Read what applies to the version that you use.
- **Everything around the engine**: hiring, asset stores, tutorials, plug-ins and their upkeep.

## When to use / scenarios
- Starting a project, or a studio.
- The current engine fights the game.
- Terms or prices have changed.
- When NOT to use it: in the middle of production. Changing engines means rebuilding. Finish, then change for the next game.

## How it works / example
**Licence snapshot** (25 December 2026, from search extracts of the sources below; confirm before relying on it)

| | Unreal Engine | Unity | Godot |
|---|---|---|---|
| Model | Royalty | Subscription per seat | Free, MIT licence |
| Free use | Until a product passes 1 million US dollars lifetime gross | Personal: up to 200,000 US dollars revenue or funding in the last 12 months | Always |
| Then | 5 percent royalty on the amount above that | Pro: 2,310 US dollars per seat and year prepaid, or 210 per month (2026 price); Enterprise above 25 million | Nothing |
| Recent change | EULA for 5.9 from 10 December 2026: standard game royalty unchanged; the revenue threshold for paid seats in non-game uses rose from 1 to 10 million | Runtime Fee cancelled in 2024; new prices from January 2026 | None noted |

**Compare the cost for your own plan**

```python
def unreal(gross):                       # standard terms, lifetime gross of one product
    return max(0, gross - 1_000_000) * 0.05

def unity(gross, years, seats, pro=2310, limit=200_000):
    yearly = gross / years               # simplification: even income, no other revenue
    return years * seats * pro if yearly > limit else 0

for gross, years, seats in ((150_000, 2, 2), (900_000, 3, 5), (4_000_000, 3, 10)):
    print(f"gross {gross:>9,}: Unreal {unreal(gross):>9,.0f}   Unity {unity(gross, years, seats):>7,.0f}   Godot 0")
assert unreal(900_000) == 0 and unity(150_000, 2, 2) == 0
```

For most first games, all three cost nothing or little next to salaries. So decide on productivity, and keep the licence as a check.

**Decision sheet, one week**
1. List the three riskiest requirements and target platforms.
2. Give each candidate two days with the same small test.
3. Score: time to first playable, result on the weakest device, how the team felt, how often the answer was found online.
4. Write down the reason, and what would change your mind.

**Rough orientation, as judgement and not measurement**: Unreal for high-end 3D and action; Unity for broad platform reach, mobile and mixed 2D and 3D; Godot for 2D, small teams and people who want full control of the source. Narrative or 2D tools such as Ren'Py or GameMaker can be quicker inside their field.

## Trade-offs
- **Full engine vs framework vs own**: your own engine gives exact fit and never-ending maintenance. Do it when the technology is the game.
- **Visual scripting vs code**: visual tools open logic to designers, and get hard to compare and merge.
- **Latest version vs stable**: start on a stable release, and freeze well before launch.
- **Asset store**: buys speed and dependencies. Check licence and upkeep.

## Gotchas
- Choosing by the most beautiful trailer.
- Starting over in another engine whenever progress is hard.
- Ignoring revenue from other work, funding and publisher money when checking Unity's limit.
- Missing Unreal's reporting duty after passing the threshold.
- Beginning without version control that handles large files.

## Related
- [[prototyping-and-finding-the-fun]] - test the idea before the technology.
- [[scope-and-production-planning]] - risk and schedule.
- [[publishers-funding-and-pitching]] - budget items and terms.
- [[launch-and-store-page]] - platform requirements.
- [[game-jams]] - a cheap weekend with a new engine.

## References
- Epic, what's changing in the Unreal Engine EULA with 5.9: https://www.unrealengine.com/en-US/news/whats-changing-in-the-unreal-engine-eula-with-5-9
- Epic, EULA change log: https://www.unrealengine.com/en-US/eula-change-log/unreal
- Unity, pricing updates: https://unity.com/products/pricing-updates
- Unity, editor terms of service: https://unity.com/legal/editor-terms-of-service/software
- Unity, cancelling the Runtime Fee: https://unity.com/blog/unity-is-canceling-the-runtime-fee
- Unity's 2026 price changes (80 Level): https://80.lv/articles/unity-announces-its-upcoming-2026-price-changes
- Game engine license agreements compared (Promise Legal): https://blog.promise.legal/game-engine-license-agreements-unreal-unity-godot/
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
