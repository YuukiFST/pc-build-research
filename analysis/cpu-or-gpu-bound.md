# CPU-bound or GPU-bound: where the next R$ goes

Evidence for the "Esports and CPU-bound games" and "high refresh" rows of the build matrix: which games the CPU limits on these GPUs, and what an X3D buys.
The CPU limits of 2026 releases are in [games-2026.md](games-2026.md); latency and limiter settings in [display-and-settings.md](display-and-settings.md).

## Decision

- **Check which one limits you:** with no frame cap, GPU usage below about 90% means the CPU is the limit (video 45).
- **GPU-bound games** (single-player at high or ultra, ray tracing, Fortnite Epic): a Ryzen 5 7600X is enough and the money goes to the GPU. On an RX 9070 a 9800X3D leads it by 3% at 1440p ultra (video 171); at 4K a 9800X3D is 3% over a 7600X or 5800X3D even on an RTX 5090 (video 194).
- **CPU-bound games** (Fortnite Performance mode, CS2, Space Marine 2, real Siege matches, 2026 Unreal Engine releases above 100 FPS): an X3D, build C or D. The memory decides it as much as the cores: on DDR5-5200 CL40 a non-X3D Zen 4 CPU loses 12-17% when CPU-bound and an X3D about 4% (videos 145, 168), and the X3D step costs R$ 1,038.90 against R$ 1,820 for DDR5-6000 CL30.
- **Not worth it:** an X3D for GPU-bound play (single-digit gains), the 7700X3D and the 9850X3D ([cpu.md](cpu.md)).

| Games | Limit on an RX 9060 XT 16GB, RX 9070 or RX 9070 XT | Source |
|---|---|---|
| Rainbow Six Siege, Marvel Rivals, 1080p medium | GPU with a 7600X on an RX 9070 (about 500 FPS in Siege); the 5600 stops at 446 | videos 79, 171 |
| Kingdom Come: Deliverance 2 | GPU on an RX 9070 and below | video 79 |
| Space Marine 2 | CPU: the 9800X3D leads by over 30% on an RX 9070 at 1080p and 22% on an RX 9060 XT; at 1440p the 9060 XT ties | video 171 |
| Fortnite Performance mode | CPU at 1080p and 1440p; about 700 FPS on a 9800X3D, "well over 300" on a 5600 | videos 59, 83 |
| CS2 | CPU, and the GPU too: RX 9070 XT +14% over the RX 9070 at 1440p medium | videos 66, 82, 172 |
| Gears of War: E-Day, Hogwarts Legacy, Stalker 2, Hitman | CPU for the 5600; a 7600 clears Gears to the 9800X3D's level on an RTX 5070 | video 01 |
| Valorant, Overwatch | No CPU scaling recorded | open item |


- **GPU-bound: a 5800X3D is enough.** It is about a 7600X on the 4-game geomean (video 79), within 1% of a 9600X over 14 games (video 31) and 2.6% ahead of a 7600X at 1080p (sheet 14).
  With an RX 9070 it trails the 9800X3D by 9% at 1080p, and with a 9060 XT 16GB at 1440p all CPUs tie (video 79).
  A 9070 XT gains 25-29% over the GRE (sheet 03) for R$ 1,500, against 3-8% from a 9800X3D over a 7600X on an RX 9070 (sheet 14) for R$ 1,600.
- **Exceptions:** Space Marine 2 stays CPU-limited (9800X3D 130 FPS vs about 90 at 1080p medium, video 79). GeForce cards lose more on a slower CPU: in Hitman from a 9800X3D to a 7600 the RTX 5070 drops 44% and the 9060 XT 25% (video 01).
- **Esports: a Ryzen 5 7600X with an RX 9070 GRE is GPU-limited in Siege and Rivals; the X3D pays in Fortnite, CS2 and wherever the CPU is the limit.**
  On an RX 9070, faster than the GRE, a 9800X3D ties a 7600X in Siege at 1080p medium (about 500 FPS each, derived) and Marvel Rivals, and leads by 8% on the 4-game average, all of it from Space Marine 2 (video 171, matching video 79). The GPU is the limit, so an X3D buys nothing there.
  **Where the X3D pays:** Fortnite 1080p end game +50% average and +65% 1% lows, from an RTX 4070 + 7800X3D against a 4070 Ti + 7600 (video 172), and CS2 a little at 1080p medium (video 172). The GeForce driver overhead inflates the Fortnite figure (inference).
  **Other side:** the creator says the Siege benchmark is less CPU-demanding than real matches (video 171); the user prefers it as a yardstick. Low settings and a 360 Hz monitor would raise the gain (inference).
- **Which X3D: the 7800X3D up to R$ 15,000, the 9800X3D above.** With the GRE the 7800X3D build costs R$ 14,458.65, R$ 1,038.90 over a 7600X with the same card. The 9800X3D adds R$ 470 for Siege +4-5%, Fortnite +8%, CS2 +5-13%, Rivals +1%, +8% average over 45 and 12 games (videos 165, 175; RTX 4090/5090); on a GRE less (inference).
  **Other side:** video 158 measures +15%; sheet 14 puts the 9800X3D 21.6% and the 7800X3D 12.7% over a 7600X at 1080p, 8.9 points apart.
- **Is the 7600 enough?** A Ryzen 5 5600 gives 446 FPS in Siege at 1080p medium on an RX 9070 and the 7600X is faster (video 79), so yes for 240 Hz and higher in Siege (inference). When CPU-bound the slower 7500X3D is +17% over a 7600X in Siege medium and about +20% in CS2, on an RTX 5090 (video 163).
  An X3D step from the 7600 later needs a non-ASRock board for a 9000X3D chip (video 78) and only the CPU price for a 7800X3D: buy the base now and upgrade if Fortnite needs it (inference).
- **X3D Turbo on Gigabyte AM5 boards:** Siege +10%, Rivals +6% on an RTX 5090, not guaranteed stable (video 178).
- **Yardstick for the Ryzen 5 7600: Siege and Fortnite (user's choice).** The 7600 plays like the 7600X: "functionally tied" in every game, identical in Siege (video 34, RTX 3090 Ti). So 7600X results stand in for it.
  Video 187 tests the 7600 directly on an RTX 5090: 2-3% behind the 7600X over 12 games, 2% ahead of the 7500F, and the three tightly grouped in Siege. That refines video 34's tie without changing the index.
  Space Marine 2 is not used: the user doubts it is a CPU benchmark. The data here is mixed: the 9800X3D leads by 33-41% on an RTX 5090, 5080 and RX 9070, but a 9060 XT at 1440p ties (video 171). It is no esports title either way.

  | Siege, 1080p medium, RTX 5090, 7600X = 100 | Index | FPS if 7600X = 446 | Source |
  |---|---|---|---|
  | Ryzen 5 7600 / 7600X | 100 | 446 | video 171, 34 |
  | Ryzen 5 9600X, 7500X3D | 117 | about 522 | videos 44, 163, 187 |
  | Ryzen 5 9500F | 110 | about 491 (469 spoken) | video 188 |
  | Ryzen 5 7500F | 95-100 | about 423-446 (398 at ultra+ in video 189) | tight group (video 187); -5% derived from video 188; sources differ |
  | Ryzen 5 7400F | 90-95 | about 400-423 | 7500F -5 to -6% (video 187) |
  | Core Ultra 5 225F | about 75-79 | over 300 spoken | 7500F / 1.27 (video 190) |
  | Core i5-12400F | about 70-74 | 301 spoken | 7500F / 1.35 (video 189) |
  | Ryzen 7 7700X3D | 113-117 | 504-522 | -8% vs 7800X3D, but also "7500X3D level" (video 186); the two routes differ |
  | Ryzen 5 7600X3D | above the 7700X3D, under about 123 | about 520 to 548 | video 186 |
  | Ryzen 7 7800X3D | 123 | about 548 | 9800X3D / 1.05 (videos 171, 165) |
  | Ryzen 7 9800X3D | 129 | 575 | video 171 |

  The table chains tests from 2025 and 2026 and from different benches, so treat each step as about ±5% (inference). Videos 188 and 190 do not name their GPU, and on video 188's own scale the 7600X is about 426 FPS.
  **The index is a DDR5-6000 CL30 ceiling:** videos 163, 165, 188 and 189 test on that memory, and video 171 does not state its own. On the builds' DDR5-5200 CL40 a non-X3D CPU loses 12-17% when CPU-bound and an X3D about 4% (videos 145, 168; neither tests Siege), which would widen the 7800X3D's lead over a 7600X from about 23% to 35-40% (inference).
  GN in Siege on an older bench: 7600 "just over 600" (video 34), 7800X3D 622, 9800X3D 643, GPU-limited (video 30); 7600X3D is cut in the captions (video 43). Patches differ, so these do not chain.

  **Siege on the GRE (inference):** a 9060 XT gives just under 340 FPS and an RX 9070 about 500 (video 171). The GRE is 31-35% over the 9060 XT (sheet 03), so about 445-460, GPU-limited. A 7600X reaches about 500 on Radeon, so it has about 10% to spare in the benchmark. Real matches load the CPU more (video 171), which can eat that margin, and so can DDR5-5200 CL40: minus 12-17% puts the 7600X at about 427-446 FPS, at or under the GRE's limit (inference). A Ryzen 5 5600 does 446 on an RX 9070 in the same benchmark (video 79).

  | Fortnite, 7600 = 100 | Index | Source and limit |
  |---|---|---|
  | Ryzen 5 7600 | 100 | reference |
  | Core i9-14900K | about 127 | 9800X3D / 1.28 (video 176) |
  | Ryzen 7 7800X3D | at least 150 | video 172, RTX 4070 against 4070 Ti + 7600, January 2024, GeForce |
  | Ryzen 7 9800X3D | at least 162 | 7800X3D +8% (video 175) |

  **Doubt:** the Fortnite index is one test and the only one with a 7600. It is high next to a typical +30% for this CPU pair (video 172 itself). Video 154 says the 9600X beats the 5800X3D in Fortnite medium (5800X3D 412 / 326), which argues against a large cache gain in other scenes. Windows 11 24H2 gave a 9700X +14% in Fortnite (video 60), after that test.
  **Fortnite Performance mode (inference):** 9800X3D about 700 FPS (video 59), so 7600 about 430 and 7800X3D about 650. A Radeon RX 9070 is within 3% of the 9070 XT there (video 82), so the CPU limits and the GRE probably does not hold it back much.
- **7600X3D or 7800X3D:** in Siege under 8% apart (video 186), 0-15% by game for six against eight X3D cores (videos 43, 181). The 7600X3D saves R$ 190 where it can be found (sheet 02: 1,489.99; not found on KaBuM!, sheet 13): take the 7800X3D unless the gap grows.
- **Esports GPU: the RX 9070 GRE, unchanged (user's decision).** The 1080p pick is already enough; the 9060 XT build is the cheaper option, not the esports default. Videos 45 and 164 rank the GPU first for latency, which argues against going below it and not for a GPU upgrade over it here.
- **Esports RAM: do not pay for faster memory.** DDR5-5200 CL40 to 6000 CL30 gives an X3D about +4% (videos 145, 168) and a 7700X +12-17% (videos 145, 167, 168). CL30 costs R$ 1,820 more (sheet 15), more than the whole 7800X3D step (R$ 1,038.90).
  Timings count more than frequency: 6000 CL40 loses 6-12% to CL30 on a 7700X (video 167), and in CS2 6000 CL40 and 5600 CL38 are only a few percent behind CL30 on a 9700X (video 166). So the 6000 CL38 kit is bought only because it is R$ 30 cheaper (sheet 13), and 5200 CL40 is equivalent on an X3D (inference).
  Keep 32GB as 2x16GB. No test here measures 6000 CL38 or any kit on a 7600 with a GRE.
- **Latency between CPUs is small:** 5800X3D vs 7950X3D about 1 ms in Overwatch 2, and 0.5 ms vs a 7950X in Valorant, on an RTX 4090 (video 164).
- **CS2:** 9800X3D 626 vs 7700X 505 FPS at competitive settings (video 66); 9800X3D +10% over the 7800X3D at medium (video 02). The 5800X3D stops scaling at about an RTX 4070 (video 45). The GPU also matters: +14% from the 9070 to the XT at 1440p medium (video 82).
  On an RX 7700 XT at 1080p medium the 7800X3D leads a Ryzen 5 7600 by 11% on average and about 20% in 1% lows, and by up to 38% in 1% lows on an RTX 4090 (video 274). Memory speed barely moves CS2 or Fortnite on a 9700X or a 7900X3D (video 281).
- **Fortnite:** Performance mode hits a CPU limit of about 700 FPS on a 9800X3D, where the 9070 XT edges an RTX 5090 by 3% at 1440p; Epic with Lumen runs at 76 FPS native 1440p, GPU-bound (video 59).
- **Benchmark quality (user's note):** CS2 and Valorant vary a lot between runs, so their figures are indicative; Rainbow Six Siege in its benchmark is the better esports yardstick.
  Siege: 7800X3D +18% over the 5800X3D (649 vs 548 FPS, RTX 4090 1080p, video 160; the user names the game); 9850X3D about 60% over the 5800X3D (video 02); on an RX 9070 at 1080p medium the 5800X3D about matches a 7600X, and at 1440p medium all CPUs tie (video 79).
- **X3D generations, sources disagree on size:** 7800X3D over 5800X3D +18% (video 160), +20-24% (video 02), +31% (video 161); 9800X3D over 7800X3D +8-10% (video 02), +15% (video 158), +8% (video 165), 0 to about 20% by game (video 159).
- **The 5800X3D in GPU-bound play:** the 7800X3D lead shrinks to 12% at 1440p and 4% at 4K on an RTX 4090, and Fortnite Epic ties (video 160); Cyberpunk at 1440p high is GPU-limited on an RTX 4090 (video 159). On a slower 9070 XT the gap shrinks further (inference).
  HUB still rejects AM4 for a new build when the 7800X3D platform costs 35-40% more (video 160); here it costs 44% more than the 5800X3D's, and the 7600 platform 21% more (sheets 02, 13).
- **Valorant:** over 500 FPS at 4K max on a 9070 XT (video 80); no CPU FPS scaling recorded, latency in video 164. Video 01 says the CPU matters more than the GPU.
- **Overwatch:** GPU-sensitive at Epic (video 80); no CPU FPS scaling recorded, latency in video 164. CPU-bound at low settings is general knowledge.
- **Platform:** the 5800X3D platform costs R$ 1,355.71 less than build B's (table in [cpu.md](cpu.md)); AM5 stays the default for its upgrade path.
- **Memory:** DDR5-6000 CL38 is R$ 30 below 5200 CL40 at KaBuM! (sheet 13); a 7800X3D gains about 4% from 6000 CL30 over 5200 (video 145). The CL38 kit itself is untested here.
- **Heat:** sheet 14 reads 60.3°C (9800X3D) and 67.2°C (7800X3D) in games, video 158 agrees the 9800X3D is easier to cool, video 159 finds them about equal with 15-25 W more from the 9800X3D; a 40°C room adds about the ambient difference (inference).
