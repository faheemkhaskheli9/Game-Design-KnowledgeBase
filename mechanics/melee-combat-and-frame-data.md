---
title: Melee combat, fighting games and frame data
category: mechanics
tags: [melee, fighting-game, frame-data, combo, cancel, hitstop, parry, yomi, footsies, action]
use_cases:
  - "how do I balance startup, active and recovery frames?"
  - "my melee combat is button mashing"
  - "how do fighting games create mind games?"
status: draft
last_verified: 2026-12-25
sources:
  - https://game.capcom.com/cfn/sfv/column/131432?lang=en
  - https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design
  - https://www.sirlin.net/ptw
  - https://www.pcgamer.com/games/rpg/if-youve-been-worried-about-avowed-not-looking-punchy-enough-obsidians-combat-designer-has-a-hitstop-animation-superpower-that-might-reassure-you
  - https://gamedeveloper.com/design/how-naughty-dog-defined-melee-attacks-and-behaviors-in-i-the-last-of-us-part-ii-i-
---

# Melee combat, fighting games and frame data

## Summary
Melee combat is a conversation in time: each move commits the attacker for a while, and that commitment is what the other side
answers. Frame data puts numbers on it, for fighting games and for action games against AI alike. This topic covers move
phases, advantage, cancels, impact, and the prediction game that makes versus fighting deep.

## Key concepts
- **Three phases.** Startup (the tell), active (it can hit), recovery (exposed). Slow startup can be reacted to; long recovery can be punished.
- **Advantage.** After contact, who can act first, and by how many frames? It decides whose turn it is.
- **Cancels.** Ending one animation early by starting another. Eric Williams separates partial from full cancels and counted around 4,000 cancel branches for Kratos in *God of War II*, so list them deliberately.
- **Hitstop.** A brief freeze on contact that sells weight. *Avowed*'s combat designer describes tuning it per animation, not as one global number.
- **Footsies.** Fighting for the range where your move reaches and theirs does not.
- **Yomi.** David Sirlin's term for knowing the opponent's mind. Each option has a counter, and the counter has a counter, so prediction matters as much as speed.

## When to use / scenarios
- Players mash one button and win, or one safe move beats the whole cast.
- Hits land but feel weak, or the player cannot act after swinging and does not know why.
- When NOT to use it: a game where combat is a small seasoning needs three readable moves, not a combo system.

## How it works / example
**Reading a move.** On block, the defender is stuck for a while; the attacker still has recovery to finish.

```python
moves = {            # startup, active, recovery, blockstun caused
    "jab":    (4, 2, 7, 11),
    "slash":  (10, 3, 16, 14),
    "launch": (6, 4, 28, 12),
}
FASTEST_PUNISH = 4   # quickest move in the cast

def on_block(active, recovery, stun):
    # Hit on the first active frame: the rest of active plus recovery remains.
    return stun - (active - 1 + recovery)

for name, (startup, active, recovery, stun) in moves.items():
    adv = on_block(active, recovery, stun)
    verdict = "punishable" if -adv >= FASTEST_PUNISH else "safe"
    print(f"{name:7} startup {startup:2}  on block {adv:+3}  {verdict}")
assert on_block(4, 28, 12) < -FASTEST_PUNISH
```

The numbers are invented; the relation is what matters. A fast, safe, far-reaching and damaging move breaks a game. Give each
move at most two of those four, and charge for a third.

**The counter loop to check in any versus system**: attack beats throw, throw beats block, block beats attack. Pay each
differently, so that the choice is a bet and not a coin flip: with unequal rewards, players must think about what the other expects.

**Against AI groups**, the player should face one attack at a time that needs an answer. Let enemies queue to strike while
others circle, threaten or reposition. Naughty Dog has described authoring melee behaviour for this kind of scene in detail.

## Trade-offs
- **Commitment vs responsiveness**: long recovery makes choices matter; generous cancels make movement expressive.
- **Execution vs decision**: hard inputs give a sense of skill and shut people out. Simple inputs move the depth to choices.
- **Long combos vs interaction**: a combo is time when one player only watches.
- **Hitstop**: more weight, less speed. In multiplayer, a freeze must also work over the network.

## Gotchas
- Showing no tell because the animation looked better without it.
- Buffering inputs for so long that old presses fire after the situation has changed.
- Balancing damage first. Speed, range and safety decide which moves are used.
- Hitboxes that outlast the weapon trail. Players trust their eyes.
- Teaching frame data in the tutorial. Teach "is it my turn?" and leave the numbers in training mode.

## Related
- [[combat-and-encounter-design]] - tells, enemy roles and encounter variety.
- [[boss-design]] - the same windows on one large opponent.
- [[game-feel-and-juice]] - impact through sound, shake and animation.
- [[game-balance]] - finding dominant moves with data and matrices.
- [[matchmaking-and-ranking]] - giving a versus game fair opponents.

## References
- Capcom, Street Fighter V column on frame data: https://game.capcom.com/cfn/sfv/column/131432?lang=en
- Eric Williams on cancels in God of War (Game Developer): https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design
- David Sirlin, Playing to Win: yomi: https://www.sirlin.net/ptw
- Avowed's combat designer on hitstop (PC Gamer): https://www.pcgamer.com/games/rpg/if-youve-been-worried-about-avowed-not-looking-punchy-enough-obsidians-combat-designer-has-a-hitstop-animation-superpower-that-might-reassure-you
- How Naughty Dog defined melee attacks and behaviours in The Last of Us Part II (Game Developer): https://gamedeveloper.com/design/how-naughty-dog-defined-melee-attacks-and-behaviors-in-i-the-last-of-us-part-ii-i-
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
