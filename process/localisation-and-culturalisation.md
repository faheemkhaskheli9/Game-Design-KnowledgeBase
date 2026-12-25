---
title: Localisation and culturalisation
category: process
tags: [localisation, translation, culturalisation, languages, text, fonts, igda, international]
use_cases:
  - "when should I prepare my game for translation?"
  - "which languages should I support?"
  - "could my game offend players in another country?"
status: draft
last_verified: 2026-12-25
sources:
  - https://igda.org/resources-archive/best-practices-for-game-localization/
  - https://www.academia.edu/28116808/Best_Practices_for_Game_Localization
  - https://gamedeveloper.com/business/10-tips-localization
  - https://gamedeveloper.com/production/9-game-localization-best-practices
---

# Localisation and culturalisation

## Summary
Localisation makes a game work in another language; culturalisation makes it make sense, and avoids harm, in another place. Both are cheap when prepared early and painful when added at the end. This topic covers technical
preparation, giving translators context, choosing languages and reviewing content for culture.

## Key concepts
- **Prepare early, translate late.** Separate text from code from the first week. Translate when the text is stable.
- **Text grows and shrinks.** Many languages need more room than English. Interfaces must stretch.
- **Context decides quality.** "Open" can be a verb, an adjective or a shop sign. Translators cannot guess.
- **Culturalisation.** Kate Edwards' chapter in the IGDA guide asks teams to look at history, religion, ethnicity and geopolitics as frequent causes of trouble.
- **Language testing is a job of its own.** Good translation can still be cut off, misplaced or wrong in the scene.

## When to use / scenarios
- Planning a release on any worldwide store.
- Your wishlists or players come from countries whose language you do not support.
- The setting borrows from a real culture, faith or conflict.
- When NOT to use it: do not translate a long text-heavy game into ten languages on hope. Begin with the store page and see who comes.

## How it works / example
**Technical checklist**
1. Every visible text has an ID in one table: no strings in code or pictures.
2. UTF-8 everywhere, and fonts with the needed characters.
3. Whole sentences with named placeholders: `{player} found {count} keys`. Order must be free.
4. Plural rules per language. "One" and "many" are not enough for all.
5. Dates, numbers and sorting follow the locale.
6. Right-to-left layout, if you may support Arabic or Hebrew.
7. A **pseudo-language** that you can switch on every day:

```python
import re
SWAP = str.maketrans("aeiouAEIOU", "áéíöüÁÉÍÖÜ")

def pseudo(text, grow=0.35):
    """Accent and lengthen text, but keep {placeholders} intact."""
    parts = re.split(r"(\{\w+\})", text)
    body = "".join(p if p.startswith("{") else p.translate(SWAP) for p in parts)
    return f"[{body}{'~' * round(len(text) * grow)}]"

line = pseudo("{player} opened the old gate")
print(line, line.format(player="Mira"))
assert "{player}" in line and len(line) > 30
```

Missing brackets on screen mean cut-off text. Plain English on screen means a string that nobody extracted.

**Kit for translators**: a build to play, screenshots, character sheet (age, tone, who speaks formally to whom), glossary of fixed terms, maximum lengths, and a person who answers questions within a day.

**Choosing languages**: compare genre audience per language on your target stores, your own traffic, text volume, and competition. Word count times price is the direct cost; testing and updates come on top, for every patch.

**Culture review**: list symbols, gestures, maps, flags, religious references, real history, names and body depictions. Ask people from those cultures, early, and pay them. Decide what is essential to the work and what is an accident.

## Trade-offs
- **Text only vs full voice**: subtitles reach far at low cost; dubbing helps markets that expect it and freezes the script.
- **Professional vs community translation**: fans bring love and knowledge, and need review, credit and clear terms.
- **Adapt vs preserve**: jokes may need replacing; a setting may need its foreignness.
- **Same content everywhere vs regional versions**: regional versions solve legal problems and multiply maintenance.

## Gotchas
- Humour, puns and riddles that puzzles depend on.
- Machine output shipped unread. It fails exactly where tone matters.
- Selecting language by country, or using flags as language icons.
- Store page in ten languages, game in one.
- Forgetting patch notes, support and community in the new languages.

## Related
- [[dialogue-systems]] - line IDs, context and conditions.
- [[hud-and-menu-ux]] - layouts that stretch.
- [[launch-and-store-page]] - translating the shop window first.
- [[scope-and-production-planning]] - budgeting words and testing.
- [[accessibility-design]] - fonts, subtitles and reading load.

## References
- IGDA, Best practices for game localization: https://igda.org/resources-archive/best-practices-for-game-localization/
- The same guide (Academia.edu): https://www.academia.edu/28116808/Best_Practices_for_Game_Localization
- "10 tips: localization" (Game Developer): https://gamedeveloper.com/business/10-tips-localization
- "9 game localization best practices" (Game Developer): https://gamedeveloper.com/production/9-game-localization-best-practices
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
