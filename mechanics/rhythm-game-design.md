---
title: Rhythm game design
category: mechanics
tags: [rhythm, music, timing, latency, calibration, judgement-windows, beat, audio-sync]
use_cases:
  - "players say the beat is off"
  - "how wide should timing windows be?"
  - "how do I sync gameplay to music?"
status: draft
last_verified: 2026-12-25
sources:
  - https://ddrkirby.com/rhythm-quest/devlog/10.html
  - https://dev.to/skywalker_2de7de5f97df567/building-fair-rhythm-game-judgement-windows-in-javascript-1og9
  - https://wireframe.raspberrypi.com/articles/latency-what-it-is-and-how-to-minimise-it
---

# Rhythm game design

## Summary
A rhythm game judges the player against music, so timing has to be trusted completely. Being a few hundredths of a second out is enough to make
a good player think that the game is broken. This topic covers the clock, calibration, judgement windows and charts that feel like
playing the song.

## Key concepts
- **The audio clock is the master.** Take song position from audio playback, not from adding up frame times, which drift.
- **Two delays, not one.** Sound arrives late through speakers or wireless headphones, and pictures arrive late on a display. Input adds its own.
- **Calibrate both.** The *Rhythm Quest* developer uses a two-phase calibration, so that audio and visual offsets are found separately.
- **Judgement windows are data.** Keep them in a table that can be tuned by difficulty, and test the edges.
- **The chart is the level.** Notes should follow something that the player can hear: drums, melody or voice.

## When to use / scenarios
- Players do well on the developer's machine and badly on a television or with Bluetooth sound.
- Experts complain about scoring and beginners about fairness.
- Adding on-beat actions to a platformer, shooter or roguelike.
- When NOT to use it: if music is only atmosphere, do not grade timing. Let the world pulse with the beat and leave the player free.

## How it works / example
**Judging a hit**

```python
WINDOWS = [("perfect", 0.035), ("great", 0.070), ("good", 0.110)]   # seconds, tune by testing

def judge(press_time, note_time, audio_offset):
    error = (press_time - audio_offset) - note_time
    for name, half in WINDOWS:
        if abs(error) <= half + 1e-9:
            return name, round(error * 1000)
    return "miss", round(error * 1000)

def calibrate(taps, beats):
    diffs = sorted(t - b for t, b in zip(taps, beats))
    return diffs[len(diffs) // 2]            # median ignores one bad tap

beats = [1, 2, 3, 4, 5]
offset = calibrate([1.09, 2.08, 3.30, 4.085, 5.095], beats)
print("offset", round(offset, 3), judge(12.11, 12.0, offset), judge(12.11, 12.0, 0))
assert judge(12.11, 12.0, offset)[0] == "perfect" and judge(12.11, 12.0, 0)[0] == "good"
```

Show early or late on every hit that is not perfect. Players correct themselves, and a run of "late" tells them to recalibrate.

**Chart checklist**
1. Play the song and tap by ear. Mark what your hand wants to do.
2. Easy follows the beat; harder charts add the melody and off-beats, not random notes.
3. Repeat a pattern when the music repeats, then vary it.
4. Leave rests. They carry the feeling of the next section.
5. Have someone play it with the sound off. If it is as easy, the chart ignores the music.

## Trade-offs
- **Strict vs loose windows**: strict windows separate experts; loose ones let people enjoy the music. Vary by difficulty, and keep the ranked setting fixed.
- **Fail out vs finish the song**: stopping the song punishes the thing players came for. Many prefer finishing with a low score.
- **Licensed vs original music**: known songs sell the game and bring rights, cost and expiry; original music can be written to suit play.
- **Quantising actions to the beat**: feels musical, costs responsiveness.

## Gotchas
- Silent calibration screens nobody finds. Offer it at first start and again after repeated early or late hits.
- Visual effects that hide the next notes at the climax.
- Relying on hearing alone. Give visual and vibration cues ([[accessibility-design]]).
- Changing tempo with no warning.
- Pausing and resuming in the middle of a pattern with no lead-in.

## Related
- [[audio-and-music-design]] - music that reacts to play, without grading it.
- [[game-feel-and-juice]] - feedback on each hit.
- [[flow-and-difficulty-curves]] - ordering songs and patterns.
- [[camera-and-controls]] - input latency.

## References
- Rhythm Quest devlog 10, latency calibration: https://ddrkirby.com/rhythm-quest/devlog/10.html
- "Building fair rhythm game judgement windows": https://dev.to/skywalker_2de7de5f97df567/building-fair-rhythm-game-judgement-windows-in-javascript-1og9
- "Latency: what it is and how to minimise it" (Wireframe): https://wireframe.raspberrypi.com/articles/latency-what-it-is-and-how-to-minimise-it
- How this was checked: these sources were read through search extracts, not opened in full. Advice without a named source is design judgement.
