---
title: Deckbuilders and card games
category: mechanics
tags: [deckbuilder, card-game, draft, synergy, mana, draw, balance, slay-the-spire]
use_cases:
  - "how do I design cards for a roguelike deckbuilder?"
  - "one combo wins every run"
  - "how likely is it to draw a card in the opening hand?"
status: draft
last_verified: 2026-12-25
sources:
  - https://gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder
  - https://gdcvault.com/play/1025731/
  - https://gdconf.com/news/learn-slay-spires-successful-metrics-driven-approach-game-balancing-gdc-2019
  - https://gamasutra.com/design/designing-for-deck-building-in-video-games
---

# Deckbuilders and card games

## Summary
Card games turn rules into small, collectable objects, and a deckbuilder makes choosing those objects the main strategy. Depth comes
from cards changing value with the rest of the deck. This topic covers card roles, cost curves, draw odds, synergy without a
single winning recipe, and balancing hundreds of cards with run data.

## Key concepts
- **A card's value is contextual.** The best design question is "in which deck is this the right pick, and in which is it a mistake?"
- **Deck size is a resource.** Each added card makes the others rarer. Skipping and removing cards must be real choices.
- **Every hand should pose a problem.** Limited energy and more cards than you can play create the turn's decision.
- **Synergy needs a floor.** Combo pieces should do something alone, or a draft is lost at the first missing piece.
- **Show intent.** Telling the player what the enemy will do next, as *Slay the Spire* does, turns a turn into a solvable question.
- **Data at scale.** The *Slay the Spire* team collected information on every run and balanced from pick and win patterns alongside player feedback.

## When to use / scenarios
- Making a roguelike deckbuilder, collectible card game, drafting game, or adding cards to another genre.
- Testers pick by rarity and never read the card.
- Winning decks all look the same.
- When NOT to use it: if actions should always be available, for example in a skill-based action game, random hands will feel like broken controls.

## How it works / example
**Draw odds.** The chance to see at least one of `copies` cards in a hand:

```python
from math import comb

def p_at_least_one(deck, copies, hand):
    return 1 - comb(deck - copies, hand) / comb(deck, hand)

for deck in (10, 15, 20, 30):
    print(deck, "cards:", f"{p_at_least_one(deck, 2, 5):.0%} to hold one of 2 key cards in a 5-card hand")
assert p_at_least_one(10, 2, 5) > 2 * p_at_least_one(40, 2, 5)
```

This is the reason that thin decks are strong, and the reason that a game must hand out tempting cards that make decks fatter.

**Card budget sheet**

| Role | Job | Healthy signal | Problem signal |
|---|---|---|---|
| Basic | Works in any deck, scales badly | Removed later in most winning runs | Kept to the end |
| Enabler | Makes a theme possible | Picked early, by some players | Picked by everyone |
| Payoff | Rewards the theme | High win rate only with its enabler | High win rate alone |
| Answer | Solves a specific threat | Picked before that threat | Never picked |

**Reading run data.** Compare how often a card is picked when offered with how often runs containing it are won. High pick, low
win: a trap, or a card that is fun. Low pick, high win: misunderstood, so rewrite the text before touching the numbers.
Watch for bias: runs that reach the end saw more cards, so late cards always look good.

## Trade-offs
- **Consistency vs surprise**: more draw and removal lets skill win; more randomness helps newcomers and stories.
- **Infinite combos**: a rare discovery is a player's best memory; a reliable one ends the game. Make them hard to assemble, not impossible.
- **Short text vs precise text**: short cards are read; precise ones are argued about less. Use keywords for rules that come up often.
- **Collectible vs complete set**: selling random packs brings the rules in [[monetization-design]].

## Gotchas
- Drafts with one good card and two fillers: that is a gift, not a choice.
- Strong common cards that make rare rewards dull.
- Balancing by averages only. A card that wins one deck in twenty may be doing its job.
- Animations that make a solved turn slow. Add a speed option early.
- More than a few keywords in the first hour.

## Related
- [[roguelike-design]] - the run structure most deckbuilders use.
- [[probability-and-game-math]] - expected value and draw calculations.
- [[randomness-and-luck]] - how draws feel, and why.
- [[game-balance]] - pick rate, win rate and dominant strategies.
- [[tabletop-and-board-game-design]] - paper prototypes, the fastest way to test cards.

## References
- How Slay the Spire's developers use data to balance (Game Developer): https://gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder
- GDC 2019, Slay the Spire: metrics-driven design and balance: https://gdcvault.com/play/1025731/
- GDC preview of the same talk: https://gdconf.com/news/learn-slay-spires-successful-metrics-driven-approach-game-balancing-gdc-2019
- "Designing for deck building in video games" (Gamasutra): https://gamasutra.com/design/designing-for-deck-building-in-video-games
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
