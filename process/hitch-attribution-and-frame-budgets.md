---
title: Hitch attribution and frame budgets
category: process
tags: [performance, hitch, stutter, frame-time, frame-budget, telemetry, time-slicing, open-world, godot]
use_cases:
  - "The game stutters now and then while I walk around the world and I do not know what causes it"
  - "Average FPS looks fine but players complain about hitches"
  - "Decide which loading or spawning work to split up first"
  - "Spawning an enemy or loading a chunk freezes the game for a moment"
status: draft
last_verified: 2026-12-25
sources:
  - https://forum.godotengine.org/t/optimizing-add-child/134214
  - https://godotforums.org/d/39810
  - https://docs.godotengine.org/en/stable/tutorials/performance/general_optimization.html
  - https://docs.godotengine.org/en/stable/tutorials/performance/using_multiple_threads.html
---

# Hitch attribution and frame budgets

## Summary
A hitch is one frame that takes far longer than its neighbours. Players feel it
as a stutter even when the average frame rate is high. Hitch attribution means
recording, for every slow frame, which piece of work ran in it, so you fix the
step that actually causes stutter instead of the one that looks expensive. Pair it
with a per-frame budget for queued work (streaming, spawning, building), so no
single frame takes on too much.

## Key concepts
- **Average hides hitches.** Track frame-time spikes (frames over a threshold,
  worst frame, frame-time percentiles), not mean FPS.
- **Step queue with a budget.** Queue the heavy world work (chunk builds, spawns,
  collision) as small named steps. Each frame runs steps until a millisecond
  budget is used up, and the rest waits for the next frame.
- **Label every step.** Time each step and keep the slowest step of each frame. A
  hitch report then reads "18 of 31 hitch frames were the monster add step", not
  just "31 hitch frames".
- **A step is the unit of stutter.** A budget only limits when steps start. One
  step that takes 10 ms still makes a 10 ms frame, so split heavy steps, don't
  shrink the budget.
- **Main-thread-only work.** Adding nodes to the scene tree must happen on the
  main thread. Build the node off-tree (or on a thread), then make the in-tree
  add as cheap as possible and time-slice it.

## When to use / scenarios
- Playtesters report stutter while traversing, but the profiler's averages
  look fine.
- An open or streamed world spawns actors and builds terrain while the player
  moves.
- Before you optimise anything: hitch attribution tells you which step to work on.
- Not needed for a game whose levels load fully behind a loading screen. There,
  measure load time instead.

## How it works / example
Case from a streamed action-RPG built in Godot 4 (measured, one machine):
1. The streamer already ran named steps under a 2 ms budget. Telemetry was added
   to record the slowest step of each frame and every step over budget.
2. A world walk showed 31 hitch frames: 18 from the monster-add step, 4 from
   rig setup, the rest from ground refits, collision and terrain.
3. The add step ran `add_child`, and `_ready` rebuilt the monster's nameplate and
   cached data that an earlier off-tree step had already built. Reusing that
   work, and rebuilding it only when the monster's HP or the game state had
   changed in between, cut the add step from 3.4 ms average (10.0 ms worst) to
   1.0 ms (2.4 ms worst) across 95 monster types.
4. Rig setup was one step (2.6 ms average, 9.5 ms worst). It was split into a
   body step and a motion step (blend tree, IK, modifiers), 0.4 + 0.9 ms average
   and 3.6 ms worst.

A minimal timing wrapper for queued steps (pseudo-GDScript):

```
func _run_steps() -> void:
    var start := Time.get_ticks_usec()
    var worst_ms := 0.0
    var worst_label := ""
    while not _steps.is_empty() and (Time.get_ticks_usec() - start) < BUDGET_MS * 1000.0:
        var step: Array = _steps.pop_front()
        var t := Time.get_ticks_usec()
        (step[1] as Callable).call()
        var ms := (Time.get_ticks_usec() - t) / 1000.0
        if ms > worst_ms:
            worst_ms = ms
            worst_label = step[0]
    frame_worst_label = worst_label
    frame_worst_ms = worst_ms
```

## Trade-offs
- **Finer steps vs. overhead.** More, smaller steps smooth frames but add queue
  overhead and make spawns take more frames to finish. Split only the steps that
  show up in hitch reports.
- **Threads vs. time-slicing.** Threads move work off the frame completely, but
  scene-tree changes still have to come back to the main thread, and shared
  state needs care. Time-slicing is simpler and often enough.
- **Reuse vs. freshness.** Caching work done off-tree saves time in the add step,
  but the cache must be rebuilt when its inputs change between steps (here: HP
  and the active game state). Test both the reuse and the rebuild path.

## Gotchas
- Measuring on a busy machine. Compare before and after on the same machine in
  the same state. Two runs of an unchanged step here differed by up to 1.8x, so
  read single-digit percentage gains as noise.
- Probing with a cold cache. The first spawn of each type pays loading and
  shader costs. Time a warm second round as well.
- Splitting a step whose later half reads local variables from the first half.
  After the split, the second half must fetch them again. A merge that adds code
  to one half can silently break this.
- Lowering the budget instead of splitting the step. A smaller budget does not
  shorten a single heavy step.

## Related
- [[predictive-world-streaming]] - deciding what the step queue should load next.
- [[playtesting-and-metrics]] - adding frame-time spikes to playtest telemetry.
- [[open-world-and-exploration]] - traversal is where streaming hitches show.
- [[engine-choice]] - how much of this the engine already provides.

## References
- Godot forum, "Optimizing add_child": add_child cost stays on the main thread; build
  off-tree and add in small batches. https://forum.godotengine.org/t/optimizing-add-child/134214
- Godot forums thread on spreading node instancing across frames. https://godotforums.org/d/39810
- Godot docs, General optimization tips (measure first, find the bottleneck).
  https://docs.godotengine.org/en/stable/tutorials/performance/general_optimization.html
- Godot docs, Using multiple threads (scene-tree access rules).
  https://docs.godotengine.org/en/stable/tutorials/performance/using_multiple_threads.html
