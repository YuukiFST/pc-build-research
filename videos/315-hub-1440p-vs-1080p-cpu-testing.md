# 315 · Hardware Unboxed: 1080p vs 1440p (native and DLSS Quality) CPU testing, 9800X3D vs 5800X3D vs 3800X

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Gamers Are Wrong About 1440p vs 1080p CPU Benchmarking
- **URL:** https://www.youtube.com/watch?v=_Ik-g61Q_Gc
- **Date:** 2026-04-18
- **Duration:** 31 min
- **Transcript:** `sources/transcripts/20260418_gamers-are-wrong-about-1440p-vs-1080p-cpu-benchmar__Ik-g61Q_Gc/`
- **Captions:** auto-generated (`en-orig`, unedited)
- **Sponsor:** AOC Q27G40ZDF QD-OLED monitor, 27", 1440p 240 Hz, below AU$600 (skipped).

## Question

Does testing CPUs at 1440p (native, or with DLSS Quality upscaling) tell a buyer anything the 1080p CPU-limited data does not?
Prompted by a channel poll in which 56% asked for 1440p CPU data; a second poll found 64% of 1440p players use upscaling.

## Test setup

- CPUs: Ryzen 7 9800X3D, Ryzen 7 5800X3D, Ryzen 7 3800X.
- GPU: RTX 5090 in every test.
- Three configurations per game: native 1080p, native 1440p, 1440p with DLSS Quality. Two presets per game (a maxed preset and medium).
- Most FPS values are on screen only; the tables hold what is spoken. Upscaled results are labelled "1440p DLSS Q" (upscaled).

## Upscaling base resolutions at 1440p (as stated)

| Mode | Base render resolution |
|---|---|
| Quality | 960p |
| Balanced | 835p |
| Performance | 720p |
| 4K Performance (for comparison) | 1080p |

## Results per game

| Game, preset | Configuration | Spoken result |
|---|---|---|
| Battlefield 6, Overkill | 1080p | 9800X3D +8% vs 5800X3D (GPU-limited), +106% vs 3800X; 5800X3D +90% vs 3800X |
| Battlefield 6, Overkill | native 1440p | 3800X 102 FPS; RTX 5090 caps everything at 103 FPS |
| Battlefield 6, Overkill | 1440p DLSS Q (upscaled) | 5800X3D +53% vs 3800X; GPU cap 158 FPS |
| Battlefield 6, Medium | all three | 9800X3D about +32% vs 5800X3D, 5800X3D about +47% vs 3800X, at every resolution |
| Marvel Rivals, Ultra | 1080p | 9800X3D +23% vs 5800X3D, +90% vs 3800X; some GPU limit on the 9800X3D |
| Marvel Rivals, Ultra | 1440p DLSS Q (upscaled) | 9800X3D margin over 5800X3D grows to 29%; 9800X3D +2.5% vs native 1080p; 164 FPS avg |
| Marvel Rivals, Ultra | native 1440p | GPU cap 133 FPS; 9800X3D +6% vs 5800X3D, +58% vs 3800X (was +90% at 1080p) |
| Marvel Rivals, Medium | native 1440p | GPU cap rises from 133 to 210 FPS (almost +60%); 9800X3D +27% vs 5800X3D, +88% vs 3800X; 3800X 112 FPS avg |
| Marvel Rivals, Medium | 1080p vs 1440p DLSS Q (upscaled) | 9800X3D vs 5800X3D: +40% at 1080p, +52% upscaled (9800X3D absorbs the DLSS overhead better); 9800X3D over 250 FPS |
| Baldur's Gate 3, Ultra | all | 3800X 79 FPS avg, 55 FPS 1% low |
| Baldur's Gate 3, Ultra | native 1440p | 5800X3D +71%, 9800X3D +162% vs 3800X |
| Baldur's Gate 3, Ultra | 1080p | 5800X3D +85%, 9800X3D +186% vs 3800X |
| Baldur's Gate 3, Medium | 1080p / native 1440p / 1440p DLSS Q (upscaled) | 9800X3D vs 5800X3D +50% / +43% / +48%; 9800X3D +165% vs 3800X at 1440p; 9800X3D 228 FPS |
| Cyberpunk 2077 Phantom Liberty, RT | native 1440p | 94 FPS; 9800X3D +3% vs 5800X3D, +24% vs 3800X |
| Cyberpunk 2077 Phantom Liberty, RT | 1440p DLSS Q (upscaled) | 9800X3D +88% vs 3800X, +28% vs 5800X3D; average "from just 112 FPS up to 143 FPS" (the audio does not say which configuration the 112 belongs to); the 9800X3D is faster upscaled than at native 1080p |
| Cyberpunk 2077 Phantom Liberty, RT | 1080p | 9800X3D +13% vs 5800X3D |
| Cyberpunk 2077 Phantom Liberty, Medium | all | CPU-limited, same at 1080p and 1440p |
| Space Marine 2, Ultra and Medium | all | CPU-limited, 1440p about equal to 1080p |
| Assetto Corsa Competizione, Epic and Medium | all | 9800X3D over 200 FPS, at least +50% vs 5800X3D; identical at 1080p and 1440p |
| Spider-Man 2, Ultimate RT | 1080p | 9800X3D +44% vs 5800X3D; 5800X3D +29% vs 3800X; unchanged at 1440p native and upscaled; RTX 5090 renders at least 104 FPS |
| Spider-Man 2, lower settings | — | 3800X about 120 FPS avg, 1% lows struggle to pass 90 FPS; 5800X3D over +50% |
| Horizon Zero Dawn Remastered, Very High and Medium | all | 1080p and 1440p virtually identical |
| Crimson Desert, Cinematic | all | 3800X cannot pass 85 FPS avg at any resolution |
| Crimson Desert, Medium | all | up to +5% vs Cinematic on all three CPUs (CPU-limited) |

Spider-Man 2: for the 3800X to become GPU-limited the GPU would have to drop to about an RTX 5060 Ti; any GPU rendering over 70 FPS in that test leaves the 3800X 100% CPU-limited.

## Averages (maxed preset)

| Comparison | 1080p | native 1440p | 1440p DLSS Q (upscaled) |
|---|---|---|---|
| 9800X3D vs 5800X3D | +33% | +27% | +36% |
| 5800X3D vs 3800X | +62% | +44% | not stated |

With the medium preset, the margins do not change between 1080p and 1440p (largely CPU-limited).

## Other numbers mentioned

| Item | Value |
|---|---|
| Creator's own floor in Battlefield 6 | 140 FPS; ideally about 200 FPS in competitive shooters |
| Rainbow Six Siege example | 5800X over 300 FPS, 9800X3D over 500 FPS |
| Why HUB dropped 720p | margins did not change from 1080p; some 720p results regressed by a few FPS on modern GPUs |

## Creator's conclusions

- 1440p CPU data adds nothing the 1080p CPU-limited data does not show, and can mislead by capping results at the GPU limit.
- The useful number is the frame rate a CPU can deliver: decide your target (60, 120, 140+ FPS), then pick the CPU that reaches it.
- With DLSS Quality at 1440p the render resolution is below 1080p, so 1080p CPU data is the relevant one for most 1440p players.
- A GPU-limited result does not make a faster CPU pointless; it only shows that configuration's cap.

## Relevance to the build

- The user plays at 1080p, 1440p at most, and judges GPUs on native rendering: at native 1440p maxed, the RTX 5090 already caps several games (Battlefield 6 Overkill 103 FPS, Marvel Rivals Ultra 133 FPS, Cyberpunk RT 94 FPS), so CPU differences shrink there; at medium settings the CPU margins stay the same at 1440p.
- Supports keeping CPU picks on 1080p CPU-limited data (methodology; no new part measured).
- The 5800X3D (AM4) to 9800X3D gap is +33% at 1080p and +27% at native 1440p maxed, relevant to the AM4 build D vs AM5 builds; the 5500X3D is slower than the 5800X3D (video 02), so its gap would be larger (inference).
- Related: videos 66 and 194 (9800X3D at 4K), video 171 (CPU/GPU scaling).
