# 329 · Battle(non)sense: FPS limiter lag with G-Sync and V-Sync (2017)

- **Channel:** Battle(non)sense
- **Title:** FPS Limiter Lag Analysis For G-Sync & V-Sync
- **URL:** https://www.youtube.com/watch?v=rs0PYCpBJjc
- **Date:** 2017-01-20 (6 min). **Old video:** 2017 games, drivers and tools (Nvidia Inspector, the RTSS of the time); no driver version is spoken. The 2020 retest with Nvidia's own limiter is video 334.
- **Transcript:** `sources/transcripts/20170120_fps-limiter-lag-analysis-for-g-sync-v-sync_rs0PYCpBJjc/`
- **Captions:** `en` per the transcript header; the text is cased and punctuated, so likely creator-uploaded rather than automatic.
- **Sponsor:** none spoken (Patreon only). The monitor was first an ASUS review sample; he then bought the same model himself. Its model is not spoken.
- Most bars are on screen only; the RTSS and V-Sync-plus-cap results are spoken only as comparisons, so they have no millisecond value here.
  Related: videos 328, 334, 246, 256.

## Test setup

| Item | Value |
|---|---|
| Games | Overwatch, CS:GO |
| Monitor | ASUS G-Sync monitor, 144 Hz fixed refresh in the tests (model not spoken) |
| Method | button to pixel: high-speed camera, mouse with an LED wired to the left button; "Move Left" bound to that button; frames counted from LED to screen change |
| Samples | 20 presses per test case |
| Effort | about 25 hours for testing, graphics, script and editing |

## Results, average button-to-pixel delay

| Case (cap 142 FPS unless stated) | Overwatch | CS:GO |
|---|---|---|
| In-game limiter, no V-Sync, no G-Sync, 144 Hz fixed | 35.4 ms | 36.11 ms |
| In-game limiter + G-Sync | about the same as above | about the same as above |
| Nvidia Inspector limiter | nearly +20 ms over in-game, about the same as V-Sync | nearly +20 ms |
| Nvidia Inspector with "Force Off" | about 2 ms lower than Inspector, still nearly as bad as V-Sync | same |
| RTSS limiter at 142 FPS | more than in-game, less than Inspector (value on screen only) | same |
| V-Sync on, G-Sync off, 144 Hz, in-game cap 143 FPS | lower than plain V-Sync, not as low as V-Sync off (value on screen only); periodic stutter | same |

## Creator's conclusions

- G-Sync adds no delay (his earlier G-Sync video).
- With G-Sync or FreeSync, cap at least two frames under the maximum refresh so VRR stays active.
- In a game without its own limiter, use RTSS rather than Nvidia Inspector.
- V-Sync with a cap 1-2 FPS under the fixed refresh cuts the V-Sync delay and keeps tearing away, at the cost of a periodic stutter whose visibility depends on refresh rate, how exactly the PC holds the cap, and game pace.

## Relevance to the build

- Confirms, with 2017 data, the order in `analysis/display-and-settings.md`: in-game limiter lowest, RTSS higher (videos 246, 256 measure the same order on a Radeon).
- Nvidia Inspector's limiter is gone and does not apply to a Radeon build; the closest Radeon driver cap, FRTC, also measured heavy latency (videos 248, 253), but that link is inference.
- V-Sync plus a cap on a fixed-refresh screen is irrelevant to a FreeSync build except as a fallback when VRR misbehaves (inference).
