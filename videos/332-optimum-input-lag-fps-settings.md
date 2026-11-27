# 332 · optimum: input lag and FPS settings (frame cap, Reflex, G-Sync)

- **Channel:** optimum
- **Title:** Unbeatable Input Lag + FPS Settings (Frame-cap, Reflex, G-Sync)
- **URL:** https://www.youtube.com/watch?v=N8ZUqT6Tfiw
- **Date:** 2022-04-18 (10 min). **Old video:** RTX 2060-class hardware and the Apex Legends of early 2022; no driver version is spoken.
- **Transcript:** `sources/transcripts/20220418_unbeatable-input-lag-fps-settings-frame-cap-reflex_N8ZUqT6Tfiw/`
- **Captions:** `en-orig`, automatic. "river tuna" is RivaTuner (RTSS), "enter end latency" is end-to-end latency, "30 70" is RTX 3070, "bengal smokes" is Bangalore's smokes.
- **Sponsor:** none spoken.
- Latency instrument and sample size are not spoken; FPS and frame-time plots are on screen only.
  Related: videos 250 (optimum on FPS vs frame time), 164 (optimum's lowest-latency specs), 245 (Hardware Accent: no cap in competitive games), 328, 333.

## Test setup

| Item | Value |
|---|---|
| Game | Apex Legends (latency tests and an 80-second firing-range benchmark with smokes and explosions at the same spots each run) |
| GPUs named | GTX 1060, RTX 2060, RTX 3070 |
| Latency measure | end to end, mouse click to muzzle flash on screen |
| Monitor case discussed | 240 Hz |

## Frame cap vs uncapped (Apex Legends, RTX 2060)

| Case | End-to-end latency |
|---|---|
| Uncapped, about 150 FPS | about 33 ms |
| Capped at 120 FPS | about 9 ms lower (about 24 ms, derived) |

He attributes the gain to the empty render queue: a frame renders as soon as the CPU schedules it.

## Reflex gain by GPU

| GPU | Latency cut from Reflex |
|---|---|
| GTX 1060 | about 9 ms |
| RTX 2060 | about 9 ms |
| RTX 3070 | about 4 ms (smaller render queue to begin with) |
| AMD Anti-Lag | "pretty similar" savings, no number spoken |

Reflex costs "a slight hit" to frame rate, no number spoken.

## Frame time against FPS

| FPS drop | Frame-time change |
|---|---|
| 300 to 240 FPS (60 FPS) | 0.8 ms slower |
| 180 to 120 FPS (60 FPS) | 2.8 ms slower |
| Frame-to-frame variation in Apex at any FPS | about 1 ms |

- FPS readouts "fluctuate a lot" above about 200 FPS in most games; in frame time the variation is no worse.
- Apex once needed a cap around 190 FPS (engine micro-stutter above it); fixed "for the last couple of seasons", he runs it above 300 FPS.

## Drops under load (Apex firing range, 80 s)

| Case | Drop |
|---|---|
| Uncapped | from over 200 FPS to about 100 FPS |
| Capped at 143 FPS | from about 140 FPS; drops "pretty much identical" in depth |

## Recommended setups

| Option | Setting |
|---|---|
| 1, simplest | uncapped, fixed refresh; Reflex (or Ultra Low Latency) on, Anti-Lag on Radeon |
| 2, no tearing | G-Sync or FreeSync on, cap 1-2 FPS under the maximum refresh (239 FPS on 240 Hz); Reflex / Anti-Lag on |
| V-Sync as a cap | no: "a ton" of input lag and possible skipped frames |

## Creator's conclusions

- Capping only to cut latency is "dated": Reflex or Anti-Lag removes the render queue without giving up frame rate.
- He runs every competitive game uncapped: frames beyond the refresh rate show newer information (example: 200 FPS on 60 Hz).
- G-Sync/FreeSync is worth it mostly below about 144 FPS, where tearing is visible; above 200 FPS he does not find tearing noticeable; its added input lag is "extremely small".
- A cap does not make drops shallower in FPS terms, only shorter in distance from the cap.

## Relevance to the build

- Backs the competitive rule in `analysis/display-and-settings.md` (no cap below the GPU limit, videos 245, 250) and adds a 2022 Apex data point: uncapped about 150 FPS was 33 ms, a 120 cap about 9 ms lower on an RTX 2060.
- Anti-Lag on Radeon is said to match Reflex's gain, but no Radeon number is spoken; for the RX 9070 XT / 9070 GRE the size of the gain is inference.
- The Reflex gain shrinks on faster GPUs (9 ms on a 2060, 4 ms on a 3070), so on an RX 9070-class card at 1080p the render-queue gain should be small (inference).
- Cap offset 1-2 FPS here vs at least 4 FPS in video 328; neither measures the offset.
