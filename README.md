# pc-build-research

Best-value gaming PC for 1080p and 1440p in a 40°C room in Brazil, picked from hardware reviewers' benchmarks.

> [!WARNING]
> Build totals are meupc.net PIX prices from 2026-11-23 ([sheet 15](sheets/15-meupc-budget-prices.md)); part prices in the evidence, GPU model and alternatives tables may be from 2026-11-19 (sheets 02, 04, 05, 12); US$ prices are what a reviewer quoted on the video's date.
> Prices change monthly: check current local prices before buying.

## Suggestions by budget (meupc.net, 2026-11-23, PIX)

Complete PC without monitor, peripherals or Windows; prices and URLs in [sheet 15](sheets/15-meupc-budget-prices.md).
A dash means nothing competent with evidence fits; a repeated build means more money buys no gain that the evidence supports.

| Use | Up to R$ 5,000 | Up to R$ 10,000 | Up to R$ 15,000 | Up to R$ 20,000 |
|---|---|---|---|---|
| 1080p | — | **A**, 9,868.83 | **B**, 13,419.75 (or C) | C, 14,919.75 |
| 1440p | — | **A**, 9,868.83 | **C**, 14,919.75 (or B) | C, 14,919.75 |
| 1440p high refresh | — | — | **C**, 14,919.75 | **F**, 16,428.65 |
| 4K | — | — | **C**, 14,919.75 (or G, 13,972.94) | C, 14,919.75 |
| Esports | — | **A**, 9,868.83 | **B**, 13,419.75; Fortnite or above 240 Hz: **D**, 14,458.65 | **E**, 14,928.65 |

| Build | CPU | Board | RAM | GPU | Cooler / case / PSU | Total (R$) |
|---|---|---|---|---|---|---|
| A | Ryzen 5 5600 (829.99) | MSI B550M Pro-VDH WiFi (848.90) | 16GB 2x8 DDR4-3200 (1,099.99) | RX 9070 GRE (4,799.99) | Hyper 212 3DHP (169.99) / Montech X5 (399.99) / MWE Gold 750 V3 (369.99) | 9,868.83 |
| B | Ryzen 5 7600X (1,049.99) | ASRock B850M Pro-A (969.99) | 32GB DDR5-5200 CL40 (3,878.87) | RX 9070 GRE | Phantom Spirit 120 SE (404.94) / Air 903 Max (519.99) / Cluster 750W (445.99) | 13,419.75 |
| C | Ryzen 5 7600X | as B | as B | RX 9070 XT (6,299.99) | as B | 14,919.75 |
| D | Ryzen 7 7800X3D (1,679.99) | Gigabyte B850M Gaming X WiFi6E (1,378.89) | as B | RX 9070 GRE | as B | 14,458.65 |
| E | Ryzen 7 9800X3D (2,149.99) | as D | as B | RX 9070 GRE | as B | 14,928.65 |
| F | Ryzen 7 9800X3D | as D | as B | RX 9070 XT | as B | 16,428.65 |
| G | Ryzen 7 5800X3D (1,899.99) | MSI B550M Pro-VDH WiFi | 32GB DDR4-3200 (2,203.15) | RX 9070 XT | as B | 13,972.94 |

Every build uses the Lexar NM790 1TB (1,349.99).

| Build | Evidence | Limit to know |
|---|---|---|
| A | GRE 125.2 FPS at 1080p, 92.0 at 1440p ultra on a 9800X3D (sheet 03). A 5600 on an RX 9070 loses about 6% to a 5800X3D at 1080p ultra and 10% across all CPUs at 1440p ultra; Siege 446 FPS at 1080p medium (video 79). Fortnite Performance mode well over 300 FPS on a 9070 XT (video 83). 16GB is enough in 12 of 13 games (video 74) and matches 32GB at equal timings (video 70) | Cheapest CPU HUB still calls worth buying (video 195). 5600 up to 21% behind a 5800X3D at 1080p medium on an RX 9070 (video 79). 16GB fails in Mafia: The Old Country (video 74). Both RAM tests are DDR5; DDR4 is an inference. No AM4 future beyond X3D |
| B | GRE as above; a 7600X ties a 9800X3D in Siege (derived) and Rivals at 1080p on an RX 9070 (video 171) | Fortnite end game: at least 50% behind a 7800X3D in one GeForce test (video 172) |
| C | 156.5 FPS at 1080p, 118.6 at 1440p on a 9800X3D (sheet 03); 65.8 at 4K ultra (Tom's, sheet 09); within 4% of an RTX 5070 Ti at 4K (video 80). At 4K an RX 9070 gives the same FPS on a 7600X and a 9800X3D (video 171) | For 1440p high refresh, DDR5-6000 CL36 raises it to R$ 15,629.88 |
| D | Fortnite +50% (1% lows +65%) over a 7600 (video 172); Siege +23% ceiling on an RTX 5090 (videos 165, 171) | Equal to B where the GRE is the limit |
| E | Siege +4-5%, Fortnite +8%, CS2 +5-13% over the 7800X3D on an RTX 4090/5090 (videos 165, 175) | R$ 470 for the last frames; it already fits in R$ 15,000 |
| F | On an RX 9070 the 9800X3D leads a 7600X by 7% at 1440p medium and 3% at ultra (video 171); ceiling +29% on an RTX 5090 | Small gain over C for R$ 1,509 |
| G | 5800X3D about a 7600X in games (video 79), GPU-limited at 4K; a 9800X3D is +3% over it at 4K on an RTX 5090 (video 194) | R$ 947 less than C; no upgrade path. A Core i5-14600KF on a DDR4 B760 board would make it R$ 13,204.03 at similar gaming speed (videos 31, 195), but DDR4-3200 speed, heat at 40°C and the board VRM are untested |

**Timing:** HUB advises against building now if you can wait: Nova Lake in Q1 2027 and Zen 6 later should lower prices (video 195).

**Why the cells are empty:**

- **Up to R$ 5,000:** a Ryzen 5 5600 platform with 16GB DDR4 and a 512GB SSD costs R$ 4,348.85 before a GPU, and the cheapest card here is R$ 2,299.99 (sheet 15). The Arc B580, Ryzen 5 5500 and 8GB of RAM are rejected by evidence (videos 01, 57, 70, 74).
- **Up to R$ 10,000, 4K and 1440p high refresh:** the best card that fits is the GRE, 46.3 FPS at 4K ultra (Tom's, sheet 09; "a stretch", sheet 03) and 92.0 at 1440p. The 9070 XT needs R$ 11,368.83 even on build A's platform.
- **Up to R$ 20,000, above build C:** an RTX 5070 Ti takes it to R$ 17,919.75 for +4-5% FPS (video 80, sheet 03); an RTX 5080 does not fit (R$ 14,999.99, sheet 15).

With 32GB and an RX 9060 XT 16GB instead of 16GB and the GRE, A costs R$ 9,621.99 with a 512GB NM790: more memory, 24-26% less GPU (sheet 03).

## Builds

| Resolution | GPU | Build total (R$) | Why |
|---|---|---|---|
| 1080p | RX 9070 GRE 12GB (R$ 4,799.99) | 13,419.75 | 125.2 FPS vs 95.4 for the 9060 XT 16GB over 25 games (+31%); cheaper per frame, R$ 38.34 vs 40.88 (sheets 03, 04); MaxMyBuild's smaller +18% gap makes them tie per R$ (sheet 09), but it publishes no method |
| 1440p | RX 9070 GRE 12GB (R$ 4,799.99) | 13,419.75 | 92.0 FPS vs 68.4 (+34.5%) for 23% more money; R$ 52.17 vs 57.02 per frame; 12GB hits no VRAM limit at 1440p (sheet 03); top 1440p pick (videos 15, 23); MaxMyBuild agrees, R$ 94.86 vs 97.80 per score point (sheet 09) |
| 1440p high refresh | RX 9070 XT 16GB (R$ 6,299.99) + DDR5-6000 CL36 | 15,629.88 | XT 12% faster over 52 games, worth it at ≤15% premium (video 82); costs 8.6% more than the RX 9070 (sheet 02); cheapest RDNA 4 card per score point at 1440p, R$ 91.70 (sheet 09); CPU-bound, so faster RAM pays (videos 45, 145-149) |
| 4K | RX 9070 XT 16GB (R$ 6,299.99) | 14,919.75 | Within 4% of the RTX 5070 Ti at native 4K, which costs about 40% more (video 80); first per dollar at 4K on MaxMyBuild, R$ 109.37 per score point in Brazil (sheet 09) |

## Upgrade paths: CPU-bound or GPU-bound

Pick by what limits the games, not by resolution alone.
Check: with no frame cap, GPU usage below about 90% means the CPU is the limit (video 45).

| Games | Limit | Spend on |
|---|---|---|
| Single-player AAA at high/ultra, ray tracing, Fortnite Epic | GPU | GPU; a 5800X3D or Ryzen 5 7600 is enough (videos 31, 59, 79, 160, 161; sheet 14) |
| Valorant, CS2, Rainbow Six Siege, Fortnite Performance mode | CPU with a fast GPU; **Siege and Rivals are GPU-limited at 1080p medium on an RX 9070 with a 7600X** (video 171) | Ryzen 5 7600 first; X3D for Fortnite and CS2 (videos 163, 172); CS2 also gains from the GPU (RX 9070 XT +14% over the 9070 at 1440p medium, video 82) |
| Overwatch | CPU at low settings (general knowledge); GPU-sensitive at Epic | Depends on the preset (video 80) |
| Space Marine 2, Battlefield 6 | CPU-heavy on fast GPUs; not used as a yardstick here (user's doubt) | X3D CPU only if this is the main game (videos 02, 79, 171) |

### If the base build is not fast enough

| Profile | Step | Build | Total (R$) | Gain | Verdict |
|---|---|---|---|---|---|
| GPU-bound | Base | Ryzen 5 7600 + RX 9070 GRE | 13,419.75 | 125.2 FPS 1080p / 92.0 1440p* | Start here |
| GPU-bound | Cheapest step up | Ryzen 7 5800X3D (AM4) + RX 9070 XT | 13,972.94 | up to +25% / +29%* for R$ 553 | Best FPS per R$; no CPU upgrade path |
| GPU-bound | Step up with a future | Ryzen 5 7600 + RX 9070 XT | 14,919.75 | up to +25% / +29%* for R$ 1,500 | Recommended on AM5 |
| Esports | **Default** | **Ryzen 5 7600 + RX 9070 GRE** (the 1080p build) | 13,419.75 | Siege: GPU-limited with about 10% CPU margin on the GRE (inference from video 171; 7600 level with the 7600X in Siege, videos 34, 187) | **Recommended** for Siege, Rivals and up to 240 Hz |
| Esports | Fortnite, high refresh | Ryzen 7 7800X3D + RX 9070 GRE | 14,458.65 | Siege ceiling +23% (RTX 5090); Fortnite at least +50% (1% lows +65%) in one test (video 172); for R$ 1,039 | Worth it for competitive Fortnite above 240 Hz |
| Esports | Top, 360 Hz and up | Ryzen 7 9800X3D + RX 9070 GRE | 14,928.65 | Siege +4-5%, CS2 +5-13%, Fortnite +8% over the 7800X3D (RTX 4090/5090, videos 165, 175) for R$ 470 | Only to chase the last frames |
| Mixed | Balanced | Ryzen 7 7800X3D + RX 9070 XT | 15,958.65 | both | For both kinds of game |
| Mixed | Maximum | Ryzen 7 9800X3D + RX 9070 XT | 16,428.65 | both | Only R$ 470 over the 7800X3D |

\* Measured on a 9800X3D (sheet 03), so slower CPUs gain less where they limit.

\** Against a Ryzen 5 7600X on an RTX 5090 at 1080p (sheet 14): the ceiling, not the result on an RX 9070 GRE.
The size varies by test: 9800X3D over 7800X3D +8% (video 165), +8-10% (video 02) or +15% (video 158); Siege 7800X3D +18% over the 5800X3D (video 160).
CS2 (varies a lot between runs) at highest settings: 7800X3D +5% (1% lows +13%), 9800X3D +9% (+18%); at competitive settings the 9800X3D leads a 7700X by 24% (video 66, RTX 4090).
On an RX 9070 in four games the 9800X3D leads a 7600X by 8% at 1080p and 3% at 1440p ultra (video 171).

**Not worth it:** an X3D for GPU-bound play (R$ 1,039-1,509 for single-digit gains), an RX 9070 XT only for Valorant or Fortnite Performance mode (inference), the 7700X3D (dearer and slower than the 7800X3D) and the 9850X3D (R$ 1,350 over the 9800X3D for 1%) (sheets 13, 14).

**Esports parts (same GPU as the 1080p build):** keep the base build; change the CPU only for Fortnite or a monitor above 240 Hz. Siege and Fortnite are the yardsticks; the index tables are in the analysis.
RAM stays the cheapest 32GB (2x16) kit, DDR5-5200 CL40 (R$ 3,878.87, sheet 15); 6000 CL38 costs R$ 5,144.75 on meupc.net and R$ 4,239.99 on KaBuM! (sheet 13).
6000 CL30 gives an X3D about 4% over 5200 CL40 (videos 145, 168) for R$ 1,820; on a Ryzen 5 7600 it gives up to 12-17% when CPU-bound, which the GRE rarely lets happen (videos 167, 168, 171).

### Totals by CPU and GPU (R$)

| CPU platform | RX 9060 XT 16GB | RX 9070 GRE | RX 9070 XT |
|---|---|---|---|
| Ryzen 7 5800X3D (AM4) | 11,672.94 | 12,472.94 | 13,972.94 |
| Ryzen 5 7600 (AM5) | 12,619.75 | 13,419.75 | 14,919.75 |
| Ryzen 7 7800X3D (AM5) | 13,658.65 | 14,458.65 | 15,958.65 |
| Ryzen 7 9800X3D (AM5) | 14,128.65 | 14,928.65 | 16,428.65 |

Rows use sheet 15 prices; the 7600 row is built with the 7600X. X3D AM5 rows add the Gigabyte B850M Gaming X WiFi6E (R$ 1,378.89; video 27's ASRock warning) and keep DDR5-5200 CL40.
The AM4 row uses the 5800X3D at R$ 1,899.99, MSI B550M Pro-VDH WiFi and DDR4-3200 (sheet 15); Pichau's JUNINHO coupon takes off R$ 190 (sheet 13).
**Check the GPU first:** the matrix uses meupc.net's lowest store price; KaBuM!'s cheapest offers on 2026-11-23 were higher (9060 XT 16GB R$ 4,564.99, GRE R$ 8,931.78, 9070 XT R$ 7,318.44), and a different GPU price changes these verdicts.

## Shared parts (AM5, R$ 8,619.76)

| Part | Pick (R$) | Why |
|---|---|---|
| CPU | Ryzen 5 7600X (1,049.99); the 7600 (1,159.99) is 2-3% slower (video 187) and dearer today | Either runs the games above; the 9600X is only 3% cheaper per MaxMyBuild point and needs a non-ASRock board (sheet 09, video 78) |
| Cooler | Thermalright Phantom Spirit 120 SE (404.94) | No cooler from US$40 to US$100+ consistently beats it (videos 04, 07, 08); still untested by Hardware Busters and Cybenetics (sheet 11), and the cheaper tested ARCTIC Freezer 36 is weak on AMD in videos 08 and 84; 154 mm fits every case finalist (sheets 10, 12) |
| Motherboard | ASRock B850M Pro-A, mATX (969.99) | 8x 50A VRM, same board as the Pro RS without the larger heatsinks (video 14) |
| Memory | 32GB (2x16) DDR5-5200 CL40, Corsair CMK32GX5M2B5200Z40 (3,878.87) | R$ 1,820 less than 6000 CL30 for 0.4-12% fewer FPS, least at GPU-bound 1080p/1440p (videos 145-149) |
| SSD | Lexar NM790 1TB (1,349.99) | Cheapest "performance" tier drive, almost half the WD SN850X (sheets 01, 02) |
| Case | Montech Air 903 Max (519.99) | Changed from the Montech XR: 51.2°C CPU / 71.2°C GPU vs 62.2 / 78.5 in TechPowerUp's gaming test, and 1.6 dBA quieter, for R$ 160 more; 180 mm cooler and 400 mm GPU clearance (sheets 10, 12). Lancool 207 still has no store price |
| Power supply | Pichau Cluster 750W, Gold, ATX 3.x (445.99) | Lowest hotspot of the 650-850 W units TecLab tested, 69-75°C at 100-110% (video 97); 29.5 mV 12V ripple and a clean OPP at 41.9°C (sheet 06) |

## GPU model

Within one chip, the card model changes FPS by only 4-6% (video 75); it is named only where it changes the price or the cooling.

| GPU | Model | Why |
|---|---|---|
| RX 9070 GRE | Gigabyte Gaming OC (R$ 4,799.99) | The only GRE below an RX 9070 XT; every other GRE costs R$ 6,494+ (sheet 02). Temperatures unmeasured |
| RX 9060 XT 16GB | Asus Prime OC (R$ 3,899.99, Terabyte promotion) or any at R$ 3,999.99 | Cheapest on 2026-11-19 (sheets 02, 04). No 9060 XT model has measured temperatures |
| RX 9070 XT | XFX Swift or PowerColor Reaper (R$ 6,299.99) | Cheapest. Swift: 79°C hotspot but 4-6% slower; Reaper untested (video 75) |
| RX 9070 XT, hot room | XFX Mercury OC (R$ 7,099.99) | Coolest hotspot, 76°C at 21°C ambient (video 75) |

## Alternatives

| Part | Alternative | When |
|---|---|---|
| GPU | RX 9060 XT 16GB (R$ 3,999.99, build R$ 12,619.75) | Budget below R$ 4,800 |
| GPU | RX 9070 XT | The R$ 4,799.99 GRE sells out |
| GPU | RX 9070 (R$ 5,799.99) | The 9070 XT costs over 15% more (video 82) |
| CPU | Ryzen 7 7800X3D (R$ 1,679.99) or 9800X3D (R$ 2,149.99) | CPU-bound games; see "Upgrade paths" (sheets 13, 14). The 7600X3D was not found on KaBuM! on 2026-11-23 |
| Motherboard | Gigabyte B850M Gaming X WiFi6E (R$ 1,378.89) | Ryzen 9000 or X3D: ASRock AM5 boards carry reports of dead Ryzen 9000 CPUs after the BIOS fix (videos 27, 78) |
| Platform | AM4: Ryzen 7 5800X3D (R$ 1,899.99) + B550 + DDR4 | R$ 947 less than the Ryzen 5 7600X platform for near-equal gaming speed, no upgrade path (video 31; sheets 02, 13, 14) |
| Case | Montech X5 (R$ 399.99) | Coolest finalist, 47.6°C CPU / 70.0°C GPU, but the loudest at 51.7 dBA under its own fan curve; 165 mm cooler limit (sheets 10, 12) |
| Case | Cooler Master MasterBox 600 (R$ 639.99) | 48.1 / 70.1°C at 46.3 dBA, R$ 140 over the Air 903 Max (sheets 10, 12) |
| Cooler | ARCTIC Freezer 36 (R$ 239.99) | R$ 160 cheaper and 99.00% of the FSP MP7 at 25 dBA on Hardware Busters (sheet 11), but weak on AMD in videos 08 and 84 |
| Power supply | Cooler Master MWE Gold 750 V3 (R$ 369.99, 5-year warranty) | Value: quieter and more efficient, but 65.5 mV 12V ripple (sheet 06) and its 850 W sibling reaches 86°C at 600 W in a 45°C hot box (sheet 07) |
| Power supply | Gamemax GX700 (R$ 379.99), Rise Mode Zeus 650 (R$ 354.90) | Value, both approved by TecLab (videos 106, 112) |
| Power supply | Montech Titan PLA 750W | Best 45°C hot-box result on record (sheet 07); sold out in Brazil on 2026-11-19 |

## Rejected

| Part | Why |
|---|---|
| Ryzen 5 8400F (R$ 759.99) | 12-14% behind the 7400F, over 30% in Siege (video 187) |
| Core i5-12400F | 18-20% behind the 7500F, 35-42% in Siege and CS2 (video 189, with DDR5) |
| Core Ultra 5 225F (R$ 499.99) | 7500F +27-32% in Siege; needs DDR5 on a dead platform (video 190) |
| Ryzen 5 9500F | Not worth it above a 7500F price (video 188) |
| Arc B580 | About 60 FPS at 1440p (video 15), 15-34% behind the RX 9060 XT 8GB (videos 16, 56), weak in Unreal Engine games (video 57) |
| RX 9060 XT 8GB (R$ 3,399.99) | Only R$ 500 below the 16GB; 13 of 19 games use over 8GB at 1080p ultra (video 57) |
| ASRock Steel Legend / Gigabyte Gaming RX 9070 XT | Hottest hotspots, among the loudest cards (video 75) |
| XPG Kyber 750 | 85°C bulk capacitor, 13.7 ms PWR_OK hold-up (sheet 06; videos 93, 99) |
| be quiet! System Power 11 | Old platform, Teapo capacitor, sleeve fan; weak in a 45°C hot box on its 550 W sibling (sheet 07) |
| Thermalright SG-750S | No test data |
| Montech XR case | 62.2°C CPU / 78.5°C GPU in TechPowerUp's gaming test at 20°C, 11.0°C / 7.3°C hotter than the Air 903 Max for R$ 140 less (sheets 10, 12) |

Every decision with its full evidence, source disagreements and open items: [`analysis/build-recommendation.md`](analysis/build-recommendation.md).

## Layout

- `videos/`: one note per video, indexed in [`videos/README.md`](videos/README.md).
- `sheets/`: one note per non-video source (spreadsheet, review, store price), indexed in [`sheets/README.md`](sheets/README.md).
- `analysis/`: the consolidated recommendations, each decision linked to its sources.
- `sources/`: raw data (`sheets/` as TSV, `transcripts/` as Markdown and SRT; captions are auto-generated).
- `AGENTS.md`: the workflow every agent follows.
