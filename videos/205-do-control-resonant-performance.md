# 205 · Daniel Owen: Control Resonant PC performance (RTX 5090, 5070 Ti, 5060 Ti, RX 9060 XT)

- **Channel:** Daniel Owen
- **Title:** Control Resonant PC Performance Tested
- **URL:** https://www.youtube.com/watch?v=peFSDCqzI8I
- **Date:** 2026-09-22, review code before launch (33 min)
- **Transcript:** `sources/transcripts/20260922_control-resonant-pc-performance-tested_peFSDCqzI8I/`
- **Captions:** auto-generated (`en-orig`). The RX 9060 XT is captioned "960 XT" or "960 XD", the RTX 5070 Ti once "570 Ti", the RTX 5060 Ti once "560 Ti". Only spoken numbers appear below; FPS are read loosely off the on-screen overlay while running around, not a repeatable benchmark run.
- **Sponsor:** none spoken.
- Same game: requirements in video 201 (and video 227), older PCs in video 204, RX 9070 XT vs RTX 5070 Ti per preset in video 199.

## Test setup

- GPUs: RTX 5090, RTX 5070 Ti, RTX 5060 Ti 16GB, RX 9060 XT 16GB. CPU, memory and drivers: not spoken in this video (video 199, same bench, uses a Ryzen 7 9800X3D).
- Review build without the day-one patch. Benchmark spot: a street the creator calls more demanding than typical but not the worst; an interior is heavier with path tracing, rooftops lighter.
- Presets: Ultra, High, Medium, Low, Handheld. RT presets: Low, Medium, High, Ultra. **RT Ultra (path tracing) needs DLSS Ray Reconstruction and RTX Mega Geometry and is locked on AMD**, which tops out at RT High.
- Only DLSS or FSR anti-aliasing, even at native (no TAA). FSR 4 is used on supported AMD GPUs.

## Results

| GPU | Output, preset, RT | Upscaling | FPS spoken |
|---|---|---|---|
| RTX 5090 | 4K Ultra, RT Ultra | Native | ~30-31 inside; upper 30s on the benchmark street; upper 40s to ~50 on a roof |
| RTX 5090 | 4K Ultra, RT Ultra | DLSS Performance | 90s average, dips into the 80s |
| RTX 5090 | 4K Ultra, RT Ultra | DLSS Quality | 69 |
| RTX 5090 | 4K Ultra, RT off | Native | well over 60, ~70 |
| RTX 5090 | 4K Low, RT off | Native | averaging in the 90s (captioned "'9s") |
| RTX 5070 Ti | 4K Ultra, RT Ultra | DLSS Performance | upper 40s to ~50; lower 40s in the interior |
| RTX 5070 Ti | 1440p Ultra, RT Ultra | DLSS Balanced | ~60 and above in the interior; mid-to-upper 60s outside |
| RTX 5070 Ti | 1440p Ultra, RT Medium | DLSS Balanced | over 90 |
| RTX 5070 Ti | 1440p Ultra, RT Medium | Native | ~50 |
| RTX 5070 Ti | 1440p Ultra, RT Low | Native | mid-50s |
| RTX 5070 Ti | 1440p Ultra, RT Low | DLSS Quality | ~80 |
| RTX 5070 Ti | 1440p Ultra, RT High | DLSS Quality | ~70 |
| RTX 5070 Ti | 1440p Ultra, RT off | DLSS Quality | upper 90s to 100, a little under 100 after a restart |
| RTX 5070 Ti | 1440p Ultra, RT off | Native (DLAA) | over 60 |
| RTX 5070 Ti | 1440p Low, RT off | Native | over 90, quick dips into the 80s |
| RTX 5060 Ti 16GB | 1440p Ultra, RT off | DLSS Balanced | dips into the 60s |
| RTX 5060 Ti 16GB | 1440p Ultra, RT off | DLSS Quality | mostly over 60, dips under 60 at zone transitions |
| RTX 5060 Ti 16GB | 1440p Ultra, RT off | Native | not spoken; "not such a good time" |
| RTX 5060 Ti 16GB | 1440p Ultra, RT Ultra | DLSS Performance | well below 60, over 40 |
| RTX 5060 Ti 16GB | 1440p Ultra, RT Medium | DLSS Performance | ~60, dips into the 50s |
| RTX 5060 Ti 16GB | 1440p Ultra, RT Low | DLSS Performance | holds ~60 |
| RTX 5060 Ti 16GB | 1440p Low, RT off | Native | ~50, not locked to 60 |
| RTX 5060 Ti 16GB | 1440p Low, RT off | DLSS Quality | well over 80, pushing 90 |
| RTX 5060 Ti 16GB | 1440p Handheld, RT off | Native | over 60 most of the time |
| RTX 5060 Ti 16GB | 1080p Low, RT off | Native | upper 70s, into the 80s |
| RTX 5060 Ti 16GB | 1080p Ultra, RT off | Native | around 60, dips into the 50s |
| RTX 5060 Ti 16GB | 1080p Medium, RT off | Native | mid-70s |
| RTX 5060 Ti 16GB | 1080p Ultra, RT Ultra | Native | ~30 |
| RTX 5060 Ti 16GB | 1080p Ultra, RT Ultra | DLSS Quality (720p internal) | ~50 |
| RTX 5060 Ti 16GB | 1080p Ultra, RT Medium | DLSS Quality | mid-60s, mostly over 60 |
| RTX 5060 Ti 16GB | 1080p Ultra, RT off | DLSS Quality | upper 70s, 80s at times |
| RX 9060 XT 16GB | 1440p Ultra, RT off | Native (FSR 4) | mid-40s (99% GPU use in AMD's overlay) |
| RX 9060 XT 16GB | 1440p Ultra, RT off | FSR Balanced | well over 60 |
| RX 9060 XT 16GB | 1440p Ultra, RT Medium | FSR Balanced (inference: setting kept from the row above) | mid-40s |
| RX 9060 XT 16GB | 1440p Low, RT off | Native | over 60 most of the time; dips at scene transitions |
| RX 9060 XT 16GB | 1080p Low, RT off | Native | 90s to ~100 |
| RX 9060 XT 16GB | 1080p Ultra, RT off | Native | mostly over 60 |
| RX 9060 XT 16GB | 1080p Ultra, RT off | FSR Quality | in the 80s |
| RX 9060 XT 16GB | 1080p Ultra, RT Medium | FSR Quality | mid-50s, dips a little under 50 |
| RX 9060 XT 16GB | 1080p Ultra, RT Low | FSR Quality | close to 60 |

## VRAM

| GPU | Settings | VRAM spoken |
|---|---|---|
| RTX 5060 Ti 16GB | 1440p Ultra native, RT off | almost 9 GB per process, ~10 GB allocated |
| RTX 5060 Ti 16GB | 1080p Ultra, RT Ultra, DLSS Quality | "well over 8 GB" |

- The creator concludes that native 1440p Ultra and 1080p path tracing would not run well on 8 GB cards.

## Other observations

- Chunky-looking fog (in a window, a screen corner) at every setting, native and RT off included.
- More distant pop-in than Alan Wake 2, worse at lower presets; Low cuts distant shadow quality but still looks good.
- Stutter and freezes after changing settings without a restart on the RTX 5070 Ti; a restart helped. Short FPS dips at zone transitions on every GPU.
- MSI Afterburner misreports GPU usage on AMD; AMD's overlay showed 99%.
- The 9060 XT seemed a little faster than the 5060 Ti at native Low 1440p (over 60 at Low vs needing Handheld on the 5060 Ti), not a like-for-like run, and FSR and DLSS have different overheads.

## Creator's conclusions

- Maxed at native it crushes even an RTX 5090, but that alone is not "unoptimized": the game scales down, and Low still looks good.
- It does not scale very low: modern hardware gets by at native on low settings, and higher settings need upscaling for most people.
- Path tracing is locked on AMD, which he calls disappointing (Alan Wake 2 allowed it).
- RTX 5070 Ti at 1440p: path tracing playable with DLSS Balanced (~60); RT High with DLSS Quality ~70.
- RTX 5060 Ti and RX 9060 XT: RT fits a 1080p output with Quality upscaling better than 1440p.
- Weak faces and characters, as in recent Remedy games. Movement and combat feel good.

## Relevance to the build

- **RX 9060 XT 16GB:** 1080p Ultra native mostly over 60, 80s with FSR Quality; 1440p Ultra needs FSR Balanced for 60+ (mid-40s native). A fit for the cheaper build at 1080p, with upscaling at 1440p.
- **16 GB matters:** 1440p Ultra native already allocates ~10 GB, and 1080p path tracing passes 8 GB. Against 8 GB cards (RTX 5060 Ti 8GB, RX 9060 XT 8GB), this supports the 16 GB picks. The 9070 GRE's 12 GB was not tested.
- **9070 GRE / RTX 5070 class:** not tested; video 199 covers the 9070 XT tier.
- Path tracing is Nvidia only. With RT Low or Medium, the AMD cards stay playable with upscaling (see video 199 for the 9070 XT).
