# 79 · Hardware Unboxed: Ryzen 7 5800X3D CPU/GPU scaling (RTX 5090, 5080, RX 9070, RX 9060 XT)

- **Channel:** Hardware Unboxed (Steve)
- **Title:** CPU/GPU Scaling: Ryzen 7 5800X3D (RTX 5090, 5080, RX 9070 & 9060 XT)
- **URL:** https://www.youtube.com/watch?v=aYYVz4q-Rt8
- **Date:** 2025-08-04 (26 min)
- **Transcript:** `sources/transcripts/20250804_cpu-gpu-scaling-ryzen-7-5800x3d-rtx-5090-5080-rx-9_aYYVz4q-Rt8/`
- **Captions:** auto-generated (`en-orig`).
- **Sponsor:** Asus TUF Gaming B850 Plus WiFi (sponsor read: 14x 80A Vcore power stages, verified with DDR5-8000).

## Test setup

- CPUs: Ryzen 7 5800X3D (AM4) against Ryzen 5 5600 (AM4), Ryzen 5 7600X (AM5) and Ryzen 7 9800X3D (AM5).
- GPUs: GeForce RTX 5090, RTX 5080, Radeon RX 9070, Radeon RX 9060 XT 16GB.
  The captions write "RX970" and "960 XT6 GB" / "960 XT 16 GB"; these are the RX 9070 and RX 9060 XT 16GB named in the title.
  The RX 9070 was included because it is popular; the 9060 XT 16GB because it looked like "the best value choice right now" (August 2025).
- Four games: Rainbow Six Siege, Kingdom Come: Deliverance 2, Marvel Rivals, Space Marine 2.
- Two presets (medium, ultra) x three resolutions (1080p, 1440p, 4K) x four GPUs = 48 data points per game, each a 3-run average.
- Memory kits, timings, board and BIOS are not spoken.
- FPS charts are on screen; the narration speaks mostly percentage gaps and only a few FPS values. Only spoken numbers appear below.
- No prices, power or temperature numbers are given.

## Rainbow Six Siege

| Preset / res | GPU | Result spoken |
|---|---|---|
| Medium 1080p | RTX 5090 | 5800X3D +15% vs 5600; -13% vs 7600X |
| Medium 1080p | RTX 5080 | Similar to the 5090 result |
| Medium 1080p | RX 9070 | 5800X3D roughly matches the 7600X |
| Medium 1080p | RX 9070 vs RTX 5090 | CPUs run faster on the slower Radeon: 7600X +10%, 5800X3D +25%, 5600 +32% (337 to 446 FPS), "highly repeatable" |
| Medium 1440p | RTX 5090 | 5800X3D -7% vs 7600X, -31% vs 9800X3D, +14% vs 5600 |
| Medium 1440p | RTX 5080 | Mostly GPU limited: 5800X3D -4% vs 7600X, -7% vs 9800X3D |
| Medium 1440p | RX 9070, 9060 XT 16GB | Identical across CPUs (GPU limited) |
| Medium 4K | all | GPU limited in all cases; AM5 adds no frames |
| Ultra 1080p | RTX 5090 | 5800X3D -8% vs 7600X |
| Ultra 1080p | RTX 5080 | 5800X3D -3% vs 7600X |
| Ultra 1440p | RTX 5080, RX 9070, 9060 XT | GPU limited |
| Ultra 1440p | RTX 5090 | 5800X3D -4% vs 7600X, -8% vs 9800X3D |
| Ultra 4K | RTX 5090 | Ryzen 5 5600 matches the 9800X3D |

- The creator ties the Radeon gain to GeForce driver overhead in CPU-limited DirectX 12 games, which he first measured 4 years earlier at over 20%.
- The RX 9070 exceeds 446 FPS with the 7600X and 9800X3D, so a 9070 XT would not have changed the 5600 result.
- The ultra preset is captioned "Ultra Plus" once; the rest of the video says ultra.

## Kingdom Come: Deliverance 2

| Preset / res | GPU | Result spoken |
|---|---|---|
| Medium 1080p | RTX 5090 | 5800X3D +9% vs 7600X, -26% vs 9800X3D, +39% vs 5600 |
| Medium 1080p | RTX 5080 | GPU limited: 5800X3D -6% vs 9800X3D, +33% vs 5600 |
| Medium 1080p | RX 9070 / 9060 XT 16GB | Largely / 100% GPU limited |
| Medium 1440p | RTX 5090 | 5800X3D -14% vs 9800X3D, +36% vs 5600 |
| Medium 1440p | RTX 5080 | All four CPUs similar on average; 9800X3D 1% lows still strong |
| Medium 1440p | RX 9070, 9060 XT 16GB | 100% GPU limited |
| Medium 4K | RTX 5090 | 5800X3D -4% vs 9800X3D |
| Medium 4K | RTX 5080, RX 9070, 9060 XT | 100% GPU limited |
| Ultra 1080p | RTX 5090 | 5800X3D -8% vs 9800X3D |
| Ultra 1080p | RTX 5080 | Both X3D chips very similar |
| Ultra 1440p | RTX 5090 | 5800X3D -3% vs 9800X3D |
| Ultra 4K | RTX 5080, RX 9070, 9060 XT | Identical |

## Marvel Rivals

| Preset / res | GPU | Result spoken |
|---|---|---|
| Medium 1080p | RTX 5090 | 5800X3D -7% avg and -14% 1% lows vs 7600X; +36% vs 5600; -33% vs 9800X3D |
| Medium 1080p | RTX 5080 | 9800X3D capped at 183 FPS; 5800X3D -8% vs 9800X3D, +42% vs 5600 |
| Medium 1080p | RX 9070 | 5800X3D, 7600X and 9800X3D neutralized (GPU bottleneck) |
| Medium 1440p | RTX 5090 | 5800X3D -5% vs 7600X, -19% vs 9800X3D |
| Medium 1440p | RTX 5080, RX 9070, 9060 XT | Same performance for the three faster CPUs |
| Medium 4K | RTX 5090 | No difference among 5800X3D, 7600X, 9800X3D; 5800X3D up to +23% vs 5600 |
| Ultra 1080p | RTX 5090 | 5800X3D +32% vs 5600, -8% vs 7600X, -24% vs 9800X3D |
| Ultra 1080p | RTX 5080 | 9800X3D, 7600X, 5800X3D within a few frames |
| Ultra 1440p | RTX 5090 | 5800X3D +34% vs 5600, -6% vs 7600X, -10% vs 9800X3D |
| Ultra 1440p | RTX 5080 | GPU limited at 94 FPS; no difference among the three faster CPUs |
| Ultra 1440p | RX 9070, 9060 XT | Fully GPU limited |
| Ultra 4K | RTX 5090 | 5800X3D = 9800X3D, limited to about 90 FPS |

## Space Marine 2 (very CPU heavy)

| Preset / res | GPU | Result spoken |
|---|---|---|
| Medium 1080p | RTX 5090 | 5800X3D -2% vs 7600X (both about 90 FPS); 9800X3D 130 FPS, so 5800X3D -31% |
| Medium 1080p | RTX 5080 | Similar margins |
| Medium 1080p | RX 9070 | 5600 -11% vs 5800X3D (was -18% on the RTX 5080, from GeForce overhead) |
| Medium 1080p | 9060 XT 16GB | 5800X3D still +13% vs 5600, -22% vs 9800X3D |
| Medium 1440p | RTX 5090 / 5080 | 5800X3D about = 7600X; +27% vs 5600; -30% vs 9800X3D |
| Medium 1440p | RX 9070 | 5800X3D +9% vs 5600; -11% vs 7600X (unexpected) |
| Medium 1440p | 9060 XT 16GB | 5800X3D, 7600X, 9800X3D identical (GPU limited) |
| Medium 4K | RTX 5090 | 5800X3D +32% vs 5600, -31% vs 9800X3D |
| Medium 4K | RTX 5080 | 9800X3D limited to 104 FPS; 5800X3D -16% vs it, +32% vs 5600 |
| Medium 4K | RX 9070, 9060 XT | 100% GPU limited |
| Ultra 1080p | RTX 5090 | 5800X3D about 90 FPS, same as 7600X; +22% vs 5600; -31% vs 9800X3D |
| Ultra 1080p | 9060 XT 16GB | GPU limited at about 82 FPS |
| Ultra 1440p | RTX 5090 | 5800X3D +24% vs 5600, -28% vs 9800X3D; similar on the 5080 |
| Ultra 1440p | RX 9070 | 5800X3D +23% vs 5600, -16% vs 9800X3D |
| Ultra 4K | RTX 5090 | 5800X3D +33% vs 5600, -26% vs 9800X3D |
| Ultra 4K | RTX 5080 | 5800X3D -5% vs 9800X3D, +21% vs 5600 |
| Ultra 4K | RX 9070, 9060 XT | Heavily GPU limited |

- The captions once call the 5800X3D "the Zen 4-based X3D processor"; the 5800X3D is Zen 3 (general knowledge), so this is a slip of speech or captions.

## 4-game average (geomean)

The creator notes four games make the average of limited use.

| Preset / res | GPU | 5800X3D vs 7600X | vs 9800X3D | vs 5600 |
|---|---|---|---|---|
| Medium 1080p | RTX 5090 | -3% avg, -6% 1% lows | almost -30% | +28% |
| Medium 1080p | RTX 5080 | similar to 5090 | -19% | not spoken |
| Medium 1080p | RX 9070 | matches | -9% | up to +21% |
| Medium 1080p | 9060 XT 16GB | not spoken | -6% | +4% |
| Medium 1440p | RTX 5090 | roughly matches | -24% | +30% |
| Medium 1440p | RTX 5080 | not spoken | -10% | not spoken |
| Medium 1440p | RX 9070 | not spoken | -9% | not spoken |
| Medium 1440p | 9060 XT 16GB | equal | equal | equal |
| Medium 4K | RTX 5090 | "7600X-like" | -10% | +14% |
| Medium 4K | RTX 5080 | not spoken | -4% | +7% |
| Medium 4K | RX 9070, 9060 XT | 100% GPU limited | | |
| Ultra 1080p | RTX 5090 | -3% avg (5800X3D 170 FPS), -6% 1% lows | -23% | +30% |
| Ultra 1080p | RTX 5080 | basically matches | -11% | +21% |
| Ultra 1080p | RX 9070 | not spoken | -9% | +6% |
| Ultra 1080p | 9060 XT 16GB | little to no difference | | |
| Ultra 1440p | RTX 5090 | -3% avg, -6% 1% lows | -13% avg, -17% 1% lows | almost +30% |
| Ultra 1440p | RTX 5080 | not spoken | -10% | +6% |
| Ultra 1440p | RX 9070 | 10% spread slowest to fastest CPU, 5800X3D in the middle | | |
| Ultra 1440p | 9060 XT 16GB | 100% GPU limited | | |
| Ultra 4K | RTX 5090 | not spoken | -8% | +10% |
| Ultra 4K | RTX 5080 / RX 9070 / 9060 XT | mostly / 100% GPU limited | | |

## Creator's conclusions

- The 5800X3D is "still an extremely capable CPU", ideal up to an RTX 5080 or 4090, and for most single-player games even an RTX 5090.
- In gaming it is roughly equal to the Ryzen 5 7600X.
- The 5800X3D and 5700X3D are an "amazing upgrade" for AM4 owners: almost 30% over a Ryzen 5 5600 when CPU limited.
- A 5600 can limit performance enough to disappoint even with an RX 9070; 5600 owners with a new GPU should consider a 5700X3D/5800X3D (whichever is cheaper) or AM5.
- Upgrading from a 5800X3D only makes sense to a 7800X3D or 9800X3D, with a high-end GPU or low settings.
- DDR5 seemed to give the 7600X better 1% lows in some games, so the 7600X "may age better"; the captions say "than the 7800 X3D" here, where the context compares with the 5800X3D (likely a slip).
- GeForce driver overhead persists in CPU-limited DX12 games: Radeon GPUs lifted slower CPUs by up to 32%.

## Relevance to the build

- Supports the AM4 alternative: the 5800X3D is about a 7600X in games (-3% avg, -6% 1% lows in the 4-game geomean), in line with videos 31 and 33.
  The 5700X3D is the binned, slower part (creator) and was about 5% behind the 5800X3D in video 31.
- At the build's GPU tier (RX 9070 / 9060 XT 16GB), 1440p was GPU limited in almost every case, so AM4 X3D vs AM5 7600-class gives the same FPS there.
  At 1080p with an RX 9070, the 5800X3D matched the 7600X on average; Space Marine 2 still separated CPUs.
- The 7500F/7600 performs close to the 7600X in games (videos 19, 34), so the 7600X results stand in for them (inference).
- Avoid a Ryzen 5 5600-class CPU even with an RX 9070: up to about 30% slower when CPU limited. Matches video 01's warning about the Ryzen 5 5500.
- GeForce overhead on slower CPUs (up to 32% here) supports Radeon picks for a mid-range CPU; video 15 says AMD has the lowest overhead.
- The 7600X's DDR5 1% lows and the AM5 upgrade path favor AM5 if prices are close; AM4 wins only on total platform cost in Brazil (open item).
- No power or temperature data. For a 40°C room, the CPU choice does not change heat much at these GPU tiers (inference; no measurements here).
- No prices given; Brazilian prices for the 5700X3D/5800X3D vs 7500F/7600 + B850 + DDR5 must be checked.
