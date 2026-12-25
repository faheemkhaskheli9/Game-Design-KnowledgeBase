# Instructions for AI agents

This repo is a reference knowledge base on game design and gameplay: what
makes games fun, core loops, difficulty and flow, player motivation,
mechanics and balance, enemy behaviour, puzzles, procedural generation,
progression and rewards, economies, monetization rules, game feel, camera and
controls, audio, accessibility, onboarding, level design, narrative, retention,
playtesting, prototyping, design specs, generative AI, quests, crafting and
inventory, saving and checkpoints, scope planning, store launch, localization, live
service, open worlds, systemic design and stealth.

## Consulting it

0. Fastest route: `python search.py "<the problem in plain words>"` prints the best
   matching files (`--json` for structured output, stdlib only). `index.json`
   holds the same data for your own tooling: path, tags, use cases, summary,
   related ids.
1. Or read `INDEX.md` (one section per category). Match your task against the
   **Tags** and **Use when** columns. `llms.txt` is a shorter one-line-per-topic
   list; `glossary.md` maps terms to the topic that explains each.
2. For "my game is boring / too hard / players quit / what should I add" start
   at `scenarios/scenario-chooser.md`, which maps symptoms to topics. To review
   a design or feature, use `scenarios/design-review-checklist.md`. If you know the
   genre, `scenarios/genre-guide.md` lists what to get right first and what to read.
   For a real precedent, use `scenarios/lessons-from-released-games.md`.
3. Read the **full** matched file(s), not just the index row. Follow `[[links]]`
   in the `## Related` section when they apply.
4. Adapt the guidance to the game's genre, audience and platform; principles
   from one genre do not transfer blindly (a roguelike wants run variance a
   competitive shooter must avoid).
5. Check `last_verified`. Principles age slowly, but laws, age ratings, store
   policies and prices do not: for topics with `review_days` (such as
   `progression/monetization-design.md`), confirm the current rule at the source
   before relying on it, and say so if you could not.
6. Snippets are self-contained and run on plain Python 3; their numbers are
   illustrative, so tune them to the game.
7. Mention which file(s) informed your work.

Quick search without reading the index: `grep -ril "<keyword>" --include=*.md .`

## Which knowledge base answers what

The other two are separate repositories on the owner's machine. If the path does
not exist where you are running, skip it and say the topic is out of scope here.

| Question | Go to |
|---|---|
| Fun, loops, balance, progression, rewards, game feel, onboarding, levels, narrative, playtesting | this base |
| Server architecture, netcode infra, databases, APIs, scaling | `E:\Projects\Software-Engineering-KnowledgeBase` |
| AI models for NPCs, procedural content with LLMs, ML | `E:\Projects\AI Knowledge Base` |

## Adding or editing a topic

1. Copy `_template.md` into the right category folder. One topic per file,
   kebab-case filename.
2. Fill in every section. Prefer worked examples from real games; code (Python)
   only where math helps (curves, drop tables, balance).
3. Cite sources (books, GDC talks, papers, designer articles). Set
   `last_verified` to today, and change it later only when you re-checked the facts.
   Add `review_days: 90` if the content is law, policy or fast-moving tech. Do not
   invent statistics; leave them out instead.
4. Link a new topic from at least one existing topic's `## Related` and, if it
   answers a symptom, from `scenarios/scenario-chooser.md`.
5. Run `python build_index.py` (stdlib only) and commit `INDEX.md`, `llms.txt` and
   `index.json`; run `python check_snippets.py` if you touched code. CI runs both.
   It fails on invalid frontmatter (`category` must match the folder, `status`
   one of draft/stable/needs-review, `last_verified` YYYY-MM-DD, non-empty
   `sources`/`use_cases`), missing or thin template sections, and broken
   `[[links]]` or relative Markdown links; it warns on orphans and on topics
   not re-verified within 365 days (or their own `review_days`).
6. New terms go in `glossary.md` as `- **Term** - definition. [[topic]]`.
7. LF line endings, UTF-8.
