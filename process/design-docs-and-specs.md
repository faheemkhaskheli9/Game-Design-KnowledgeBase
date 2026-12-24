---
title: Design documents and feature specs
category: process
tags: [gdd, design-document, spec, one-page, pillars, scope, acceptance-criteria, ai-agents, handoff]
use_cases:
  - "write a game design document people will read"
  - "turn an idea into a spec a programmer or AI agent can build"
  - "the team keeps building different versions of the same feature"
  - "the project keeps growing; decide what to cut"
status: draft
last_verified: 2026-12-24
sources:
  - https://gdcvault.com/play/1012356
  - https://gamedeveloper.com/design/video-one-page-designs
  - https://gamedeveloper.com/design/how-to-write-a-game-design-document
---

# Design documents and feature specs

## Summary
A design document exists so that people who were not in your head build the same game. Long documents go unread and out
of date, so write the least that prevents a wrong build: a one-page vision, a one-page spec per feature, and numbers in
data files. The same qualities make a spec usable by an AI coding agent, which will fill every gap with a guess.

## Key concepts
- **Pillars**: three or so statements that decide arguments ("every death is the player's fault"). A pillar that rules nothing out is a slogan.
- **One-page design** (Stone Librande): one annotated diagram that shows how the parts relate. It gets read, and its limit forces choices. It does not scale to a whole game or search well.
- **Intent before solution**: record the experience wanted and the reason, so a builder can judge details you missed.
- **Acceptance criteria**: statements someone else can check as true or false.
- **Non-goals**: what the feature will not do. The cheapest scope control there is.
- **Single source for numbers**: tuning values live in data; the document names them and gives the intended range.

## When to use / scenarios
- After a prototype has answered the main question, not before ([[prototyping-and-finding-the-fun]]).
- Handing work to another person, a contractor or an agent.
- Two people describe the same feature differently.
- Not for a solo weekend prototype: a sentence and a kill criterion are enough.

## How it works / example
**Feature spec template**, filled in:

```
Feature: Dash
Intent:       Let a cornered player escape by skill, not by luck. Pillar: "aggressive, never helpless".
Player story: Surrounded, I dash through a gap and punish the enemy that missed.
Rules:        Press dash: move 4 m in the stick direction (facing direction if neutral) in 0.18 s.
              Invulnerable for the first 0.12 s. Cooldown 1.2 s, starts when the dash ends.
              Cannot cross walls or gaps. Can cancel attack recovery, not attack wind-up.
Feedback:     Trail, short sound, HUD pip refills. Failed press on cooldown: dull click.
Edge cases:   Dash into a wall: stop at the wall, cooldown still applies.
              Dash on a ledge: stops at the edge. Paused during dash: resumes.
Data:         dash.distance, dash.duration, dash.iframes, dash.cooldown  (tuning range +/-30%)
Non-goals:    Air dash, dash attacks, upgrades. Not in this version.
Done when:    - Distance is the same at 30 and 144 fps.
              - Damage during the first 0.12 s is ignored, after that it is not.
              - 4 of 5 new testers use it to escape without being told twice.
```

**Extra care when an agent will build it**
- Name the files, systems and conventions to reuse, and what must not change.
- Give units for every number. "Fast" becomes someone else's number.
- Make most criteria testable by code, and mark which need a human ("feels responsive" is a playtest, not a unit test).
- Say what to do when something is unclear: ask, or choose the simplest option and list it.
- Keep one feature per spec, small enough to review in one sitting.

**Scope triage.** Sort features into must (the loop fails without it), should, could and not now. Test each "must" by
removing it from a playtest build. Cut whole features instead of shaving quality from all of them.

## Trade-offs
- **Detail vs freedom**: specify outcomes and rules tightly, implementation loosely, unless the implementation matters to feel.
- **Wiki vs pages**: wikis are searchable and go stale in the corners; single pages stay coherent and multiply. Give each page an owner and a date.
- **Document first vs build first**: documents are cheap to change and easy to agree with; builds are costlier and honest.

## Gotchas
- Describing content (40 weapons, 12 biomes) before the loop is proven.
- Lore at the top, controls on page thirty.
- Numbers copied into the document that disagree with the game a week later.
- "Like *Dark Souls* but..." without saying which part and why.
- Updating the build but not the spec. For an agent, a stale spec is an instruction to undo your change.

## Related
- [[prototyping-and-finding-the-fun]] - proving the idea before documenting it.
- [[design-review-checklist]] - questions to run against a finished draft.
- [[core-gameplay-loop]] - the diagram that belongs on page one.
- [[playtesting-and-metrics]] - checking the criteria that need people.
- [[generative-ai-in-games]] - other uses of AI in production, and their limits.
- [[scope-and-production-planning]] - sizing the whole plan, not one feature.

## References
- Stone Librande, "One-Page Designs" (GDC 2010); write-up on Game Developer.
- Game Developer, "How to Write a Game Design Document".
- Tracy Fullerton, "Game Design Workshop", chapters on documentation and scope.
