# 208 · Daniel Owen: Mortal Shell 2 PC performance

- **Channel:** Daniel Owen
- **Title:** Mortal Shell 2 PC Performance Tested
- **URL:** https://www.youtube.com/watch?v=jRU_HJa4lWY
- **Date:** 2026-08-17 (33 min)
- **Transcript:** `sources/transcripts/20260817_mortal-shell-2-pc-performance-tested_jRU_HJa4lWY/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; FPS are read loosely off the on-screen overlay in the intro area, not a fixed benchmark pass.
- **Sponsor:** none spoken. The RTX 5070 system is a review sample of a compact prebuilt (brand not spoken).
- Unreal Engine 5 Souls-like with shader precompilation. Day-one (paid early access) test of the opening area only; the stress scene is a bonfire with many NPCs, fire, foliage and reflective puddles.

## Official requirements (Steam, minimum only)

| Tier | CPU | GPU | Target |
|---|---|---|---|
| Minimum | Core i7-10700K / Ryzen 5 3600 | RTX 2060 Super / RX 6600 | not stated |
| Recommended | none published | | |

- Price: $50, or $60 to play before the 20th (August 2026).

## Test systems

| System | CPU | GPU | RAM | Display |
|---|---|---|---|---|
| Older mid-range | Ryzen 5 5600X | RTX 3060 | not spoken | 1080p |
| Compact prebuilt | Ryzen 9 9955HX3D (mobile, 16 cores / 32 threads) | RTX 5070 | 64 GB, 2 TB SSD | 4K and 1440p |
| Bench | Ryzen 7 9800X3D | RX 9060 XT 16GB (captioned "960 XT") | 32 GB | 1440p |

- Defaults on every system: medium preset, DLSS/FSR Balanced, Vsync on, 60 FPS cap (Owen removed the cap and Vsync). Hardware ray tracing off by default; ultra is the top preset. DLSS preset K (transformer). FSR frame generation exists; FSR 4 driver upgrade works on AMD.
- "Action" camera chosen over the default "immersive".

## Results

| GPU / CPU | Resolution, preset, upscaling | Avg FPS | 1% low | Limit |
|---|---|---|---|---|
| RTX 3060 / 5600X | 1080p medium, DLSS Balanced (630p internal), opening area | nearly 100 | not spoken | GPU, usage dips to ~90% |
| RTX 3060 / 5600X | same, bonfire | ~89 standing, ~80 and into the 70s running | not spoken | CPU/system (GPU usage below 90%) |
| RTX 3060 / 5600X | 1080p native DLAA, medium, bonfire | ~60 | mid-30s | |
| RTX 5070 / 9955HX3D | 4K medium, DLSS Balanced | nearly 100 (opening); mid-80s, ~92 (bonfire) | dips into the 50s | GPU 96-98% |
| RTX 5070 / 9955HX3D | 1440p medium, DLSS Balanced | ~140 | better than 4K (not spoken) | GPU 97% |
| RTX 5070 / 9955HX3D | 1440p medium, native DLAA | ~90 | not spoken | GPU |
| RTX 5070 / 9955HX3D | 1440p high, native DLAA, HW RT off | 90-something sprinting; upper 70s at bonfire; mid-80s overall | not spoken | GPU |
| RTX 5070 / 9955HX3D | 1440p high, DLSS Balanced, HW RT off | well over 100, ~120-130 | not spoken | GPU |
| RTX 5070 / 9955HX3D | 1440p ultra, native DLAA, HW RT off | ~60 | not spoken | GPU |
| RTX 5070 / 9955HX3D | 1440p ultra, DLSS Balanced, HW RT off | "pretty solid" (number not spoken) | one big stutter | |
| RTX 5070 / 9955HX3D | 1440p ultra, native DLAA, HW RT on | little below RT off (number not spoken) | | |
| RTX 5070 / 9955HX3D | 1440p ultra, DLSS Balanced, HW RT on | close to 100 | repeatable big stutter | |
| RTX 5070 / 9955HX3D | 4K ultra, DLSS Performance, HW RT on | over 60 | not spoken | |
| RTX 5070 / 9955HX3D | 4K ultra, native, HW RT on | 30s | not spoken | |
| RX 9060 XT 16GB / 9800X3D | 1440p medium, FSR 4 Balanced | over 100 | not spoken | |
| RX 9060 XT 16GB / 9800X3D | 1440p medium, native FSR 4 | ~60, mid-60s | not spoken | |
| RX 9060 XT 16GB / 9800X3D | 1440p ultra, native FSR 4, HW RT on | mid-50s (opening); mid-40s (bonfire) | not spoken | |
| RX 9060 XT 16GB / 9800X3D | 1440p ultra, FSR 4 upscaled (mode not spoken), HW RT on | mid-70s | not spoken | |
| RX 9060 XT 16GB / 9800X3D | 1440p ultra, HW RT off | no large change from RT on | | |
| RX 9060 XT 16GB / 9800X3D | 1440p high, native FSR 4, HW RT off | ~70 (opening); a little under 60, close to 60 (bonfire) | not spoken | |

- RTX 5060 Ti (captioned "560 Ti") is "maybe 5-10% faster" than the 9060 XT 16GB on average, per Owen.
- VRAM use: not spoken. Temperatures and noise of the prebuilt: looked at, values not spoken.
- Random big stutters repeat in the same spot on both PCs; Owen thinks they are traversal, not shader compilation.

## Creator's conclusions

- One of the less demanding UE5 games: a 5070 averages ~60 at native 1440p ultra, which many UE5 games miss.
- Hardware RT costs little in this area.
- A 9060 XT 16GB holds ~60 at native 1440p high in the stress scene; upscaling is optional.
- Older mid-range systems can play it; the 5600X tops out near 80 FPS in NPC-heavy scenes.
- Expect a few traversal stutters over a long playthrough.

## Relevance to the build

- **RX 9060 XT 16GB:** ~60 FPS at native 1440p high, ~100+ at 1440p medium FSR 4 Balanced, mid-70s at 1440p ultra + RT upscaled. 1080p should run higher (inference, 1080p not tested on it). Supports it as the cheaper pick.
- **RX 9070 GRE / 5070 class:** the 5070 gets ~60 at native 1440p ultra and ~120-130 at 1440p high DLSS Balanced. No 9070-family card tested.
- **CPU:** a Ryzen 5 5600X caps around 80 FPS in crowded scenes at 1080p; that is above 60, so the AM4 budget path is fine for a 60 FPS target. The Ryzen 5 7600 was not tested.
- Only the intro area was tested (August 2026, day one).
