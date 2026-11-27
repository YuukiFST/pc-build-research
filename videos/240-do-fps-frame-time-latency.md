# 240 · Daniel Owen: FPS, frame time and PC latency ("it's only 10 extra FPS")

- **Channel:** Daniel Owen
- **Title:** "It's only 10 extra FPS" Please STOP saying this!!! (Rant about FPS, Frametimes, PC Latency)
- **URL:** https://www.youtube.com/watch?v=XV0ij1dzR3Y
- **Date:** 2025-04-09 (19 min)
- **Transcript:** `sources/transcripts/20250409_it-s-only-10-extra-fps-please-stop-saying-this-ran_XV0ij1dzR3Y/`
- **Captions:** auto-generated (`en-orig`). "160th of a second" is 1/60; "16 and 2/3 seconds" is 16 2/3 milliseconds; "anti-LG 2" is AMD Anti-Lag 2.
- **Sponsor:** none spoken.
- An explainer with no new benchmark. The latency screenshots come from his earlier RTX 3070, 4070 and 5070 videos; the game is not named.

## Frame time from FPS (frame time in ms = 1000 / FPS)

| FPS | Frame time (ms) | Gain from the previous +10 FPS (ms) |
|---|---|---|
| 10 | 100 | — |
| 20 | 50 | 50 |
| 30 | 33 1/3 | 16 2/3 |
| 40 | 25 | 8 1/3 (own calculation) |
| 50 | 20 | 5 |
| 60 | 16 2/3 | 3 1/3 (own calculation) |
| 90 to 100 | 11.1 to 10 (own calculation) | 1.1 |

- In frame time, 40 FPS is the midpoint between 30 and 60 FPS: 30 to 40 saves the same milliseconds as 40 to 60.
- "10 more FPS" means nothing without the base: 10 to 20 FPS is a large change, 90 to 100 FPS is "very hard to tell" side by side.

## Latency is not frame time

| Card | Mode | FPS | PC latency |
|---|---|---|---|
| RTX 3070 | native, no frame generation | a little over 30 (32) | about 54.5 ms |
| RTX 4070 | frame generation 2x | about 83 | about 50 ms |
| RTX 5070 | multi frame generation 4x | about 166 | about 50 ms |

- 30 FPS is 33.3 ms of frame time, but PC latency was 54.5 ms: latency covers input sampling, CPU simulation, the render queue and GPU render, not only the frame interval.
- 50 ms of latency does not "feel like 20 FPS".
- The PC latency counter starts when the PC receives the input and ends when the frame leaves for the display; mouse and display delays are outside it (end-to-end chart from an Nvidia blog).
- Nvidia Reflex and AMD Anti-Lag 2 shorten the render queue with a slight frame cap; Anti-Lag 1 is "a little bit less effective". He uses Reflex in both modes when comparing frame generation.
- Frame generation holds back one rendered frame to interpolate between two, adding a buffer: frame times drop, but responsiveness does not improve and may get worse.

## Creator's conclusions

- FPS used to measure both motion fluidity and responsiveness; frame generation splits them, so generated FPS numbers are "misleading".
- Frame time graphs beat average FPS for stutter; latency is the best measure of responsiveness.

## Relevance to the build

- Supports the user's rule (2026-11-27) to judge GPUs on native performance: frame generation FPS does not buy responsiveness, so FPS with generated frames is not comparable to native FPS.
  Upscaling (DLSS/FSR Super Resolution) is a different technique that renders fewer pixels and does lower latency; the video does not cover it (general knowledge). The user's rule excludes it too.
- Gains read in milliseconds: at the 60-90 FPS where the GRE and 9070 XT sit in 2026 releases at native 1440p (see "What 2026 releases demand from the GPU" in the analysis), +10 FPS is worth 1-3 ms of frame time; below 50 FPS it is worth 5 ms or more. A card that lifts a game from the 40s to 60 matters more than one that lifts 90 to 100.
- 1% lows and frame-time spikes matter as much as averages; most 2026 game notes (videos 199-239) only have spoken averages.
