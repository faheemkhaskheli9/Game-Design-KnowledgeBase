---
title: Accessibility design
category: experience
tags: [accessibility, subtitles, remapping, colour-blind, motor, cognitive, photosensitivity, assist-mode, xag, inclusive-design]
use_cases:
  - "make the game playable for people with visual, hearing, motor or cognitive disabilities"
  - "which accessibility options should we build first?"
  - "subtitles, remapping, colour-blind modes and text size"
  - "do accessibility laws or store tags apply to my game?"
status: draft
last_verified: 2026-12-25
review_days: 180
sources:
  - https://learn.microsoft.com/en-us/gaming/accessibility/guidelines
  - https://devdocs.xbox.com/gaming/accessibility/xbox-accessibility-guidelines/101
  - https://devdocs.xbox.com/gaming/accessibility/xbox-accessibility-guidelines/104
  - https://gameaccessibilityguidelines.com/
  - https://devdocs.xbox.com/build/game-principles/accessibility/accessibility-feature-tags
  - https://igda-gasig.org/what-and-why/demystifying-eaa-gpsr/
---

# Accessibility design

## Summary
Accessibility is removing demands that stop people from playing and that the game does not need. A demand that is the
point of the game (timing in a rhythm game) can stay, with options around it; a demand that is an accident (tiny text,
fixed controls) should go. Most high-value fixes are cheap if planned before UI, input and audio are built, and expensive after.

## Key concepts
- **Barrier, not player.** Ask what the game requires (see red against green, hold a trigger for ten seconds, read fast)
  and whether that requirement is essential.
- **Two channels for anything important.** Sound also has a visual, colour also has a shape, text also has an icon or voice.
- **Options beat modes.** Separate toggles fit real people better than one "accessible mode".
- **Situational need.** The same options help a player in a noisy room, on a small screen, with a broken wrist or a sleeping baby.
- **Available before needed.** Text size, subtitles and controls must be reachable before the first cutscene and first input.

## When to use / scenarios
- Pre-production: input system, UI scaling and audio buses decide what is possible later.
- Players report they cannot read, hear, distinguish or physically perform something.
- Filling in store accessibility tags, or shipping communication features in the EU.
- Not a replacement for difficulty design; difficulty options help everyone, but do not fix unreadable text ([[flow-and-difficulty-curves]]).

## How it works / example
**Build in this order.** The first group matches the basic tier of the Game Accessibility Guidelines and is the usual minimum.

| Priority | Feature | Concrete target |
|---|---|---|
| 1 | Full remapping, including gamepad | Every action; warn about conflicts instead of blocking |
| 1 | Readable, scalable text | Xbox guideline 101 minimum at 1080p: 26 px console, 18 px PC |
| 1 | Subtitles | On or offered before any speech; name the speaker; about 38 characters a line, two lines, on a backing |
| 1 | No information by colour alone | Add shape, icon, pattern or label |
| 1 | Separate volume sliders | Music, effects, speech at least |
| 2 | Hold/toggle and mash alternatives | Any long hold or rapid press |
| 2 | Motion settings | Shake, camera bob, blur and field of view each adjustable |
| 2 | Captions for key sounds | "[footsteps, left]" when the sound matters to play |
| 2 | Assists | Speed, damage, aim, skip a failed section, no penalty or shaming |
| 3 | Narrated menus, high-contrast mode, single-stick or one-handed layouts | Plan the hooks early even if built late |

**Photosensitive safety.** Flashing and strong regular patterns can trigger seizures. Avoid full-screen flashes, limit
flash rate, and test footage with a photosensitivity analysis tool. A warning screen does not replace fixing the content.

**Audit one minute of play.** List each thing the player must perceive, decide and do, then mark what happens without sound,
without colour, with one hand and at triple the reading time.

```python
# Which requirements have only one channel or one input method?
moments = [
    {"what": "sniper shot incoming", "channels": {"sound"}, "inputs": {"dodge"}},
    {"what": "poison pool",          "channels": {"colour"}, "inputs": {"walk"}},
    {"what": "open heavy door",      "channels": {"icon", "text"}, "inputs": {"mash"}},
    {"what": "low health",           "channels": {"sound", "screen edge", "bar"}, "inputs": set()},
]
for m in moments:
    issues = []
    if len(m["channels"]) < 2:
        issues.append("single channel: " + ", ".join(m["channels"]))
    if m["inputs"] & {"mash", "long hold"}:
        issues.append("needs hold/toggle alternative")
    print(f"{m['what']:22s} {'; '.join(issues) or 'ok'}")
```

**Tags and law, December 2026.**
- The Accessible Games Initiative tags (run by the ESA) are 24 shared labels in auditory, gameplay, input and visual groups.
  Platforms and publishers show them on product pages. Each has criteria; claim only what passes.
- The European Accessibility Act has applied since 28 June 2025. By industry-group and law-firm readings, games as such are
  not directly covered, but player chat and online purchase flows can be. Micro-enterprises are exempt for
  services. Get advice if you ship either in the EU.

## Trade-offs
- **Design intent vs reach**: keep the essential challenge and state it; make everything around it adjustable. *Celeste* recommends its default and still offers assists.
- **Many options vs a usable menu**: group by need, offer presets as a starting point, and preview changes live.
- **Competitive integrity**: separate options that remove a barrier (remapping, contrast) from those that change the contest (aim assist); restrict only the second kind in ranked play.

## Gotchas
- A colour-blind filter over the whole screen instead of fixing the few colours that carry meaning.
- Remapping that skips menus, or button prompts that still show the old key.
- Subtitles that cover only cutscenes, not combat callouts.
- Disabling achievements or mocking the player for using assists.
- Testing only with the team. Recruit disabled players, and pay them.

## Related
- [[hud-and-menu-ux]] - contrast, text size and focus states in detail.
- [[camera-and-controls]] - remapping, sensitivity and motion comfort.
- [[audio-and-music-design]] - mixes and captions that carry information.
- [[flow-and-difficulty-curves]] - assists as part of the difficulty design.
- [[playtesting-and-metrics]] - running sessions that include disabled players.
- [[vr-comfort-and-interaction]] - comfort options for players who get sick.

## References
- Microsoft, Xbox Accessibility Guidelines (101 text display, 104 subtitles and captions).
- Game Accessibility Guidelines: https://gameaccessibilityguidelines.com/
- Microsoft, accessibility feature tags (Accessible Games Initiative and Xbox tags).
- IGDA Game Accessibility SIG, "Demystifying EAA & GPSR".
- CMF, "Subtitles in Video Games: The Best Practices" (line length, attributed to Ian Hamilton): https://cmf-fmc.ca/now-next/articles/subtitles-in-video-games-the-best-practices/
