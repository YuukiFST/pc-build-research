# 218 · Daniel Owen: Halo: Campaign Evolved PC performance

- **Channel:** Daniel Owen
- **Title:** Halo: Campaign Evolved PC Performance Tested
- **URL:** https://www.youtube.com/watch?v=clYVQ8up-qM
- **Date:** 2026-07-23 (31 min)
- **Transcript:** `sources/transcripts/20260723_halo-campaign-evolved-pc-performance-tested_clYVQ8up-qM/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; FPS are read loosely off the on-screen overlay during play, not a repeatable benchmark run. The RX 9060 XT is captioned "RX 9600 XT" and the RTX 5060 Ti "5600 TI".
- **Sponsor:** none; Gamesplanet affiliate link (10% off; Microsoft Store key from the UK store).
- Remake of the original Halo campaign on Unreal Engine 5, tested on premium-edition early access day. Head-to-head follow-up: video 217. Requirements: video 226.

## Test setup

| System | CPU | GPU | Output |
|---|---|---|---|
| High end | Ryzen 7 9800X3D | RTX 5090 | 4K |
| Older mid-range | Ryzen 5 5600X, DDR4 | RTX 3060 | 1440p |
| CPU-limit check | Ryzen 5 5600X, DDR4 | RTX 4070 Super | 1440p |
| Modern mid-range | "higher-end CPU" (inference: the 9800X3D) | RX 9060 XT 16 GB | 1440p |

- **Upscaler names in the menu:** native = DLAA/FSR native, "Ultra" = Quality (67% render scale), "High" = Balanced, "Medium" = Performance, "Low" = Ultra Performance.
- Upscalers: DLSS, FSR 4 on supported GPUs. **XeSS is absent from the Microsoft Store version.** Frame generation exists (off in all tests).
- Hardware Lumen reportedly used (no toggle found); the creator believes it is the first UE5 game shipping MegaLights.
- Shaders compile in the background on first load (the creator waited a couple of minutes). No chromatic aberration or film grain toggle; motion blur toggle exists, and with it on, FSR showed bad disocclusion around the gun.
- V-sync misbehaves: a pre-rendered cutscene ran at ~33 FPS with poor pacing; with v-sync on, gameplay reported ~68 FPS with judder and tearing on the 60 Hz capture; off, over 120.

### Default settings per GPU

| GPU | Display | Default preset | Default upscaling |
|---|---|---|---|
| RTX 5090 | 4K | Ultra | Ultra (Quality) |
| RTX 3060 | 1440p | Low | Low (Ultra Performance, below 720p internal) |
| RTX 4070 Super | 1440p | High | High (Balanced) |
| RX 9060 XT 16 GB | 1440p | Medium | Medium (Performance) |

## Results

| GPU / CPU | Area | Output, preset, upscaling | FPS spoken | 1% low | Limit / note |
|---|---|---|---|---|---|
| RTX 5090 / 9800X3D | first mission (ship) | 4K ultra, native DLAA | "well over 60"; dips into the 70s in combat | not spoken | |
| RTX 5090 / 9800X3D | first mission | 4K ultra, DLSS Quality | ~120 in combat; **122 average** for the mission | not spoken | no stutters seen |
| RTX 5090 / 9800X3D | first open area | 4K ultra, DLSS Quality | ~100 | not spoken | open areas heavier |
| RTX 5090 / 9800X3D | first open area | 4K ultra, native DLAA | ~70 average, 70-80 | not spoken | |
| RTX 3060 / 5600X | first open area | 1440p low, Low (Ultra Performance) | ~80 | not spoken | very blurry |
| RTX 3060 / 5600X | first open area | 1440p low, DLSS Balanced | ~60, averaging "close to 60" in a fight | not spoken | creator says low still looks good |
| RTX 4070 Super / 5600X | first open area | 1440p high, DLSS Balanced | "80-ish" | not spoken | **CPU limit**: GPU usage 80s to low 90s % |
| RTX 4070 Super / 5600X | first open area | 1440p high, DLSS Performance | dips below 70 in grenade fights, stays over 60 | not spoken | **CPU limit**: GPU usage 70%, down to the 60s % |
| RX 9060 XT 16 GB | first open area | 1440p medium, FSR 4 Balanced | close to 100; ~80 in the fight | not spoken | |
| RX 9060 XT 16 GB | first open area | 1440p high, FSR 4 Quality | 80s in combat, dips into the 70s; mid-70s with many NPCs | 73 | ~8 GB VRAM allocated |
| RX 9060 XT 16 GB | first open area | 1440p high, native | a little below 60; ~50 in combat | not spoken | |
| RX 9060 XT 16 GB | first open area | 1440p ultra, native | ~40 in combat, upper 30s | not spoken | over 8 GB VRAM allocated |
| RX 9060 XT 16 GB | first open area | 1440p ultra, FSR 4 Quality | ~60; below 60 when many explosions | not spoken | |

- The RX 9060 XT is "similar" to the RTX 5060 Ti 16 GB; the creator says Nvidia is usually 5-6% faster on average.
- Frame-time graph smooth on every system, including checkpoints: no UE5 traversal or shader stutter seen.
- 1080p on a modern GPU: not tested.

## Creator's conclusions

- Not the worst-performing UE5 game; smooth frame times are the highlight.
- The 5600X is a real limit with a fast GPU (80-ish FPS at 1440p high Balanced on a 4070 Super), but it stayed over 60 FPS in the tested area.
- On a 9060 XT-class card, high + Quality upscaling at 1440p is "how a lot of people might want to play"; ultra native drops to the upper 30s. 8 GB cards should stay on high rather than ultra.
- Disappointed: no split-screen co-op on PC, no PvP multiplayer.

## Relevance to the build

- **RX 9060 XT 16GB at 1440p:** high + FSR 4 Quality gives 70s-80s FPS in combat (1% low 73); native high is ~50-60. The cheaper GPU tier is playable at 1440p with upscaling; at 1080p it should do better (inference, not tested).
- **VRAM:** ~8 GB at high, over 8 GB at ultra (1440p). Supports 12-16 GB cards (9070 GRE 12 GB and 9060 XT 16 GB are fine); an 8 GB card is borderline at ultra.
- **CPU:** the Ryzen 5 5600X caps a 4070 Super at ~70-80 FPS. A high-refresh target with a 9070-class GPU calls for the AM5 Ryzen 5 7600 over the AM4 5600 path (inference: the 7600 was not tested).
- 9070 XT vs 5070 Ti numbers at 1440p in a heavier scene are in video 217.
