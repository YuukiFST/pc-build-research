# 294 · Hardware Unboxed: Forza Horizon 6, 47 GPUs

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Forza Horizon 6: 47 GPU Benchmark, 1080p, 1440p, 4K @ Extreme+RT, High+RT, Extreme & High
- **URL:** https://www.youtube.com/watch?v=oMQj1lVj56U
- **Date:** 2026-05-15 (40 min)
- **Transcript:** `sources/transcripts/20260515_forza-horizon-6-47-gpu-benchmark-1080p-1440p-4k-ex_oMQj1lVj56U/`
- **Captions:** auto-generated (`en-orig`). The RX 9070 is often "970", the RTX 5070 Ti "570 Ti"; the RX 9070 XT is also captioned "9070 Ti" and "RX 7900 XT", the RX 9070 "RX 7900", the 9060 XT "960 XC" and "9600 XT". Where only the sentence pattern identifies a card, the note says so; where it does not, the value is left out.
- **Sponsor:** AOC Q27G4SD QD-OLED monitor (skipped).
- Related: video 235 (Daniel Owen, RX 9070 XT vs RTX 5070 Ti and RX 9060 XT vs RTX 5060 Ti in this game), videos 219, 220, 224 and 225 (Daniel Owen 2026 suites with Forza Horizon 6), video 231 (8GB VRAM in 2026). HUB's own 8GB vs 16GB RTX 5060 Ti Forza video, cited at the start, is not recorded here.

## Test setup

- CPU: Ryzen 7 9800X3D (named in the 1440p High section). Memory not spoken.
- Built-in benchmark, "highly representative of actual gameplay"; it runs in overcast, rainy conditions.
- **Native** 1080p, 1440p and 4K; presets Extreme + RT (the maximum), High + RT, Extreme (no RT) and High; frame generation not tested.
- 47 GPUs (46 RT-capable; the RX 5700 XT runs only without RT). Ambient not spoken.
- The **RX 9070 GRE is absent**: it is not in the 47 cards (the RX 7900 GRE that appears is the RDNA 3 card).
- Earlier HUB finding quoted at the start: the game needs at least 12 GB of VRAM to get the most from it.

## Preset scaling (1440p native, RX 9070 XT vs RTX 5070 Ti)

| Preset | Average FPS lead | 1% low lead |
|---|---|---|
| Extreme + RT | 5070 Ti +4% | |
| Ultra + RT | 5070 Ti +13% | |
| High + RT | 5070 Ti +8% | |
| Extreme | 5070 Ti +13% | |
| Ultra | 5070 Ti +14% | |
| High | 5070 Ti +17% | 5070 Ti +5% |
| Medium | 5070 Ti +17% | tied (160-161 FPS each) |
| Low | 5070 Ti +13% | 9070 XT +11% |
| Very Low | 5070 Ti +8% | 9070 XT +12% |

- Steve suspects AMD has driver work to do here.
- **Upscaled** (DLSS vs FSR, Extreme + RT, 1440p): the 5070 Ti lead grows to 8-14%.

## Results for the build's cards (average FPS, native)

"—" means not spoken. The RX 9070 GRE 12GB is not tested.

| Card | E+RT 1080p | E+RT 1440p | E+RT 4K | H+RT 1080p | H+RT 1440p | H+RT 4K | Extreme 1080p | Extreme 1440p | Extreme 4K | High 1080p | High 1440p | High 4K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RX 9070 XT 16GB | 91 | — | — | 147 (a) | 120 | 84 | 136 | 117 | 90 (b) | 191 | 166 | 120 |
| RX 9070 16GB | — (+9% over RTX 5070) | about 60 | — | 141 | 115 | 79 | 132 | 112 | 85 (c) | 184 | 159 | 113 |
| RX 9060 XT 16GB | 57 | — | — | 105 | 78 | 51 | 95 | 77 | — (d) | 143 | 115 | 75 |
| RX 9060 XT 8GB | — | — | — | — | — | — (just below Arc B580's 47) | — | — | — | 143 | 115 | 75 |
| RTX 5070 12GB | — | 56 | — | about 141 (tied with RX 9070) | 106 | — (RX 9070 +10%) | — | 112 | — (RX 9070 +5%) | — | — (just below the 9070 XT) | — |
| RTX 5070 Ti 16GB | — (+9% over 9070 XT) | — (+4%, preset scaling) | — | 166 | — (+8% over 9070 XT) | 88 | 163 | 132 | 99 | — (e) | — (+17% over 9070 XT) | 134 |
| RTX 5060 Ti 16GB | 63 | mid-40s | — | 114 | 83 | 54 | 108 | 85 | 61 | 167 | 135 | — (f) |
| RTX 5060 Ti 8GB | — (16GB +40%) | — | — | — (16GB +21%) | — (16GB +14%) | — (16GB +20%) | 83 | 63 | 45 | — (16GB +27%) | — (16GB +25%) | — (f) |

- (a) Captioned "9070 Ti"; the next sentence calls it "the top-tier Radeon GPU" at 147, which is the 9070 XT.
- (b) The caption says the 5070 Ti leads the "RX 7900 XT" by 10%, then "the top Radeon GPU hit 90"; the RX 7900 XT itself is at 73 later in the same section.
- (c) Captioned "standard RX 7900", 85 FPS, edging the 7900 XTX and 5% over a "RTX 5700"; the pattern matches the RX 9070 in every other section.
- (d) A card captioned "RX 7600 XT 16GB" is "roughly 10% slower than the 16GB 5060 Ti" at 55 FPS, where every other section puts the RX 9060 XT 16GB; the RX 7600 XT itself is at 36 later in the same section. The auto-captions cut the name, so 55 stays out of the table.
- (e) Captioned "288 FPS", above the RTX 5080's 235; the auto-captions cut the number.
- (f) A card captioned "RTX 4060 Ti 16 GB" gets 89 and its 8GB sibling 78 (+14%), "a single frame shy of the RTX 4070"; later "the 16 GB version of the RTX 4060 Ti" ties the RTX 3060 Ti at 58. The two figures cannot both be the 4060 Ti, so the auto-captions cut a name; neither is assigned to the RTX 5060 Ti.
- Extreme + RT 1440p: the 7900 XTX loses 20% from 1080p and the RX 9070 loses 30%, so they tie at about 60.
- Extreme + RT 1080p: the RX 9060 XT 8GB and RTX 5060 Ti 8GB sit with the Arc B580 and RX 7700 XT just above 40 FPS (their figures are not spoken).
- High 1440p: the 9060 XT 16GB and 8GB tie at 115, "about 15% slower" than the 5060 Ti 16GB; Steve guesses the 9060 XT's full PCIe x16 link, unverified.

## Other cards (average FPS, native)

| Test | Figures |
|---|---|
| Extreme + RT 1080p | RTX 5090 157 (+38% over 4090, +45% over 5080); RTX 5080 108 (+9% over 5070 Ti); RX 7900 XT about RTX 4070, 12% behind 4070 Super; RTX 3080 48 (8% behind 4060 Ti 16GB); 5060 Ti 16GB about RTX 4070, 3090 and 7900 GRE |
| Extreme + RT 1440p | RTX 5090 120 (-24% from 1080p); RTX 4070 Ti Super 58; RTX 4070 Super 54; RX 7900 XT 52; mid-40s: 7900 GRE, 3090, 4070, 5060 Ti 16GB; mid-30s: 4060 Ti 16GB, 3080, 6950 XT, Arc B580; the rest about 30 or less |
| Extreme + RT 4K | RTX 5090 78 (about +40%); RTX 4090 56; RTX 5080 49; Balanced upscaling would make the 5070 Ti, 4080 Super and a card captioned "9070 Ti" playable (upscaled, inference by Steve) |
| High + RT 1080p | RTX 5090 215 (+30%, +22%); RTX 5080 176 (+6% over 5070 Ti); RTX 4090 166; RX 9070 +11% over 7900 XTX; RX 7900 XT 117; RTX 3080 96; Arc B580 91; only the RTX 2060 below 40 |
| High + RT 1440p | RTX 5090 193 (+39%, +40%); RTX 5080 138 (about the 4090; +7% over 5070 Ti); RX 7900 XTX 106; RX 7900 XT 96; RTX 4070 Super 95; RTX 4070 83 (tied with the 5060 Ti); RTX 3090 one frame above the 5060 Ti; RTX 3080 77 (+17% over 4060 Ti 16GB); a card captioned "Arc A580" 69; RX 6650 XT or better stays above 40; A580, RX 7600, RTX 3050 fall just short |
| High + RT 4K | RTX 5090 142 (+29%, +48%); RTX 5080 96 (+9% over 5070 Ti); RX 7900 XTX 81; RX 7900 XT 70; RTX 4070 Super 67; RTX 3080 55 (+22% over 4060 Ti 16GB); a card captioned "Arc P580" 47; Arc B570, RTX 5060 or RX 6800 needed for 40; RTX 3070 and below struggle |
| Extreme 1080p | RTX 5090 204 (+26%, +19%); RTX 5080 172 (about +6% over 5070 Ti); 5070 Ti just ahead of RTX 4090; RX 9070 +12% over 7900 XTX; RX 7900 XT 108-109; Arc B580 83; RTX 3060 Ti 70; RX 7600 XT 64; RTX 3060 62; RTX 5050 50; RX 5700 XT 46 (+18% over RTX 2060); RTX 3050 and 2060 39 |
| Extreme 1440p | RTX 5090 187 (+34%, +32%); RTX 5080 142 (+8% over 5070 Ti); RX 7900 XTX 103; RX 7900 XT 94; RTX 3080 79; Arc B580 67; RTX 3060 Ti 55; RX 7600 XT 51; RTX 3060 48; RTX 5050 39 |
| Extreme 4K | RTX 5090 151 (+29%, +40%); RTX 5080 108 (+9% over 5070 Ti); RX 7900 XT and RTX 4070 Super 73; Arc B580 49; RTX 3060 Ti 38; RX 7600 XT 36; RTX 3060 35; RTX 5050 26 |
| High 1080p (CPU-bound at the top) | RTX 5090 244 (+13% over 4090, +4% over 5080); RTX 5080 235 (+3% over 5070 Ti); RX 9070 +16% over 7900 XTX; RX 7900 XT 148; Arc B580 121; RTX 3060 Ti 104; RTX 3060 95; RX 7600 XT 94; RTX 5050 87; every card above 60 |
| High 1440p | RTX 5090 241 (+24%, +18%); RTX 5080 205 (+5% over 5070 Ti); RX 7900 XTX and RTX 4070 Ti Super 141; RX 7900 XT 129; Arc B580 98; RTX 3060 Ti 79; RX 7600 XT and RX 7600 76; RTX 3060 73; RTX 5050 71; RTX 3050 52 |
| High 4K | RTX 5090 205 (+32%, +43%); RTX 4090 155; RTX 5080 143 (+7% over 5070 Ti); RX 7900 XTX and RTX 4070 Ti Super 111; RX 7900 XT and RTX 3090 79; a card captioned "Arc A580" and the RX 6800 64; RTX 3060 Ti 58; RTX 3060 51; RX 7600 XT 49; a card captioned "RTX 4050" 48, with Arc A750 and RX 7600; below 40: A580, RTX 2060, RX 6600, RTX 3050 |

## VRAM: 8GB against 16GB

| Test | RTX 5060 Ti 16GB lead over 8GB | RX 9060 XT 16GB vs 8GB |
|---|---|---|
| Extreme + RT 1080p | +40% (the conclusion says +14%) | not spoken |
| High + RT 1080p / 1440p / 4K | +21% / +14% / +20% | not spoken |
| Extreme 1080p / 1440p / 4K | +30% / +35% (85 vs 63) / +35% (61 vs 45) | not spoken |
| High 1080p / 1440p | +27% / +25% | tied (143, 115) |
| High 4K | see note (f) | tied (75) |

- Steve: at High the game "doesn't appear to require more than 8 GB", yet the 16GB 5060 Ti stays 25% faster; he puts it down to allocation and faster asset streaming.
- **Contradiction inside the video:** the conclusion gives the 16GB 5060 Ti +14% at 1080p Extreme + RT; the 1080p Extreme + RT section gives +40%.
- No 12GB card is shown hitting a limit; the RTX 5070 stays in its usual place.

## Ray tracing and settings (Steve, with Tim)

- The RTX 5060 Ti 16GB is almost 100% faster at Extreme than at Extreme + RT; in the benchmark the difference is hard to see.
- RT reflections matter in the city's glass buildings, less elsewhere; GI quality matters at sunset, less at midday.
- RT Low looks like screen-space reflections, so High + RT is "useless" (low GI and low RT reflections); **Extreme without RT** runs about as fast with better world detail and textures.
- Tim's optimisation guide follows the next day (not recorded).

## Creator's conclusions

- "A well-optimized game that really pushes the latest hardware", especially with RT.
- Use Extreme over High + RT.
- 16GB matters even where 8GB "shouldn't" be the limit.
- The Arc B580 is "a highly capable budget option even at 1440p".

## Relevance to the build

- **Answers in part the open item "RX 9070 GRE at 1080p in 2026 releases ... native ultra" for Forza Horizon 6:** the GRE is absent, but the brackets are here. At native 1080p Extreme + RT the 9060 XT 16GB gets 57 and the 9070 XT 91; at native 1080p Extreme (no RT) 95 and 136, with the RX 9070 at 132. The GRE sits between the 9060 XT and the 9070, so about 75-110 at 1080p Extreme is likely (inference). Bears on `games-2026.md` ("1080p: the GRE is enough, by inference").
- **Answers in part "which setting clears the 12GB limit":** the 12GB RTX 5070 shows no limit in HUB's benchmark at any preset, including 1440p Extreme + RT (56 FPS, against 60 for the 16GB RX 9070). Daniel Owen saw the GRE run out of VRAM at Extreme + RT and growing allocation at Extreme (video 225), and the 5070 strain over longer sessions (video 219). The short built-in benchmark may hide what longer play shows (inference). Bears on `games-2026.md` ("12GB falls short at 1440p max settings with RT").
- **contradicts** `games-2026.md` table row "Forza Horizon 6, Extreme, RT off | 80 (71 at launch) | 93 | 119 | 127": HUB gets 77 (9060 XT 16GB), 112 (RX 9070) and 117 (RX 9070 XT) at native 1440p Extreme, 5-8% below Daniel Owen. The 1440p Extreme + RT RX 9070 figure agrees (about 60 in both). The scenes differ (built-in benchmark vs his run).
- **Disagreement on the 9060 XT vs 5060 Ti 16GB:** at 1080p Extreme + RT, HUB has the 5060 Ti 10% ahead (63 vs 57); Daniel Owen has the 9060 XT 2 FPS ahead (56 vs 54, video 235). Their 9060 XT figures match.
- **RX 9070 XT vs RTX 5070 Ti:** the XT trails by 4% at the max preset and by 12-20% without RT, wider than `gpu.md`'s "within 4% of the RTX 5070 Ti at native 4K" (video 80); Steve suspects a driver issue. The XT pick is unchanged: the 5070 Ti costs 48% more (`gpu.md`).
- **Settings advice for the build:** Extreme without RT gives about the High + RT frame rate with better detail; at native 1440p that is 117 (9070 XT), 112 (RX 9070) and 77 (9060 XT 16GB).
