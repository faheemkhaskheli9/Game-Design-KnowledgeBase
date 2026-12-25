---
title: Player research methods
category: process
tags: [user-research, interviews, survey, usability, think-aloud, biometrics, diary-study, observation]
use_cases:
  - "which research method answers my question?"
  - "how do I ask players questions without leading them?"
  - "what can I learn from five testers?"
status: draft
last_verified: 2026-12-25
sources:
  - https://gur.ucsc.edu/testing-methods
  - https://gamesuserresearch.com/games-user-research-methods/
  - https://kksgandhi.github.io/personal_site/Biometrics_In_Games_User_Research-Pejman.html
  - https://gamedeveloper.com/business/finding-out-what-they-think-a-rough-primer-to-user-research-part-2
---

# Player research methods

## Summary
Research methods answer different questions: some show what players do, others why, how many, or how it feels over weeks. Choosing by habit wastes sessions. This topic matches questions to methods, with practical rules for interviews, surveys and observation. For running a first
playtest, start at [[playtesting-and-metrics]].

## Key concepts
- **Question first, method second.** Write down what you will decide with the answer. If nothing would change, skip the study.
- **Behaviour vs opinion.** What people do is stronger evidence than what they predict they would do.
- **Few and deep, or many and shallow.** Five observed people reveal problems. They cannot tell you how common those are.
- **Think-aloud has a price.** Talking while playing shows reasoning and disturbs flow, timing and difficulty. Reviewing a video together afterwards avoids that.
- **Combine.** Numbers show where, observation shows how, interviews suggest why.

## When to use / scenarios
- The team disagrees about what players think.
- Telemetry shows a cliff and no reason.
- You are about to send a survey with thirty questions.
- When NOT to use it: to have players design the game or settle its vision. They are experts on their experience, not on your solution.

## How it works / example
**Method chooser**

| Question | Method | People | Watch out for |
|---|---|---|---|
| Can they work it out? | Observed session | 5-8 per audience | Helping them |
| What were they thinking? | Think-aloud, or video review after play | 5-8 | Changing how they play |
| Is it fun, and where not? | Play, then rate each section | 15-30 | Politeness |
| How many feel this? | Survey | Hundreds | Who answers |
| Where do they stop? | Telemetry | All | Missing reasons |
| Does it last? | Diary over two weeks | 10-15 | Drop-outs |
| Can experts foresee trouble? | Review against guidelines | 2-3 reviewers | Taste as fact |
| Which moments excite? | Biometrics with video | 10 or more | Cost, unclear meaning |

The group sizes are working rules, not laws. Body signals show arousal but not whether it was joy or anger, so they need a second source.

**Interview questions that work**
- "Tell me about the last ten minutes."
- "What were you trying to do there?"
- "What did you expect?"
- "Was there a moment when you wanted to stop?"

Avoid "Did you like...?", "Would you buy...?" and any question with the answer inside. Then be quiet: the best remark often follows the pause.

**Survey rules**: under ten questions, one idea each, balanced scales with the same direction, behaviour before opinion, one open field, and a trial with three people.

**From notes to decisions**
1. Write observations separately from interpretations: "opened the map four times", not "was lost".
2. Group them and count people, not remarks.
3. Rate each: how bad, how many, how sure.
4. Report the top five with a clip each. A twenty-second video persuades better than ten pages.

## Trade-offs
- **Own team vs outside researcher**: closeness gives speed and bias. At least let someone other than the level's designer moderate.
- **Lab vs home**: control against reality.
- **Friends vs strangers**: friends are quick and kind; strangers are right for you.
- **Speed vs rigour**: a rough test today usually beats a perfect one after the decision.

## Gotchas
- Testing the game's fans about its first hour.
- Explaining the controls because the silence is painful.
- Treating a feature request as the finding. Ask which problem it solves.
- Recording without consent, or keeping recordings forever. Minors need a parent's consent.
- Doing research and never closing the loop with what changed.

## Related
- [[playtesting-and-metrics]] - organising tests and basic metrics.
- [[ab-testing-and-experiments]] - proving that a change works.
- [[player-motivation-and-player-types]] - models to compare findings with.
- [[onboarding-and-tutorials]] - the part that needs observation most.
- [[prototyping-and-finding-the-fun]] - what to test first.

## References
- UC Santa Cruz games user research, testing methods: https://gur.ucsc.edu/testing-methods
- Games user research methods: https://gamesuserresearch.com/games-user-research-methods/
- Biometrics in games user research: https://kksgandhi.github.io/personal_site/Biometrics_In_Games_User_Research-Pejman.html
- "Finding out what they think: a rough primer to user research, part 2" (Game Developer): https://gamedeveloper.com/business/finding-out-what-they-think-a-rough-primer-to-user-research-part-2
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
