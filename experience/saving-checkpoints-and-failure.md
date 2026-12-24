---
title: Saving, checkpoints and failure
category: experience
tags: [save-system, checkpoint, autosave, death, respawn, failure, quicksave, corruption, permadeath]
use_cases:
  - "where should I put checkpoints?"
  - "should players be able to save anywhere?"
  - "players quit after dying; what should death cost?"
  - "save files get corrupted or break after an update"
status: draft
last_verified: 2026-12-24
sources:
  - https://www.sirlin.net/articles/save-game-systems
  - https://www.gamedeveloper.com/design/save-system-design-pt-3
  - https://www.gamedeveloper.com/design/game-design-deep-dive-the-save-system-of-i-alien-isolation-i-
  - https://gameaccessibilityguidelines.com/provide-a-manual-save-feature/
  - https://docs.python.org/3/library/os.html
---

# Saving, checkpoints and failure

## Summary
Saving answers two separate questions: can the player stop now, and how much is at stake when they fail? Problems start when
one feature is made to answer both. This topic covers separating them, placing checkpoints, choosing what death costs, and
writing save files that survive crashes and updates.

## Key concepts
- **Stopping is a right, retrying is a design choice.** David Sirlin argues that players should be able to stop at any time without losing meaningful progress, and that this need not make the game easier.
- **Suspend save**: written on quit and used once on return. It allows stopping anywhere without allowing endless retries.
- **Checkpoint**: a point the game picks to return to. It sets how much is repeated after failure.
- **Retry cost** = time to return to the challenge + what was lost + how much solved play must be repeated.
- **Loss that teaches vs loss that wastes**: repeating the hard part is practice; repeating the walk, the cutscene and the menu is tax.
- **Save scumming**: reloading to change luck. It is a sign that a random result matters too much or cannot be recovered from.

## When to use / scenarios
- Testers quit after a death, not during the challenge.
- "I had to leave and lost half an hour."
- Tension is missing because any mistake can be undone.
- An update made old saves unreadable.
- For short rounds, a pause and a suspend save are enough; do not build a save menu.

## How it works / example
**Pick a model**

| Model | Fits | Watch for |
|---|---|---|
| Save anywhere, many slots | Long RPGs, simulations, immersive sims | Players forget to save, or save in a hopeless spot; add autosaves |
| Automatic checkpoints | Action, platformers, story games | Spacing; saving just before certain death |
| Fixed save points | Survival horror, where reaching one is relief | Real life interrupts; add a suspend save |
| Single run, suspend save only | Roguelikes | Crashes must not delete a run |
| Always saved | Life sims, online games | No way back from a mistake; confirm destructive actions |

**Placing checkpoints**
1. Put one right before each hard challenge and right after it.
2. Put one after anything unskippable: cutscenes, dialogue, long walks, shopping.
3. Restore enough health and ammunition to make the next attempt possible.
4. Never save while the player is falling, on fire or surrounded. Save at a safe moment and keep the previous one.
5. Time the retry in playtests. If the return takes longer than the attempt, move the checkpoint.

**Choosing the cost of death**: start with only lost time. Add a loss of currency, items or the run only if the game is about
risk, the player can see the risk in advance, and there is a way to recover, as when *Dark Souls* lets you reclaim lost souls.
Watch for spirals where each loss makes the next more likely ([[feedback-loops-and-snowballing]]).

**A save file that survives**: write to a temporary file, flush it, then swap it in, keep the previous copy, store a version
and a checksum.

```python
import hashlib, json, os, tempfile

VERSION = 2

def migrate(data):
    if data["version"] == 1:                       # v1 had one "gold" field
        data = {"version": 2, "wallet": {"gold": data["gold"]}, "level": data["level"]}
    return data

def save(path, data):
    body = json.dumps({**data, "version": VERSION}, sort_keys=True)
    text = json.dumps({"sum": hashlib.sha256(body.encode()).hexdigest(), "body": body})
    with open(path + ".tmp", "w", encoding="utf-8") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())                       # really on disk before the swap
    if os.path.exists(path):
        os.replace(path, path + ".bak")
    os.replace(path + ".tmp", path)                # whole new file or nothing

def load(path):
    for p in (path, path + ".bak"):                # fall back to the previous save
        try:
            with open(p, encoding="utf-8") as f:
                box = json.load(f)
            if hashlib.sha256(box["body"].encode()).hexdigest() == box["sum"]:
                return migrate(json.loads(box["body"])), p.endswith(".bak")
        except (OSError, ValueError, KeyError, TypeError):
            pass
    return None, False

with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "slot1.json")
    save(p, {"wallet": {"gold": 10}, "level": 3})
    save(p, {"wallet": {"gold": 25}, "level": 4})
    print(load(p))
    with open(p, "w") as f:
        f.write('{"sum": "x", "bo')                # simulated crash or damaged disk
    print(load(p))                                 # the older save, flagged as a backup
print(migrate({"version": 1, "gold": 7, "level": 2}))
```

The checksum finds damage; it does not stop cheating. Keep old save files from every released version as test data, and tell
the player when a backup was loaded.

**Store meaning, not memory**: save "door 12 is open", not the engine's object list. It loads across updates and lets the
design decide what comes back.

## Trade-offs
- **Freedom vs tension**: free saving suits experiments and long games; limits create fear and commitment. *Alien: Isolation* uses manual save stations as part of its horror.
- **Frequent vs sparse checkpoints**: frequent keeps momentum and lowers stakes; sparse makes survival matter and multiplies frustration.
- **Autosave vs manual**: accessibility guidelines suggest offering both. Autosave helps people who forget; manual saves give control.
- **Permadeath vs persistence**: permanent loss gives weight to choices, but needs short runs, variety, or something kept between runs ([[progression-systems]]).

## Gotchas
- One autosave slot. Keep several, or one bad save ends the game.
- No sign that saving happened. Show a small icon and the time of the last save.
- Unskippable scenes between the checkpoint and the boss.
- Overwriting or deleting a slot without asking.
- Cloud saves that quietly replace newer progress. Show both dates and let the player pick.
- Demo progress that does not carry over, without a warning.
- Punishing the weakest players most: losing resources on death makes the next attempt harder.

## Related
- [[flow-and-difficulty-curves]] - retry cost is part of difficulty.
- [[level-design-and-pacing]] - checkpoints as rhythm.
- [[randomness-and-luck]] - reloading and seeds.
- [[accessibility-design]] - stopping, memory and undoing mistakes.
- [[combat-and-encounter-design]] - boss run-backs.
- [[quests-and-objectives]] - quest state that must survive a reload.

## References
- David Sirlin, "Save Game Systems": https://www.sirlin.net/articles/save-game-systems
- Richard Terrell, "Save System Design", parts 2 and 3 (Game Developer).
- Game Developer, "Game Design Deep Dive: The save system of Alien: Isolation".
- Game Accessibility Guidelines, "Provide a manual save feature"; Xbox Accessibility Guideline 115, Error messages and destructive actions.
- Python documentation, `os.replace` and `os.fsync`.
