---
title: VR comfort and interaction
category: experience
tags: [vr, xr, comfort, locomotion, motion-sickness, vection, teleport, vignette, hands]
use_cases:
  - "players feel sick in my VR game"
  - "teleport or smooth movement in VR?"
  - "how should hands and objects work in VR?"
status: draft
last_verified: 2026-12-25
review_days: 180
sources:
  - https://developers.meta.com/vr/design/locomotion-best-practices/
  - https://developers.meta.com/horizon/resources/locomotion-design-techniques-best-practices/
  - https://developers.meta.com/horizon/resources/locomotion-comfort-usability
---

# VR comfort and interaction

## Summary
In virtual reality the player's body is the camera, so choices that are cosmetic on a screen can make people ill. Comfort comes first, and it
varies widely between people. This topic covers moving, turning, frame rate, hands and comfort settings. Platform guidance changes, so
check the vendor's current pages before you ship.

## Key concepts
- **Vection** is the feeling of moving caused by what the eyes see. When the inner ear disagrees, many people feel unwell.
- **Never move the head for the player.** No camera shake, forced turns or cutscene cameras. The world may move; the viewpoint belongs to the player.
- **Prefer constant speed.** Meta's guidance is to keep acceleration brief and infrequent, because changes in speed cause more discomfort than steady motion.
- **Snap turns, teleports and blinks** remove the visual motion that causes trouble. Smooth turning should be something players choose.
- **Vignettes** darken the edge of the view while moving and reduce what the eye reads as motion.
- **A steady frame rate is a comfort feature**, not a graphics setting.

## When to use / scenarios
- Starting a VR project, or porting a flat game.
- Some testers stop early or take off the headset without saying why.
- Players reach for something and nothing happens.
- When NOT to use it: if the game depends on fast camera cuts, a floating chase camera or long menus, consider whether VR adds anything.

## How it works / example
**Comfort settings by tier**

| Setting | Default for newcomers | Middle | Experienced |
|---|---|---|---|
| Movement | Teleport or fixed place | Smooth, with vignette | Smooth |
| Turning | Snap | Snap, adjustable angle | Smooth |
| Vignette | Strong while moving | Light | Off |
| Posture | Seated or standing | Either | Room scale |

Ask one question at first start, begin at the gentle end, and keep every setting changeable at any time. As a reference for speed, Meta cites about 1.4 metres
per second for walking and 2.8 for running: many flat games move several times faster than that.

**Hands**
- Let anything that looks loose be picked up, or make it look fixed. Broken expectations hurt more here than on a screen.
- Give weight through lag, sound and vibration. The controller itself weighs the same whatever it holds.
- Keep important objects between waist and eye height, at arm's length, for people of different heights and for seated players.
- Snap generously: hands in the air are less exact than a mouse.

**Reading and interface**: place text at a comfortable distance in the world, not fixed to the face. Attach common tools to the body, for example at the wrist or belt.

**Testing protocol**
1. Recruit people with no VR experience; the team has adapted and no longer notices.
2. Ask before, during and after about comfort on a simple scale, and let anyone stop freely.
3. Note which moment preceded each drop. Elevators, stairs and sideways movement are frequent suspects.
4. Test again after each change to movement, however small.

## Trade-offs
- **Comfort vs presence**: teleporting is comfortable and breaks the sense of travel. Movement by the player's own arms or steps can offer both, at the cost of effort.
- **Physical interaction vs speed**: loading a weapon by hand is a pleasure for ten minutes and work after two hours.
- **Session length**: effort, heat and weight shorten sessions. Design chapters that end early and well.
- **Room scale vs reach**: more space gives more immersion and fewer customers.

## Gotchas
- Loading screens that freeze the view while the head keeps moving.
- Assuming that no complaints means comfort. People blame themselves and simply stop playing.
- Adding comfort options in the last month, when levels already need fast movement.
- Requiring both hands, standing or crouching without alternatives ([[accessibility-design]]).
- Enemies appearing right behind the player: turning fast is tiring, and walls are real.

## Related
- [[camera-and-controls]] - the rules that VR overturns.
- [[accessibility-design]] - posture, reach and alternatives.
- [[game-feel-and-juice]] - feedback without moving the camera.
- [[mobile-and-touch-design]] - another platform defined by the body.
- [[playtesting-and-metrics]] - setting up sessions.

## References
- Meta, locomotion best practices: https://developers.meta.com/vr/design/locomotion-best-practices/
- Meta, locomotion design techniques: https://developers.meta.com/horizon/resources/locomotion-design-techniques-best-practices/
- Meta, locomotion comfort and usability: https://developers.meta.com/horizon/resources/locomotion-comfort-usability
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
