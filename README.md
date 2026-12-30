# Game Design Knowledge Base

A reference on game design and gameplay for people and AI coding agents: what
makes games fun, core loops, difficulty and flow, player motivation, mechanics
and balance, randomness, combat, enemy behaviour, puzzles, quests, crafting and
inventory, saving and checkpoints, procedural generation,
progression, rewards and loot, economies, monetization and its rules, retention
(without dark patterns), game feel, camera and controls, audio, accessibility,
onboarding, level design, narrative, multiplayer, prototyping, design specs,
generative AI, playtesting, scope planning and launch. Genre guides cover
platformers, melee and fighting games, shooters, bosses, stealth, horror,
roguelikes, metroidvanias, RPG builds, cozy and idle games, deckbuilders, strategy,
tower defence, survival, management, racing,
rhythm, open worlds, immersive sims, VR, mobile, educational and board games.
Around the game itself: co-op, matchmaking, player safety, children's wellbeing,
cheating, esports, modding, live operations, localisation, player research, A/B
tests, QA, community, funding, engine choice and game jams.

- `INDEX.md` - every topic with tags and use cases (generated).
- `python search.py "players quit early"` - find the right topic from a question;
  `--read ID [SECTION]` prints a topic or one section, `--export` writes JSONL.
- `index.json`, `llms.txt` - the same index for tools and AI agents (generated).
- `scenarios/scenario-chooser.md` - start here with a symptom ("players quit early").
- `scenarios/genre-guide.md` - start here with a genre.
- `scenarios/design-review-checklist.md` - review a design or feature.
- `scenarios/lessons-from-released-games.md` - real examples of what worked and failed.
- `glossary.md` - terms, each linked to the topic that explains it.
- `AGENTS.md` - how agents consult and extend the base.

After adding or editing a topic: `python build_index.py`, `python test_search.py`,
and `python check_snippets.py` if it contains code.

## Game design and game development resources

Study game mechanics, gameplay loops, RPG progression, combat design, level design, procedural generation, game economy balancing, multiplayer game design and player research using the topic index and scenario guides. This collection is intended for game developers, indie game designers, students and AI coding agents.

Related: [software engineering and cybersecurity](https://github.com/faheemkhaskheli9/Computer-Science-Knowledge-Base) for game systems and [artificial intelligence and machine learning](https://github.com/faheemkhaskheli9/AI-Knowledge-Base) for AI techniques.

Browse the [public knowledge base directory](https://github.com/faheemkhaskheli9/KnowledgeBase) for other disciplines.
