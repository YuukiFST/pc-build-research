# 334 · Battle(non)sense: Nvidia's driver FPS limiter vs RTSS vs in-engine

- **Channel:** Battle(non)sense
- **Title:** NVIDIA's NEW FPS Limiter vs. RTSS & In-Engine Limiters / Input Lag Results
- **URL:** https://www.youtube.com/watch?v=W66pTe8YM2s
- **Date:** 2020-01-11 (6 min). **Old video:** Nvidia driver 441.87, the release that added "Max Frame Rate" to the control panel.
- **Transcript:** `sources/transcripts/20200111_nvidia-s-new-fps-limiter-vs-rtss-in-engine-limiter_W66pTe8YM2s/`
- **Captions:** `en-GB` per the transcript header; cased and punctuated.
- **Sponsor:** none spoken (Patreon only).
- Every latency and frame-time value is on screen only; the video speaks only the ranking. GPU and monitor are not spoken.
  Related: video 329 (2017 Inspector and RTSS test), 328, 246, 256.

## Test setup

| Item | Value |
|---|---|
| Games | Overwatch, Fortnite |
| Caps tested | 60 FPS and 144 FPS |
| Limiters | in-engine, RTSS, Nvidia control panel Max Frame Rate (driver 441.87) |
| Method | button to pixel: high-speed camera, mouse with an LED on the left switch, frames counted from LED to gunfire on screen |
| Samples | not spoken |

## Results (spoken ranking; values on screen only)

| Comparison | Spoken result |
|---|---|
| In-engine vs RTSS, Overwatch 60 and 144 FPS | RTSS adds input lag; in-engine usually lowest |
| Nvidia Max Frame Rate vs RTSS, Overwatch 60 and 144 FPS | "pretty much match" |
| Nvidia Max Frame Rate vs RTSS, Fortnite 60 and 144 FPS | "very similar" |
| Frame times, in-engine limiter | lowest delay but not perfectly stable; "small variation" |
| Frame times, RTSS | "perfectly stable" if the PC holds the cap |
| Frame times, Nvidia Max Frame Rate | "extremely stable" |
| Old Nvidia Inspector limiter | performed worse than RTSS in his earlier tests (video 329) |

## Limits of the driver limiter (2020)

| Item | Value |
|---|---|
| Range | 40 to 240 FPS only |
| Scope | global value, plus per-game profile values |
| Change while a game runs | needs a game restart |
| Overlay indicator | none; he asks for one and for control from the GeForce Experience overlay |

## Creator's conclusions

- Lowest input delay: the in-engine limiter.
- No in-game limiter, or only coarse presets (Fortnite): the driver limiter gives RTSS's latency and frame-time stability without extra software.
- Third-party limiters can conflict with recording software like OBS and with other overlays.

## Relevance to the build

- Same order as the Radeon measurements in `analysis/display-and-settings.md`: in-engine lowest latency with less even pacing, RTSS-style limiters steadier at slightly more latency (videos 246, 247, 253, 256).
- The Nvidia driver limiter has no Radeon counterpart tested here; Radeon Chill with equal values behaves like RTSS Async (videos 246, 247), and that equivalence to this Nvidia result is inference.
