# 333 · Battle(non)sense: FPS, refresh rate and latency consistency (LDAT)

- **Channel:** Battle(non)sense
- **Title:** Low & Consistent Input Lag - The Truth About FPS & Refresh Rate
- **URL:** https://www.youtube.com/watch?v=msOWcvoIC8M
- **Date:** 2020-11-02 (9 min). **Old video:** 2020 Fortnite; GPU, CPU, monitors and driver version are not spoken.
- **Transcript:** `sources/transcripts/20201102_low-consistent-input-lag-the-truth-about-fps-refre_msOWcvoIC8M/`
- **Captions:** `en-GB` per the transcript header; cased and punctuated.
- **Sponsor:** Nvidia (also the maker of the LDAT tool used).
- Only the 60 FPS at 60 Hz case is spoken in milliseconds; every other case is on screen only and spoken as a ranking.
  Related: videos 328, 329, 334, 332, 45 (optimum: 240 Hz esports floor, 360 Hz diminishing returns).

## Test setup

| Item | Value |
|---|---|
| Game | Fortnite, 1080p, low preset |
| Sync | V-Sync off, G-Sync off |
| Limiter | in-game, locking each FPS value |
| Reflex | off; never GPU bound |
| GPU load | under 90% in every case |
| Instrument | Nvidia LDAT, results live on a second PC |
| Samples | 200 per case (vs 20 in his older camera tests, which took over 2 hours) |
| Spread metric | standard deviation: the band around the average holding 68% of samples |

## 60 FPS at 60 Hz (the only case spoken in numbers)

| Metric | Value |
|---|---|
| Maximum | 44.7 ms |
| Average | 28.9 ms |
| Minimum | 11.5 ms |
| 68% band (± 1 SD) | 21.5 to 36.4 ms |

## Other cases (spoken ranking; values on screen only)

| Comparison | Spoken result |
|---|---|
| 60 Hz: 60 → 144 → 240 → 360 FPS | lower latency and lower SD at each step |
| 144 FPS: 60 Hz → 144 Hz | lower latency and, "more importantly", lower SD |
| 144 FPS at 144 Hz vs 360 FPS at 60 Hz | 144/144 beats 360/60 |
| 144 Hz: FPS above 144 | latency keeps falling and steadying |
| 240 FPS: 144 Hz → 240 Hz | less delay and less variation at 240 Hz |
| 360 FPS at 240 Hz | lower and steadier again, but the gain shrinks |
| 360 FPS at 360 Hz | lowest and most stable of all tests |

## Why FPS above refresh lowers latency (his explanation)

- The game processes input once per frame, so more FPS means more frequent input.
- Without sync, a new frame enters the front buffer mid-scanout, so part of the screen shows a newer image (tearing); at 144 FPS on 60 Hz one refresh shows slices of images A, B and C, more at 240 FPS.

## Creator's conclusions

- Latency consistency matters, not only average, minimum and maximum.
- FPS above the refresh rate lowers and steadies latency, at the cost of tearing.
- Upgrading from 60 to 144 Hz at the same 144 FPS lowers latency and makes it more predictable; then G-Sync makes sense to stop tearing.
- 240 Hz and 360 Hz lower it further, if the CPU and GPU hold the frame rate.

## Relevance to the build

- Supports the monitor guidance in `analysis/display-and-settings.md`: a higher refresh rate lowers latency and its spread, with shrinking gains past 240 Hz, in line with video 45.
- Supports running competitive games uncapped above the refresh rate when tearing is acceptable (videos 245, 250, 332).
- Measured with G-Sync off on Nvidia hardware; refresh-rate and FPS effects are display and engine behaviour, so they should carry to a Radeon build (inference).
