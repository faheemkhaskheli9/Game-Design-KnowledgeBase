---
title: Publishers, funding and pitching
category: process
tags: [publisher, funding, pitch, contract, recoup, revenue-share, vertical-slice, indie, budget]
use_cases:
  - "how do I pitch my game to a publisher?"
  - "what is a fair publishing deal?"
  - "how does recoup work?"
status: draft
last_verified: 2026-12-25
review_days: 180
sources:
  - https://www.gamedeveloper.com/business/pitching-your-game-to-a-publisher-tips-and-advice
  - https://www.tinybuild.com/how-to-pitch-your-game
  - https://unity.com/blog/how-to-prepare-and-pitch-your-indie-game
  - https://www.gamedeveloper.com/marketing/five-key-publishing-contract-pitfalls-for-indies-to-avoid
  - https://www.pcgamer.com/what-a-good-and-bad-indie-game-publishing-deal-looks-like
  - https://gamedevreports.substack.com/p/voyer-law-publishing-agreements-in
  - https://www.wiggin.co.uk/app/uploads/2025/11/Wig-Indies-A-Developers-Guide-to-Negotiating-Publishing-Deals.pdf
---

# Publishers, funding and pitching

## Summary
Outside money buys time and expertise, and is paid for with revenue, control or both. This topic covers deciding whether you need a publisher, what to show, how recoup changes what you earn, and which contract points need attention. It is general
information and not legal advice: have a lawyer who knows games read anything before you sign.

## Key concepts
- **Know what you are buying.** Money, marketing, platform contacts, porting, testing, translation. If you need only one, look for it alone.
- **A playable build beats a deck.** Publishers' own advice is consistent: a short, polished piece of the real game shows the team can make it.
- **State the ask.** How much, for what, until when, and what the publisher gets.
- **Fit.** Pitch to companies whose catalogue contains games like yours, and say why it belongs there.
- **Recoup.** The publisher usually takes back its advance and agreed costs from income before, or while, you are paid. The order matters as much as the percentage.
- **Other sources**: savings, contract work, grants, platform deals, crowdfunding, early access, investors. Investors buy part of the company, not of the game.

## When to use / scenarios
- The game needs more money or reach than you have, and you can already show it.
- An offer is on the table.
- When NOT to use it: a small game you can finish alone. A publisher's share must be earned back by extra sales.

## How it works / example
**Deck in about ten pages**: hook in one sentence and a moving picture; what you do in the game; what is new; audience and comparable games with honest numbers; state of the build; team; schedule; budget; the ask; contact. Practise telling it in five minutes, and send the build with a short
video for people without time.

**What reaches the developer?**

```python
def developer_income(net, advance, dev_share, recoup="all"):
    """net: income after store fees, refunds and tax. The advance is already paid to the developer."""
    if recoup == "all":                      # advance returned from the whole income first
        later = max(0, net - advance) * dev_share
    else:                                    # returned from the publisher's share only
        later = net * dev_share
    return round(advance + later)

for net in (100_000, 300_000, 1_000_000):
    a = developer_income(net, 150_000, 0.6)
    b = developer_income(net, 150_000, 0.6, recoup="publisher share")
    print(f"net {net:>9,}: from all income {a:>8,}   from publisher share {b:>8,}")
assert developer_income(100_000, 150_000, 0.6) == 150_000
```

Same percentage, very different result in the middle case. Real contracts add marketing and other costs to the recoup, so ask for a list and a cap.

**Contract points to understand before signing**

| Point | Look for |
|---|---|
| Ownership | You keep the IP and license rights for defined platforms and time |
| Recoup | Only documented costs, with a cap; no multiple of the advance |
| Milestones | Clear acceptance rules and a deadline for the answer |
| Sequels | Limits on first-refusal rights |
| Control | Who decides price, discounts, release date, changes |
| Reports | Regular statements and a right to audit |
| Ending | When and how rights return, including if the publisher fails or stops selling |

Published reviews give a rough idea of the market. The law firm Voyer reports that developers kept the IP in 93 percent of the independent deals it reviewed, and an average split near 60 percent to the developer. Another source in the same field finds a median near half with an advance. These come from firms with their own clients, so treat them as indications.

## Trade-offs
- **Advance vs share**: more money now usually costs share and control later.
- **Large vs small publisher**: reach against attention.
- **Crowdfunding**: tests demand and builds a community, and is a job of its own with promises to keep.
- **Early access**: income during development; the first impression happens then. See [[launch-and-store-page]].

## Gotchas
- Pitching an idea without anything to play.
- Asking for too little, and running out before release. Include tax, tools, testing, time off and a reserve.
- Signing away the name of the studio's only world.
- Silence as a plan: ask when to expect an answer, and keep pitching elsewhere.
- Paying anyone who promises funding for an upfront fee.

## Related
- [[scope-and-production-planning]] - the schedule and budget behind the ask.
- [[launch-and-store-page]] - what marketing must achieve.
- [[prototyping-and-finding-the-fun]] - getting to something worth showing.
- [[design-docs-and-specs]] - the one-page pitch document.
- [[monetization-design]] - income after store fees.

## References
- "Pitching your game to a publisher" (Game Developer): https://www.gamedeveloper.com/business/pitching-your-game-to-a-publisher-tips-and-advice
- tinyBuild, how to pitch your game: https://www.tinybuild.com/how-to-pitch-your-game
- Unity, how to prepare and pitch your indie game: https://unity.com/blog/how-to-prepare-and-pitch-your-indie-game
- "Five key publishing contract pitfalls for indies" (Game Developer): https://www.gamedeveloper.com/marketing/five-key-publishing-contract-pitfalls-for-indies-to-avoid
- "What a good, and bad, indie game publishing deal looks like" (PC Gamer): https://www.pcgamer.com/what-a-good-and-bad-indie-game-publishing-deal-looks-like
- Voyer Law's review of publishing agreements (GameDev Reports): https://gamedevreports.substack.com/p/voyer-law-publishing-agreements-in
- Wiggin, a developer's guide to negotiating publishing deals (2025): https://www.wiggin.co.uk/app/uploads/2025/11/Wig-Indies-A-Developers-Guide-to-Negotiating-Publishing-Deals.pdf
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
