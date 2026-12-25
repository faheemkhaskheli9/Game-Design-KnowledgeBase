---
title: QA and bug triage
category: process
tags: [qa, testing, bugs, triage, severity, priority, regression, release]
use_cases:
  - "how do I decide which bugs to fix first?"
  - "how do I write a good bug report?"
  - "how should a small team test its game?"
status: draft
last_verified: 2026-12-25
sources:
  - https://subscription.packtpub.com/book/game-development/9781803244402/10/ch10lvl1sec49/severity-versus-priority
  - https://gamedeveloper.com/design/how-to-report-bugs
  - https://ocw.mit.edu/courses/cms-611j-creating-video-games-fall-2014/77735532cada1b978e3545dbe5b57da0_MITCMS_611JF14_BugReportng.pdf
  - https://hacknplan.com/the-bug-triage-process/
  - https://gamedeveloper.com/production/introducing-the-quality-assurance-pipeline
---

# QA and bug triage

## Summary
Quality assurance finds out what state the game is really in, early enough to do something about it. It is different from playtesting, which asks if the game is good. This topic covers bug reports that can be acted on, triage by severity and priority, and a test
plan that a small team can keep up.

## Key concepts
- **Severity is a fact, priority is a decision.** Severity says how badly the bug hurts a player. Priority says when it gets fixed, and belongs to whoever owns the schedule.
- **Reproduction is half the fix.** A bug that anyone can trigger on demand is usually solved quickly.
- **Test from the first playable build.** Old bugs hide under new code and cost more every week.
- **Regression.** Fixes break things. Test the fix, and whatever is next to it.
- **Known and shipped is a valid state.** All games ship with bugs. Know which, and choose them.

## When to use / scenarios
- The bug list grows and nobody trusts its order.
- Each build breaks something that worked.
- A release date, platform check or demo event is coming.
- When NOT to use it: throwaway prototypes need no bug process. Fix only what blocks the question that you are testing.

## How it works / example
**Report template**

```text
Title:     Player falls through bridge when loading a save on it
Build:     0.8.3 (1412), Windows, gamepad
Steps:     1. Walk to the middle of the rope bridge in Marsh
           2. Save, quit to menu, load
Expected:  Player stands on the bridge
Actual:    Player falls into the river and dies
How often: 5 of 5
Evidence:  video, save file, log
```

One bug per report. Search before writing. Describe what happened, not whose fault it is.

**Triage grid**

| | Many players | Few players |
|---|---|---|
| **Critical**: crash, lost save, cannot continue | Stop and fix now | Fix before release |
| **Major**: feature broken, has a workaround | This week | Before release, or list as known |
| **Minor**: looks wrong, still works | When nearby | Perhaps never |
| **Visible in the first ten minutes** | Raise one step | Raise one step |

Hold a short meeting two or three times a week with someone from design, code and testing. Each new bug leaves with an owner and a target, or a reason for closing it. If deciding takes longer than two minutes, somebody must investigate first.

**A plan for a small team**
1. **Every build**: automatic start, load each level, save and load, quit. Ten minutes.
2. **Every week**: full playthrough of one area by somebody who did not make it.
3. **Before milestones**: a matrix of platforms, controllers, languages, screen sizes, slow disk, no network.
4. **Try to break it**: pause in odd places, pull the cable, spam buttons, walk backwards through the story.
5. **After release**: crash reports grouped by cause, and a hotfix path that you have rehearsed.

Watch the trend of open critical bugs and not the total. A rising number near release means that the content is not finished, whatever the schedule says.

## Trade-offs
- **Fix now vs feature now**: fixing as you go is slower to show and faster to ship.
- **Outside testers vs own team**: fresh eyes and hardware, against knowledge and confidentiality.
- **Automated vs manual**: machines repeat; people notice. Automate the boring checks first.
- **Postpone vs patch**: patches are easy to send, and first reviews are permanent.

## Gotchas
- Priority set by whoever is loudest.
- "Cannot reproduce" as a way to close reports. Ask for a video or a save first.
- Testing only on developers' machines, with old saves.
- Large changes in the last week.
- Treating testers as a separate, lower team. They know the game best.

## Related
- [[playtesting-and-metrics]] - whether it is fun, not whether it works.
- [[scope-and-production-planning]] - keeping time for fixing.
- [[launch-and-store-page]] - the release checklist.
- [[emergent-systems-and-immersive-sims]] - systems that need combination tests.
- [[community-and-post-launch-support]] - reports from players.

## References
- Severity versus priority (Packt): https://subscription.packtpub.com/book/game-development/9781803244402/10/ch10lvl1sec49/severity-versus-priority
- "How to report bugs" (Game Developer): https://gamedeveloper.com/design/how-to-report-bugs
- MIT OpenCourseWare CMS.611J, bug reporting: https://ocw.mit.edu/courses/cms-611j-creating-video-games-fall-2014/77735532cada1b978e3545dbe5b57da0_MITCMS_611JF14_BugReportng.pdf
- HacknPlan, the bug triage process: https://hacknplan.com/the-bug-triage-process/
- "Introducing the quality assurance pipeline" (Game Developer): https://gamedeveloper.com/production/introducing-the-quality-assurance-pipeline
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
