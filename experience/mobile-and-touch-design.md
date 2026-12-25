---
title: Mobile and touch design
category: experience
tags: [mobile, touch, thumb-zone, virtual-joystick, gestures, session, portrait, phone]
use_cases:
  - "how do I design touch controls for a mobile game?"
  - "my virtual joystick feels bad"
  - "porting a console or PC game to phones"
status: draft
last_verified: 2026-12-25
sources:
  - https://dev.epicgames.com/documentation/fortnite/designing-for-mobile-in-fortnite
  - https://developer.apple.com/design/human-interface-guidelines/game-controls.md
  - https://www.gamedeveloper.com/game-platforms/deep-dive-creating-the-touch-controls-for-descenders-on-mobile
  - https://gamedeveloper.com/design/designing-touch-controls-for-human-fall-flat
  - https://gamedeveloper.com/design/how-to-design-for-thumbs-in-the-era-of-huge-screens
---

# Mobile and touch design

## Summary
On a phone, the fingers that play also cover the picture, there is nothing to feel under the thumb, and the session can end at any second.
Good mobile design accepts these limits and does not imitate a controller. This topic covers reach, input schemes, small screens
and play that survives interruption.

## Key concepts
- **Thumb zone.** Hands hold the device, so frequent actions belong where thumbs rest: the lower corners in landscape.
- **No tactile edge.** Players drift off a virtual button without noticing. Make the touch area bigger than the drawing, and let sticks appear where the thumb lands.
- **Occlusion.** Everything under a finger is invisible. Show results above it or elsewhere.
- **Direct beats virtual.** Dragging the object itself is clearer than a button that moves it.
- **Fewer inputs, more context.** One button that does the sensible thing saves screen and learning.
- **Interruptible.** Calls, notifications and bus stops are normal. Save constantly and resume at once.

## When to use / scenarios
- Designing for phones or tablets, or porting to them.
- Reviews mention controls, and testers look at their thumbs.
- Text and icons shrink from the desktop interface to fit.
- When NOT to use it: a game whose heart is precise input on many buttons may be better with a controller requirement, or left on its platform.

## How it works / example
**Porting worksheet.** List each action with how often it is used, then decide.

| Action | Use per minute | On touch |
|---|---|---|
| Move | Constant | Floating stick, left half of the screen |
| Look | Constant | Drag anywhere on the right |
| Attack | 30 | Large button under the right thumb |
| Interact | 4 | Context button, shown only when possible |
| Swap weapon | 3 | Swipe on the attack button |
| Map | 0.5 | Small, top corner |
| Crouch | 0.2 | Automatic near cover |

If more than four or five things must be on screen at once, remove or automate before you shrink. The developers of the *Descenders* and *Human: Fall Flat*
ports both describe reworking controls around touch instead of overlaying a gamepad.

**Session shape.** Aim for something worthwhile in a couple of minutes and a clean stopping point, then allow longer play to anyone who wants it.
Resume to the same second after an interruption, with a short countdown for action games.

**Test on real devices**: the smallest phone you support, one with a notch, one that is old and warm. Try it one-handed, with sound off, in sunlight, and
for left-handed players.

**Checklist**: controls can be moved and resized; text is readable at arm's length; nothing important sits under the system gesture area; physical controllers work and hide the touch interface.

## Trade-offs
- **Portrait vs landscape**: portrait suits one hand and short play; landscape gives space and needs both.
- **Auto-play and assists**: they make a deep game possible on the move and can remove the game. Let players choose when.
- **Gestures vs buttons**: gestures free the screen and must be taught and remembered.
- **Cross-play**: more players per match, and different abilities per input. See [[matchmaking-and-ranking]].

## Gotchas
- A fixed stick in the corner that thumbs slide away from.
- Swipes near the edge that trigger the system's own gesture.
- Heat and battery: a beautiful game that dims the screen after twenty minutes.
- Buying buttons beside action buttons. Accidental purchases bring refunds, and in games for children regulators too.
- Assuming a connection. Tunnels exist.

## Related
- [[camera-and-controls]] - input principles on every platform.
- [[hud-and-menu-ux]] - hierarchy in small spaces.
- [[retention-and-session-design]] - short sessions and returning.
- [[monetization-design]] - store rules and mobile business models.
- [[accessibility-design]] - size, reach and one-handed play.

## References
- Epic, designing for mobile in Fortnite: https://dev.epicgames.com/documentation/fortnite/designing-for-mobile-in-fortnite
- Apple Human Interface Guidelines, game controls: https://developer.apple.com/design/human-interface-guidelines/game-controls.md
- "Creating the touch controls for Descenders on mobile" (Game Developer): https://www.gamedeveloper.com/game-platforms/deep-dive-creating-the-touch-controls-for-descenders-on-mobile
- "Designing touch controls for Human: Fall Flat" (Game Developer): https://gamedeveloper.com/design/designing-touch-controls-for-human-fall-flat
- "How to design for thumbs in the era of huge screens" (Game Developer): https://gamedeveloper.com/design/how-to-design-for-thumbs-in-the-era-of-huge-screens
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
