# 213 · Daniel Owen: Beast of Reincarnation PC performance

- **Channel:** Daniel Owen
- **Title:** Beast Of Reincarnation PC Performance Tested
- **URL:** https://www.youtube.com/watch?v=3X_nKUXHqyo
- **Date:** 2026-08-04 (31 min)
- **Transcript:** `sources/transcripts/20260804_beast-of-reincarnation-pc-performance-tested_3X_nKUXHqyo/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; FPS are read loosely off the on-screen overlay during play (opening area and first level), not a repeatable benchmark run. The RTX 5060 Ti is once captioned "560 Ti" and the RX 9070 XT "970 XT".
- **Sponsor:** none; Gamesplanet affiliate link (10% off).
- Game Freak (team B) action game on Unreal Engine 5. The system requirements are analysed in video 214.

## Test setup

| System | CPU | GPU | Output |
|---|---|---|---|
| Recommended-spec check | Ryzen 5 5600X (the spec lists a Ryzen 7 5800X; the creator calls them close in games) | RTX 3060 (12 GB, the recommended GPU) | 1080p |
| Modern mid-range | Ryzen 7 9800X3D | RTX 5060 Ti 16 GB | 1440p |
| High end | Ryzen 7 9800X3D (inference: not restated) | RX 9070 XT, latest driver | 4K |

- **Default settings on every system:** medium preset, ray tracing off, 60 FPS cap, and **FSR 1 Performance** upscaling. The creator calls this default "disastrous"; the highest preset switches it to FSR 1 Quality. There is no native/DLAA option inside the upscaler menu, but upscaling can be turned off (100% resolution scale), which also drops anti-aliasing.
- The highest preset turns ray tracing on.
- The game ships FSR 3 (not FSR 4). The AMD driver's FSR 4 upgrade showed "inactive"; the creator guesses the game uses FSR older than 3.1 or a non-standard install (not checked in the game folder).
- Cutscenes cannot be skipped; cutscenes have their own frame rate option (24 FPS "cinematic" or match gameplay).
- CPU cores sit at 100% during the first shader load, with no on-screen notice.

## Results

| GPU / CPU | Output, preset, upscaling | FPS spoken | 1% low | Limit / note |
|---|---|---|---|---|
| RTX 3060 / 5600X | 1080p medium, upscaling off (native) | ~70 in the intro cutscene area; dips into the 40s | not spoken | the dips are CPU (cores at 100%), loading effects |
| RTX 3060 / 5600X | 1080p medium, native | "60-ish", averaging "in the 60s" in the first level | not spoken | stutters on new scenes |
| RTX 3060 / 5600X | 1080p medium, DLSS Ultra Quality (832p internal, preset F) | similar to native | not spoken | cleans up the aliasing of native-without-AA |
| RTX 3060 / 5600X | 1080p medium, DLSS Quality | "closer to 70" average | not spoken | |
| RTX 3060 / 5600X | 1080p medium, FSR 1 Performance (the default) | not spoken | not spoken | image "really, really bad" |
| RTX 5060 Ti 16 GB / 9800X3D | 1440p highest (RT on), DLSS Ultra Quality | 87 average in the opening fight; "80 to 90" | not spoken | frame-time spikes remain even with the X3D |
| RTX 5060 Ti 16 GB / 9800X3D | 1440p highest (RT on), DLSS Quality | 90-100 in the first open area | not spoken | |
| RX 9070 XT / 9800X3D | 4K highest (RT on), FSR 3 Quality | "mid 70s" | not spoken | FSR 3 image "a little crunchy"; FSR 4 override inactive |

- **Official recommended target (video 214):** RTX 3060 at 1080p 60 FPS medium needs Performance upscaling. Measured: the 3060 gets 60-70 FPS at **native** 1080p medium, so the spec is overstated for the GPU.
- VRAM use: not spoken.
- Stutters: frame-time spikes on camera cuts, new enemies and new areas on every system, likely incomplete shader pre-compilation. CPU-usage spikes when the game streams assets, worst on the 5600X.

## Creator's conclusions

- Performance is better than the requirements suggest and "not incredibly demanding" for Unreal Engine 5; the 3060 never needs Performance upscaling in the areas tested.
- Lacks polish: shader stutter, FSR 1 Performance as default on all hardware, no FSR 4 path, unskippable cutscenes.
- Post-processing on low (with depth of field and motion blur off) looks sharper to him.
- Only the opening areas were tested; later areas may be heavier.

## Relevance to the build

- A **5060 Ti 16 GB** (the RX 9060 XT 16GB tier) holds 80-100 FPS at **1440p highest with RT** plus DLSS Quality/Ultra Quality. So the cheaper GPU tier is enough for this game at 1440p, and more so at 1080p (inference: the 1080p result on a modern GPU was not tested).
- A **9070 XT** holds mid-70s at **4K** highest with FSR 3 Quality; at 1440p it would be well above that (inference). No 9070 GRE or RTX 5070 was tested.
- AMD caveat: no FSR 4 in this game at launch, so Radeon owners get the weaker FSR 3 image while GeForce owners get DLSS. A point for the 5070 Ti/5060 Ti side in this title only.
- CPU: the Ryzen 5 5600X caused dips into the 40s during asset loading in the intro. Supports the AM5 Ryzen 5 7600 over the AM4 5600 path; the 7600 itself was not tested here.
