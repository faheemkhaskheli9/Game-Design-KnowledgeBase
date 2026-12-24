---
title: Generative AI in game design and production
category: process
tags: [generative-ai, llm, npc-dialogue, disclosure, steam, prototyping, guardrails, ai-assets]
use_cases:
  - "should we use generative AI for art, text, voices or code?"
  - "design an NPC that talks through a language model"
  - "what AI use must be disclosed on Steam?"
  - "AI-generated content makes the game feel generic"
status: draft
last_verified: 2026-12-24
review_days: 90
sources:
  - https://partner.steamgames.com/doc/gettingstarted/contentsurvey
  - https://www.pcgamer.com/software/ai/steam-updates-ai-disclosure-form-to-specify-that-its-focused-on-ai-generated-content-that-is-consumed-by-players-not-efficiency-tools-used-behind-the-scenes/
  - https://www.videogameschronicle.com/news/valve-has-significantly-rewritten-steams-rules-for-how-developers-much-disclose-ai-use
  - https://arxiv.org/abs/2305.02131
---

# Generative AI in game design and production

## Summary
Generative AI can speed up exploration and produce content, before release or live during play. The design question is
the same as for any tool: what does the player get that they would not have had? This topic covers where it helps, how to
design live generation safely, and what stores ask you to disclose as of December 2026.

## Key concepts
- **Three different uses**: tools behind the scenes (code help, brainstorming), pre-generated content that ships, and live-generated content created during play. Risk and disclosure rise in that order.
- **Generation is cheap, selection is the work.** Someone with taste still has to choose, edit and make it consistent.
- **The model proposes, the game decides.** Rules, inventory, quests and win states stay in ordinary code; the model may only pick from actions the game allows.
- **Bounded fiction**: give a character a small world, a goal, facts they know and facts they must not reveal.
- **Fallback**: every live call needs an authored answer for when it is slow, refused, offline or wrong.

## When to use / scenarios
- Placeholder art, text or voices to test a mechanic before commissioning real work.
- Games where open-ended language is the mechanic: interrogation, negotiation, improvised storytelling.
- Large volumes of low-stakes variation, reviewed before shipping.
- Not to fill a world with more dialogue nobody asked for, or where consistency and authorship are what players came for.

## How it works / example
**Negotiating shopkeeper.** Weak design: the model chats and sets prices, so players talk it into giving everything away.
Stronger design:
1. The game computes the lowest acceptable price from stock, reputation and mood.
2. The model receives the character sheet, allowed moves (`offer`, `refuse`, `ask_favour`, `end`) and the current state, never the secret minimum.
3. It returns a move and a line. Code checks the move and the numbers, and replaces the line if it contradicts them.
4. The interface shows the effect ("mood: annoyed"), so talking is a readable system.

```python
ALLOWED = {"offer", "refuse", "ask_favour", "end"}

def resolve(reply, floor, last_offer):
    """reply: dict from the model, untrusted. Returns a legal move or an authored fallback."""
    move, price = reply.get("move"), reply.get("price")
    if move not in ALLOWED:
        return {"move": "refuse", "line": "Hm? Say that again."}
    if move == "offer":
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            return {"move": "refuse", "line": "Let me think about the price."}
        price = max(floor, min(price, last_offer))      # never below cost, never rising
        return {"move": "offer", "price": price, "line": f"{price:g} gold. Final word."}
    return {"move": move, "line": str(reply.get("line", "..."))[:200]}

print(resolve({"move": "offer", "price": 1}, floor=40, last_offer=60))
print(resolve({"move": "give_all_items"}, floor=40, last_offer=60))
print(resolve({"move": "offer", "price": "free"}, floor=40, last_offer=60))
```

**Steam disclosure.** Valve's content survey separates pre-generated and live-generated AI content. After a January 2026
rewrite the focus is on content players consume, including the store page; efficiency tools used in development are not
the target. Live-generated content also needs a description of the guardrails that stop illegal output, and players can
report it from the overlay. Valve does not currently accept live-generated adult sexual content. Developers remain responsible for what appears. Read the current survey text before
submitting, and check other stores separately.

**Before shipping generated assets**: check tool licence terms, keep a record of what was generated and with what, get consent
for any voice or likeness, and run the art bible check ([[art-style-cohesion]]).

## Trade-offs
- **Speed vs identity**: average output is the default. Without strong direction the game looks like everyone else's.
- **Live vs pre-generated**: live reacts to anything, and brings latency, running cost, moderation and unpredictable tests. Pre-generated can be reviewed and never goes offline.
- **Hosted vs on-device models**: hosted are stronger and cost per use for as long as the game lives; local ones are private and limited by the player's hardware.
- **Audience reaction**: some players object to generative AI on principle. Decide openly, and expect to explain it.

## Gotchas
- Using generated volume to hide a thin loop: that is the oatmeal problem ([[procedural-generation]]).
- Trusting model text as game state. Treat it like user input.
- Testing with friendly prompts only. Players will try to break the character in the first minute.
- A purchased game that dies when the AI service is switched off. Plan the offline mode.
- AI feedback in place of playtests: a model can review a document but cannot be bored, lost or delighted.

## Related
- [[procedural-generation]] - rule-based generation, usually cheaper and easier to test.
- [[enemy-and-npc-behaviour]] - deciding what NPCs do, with or without a model.
- [[narrative-and-player-agency]] - what authored and emergent story each do well.
- [[art-style-cohesion]] - keeping assets from many sources in one style.
- [[design-docs-and-specs]] - specs that coding agents can build from.

## References
- Valve, Steamworks Content Survey documentation.
- PC Gamer and Video Games Chronicle on the January 2026 disclosure rewrite.
- Rabii and Cook, "Why Oatmeal is Cheap" (2023), on perceived variety in generated content.
