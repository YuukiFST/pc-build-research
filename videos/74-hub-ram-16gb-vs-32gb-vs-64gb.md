# 74 · Hardware Unboxed: how much RAM gamers need, 16GB vs 32GB vs 64GB

- **Channel:** Hardware Unboxed (Steve)
- **Title:** How Much RAM Do Gamers Need, 2x8 16GB vs. 2x16 32GB vs. 2x32 64GB
- **URL:** https://www.youtube.com/watch?v=Bj5v52R4qnk
- **Date:** 2025-12-30 (14 min)
- **Transcript:** `sources/transcripts/20251230_how-much-ram-do-gamers-need-2x8-16gb-vs-2x16-32gb_Bj5v52R4qnk/`
- **Captions:** auto-generated (`en-orig`).

## Test setup

- Steve's personal gaming PC: a 3-year-old Windows 11 install with games and applications, presented as a real-world, well-maintained system rather than a fresh install.
- Background load during every test: Chrome with 6 tabs, Discord and hardware monitoring software.
- CPU: Ryzen 7 9800X3D. GPU: GeForce RTX 5090 (main tests).
- Resolution: 4K, generally maximum quality settings (Cyberpunk 2077 also at the medium preset).
- Memory: one 64 GB DDR5 kit (2x32). Smaller capacities simulated with MSConfig's "maximum memory" option, so timings, frequency and ranks stay identical across 8, 16, 32 and 64 GB.
  - The captions garble the list as "8,6 32, and of course, 64 GB"; the title and the rest of the video make clear it is 8, 16, 32 and 64 GB.
  - Kit speed and timings are not spoken.
- The video shows FPS and 1% low charts on screen, but the narration speaks no FPS values for the RTX 5090 tests.
  Only the numbers below are spoken; the per-game FPS are not in the transcript.
- VRAM section: Marvel Rivals with an unnamed 8 GB GPU, and Spider-Man 2 with the 8 GB and 16 GB "Radeon RX 960 XT" (captions; almost certainly the RX 9060 XT, inference).

## Per-game results (RTX 5090, 4K)

| Game | Peak RAM used (GB) | 8 GB | 16 GB | 32 / 64 GB |
|---|---|---|---|---|
| Marvel Rivals | 18 (32 and 64 GB configs) | Very poor, frequent frame-time stutters | Virtually identical to 32/64 (some data paged out) | Baseline |
| Borderlands 4 | up to 18 | Horrible; average looks decent, 1% lows hit | About as good as 32/64 | Baseline |
| Stalker 2 | up to 18 (64 GB); just under 17 (32 GB config); 14 (16 GB config) | Poor frame times | Similar average and 1% lows | Baseline |
| Mafia: The Old Country | needs about 20 | Will not work | **Really terrible, poor frame times** | Needed: "24 to 32 GB kit" |
| Arc Raiders | not spoken | Playable, minimal stuttering | Optimal | No gain |
| Space Marine 2 | not spoken | Stats look fine but misleading: high-res textures replaced with low-res, muddy ones | Fine; no real difference vs 32 | No gain |
| Battlefield 6 (extreme preset) | 11 (16 GB config); up to 14 (64 GB config) | Plays reasonably well | Fine | No gain stated; heavy VRAM use, so cards under 16 GB VRAM push RAM use up |
| Black Myth: Wukong | not spoken | Somewhat playable, fairly frequent stutter | Perfectly fine | No improvement |
| Clair Obscur: Expedition 33 | max 13 | Playable with periods of stutter | Optimal | Unnecessary |
| Cyberpunk 2077 Phantom Liberty (ultra) | never reached 15, even with 64 GB available | Mostly playable, occasional frame-pacing issues | Ideal, excellent | No gain |
| Cyberpunk 2077 Phantom Liberty (medium) | not spoken | Playable, some stutter | Full performance, no frame-time issues | Same trend as ultra |
| Doom: The Dark Ages | up to 13.5 | No-go, constant frame-time issues | Perfectly well | No real advantage |
| Kingdom Come: Deliverance 2 | up to 13.5 (32 and 64 GB configs) | Technically playable, frequent frame-pacing issues hurting 1% lows | Plays well | No gain stated |
| The Outer Worlds 2 | up to 15.5 (32 and 64 GB configs) | Mostly playable, frame-time issues | No issues | No gain stated |

- Mafia: The Old Country is the only one of the 13 games where 16 GB was not enough on the RTX 5090.

## 8 GB VRAM: system RAM demand rises

| Test | Number spoken |
|---|---|
| Marvel Rivals, 8 GB GPU vs RTX 5090 | Typical DRAM read bandwidth about +70% |
| Marvel Rivals, 8 GB GPU, 16 GB RAM | Data offloaded to the page file, horrible frame times |
| Marvel Rivals, 8 GB GPU, 8 GB RAM | Completely unusable (was somewhat usable with the 5090) |
| Marvel Rivals, 8 GB GPU, 32 GB RAM | Frame-time issues not fully avoided, but a lot better |
| Spider-Man 2, 16 GB RAM: RX 9060 XT 16 GB vs 8 GB | 16 GB card +35% average FPS, +70% 1% lows |
| Spider-Man 2, 16 GB RAM: DRAM read bandwidth | 16 GB card 15 GB/s average; 8 GB card 26 GB/s (73% higher) |
| Spider-Man 2, 32 GB RAM, 16 GB card | Performance much the same as with 16 GB RAM |
| Spider-Man 2, 32 GB RAM, 8 GB card | 1% lows over +60% vs 16 GB RAM |
| Spider-Man 2, 32 GB RAM, 8 GB card RAM use | 23 GB total, a little over 30% more than the 16 GB card |

## Prices (US$, late December 2025)

| Kit | Price |
|---|---|
| DDR5 2x8 GB (16 GB) | about $200 |
| DDR5 32 GB, similar quality | more like $350 ("almost twice the price") |

## Creator's conclusions

- With enough VRAM, most games still play perfectly well with 16 GB, especially multiplayer titles.
- 8 GB RAM is not viable: stutter in almost every game, broken textures in Space Marine 2.
- 32 GB is the real sweet spot and, at normal prices ("anytime in 2025"), he would not recommend buying a 16 GB DDR5 kit.
- Because of the DRAM pricing crisis, 16 GB is a viable money-saver for budget builds until prices recover; higher-end builds should pay for a decent 32 GB kit.
- Owners of 8 GB GPUs need a surplus of fast system RAM (32 GB) to soften VRAM spill-over, which defeats the point of a budget GPU.

## Relevance to the build

- The build keeps 32 GB DDR5-6000 CL30; this video supports it as the "real answer" and shows Mafia: The Old Country already needs about 20 GB.
- If RAM prices force a cut (32 GB from US$400 in Jul 2026, about US$460 in Nov 2026, repo price notes), 2x8 GB is a defensible stopgap: 12 of 13 games ran as well with 16 GB as with 32 GB, on an RTX 5090 (32 GB VRAM, general knowledge).
- That holds only with enough VRAM; the video's counter-example is an 8 GB card. With an 8 GB card, 16 GB RAM gave page-file stutter; 32 GB RAM lifted Spider-Man 2 1% lows by over 60%.
  An 8 GB GPU plus 16 GB RAM is the worst combination for this build.
- Tests ran at 4K max on a 9800X3D; at 1080p/1440p VRAM use is lower, so the VRAM spill-over risk is somewhat smaller (inference), but the RAM footprint of the game itself changes little (inference).
- A 2x8 kit later means replacing it, not adding 2 sticks: 4 DIMMs on AM5 usually forces lower DDR5 speeds (general knowledge).
- Prices are US$ (US market, December 2025); Brazilian prices must be checked.
