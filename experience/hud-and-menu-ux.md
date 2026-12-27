---
title: HUD and menu UX
category: experience
tags: [hud, ui, ux, menus, minimap, readability, accessibility, contrast]
use_cases:
  - "review the HUD and menus and find what to fix"
  - "the screen is cluttered or players miss important information"
  - "text is hard to read or cut off in menus"
  - "minimap markers do not tell players what is dangerous"
status: draft
last_verified: 2026-12-27
sources:
  - https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102
  - https://devdocs.xbox.com/gaming/accessibility/xbox-accessibility-guidelines/101
  - https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/113
  - https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/115
  - https://www.strayspark.studio/blog/game-ui-ux-design-principles
  - https://bootcamp.uxdesign.cc/7-obvious-beginner-mistakes-with-your-games-hud-from-a-ui-ux-art-director-d852e255184a
---

# HUD and menu UX

## Summary
The HUD answers "what do I need to know right now?" and menus answer "what can I do about it?". Most HUD problems are not missing information but wrong priority: too much shown at once, one colour meaning two things, or text that cannot be read at the player's distance and scale. This topic gives a way to review both from real screenshots.

## Key concepts
- **Show by context.** An element earns a permanent place only if it changes a decision every few seconds. The rest appears when it becomes relevant and fades after.
- **One layer owns the screen.** While a wheel or menu asks for a choice, the HUD under it is noise and should hide.
- **One colour, one meaning.** If red means "will attack you", nothing harmless may be red. Back the colour with shape or size for colour-blind players.
- **Contrast is measurable.** Xbox guideline 102 asks for 4.5:1 for normal text and 3:1 for large text. Measure against what is really behind the text, not against the panel colour in the style guide.
- **Text has a floor.** Xbox guideline 101 gives a minimum body text height of 26 px on console and 18 px on PC at 1080p (52 and 36 px at 4K). Let players scale up from there.
- **Every state is visible.** Focused, selected, disabled and primary must be told apart without a mouse, or gamepad players get lost.

## When to use / scenarios
- Players say "I did not see it" about something that was on screen.
- Playtesters flee from harmless creatures or walk into dangerous ones.
- Before a release: review every screen at the smallest supported resolution with the largest UI scale and the longest language.
- Not the right topic when players see the information but do not know what to do with it; read [[onboarding-and-tutorials]].

## How it works / example
Review from screenshots, not from code. For each screen:

| Check | Typical defect | Fix |
|---|---|---|
| Blur the picture: what stands out? | Three things compete | Leave one hero element or primary action |
| Read the smallest text | Sizes set by hand, below the project's own minimum | One shared minimum size constant |
| Follow focus with a pad | Focus ring cut off by the edge of a scroll area | Padding inside every scroll area, set once in the theme |
| Open each overlay | HUD prompts show through a radial menu | Hide the HUD while the overlay is open |
| Name each marker | Deer and wolves are both red dots | Harmless animals small and pale, enemies red |
| Compare the two maps | Minimap shows enemies the full map hides in fog | Same visibility rule for both |
| Look for "..." | A requirement is cut, so the player cannot act on it | Wrap requirements; trim only what can be read in full elsewhere |

Fix shared causes in the theme or widget rather than screen by screen, then take the same screenshots again.

When the menus "look like an app", these changes to the shared material did the most in one large RPG (2026-12):

| App-like | Game-like |
|---|---|
| Page in a bordered dialog box | Page straight on a dark, blurred view of the world; keep a solid box in high-contrast mode |
| Grey filled buttons, white main button | Dark glass buttons, one metal main button |
| Outlined rectangle on the selected entry | A lit band that fades out, with an edge mark |
| Hard-edged tint behind HUD text | Tint whose edges fade into the scene |
| Large blank area under a short bag | Empty slots down to the foot of the list |
| Status lines boxed like text fields | Plain text; boxes only for things the player can use |

## Trade-offs
- **Minimal vs informative.** Exploration games gain from an empty screen; competitive and survival games need state at a glance. Offer toggles and opacity rather than guessing for everyone.
- **Wrap vs trim.** Wrapping keeps meaning but moves the layout; trimming keeps the layout but hides meaning. Wrap costs, requirements and warnings; trim titles in lists that have a detail pane.
- **Themed vs plain.** Ornament sets the mood at the edges of a frame and costs readability under text.

## Gotchas
- Automated overlap and clipping checks miss meaning: a red dot on a deer passes every layout test.
- A layout that fits in English can fail in German or at 150% UI scale.
- A HUD element that hides itself also hides that its key exists. Teach it once before hiding it.
- Hiding a danger marker for tidiness is worse than clutter; when unsure whether a foe should show, show it.

- A confirm button that appears under the button just pressed turns a double-click into a yes. Ignore the second press for about 400 ms, or put the confirmation elsewhere. Xbox guideline 115 asks for a review step before permanent actions, such as dismissing a companion, and says not to require a button hold for it.
- Rebuilding a menu on every data update throws keyboard and gamepad focus back to the first control. Update the widgets in place, or put focus back on the control in the same spot. Do not restore it when the new page has a different, destructive button there.
- Filtering a list while an item is selected can leave its action buttons working on something the player no longer sees. Clear the selection with the filter.

## Related
- [[game-feel-and-juice]] - feedback that lives in the world lets the HUD show less.
- [[onboarding-and-tutorials]] - teaching what the HUD means, one element at a time.
- [[accessibility-design]] - the wider set of options the HUD is one part of.
- [[crafting-and-inventory]] - the menus players open most.
- [[playtesting-and-metrics]] - watching players finds what they never look at.
- [[level-design-and-pacing]] - good landmarks reduce the need for markers.
- [[localization]] - layouts that survive longer translated text.

## References
- Microsoft, Xbox Accessibility Guidelines 101 (text display), 102 (contrast), 113 (focus handling) and 115 (destructive actions).
- StraySpark, "Game UI/UX design principles".
- UX Design Bootcamp, "7 obvious beginner mistakes with your game's HUD, from a UI/UX art director".
