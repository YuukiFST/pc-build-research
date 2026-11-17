# 55 · Hardware Unboxed: Arc B580 vs RTX 4060, 50-game benchmark

- **Channel:** Hardware Unboxed (Steve)
- **Title:** Arc B580 vs. GeForce RTX 4060, 50 Game Benchmark
- **URL:** https://www.youtube.com/watch?v=zcvvUce6O0Q
- **Date:** 2025-01-15
- **Duration:** 21 min
- **Transcript:** `sources/transcripts/20250115_arc-b580-vs-geforce-rtx-4060-50-game-benchmark_zcvvUce6O0Q/` (auto-captions, `en-orig`)

## Context and caption notes

- Follow-up to HUB's B580 day-one review (12 games), testing 50 games.
- The Arc B580 is US$250 MSRP with 12 GB VRAM; the RTX 4060 has 8 GB.
- The B580's **CPU overhead issue** was found after the review and before this video: performance drops in CPU-limited games on a slower CPU such as the Ryzen 5 5600. This video does **not** test that; it uses a 9800X3D.
- The video is mostly charts. The narration gives percentages for most games but FPS for only a few, and it skips some games' numbers entirely. Missing values are "not stated" below.
- The auto-captions mangle some numbers:
  - "RTX 460" appears for RTX 4060 throughout.
  - "10p" and "108p" appear where context implies 1080p; recorded as 1080p with a flag.
  - Some percentages look like a doubled digit ("177%", "133%", "42 2%"). They are recorded as printed and flagged "illegible", not corrected.
- No temperature, power, noise or clock data in this video.

## Test setup

- CPU: **Ryzen 7 9800X3D** (chosen to remove the CPU bottleneck). No board, memory or driver versions stated.
- Resolutions: 1080p and 1440p.
- Quality settings named per game where stated (Black Ops 6 basic preset, Jedi Survivor max preset, Alan Wake 2 high with RT off, Hitman 3 highest preset without RT, Star Wars Outlaws ultra with default RT, Black Myth Wukong medium with RT off, Gears 5 ultra, Gotham Knights high, Returnal epic, Shadow of the Tomb Raider highest preset, F1 24 high).
- Fortnite measured after a few matches, once shader compilation finished.

## Per-game results (B580 relative to RTX 4060, positive = B580 faster)

| # | Game | 1080p | 1440p | B580 FPS / other notes |
|---|---|---|---|---|
| 1 | Fortnite (competitive settings) | Slower (no % stated) | Slower (no % stated) | B580 218 FPS at 1080p, 160 FPS at 1440p; "not better than the 4060" |
| 2 | Horizon Forbidden West | about +20% avg; 1% lows +42% (captions "42 2%", illegible) | **+56% avg, 1% lows +113%** | 4060's 8 GB to blame; 4060 "a stuttery mess" at 1440p |
| 3 | Remnant 2 | +7% | +18% | Needs upscaling or lower settings for 60+ FPS |
| 4 | Rainbow Six Siege | **-22%** | -7% | |
| 5 | Assassin's Creed Mirage | -14% | -8%; 1% lows down nearly 20% | |
| 6 | Call of Duty Black Ops 6 (basic preset) | **-22%** | **-21%** | |
| 7 | Ratchet & Clank Rift Apart | +15% | +16% | |
| 8 | The Last of Us Part I (ultra) | not stated | **+29% avg, 1% lows +110%** | 12 GB enough at 1440p ultra |
| 9 | Counter-Strike 2 | slower; captions "177% at 10p" (illegible) | -9%; 1% lows higher on B580 | |
| 10 | Star Wars Jedi Survivor (max preset) | +7% | +16% | B580 79 FPS 1080p, 51 FPS 1440p |
| 11 | Baldur's Gate 3 | -6% | -5% | B580 81 FPS at 1080p |
| 12 | Indiana Jones and the Great Circle | +2% avg; **1% lows +56%** | "much the same" as 1080p (no number) | 4060 runs out of 8 GB |
| 13 | F1 24 (high preset) | about tied ("not really any faster") | about tied | High refresh even at 1440p |
| 14 | Forza Horizon 5 | +6% | +10%; 1% lows less consistent | B580 109 FPS at 1080p |
| 15 | Resident Evil 4 | +8% | faster; captions "133%" (illegible) | Well above 60 FPS at 1440p |
| 16 | Starfield | much slower (no % stated) | much slower (no % stated) | "Shockingly bad" 1% lows; arguably not playable |
| 17 | The Callisto Protocol | +6% | +12% | |
| 18 | Alan Wake 2 (high, RT off) | -9% | not stated | B580 43 FPS at 1080p (captions "10p") |
| 19 | Cyberpunk 2077 | +15% | **+29%** | |
| 20 | Far Cry 6 | not stated | not stated | Average looks decent; poor 1% lows, bad frame consistency on B580 |
| 21 | Spider-Man Remastered | +20% | +25% | |
| 22 | Avatar: Frontiers of Pandora | +3% | +7%; 1% lows +17% | |
| 23 | Hitman 3 (highest, no RT) | +12% | **+27%** | B580 145 FPS at 1080p |
| 24 | Dying Light 2 | faster; captions "177%" (illegible) | +25% | |
| 25 | Hogwarts Legacy | tied | +11% | 1440p: 53 vs 59 FPS (4060 vs B580) |
| 26 | A Plague Tale: Requiem | +20% | +24% | B580 77 FPS at 1080p |
| 27 | Dragon Age: The Veilguard | -15% | +8% | 1080p loss attributed to CPU overhead (captions "10p") |
| 28 | War Thunder | +7% | +16% | "Should have no issue at 4K" |
| 29 | Space Marine 2 | -16% | +6% | 1440p barely lowers B580 FPS; attributed to CPU overhead |
| 30 | Star Wars Outlaws (ultra, RT on by default) | +18% | not stated | B580 40 FPS at 1080p (captions "10p") |
| 31 | Assetto Corsa Competizione | -20% | -25% | Unusual: B580 usually gains at 1440p |
| 32 | Black Myth: Wukong (medium, RT off) | +20% | **+45%** | B580 79 FPS 1080p, 64 FPS 1440p |
| 33 | Borderlands 3 | +11% (captions "108p") | +7% | Narration calls the 1440p margin "becoming quite substantial", which conflicts with 7%; recorded as printed |
| 34 | Total War: Warhammer III | +7% | +9% | |
| 35 | Delta Force | faster avg (no % stated) | not stated | Poor 1% lows / frame times on B580 |
| 36 | Dragon's Dogma 2 | -22% | -17% | B580 61 FPS at 1080p; inconsistent frame times |
| 37 | Gears 5 (ultra) | **-34%** | **-31%** | Rerun to confirm; worst result |
| 38 | God of War Ragnarök | -14%; similar 1% lows | +3%; similar 1% lows | |
| 39 | Gotham Knights (high) | about tied | about tied | |
| 40 | Halo Infinite | **-31%** | -24% | |
| 41 | Homeworld 3 | -22%; 1% lows -37% | slower; captions "133%" (illegible) | Creator suspects CPU overhead |
| 42 | Horizon Zero Dawn | -11% | +8% | Similar 1% lows |
| 43 | Hunt: Showdown 1896 | high avg (no % stated) | not stated | Constant severe stutter every few seconds on B580; "technically not a pass" |
| 44 | Microsoft Flight Simulator 2024 | -17% | not stated | Both under 30 FPS at 1080p; 1440p "out of the question" |
| 45 | Returnal (epic) | +14% | +22% | |
| 46 | The Riftbreaker | +14% | +20% | |
| 47 | Rocket League | -7% | -16% | |
| 48 | Shadow of the Tomb Raider (highest) | -6% | +5% | |
| 49 | S.T.A.L.K.E.R. 2 | -15% | -10% | |
| 50 | Skull and Bones | **fail** | **fail** | B580 crashes loading a level; Intel aware |

## Averages and value

| Metric | 1080p | 1440p |
|---|---|---|
| Day-one review, 12 games | B580 +7% | B580 +14% |
| This video, 50 games | **B580 -1%** | **B580 +5%** |
| Without Hunt: Showdown | B580 -2% | not stated |
| Without MSFS 2024 | not stated | B580 +7% |

| Value metric (cost per frame, US$250 MSRP B580) | Result |
|---|---|
| Day-one review | B580 27% better value than RTX 4060 |
| This video (9800X3D) | B580 about 21% better value |
| With a Ryzen 5 5600 instead | Value "would go down the toilet" (no number) |

## Creator's conclusions

- Over 50 games the B580 and RTX 4060 are much closer than the 12-game review showed; Arc results are "still a bit all over the place", often due to CPU overhead.
- Worst titles for Arc: Gears 5, Halo Infinite, Rainbow Six Siege, Black Ops 6, Homeworld 3, Starfield; Hunt: Showdown stutters; Skull and Bones does not load.
- The 4060's 8 GB causes very bad 1% lows in several titles (Horizon Forbidden West, The Last of Us, Indiana Jones); the B580's 12 GB "goes a long way in saving this product".
- Testing was "almost issue free": a few frame-pacing problems and one game that does not run. Arc drivers "have come a long way".
- HUB still wants a **20% discount** over RX 7600 / RTX 4060 to offset the higher risk of issues; with a weak CPU that discount may not hold.
- Under US$300 there is "no better choice than the B580", **if** it sells at US$250 (mostly it does not) and it is paired with a decent CPU.
- Availability and regional pricing are the main problems; it is much less compelling in Australia than in the US.

## Relevance to the build

- At 1080p the B580 only ties the RTX 4060 (-1%) even with a 9800X3D; at 1440p it is +5%. Its lead is mostly a VRAM story (8 GB 4060 collapses in some titles).
- **CPU overhead:** these numbers are a best case. A budget build with a Ryzen 5 5600-class CPU will lose more, mostly at 1080p (Dragon Age, Space Marine 2 and Homeworld 3 already show it here). Pair the B580 only with a strong CPU, or prefer another card for a budget CPU (inference from the creator's statements).
- Game library matters: competitive titles (Siege -22%, Black Ops 6 -22%, CS2 slower, Rocket League -7/-16%) favour the 4060.
- Prices are US MSRP, January 2025; HUB says US$250 was rarely available. Check Brazilian street prices before using the value numbers.
- No GPU temperature or power data, so the 40°C-room margin cannot be judged from this video.
