---
title: Localization
category: process
tags: [localization, translation, internationalization, i18n, languages, fonts, plurals, lqa, steam]
use_cases:
  - "translate my game into other languages"
  - "which languages should I support first?"
  - "translated text does not fit in buttons and menus"
  - "prepare the game for translation before it is finished"
status: draft
last_verified: 2026-12-25
review_days: 90
sources:
  - https://partner.steamgames.com/doc/store/localization
  - https://igda.org/resources-archive/best-practices-for-game-localization/
  - https://partner.steamgames.com/doc/store/localization/languages
  - https://www.w3.org/International/articles/article-text-size/index.en
  - https://cldr.unicode.org/index/cldr-spec/plural-rules
  - https://www.gamedeveloper.com/programming/the-indie-developer-s-guide-to-a-kickass-game-localization-part-i-how-to-prepare-your-game-for-localization
  - https://gamedeveloper.com/business/localizing-a-unity-indie-game-the-hidden-costs
  - https://www.gamedeveloper.com/audio/game-translation-fails-common-causes-and-how-to-avoid-them
---

# Localization

## Summary
Localization makes a game feel made for players of another language, not only translated for them. Most of the cost comes
from code and menus that assumed one language. Prepare the game early, choose languages from evidence, give translators
context, and test the result inside the game.

## Key concepts
- **Internationalization (i18n)**: building the game so that any language can be added without code changes. Do this from the start.
- **Localization (l10n)**: the translation and adaptation for one language, including art, audio, dates and jokes.
- **String table**: every visible text in one file, found by a key such as `shop.buy_button`. No text in code or in images.
- **Text expansion**: translations are often longer than English, and short texts grow the most.
- **Plural rules**: English has two forms (1 coin, 2 coins). Russian and Polish have more. The Unicode CLDR list names six possible categories: zero, one, two, few, many, other.
- **LQA** (linguistic quality assurance): a native speaker plays the build and checks the text where it appears.
- **Pseudo-localization**: a fake language, longer and with accents, used to find layout and font bugs before paying a translator.

## When to use / scenarios
- Any game with text that may be sold outside one country, even if the first release has one language.
- The store page gets visits from a country whose language the game lacks.
- Before the menus are final, because that is when fixing them is cheap.
- Wait with the translation itself while the story text still changes every week. Prepare the code, not the words.

## How it works / example
**Choose languages from evidence.** Steam's documentation advises against translating into every language. It suggests
looking at store page traffic, sales, regional wishlists, community feedback and the language figures in the Hardware
Survey. Languages can be added later in an update. Do not mix up language and country: Spanish players live in many places.

**Go in steps**
1. Move all text into a string table with keys.
2. Translate the store page. It is a separate job from the game, and it shows which languages bring interest.
3. Translate the interface and subtitles for the best few languages.
4. Add voices only where players expect them and the budget allows it.

On Steam, support is declared per language for interface, full audio and subtitles. Declare only what is really there.

**Plan room for growth.** The W3C quotes these average sizes, compared with an English source text:

| English length | Average size after translation |
|---|---|
| Up to 10 characters | 200 to 300% |
| 11 to 20 characters | 180 to 200% |
| Over 70 characters | 130% |

So the button "Play" is at more risk than a paragraph of lore. Let boxes grow, wrap or scroll, and do not shrink the
font until nobody can read it.

**Never build a sentence from pieces.** `"You found " + n + " " + item` fixes the English word order and plural. Store
one whole sentence per plural form, with named gaps.

```python
def plural(lang, n):
    """CLDR categories for whole numbers in three languages."""
    if lang == "en":
        return "one" if n == 1 else "other"
    few = n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14)
    if lang == "ru":
        one = n % 10 == 1 and n % 100 != 11
    elif lang == "pl":
        one = n == 1
    else:
        raise ValueError(lang)
    return "one" if one else "few" if few else "many"

COINS = {
    "en": {"one": "{n} coin", "other": "{n} coins"},
    "pl": {"one": "{n} moneta", "few": "{n} monety", "many": "{n} monet"},
    "ru": {"one": "{n} монета", "few": "{n} монеты", "many": "{n} монет"},
}
for n in (1, 2, 5, 21, 22):
    print(" | ".join(COINS[l][plural(l, n)].format(n=n) for l in COINS))

def pseudo(text):
    """Fake translation: accents, brackets, and padding by source length."""
    grow = 2.5 if len(text) <= 10 else 1.9 if len(text) <= 20 else 1.5
    body = text.translate(str.maketrans("aeiouAEIOU", "áéíóúÁÉÍÓÚ"))
    return "[" + body + "~" * (round(len(text) * grow) - len(text)) + "]"

LIMITS = {"Play": 12, "Settings": 14, "Continue game": 28}
for text, limit in LIMITS.items():
    fake = pseudo(text)
    print(fake, "ok" if len(fake) <= limit else f"too long for {limit}")
```

Output: 21 is "21 coins" in English, "21 monet" in Polish and "21 монета" in Russian, so one shared rule cannot work.
"Settings" fails its 14-character box before any translator is hired. Real projects should use a library with the full
CLDR rules instead of this short function.

**Give translators context.** For each string: who speaks, to whom, where it appears, the maximum length, what the gaps
hold, and a picture. "Open" may be an action or a state, and many languages need two different words. Send a glossary
of names and game terms first.

**Review the culture as well as the words.** List symbols, gestures, maps, flags, religious references, real history,
names and body depictions. Ask people from those cultures early, and pay them. Decide what is essential to the work and
what is an accident.

## Trade-offs
- More languages reach more players, but every later patch must be translated and tested in all of them.
- Machine translation is quick and cheap for a rough draft. It misses tone, jokes and context, so a native speaker must check it before release.
- Fan translation brings care and knowledge, but it needs credit, a clear agreement and someone to check quality.
- Full audio adds the most warmth and the most cost. It also makes late story changes expensive.
- Leaving room for long text makes the English layout look emptier.

## Gotchas
- The font lacks the letters. Test Cyrillic, Polish, Turkish, Chinese, Japanese and Korean before choosing it.
- Text drawn into textures cannot be translated without new art.
- Chinese and Japanese do not put spaces between words, so simple line wrapping fails. Arabic and Hebrew run right to left.
- Only the store page was translated, so buyers expect a language that the game does not have.
- A new patch adds English text, and other languages silently show key names. Fail the build on missing keys, or fall back to English.
- Dates, decimal marks and sorting also change by language.
- Players should be able to change language in the game, from a menu they can find without reading it. Write each name in its own language.

## Related
- [[launch-and-store-page]] - the store page is the first thing to translate.
- [[hud-and-menu-ux]] - flexible layouts and readable text sizes.
- [[accessibility-design]] - subtitles and font size serve both goals.
- [[scope-and-production-planning]] - each language is a cost that repeats with every patch.
- [[narrative-and-player-agency]] - branching text multiplies the words to translate.
- [[pricing-and-regional-prices]] - prices for the same regions.

## References
- Steamworks documentation, "Localization" and "Supported languages" (platform facts change; check them before release).
- IGDA, "Best Practices for Game Localization".
- W3C, "Text size in translation", for the growth table, which quotes IBM guideline figures.
- Unicode CLDR, "Plural rules".
- Game Developer articles on preparing an indie game, hidden costs in Unity, and common translation failures.
- These pages were checked through search extracts, not read in full.
