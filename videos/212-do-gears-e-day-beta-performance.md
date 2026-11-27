# 212 · Daniel Owen: Gears of War: E-Day open beta, CPU and GPU performance

- **Channel:** Daniel Owen
- **Title:** Crushes CPUs and GPUs- Gears of War E-Day PC Performance Benchmarks (Open Beta)
- **URL:** https://www.youtube.com/watch?v=gn22kRLaiqw
- **Date:** 2026-08-06 (23 min)
- **Transcript:** `sources/transcripts/20260806_crushes-cpus-and-gpus-gears-of-war-e-day-pc-perfor_gn22kRLaiqw/`
- **Captions:** auto-generated (`en-orig`). Only spoken numbers appear below; most values are read approximately from the on-screen overlay ("around", "-ish"). The 5060 Ti is captioned once as "560 Ti".
- **Sponsor:** none spoken.
- Tested in the first hours of the multiplayer open beta (Game Pass or pre-order weekend; fully open the following weekend). Follow-up: video 211 (9070 XT vs 5070 Ti). Requirements: video 203.

## Test setup

| Item | Detail |
|---|---|
| Systems | RTX 5090 + Ryzen 7 9800X3D; RTX 5060 Ti 16 GB on a "modern system" (CPU not spoken); RTX 3060 12 GB + Ryzen 5 5600X |
| Test | Built-in benchmark tool, no live gameplay |
| Engine features | Unreal Engine 5, hardware Lumen (always on, RT hardware required), Nanite, MegaLights |
| Presets | Low, Medium, High, Ultra, Ludicrous; optional hair strands (off by default, even on a 5090) |
| DRS | Dynamic resolution targets of 30, 60 or 90 FPS; lowest scale 50% (DLSS Performance); on by default with a 60 FPS target |
| Overlay | DLSS developer overlay (registry edit) shows the internal resolution |

## Results

| GPU + CPU | Output | Preset | Upscaling | FPS | Notes |
|---|---|---|---|---|---|
| RTX 5090 + 9800X3D | 4K | Ludicrous | Native DLAA | about 30 | |
| RTX 5060 Ti 16 GB | 1440p | High (default) | DRS, 60 FPS target | a little over 60 | Internal scale about 80% (DLSS Quality is about 68%) |
| RTX 5060 Ti 16 GB | 1440p | High | DRS, 90 FPS target | around 90, sometimes mid-80s | Scale down to about 50%; grass breaks up |
| RTX 3060 12 GB + 5600X | 1080p | Medium (default) | DRS, 60 FPS target | around 60 | Scale about 70%, about 626p internal, DLSS preset K; CPU cores often near 100%, GPU usage dips to about 90% and into the 80s |
| RTX 3060 12 GB + 5600X | 1080p | Medium | Native DLAA | mid-40s | CPU still working very hard |
| RTX 3060 12 GB + 5600X | 1080p | Medium | DLSS Quality (721p) | around 60 | GPU often below 90%, CPU near 100%; bounces between GPU and CPU limits |
| RTX 5090 + 9800X3D | 4K | High | Native DLAA | 70-ish | Overlay says GPU-bound about 20% of the time (looks bugged); CPU game frames generally over 120 FPS |
| RTX 5090 + 9800X3D | 4K | Ultra (default), hair off | DRS, 60 FPS target | around 60 | Scale stays over 90% |
| RTX 5090 + 9800X3D | 1080p | Ludicrous, hair on | DLSS Performance (540p) | over 100, dips under 100 | CPU-limited: GPU usage 80-something %; average CPU game frame rate about 120 |
| RTX 5090 + 9800X3D | 1080p | Ultra, hair off | DLSS Performance | over 100, dips below 100 | 1% low about 80; CPU-limited |
| RTX 5090 + 9800X3D | 4K | Ultra, hair off | DLSS Performance | 90-ish, often in the 80s | Grass breakup visible |
| RTX 5090 + 9800X3D | 4K | Ludicrous, hair on | DLSS Balanced | around 60, mid-50s at times | |
| RTX 5090 + 9800X3D | 4K | Ludicrous, hair on | DRS, 90 FPS target | closer to 70 at times | Hits the 50% floor; never near 90 |
| RTX 5090 + 9800X3D | 4K | Ludicrous, hair on | DLSS Ultra Performance (720p) | about 90 | Visible breakup |

No VRAM, temperature or power figure is spoken.

## Creator's conclusions

- Ludicrous targets future hardware and crushes even a 5090; High is the most balanced preset, as in most Unreal Engine 5 games.
- Around 60 FPS needs little upscaling; 100 FPS or more is very hard.
- **The game is heavy on the CPU.** The Ryzen 5 5600X is often the limit at around 60 FPS, so a faster GPU on a Ryzen 5000 CPU will struggle to go above 60 FPS. Even the 9800X3D averages only about 100-120 FPS when CPU-bound. Rough performance may come from the CPU, not the GPU.
- A 5060 Ti gives a reasonable experience; a 3060 is playable with DLSS Quality.
- Open beta, built-in benchmark: the October release may change.

## Relevance to the build

- **The CPU pick matters here more than usual:** the Ryzen 5 5600X caps near 60 FPS, so the AM4 budget build (Ryzen 5 5600) is a 60 FPS machine in this game whatever the GPU. The Ryzen 5 7600 was not tested; that it lands between the 5600X and the 9800X3D is inference.
- **RX 9060 XT 16GB class:** the 5060 Ti 16 GB holds about 60 FPS at 1440p High with about 80% internal resolution. Treating the 9060 XT as roughly equal is general knowledge (video 203 quotes TechPowerUp only for the 9060 XT vs the RTX 5060).
- The 9070 XT and 5070 Ti numbers per preset are in video 211; the official requirements in video 203.
