# 250 · optimum: does higher FPS mean more stutter? Frame rate vs frame time

- **Channel:** optimum
- **Title:** Does Higher FPS = More Stutter? Framerate vs. Frame Pacing
- **URL:** https://www.youtube.com/watch?v=nbHCU--VvpQ
- **Date:** 2019-06-15 (11 min). **Old video:** 2019 hardware (RTX 2080 Ti, RX 580, 8th-gen Intel) and 2019 games; the principles hold, the numbers do not describe the build.
- **Transcript:** `sources/transcripts/20190615_does-higher-fps-more-stutter-framerate-vs-frame-pa_nbHCU--VvpQ/`
- **Captions:** `en` per the transcript header. "for ona" is Fortnite, "20 ATT I"/"20 attr"/"2080 TR" is RTX 2080 Ti, "battle nonsense" is Battle(non)sense, "back Orioles" is battle royales.
- **Sponsor:** none spoken.
- Related: video 240 (frame time from FPS), 245, 252 and 255 (Hardware Accent on capping and VRR); VRR notes 243, 244 and 251.

## Test setup

| Item | Value |
|---|---|
| GPUs | RTX 2080 Ti, RX 580 |
| CPUs (Far Cry 5 test) | Core i3-8100, Core i5-8400, Core i7-8700K, each with RTX 2080 Ti |
| Games | Fortnite, Project CARS 2, Rainbow Six Siege, GTA V, Apex Legends, Far Cry 5 |
| Resolution | 1080p and 4K (Far Cry 5); 1080p (Apex) |
| Assumption | every rendered frame reaches the monitor (display technology left out) |

## Frame rate vs frame time

| Case | Frame rate | Frame time |
|---|---|---|
| 60 FPS | 60 | 16.7 ms |
| Very high FPS | — | 3-4 ms, where "frame rate can be quite misleading" |
| Viewer comment | "solid 100 FPS" vs dipping 110 to 240 | — |
| Perceptible example | about 60 to 50 FPS | 17 to 20 ms, "noticeable" |
| Imperceptible example | — | 2 to 5 ms (captioned "two more seconds to five milliseconds"), "barely noticeable" |

## Fortnite: spread between average and 1% low

| GPU | Average FPS | 1% low FPS | Frame time, average to 1% low | Delta |
|---|---|---|---|---|
| RTX 2080 Ti | 217.4 | 160 (captioned "100 60"; the spoken 6.2 ms matches 160) | 4.6 to 6.2 ms | 1.6 ms |
| RX 580 | 86 | 66.5 | 11.6 to 15 ms | 3.4 ms |

- In FPS, and as a % of the average, the 2080 Ti swings more; in frame time the RX 580 swings more, and frame time is what is perceived.
- Frame time deviation between 140 and 240 FPS is "rarely perceivable"; the same deviation near 60 FPS is.

## Game engine and design

| Game | Observation |
|---|---|
| Project CARS 2 | tight spread between 1% low and average (chart only, no spoken number) |
| Rainbow Six Siege | much wider spread (chart only) |
| GTA V | stutters "like an absolute mess" above about 180 FPS |
| Apex Legends, 1080p, RTX 2080 Ti | 300 FPS looting indoors, 120-140 FPS on opening a door to the map; as low as 100 FPS dropping from the plane, as high as 260 FPS looting in closed areas |

## CPU limit (Far Cry 5, RTX 2080 Ti)

| Resolution | i3-8100 | i5-8400 | i7-8700K |
|---|---|---|---|
| 4K | solid, a couple of spikes | solid | solid |
| 1080p | frequent spikes above 25 ms: about 85 FPS average dropping to the low 40s | frequent spikes (no number) | solid (implied) |

- With the CPU at 100% the GPU sits around 90%, and the CPU sends draw calls "whenever it's ready", which causes stutter.

## Creator's conclusions

- Higher frame rates widen the FPS swing, but in milliseconds the swing at 140-240 FPS is small; judge smoothness in frame time.
- High FPS causes stutter only when it maxes the CPU, RAM or game engine; otherwise the game may be unoptimized.
- Stutter at high FPS on a strong GPU: upgrade or overclock the CPU.
- Cap the frame rate with RTSS: a flat line with no noticeable added input lag (citing Battle(non)sense). V-Sync and in-game caps "might" add lag.
- Do not cap in competitive shooters (lowest input lag); cap in single-player games such as The Witcher 3 and Far Cry 5.

## Relevance to the build

- Read the 1% lows in other notes in milliseconds: an average-to-1%-low gap matters more at 60 FPS than at 150 FPS. Convert with 1000 / FPS (video 240).
- Supports a CPU with headroom for the GPU where a game is CPU-bound at 1080p: the stutter here came from a CPU at 100%, not the GPU. The 2019 parts are far slower than the Ryzen 5 5600 or 7600, so this is the principle only.
- The RTSS cap for single-player games agrees with video 245; the "no noticeable input lag" claim is 2019 secondhand evidence, check it against the newer latency notes.
