---
title: Pricing and regional prices
category: process
tags: [pricing, price, regional-pricing, currency, discount, steam, revenue, launch-price, sales]
use_cases:
  - "how much should my game cost?"
  - "set regional prices on Steam"
  - "can I raise or lower the price after launch?"
  - "how many copies must I sell to break even?"
status: draft
last_verified: 2026-12-25
review_days: 90
sources:
  - https://partner.steamgames.com/doc/store/pricing
  - https://partner.steamgames.com/doc/store/pricing/currencies
  - https://partner.steamgames.com/doc/marketing/discounts
  - https://partner.steamgames.com/doc/marketing/discount_rule_changes
  - https://blog.playio.co/steam-regional-pricing-guide
  - https://datahumble.com/blog/steam-game-pricing-strategy
  - https://marketyourindie.com/learn/how-to-price-an-indie-game-on-steam
---

# Pricing and regional prices

## Summary
Choose the price by looking at recent, similar games, then check that the money left after the store, tax and refunds can
pay for the work. Set each region on purpose, because a straight currency conversion is too expensive in many countries.
Plan the discounts together with the launch price, since store rules limit later changes.

## Key concepts
- **Base price**: the full price, before discounts. Players judge the game against it.
- **Comparable games**: recent games with the same genre, size and polish. Compare launch prices, not sale prices.
- **Net revenue**: what the developer keeps after the store's share, sales tax, refunds and any publisher share.
- **Regional price**: a price set for one currency or country group, based on what people there usually pay.
- **Price anchor**: the first price that people see. Raising it later is hard; lowering it is easy.
- **Discount cooldown**: the time a store makes you wait between discounts or after a price change.

## When to use / scenarios
- Before the store page shows a price, and again before launch.
- Before early access, a big update, a new platform or a bundle.
- Sales are fine in one region and near zero in others.
- For a free game with paid items, start with [[monetization-design]] instead.

## How it works / example
**Pick the base price**
1. List about 5 to 20 recent games of the same genre, scope and polish.
2. Write down launch price, review count and length. Ignore the giant hit and the failed one.
3. Place your game honestly in that list.
4. Work out the break-even sales below. If the number is not realistic, reduce the budget. A higher price rarely saves it.
5. Ask testers what they would expect to pay, before they see the price.

Guides disagree on which price is best for an indie game, so trust your own list more than a rule.

```python
import math

def net_per_copy(price, tax=0.10, refunds=0.10, store=0.30, avg_discount=0.25):
    """Rough money kept per copy sold. Replace every rate with your own."""
    paid = price * (1 - avg_discount)
    return paid / (1 + tax) * (1 - refunds) * (1 - store)

budget = 40_000
for price in (9.99, 14.99, 19.99):
    net = net_per_copy(price)
    print(f"${price}: keep ${net:.2f} a copy, break even at {math.ceil(budget / net):,} copies")
```

With these example rates, a $14.99 game keeps about $6.44 a copy and needs 6,213 copies to earn back 40,000. At $9.99 it
needs 9,322 copies, and at $19.99 it needs 4,659.

These rates are examples, not advice on tax or fees. Ask an accountant, and read the store agreement.

**Steam rules to know** (checked on the date above; open the source pages before you decide)

| Rule | Effect on the plan |
|---|---|
| The pricing tool suggests a price for every currency from one US dollar price; you may change each one | Start there, then look at each important region |
| 37 currencies; without a price in a currency, players who depend on it cannot buy | Fill in all of them |
| Four US dollar groups for regions without their own currency: CIS, Latin America, Middle East and North Africa, South Asia | They can have a lower price than the US |
| New prices are reviewed, usually in 1 to 2 business days | Do not leave it to the last day |
| Lowest base price is about the $0.99 level, and a sale may go no lower than half of that | Very cheap games have little room for discounts |
| Discounts are 10 to 95 percent, for 1 to 14 days (an older notice says 90 at most) | Check the limit in the tool |
| No discount for 30 days after release, except a launch discount set up before release | See [[launch-and-store-page]] |
| No discount for 30 days after a price rise in any currency | Do not adjust regions just before a sale |
| 30 days between discounts; seasonal sales are exempt from this one | Build a calendar for the year |
| The base price cannot change while a discount runs or is scheduled | Change the price first |

**Regional prices.** Compare the suggested price with similar games in that currency. Look first at regions where
wishlists are high and sales are low. Keep the price steps that the currency needs, such as whole numbers for yen. Check
all regions again about twice a year, as exchange rates move.

**A simple year of discounts.** Launch discount, then small ones, then deeper ones as the game ages. A deep early
discount teaches players to wait.

## Trade-offs
- A low price sells more copies and may signal low quality. A high one raises what reviewers expect.
- Lower regional prices reach more people and may attract buyers from other regions, which stores try to limit.
- Raising the price at the end of early access rewards early buyers, but needs to be announced clearly.
- Frequent discounts bring sales and lower the price that players believe is right.

## Gotchas
- Comparing with games from years ago, or with their sale price.
- Counting gross revenue as income.
- A small price rise in one currency that blocks the discount planned for next week.
- Different prices on different stores without reading each store's agreement.
- Forgetting the prices of the soundtrack, extra content and bundles.
- Trusting this page after its date. Store rules change.

## Related
- [[launch-and-store-page]] - launch discount, refunds and sale dates.
- [[monetization-design]] - free games, paid items and price display rules.
- [[scope-and-production-planning]] - keeping the budget under the likely income.
- [[publishers-funding-and-pitching]] - publisher shares and recoup.
- [[localization]] - languages for the regions that you price for.
- [[community-and-post-launch-support]] - how to announce a price change.

## References
- Steamworks documentation: Pricing, Currencies, Discounting, and the discount rule changes of 2023.
- Playio on regional prices; Data Humble and Market Your Indie on choosing a price (secondary sources).
- These pages were checked through search extracts, not read in full. The rates in the code are illustrations.
