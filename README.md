# pc-build-research

Best-value gaming PC for 1080p and 1440p in a 40°C room in Brazil, picked from hardware reviewers' benchmarks.

> [!WARNING]
> R$ prices are PIX prices from 2026-11-19 (meupc.net, [sheet 02](sheets/02-meupc-brazil-prices-2026-11.md) and [sheet 12](sheets/12-meupc-case-cooler-prices.md), plus store promotions in sheets 04-05); US$ prices are what a reviewer quoted on the video's date.
> X3D CPU and related prices under "Upgrade paths" are from 2026-11-23 (sheet 13).
> Prices change monthly: check current local prices before buying.

## Builds

| Resolution | GPU | Build total (R$) | Why |
|---|---|---|---|
| 1080p | RX 9070 GRE 12GB (R$ 4,799.99) | 13,536.31 | 125.2 FPS vs 95.4 for the 9060 XT 16GB over 25 games (+31%); cheaper per frame, R$ 38.34 vs 40.88 (sheets 03, 04); MaxMyBuild's smaller +18% gap makes them tie per R$ (sheet 09), but it publishes no method |
| 1440p | RX 9070 GRE 12GB (R$ 4,799.99) | 13,536.31 | 92.0 FPS vs 68.4 (+34.5%) for 23% more money; R$ 52.17 vs 57.02 per frame; 12GB hits no VRAM limit at 1440p (sheet 03); top 1440p pick (videos 15, 23); MaxMyBuild agrees, R$ 94.86 vs 97.80 per score point (sheet 09) |
| 1440p high refresh | RX 9070 XT 16GB (R$ 6,299.99) + DDR5-6000 CL36 | 15,501.31 | XT 12% faster over 52 games, worth it at ≤15% premium (video 82); costs 8.6% more than the RX 9070 (sheet 02); cheapest RDNA 4 card per score point at 1440p, R$ 91.70 (sheet 09); CPU-bound, so faster RAM pays (videos 45, 145-149) |
| 4K | RX 9070 XT 16GB (R$ 6,299.99) | 15,036.31 | Within 4% of the RTX 5070 Ti at native 4K, which costs about 40% more (video 80); first per dollar at 4K on MaxMyBuild, R$ 109.37 per score point in Brazil (sheet 09) |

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
| GPU-bound | Base | Ryzen 5 7600 + RX 9070 GRE | 13,536.31 | 125.2 FPS 1080p / 92.0 1440p* | Start here |
| GPU-bound | Cheapest step up | Ryzen 7 5800X3D (AM4) + RX 9070 XT | 13,970.22 | up to +25% / +29%* for R$ 434 | Best FPS per R$; no CPU upgrade path |
| GPU-bound | Step up with a future | Ryzen 5 7600 + RX 9070 XT | 15,036.31 | up to +25% / +29%* for R$ 1,500 | Recommended on AM5 |
| Esports | **Default** | **Ryzen 5 7600 + RX 9070 GRE** (the 1080p build) | 13,536.31 | Siege: GPU-limited with about 10% CPU margin on the GRE (inference from video 171; 7600 = 7600X, video 34) | **Recommended** for Siege, Rivals and up to 240 Hz |
| Esports | Fortnite, high refresh | Ryzen 7 7800X3D + RX 9070 GRE | 14,666.21 | Siege ceiling +23% (RTX 5090); Fortnite at least +50% (1% lows +65%) in one test (video 172); for R$ 1,130 | Worth it for competitive Fortnite above 240 Hz |
| Esports | Top, 360 Hz and up | Ryzen 7 9800X3D + RX 9070 GRE | 15,136.21 | Siege +4-5%, CS2 +5-13%, Fortnite +8% over the 7800X3D (RTX 4090/5090, videos 165, 175) for R$ 470 | Only to chase the last frames |
| Mixed | Balanced | Ryzen 7 7800X3D + RX 9070 XT | 16,166.21 | both | For both kinds of game |
| Mixed | Maximum | Ryzen 7 9800X3D + RX 9070 XT | 16,636.21 | both | Only R$ 470 over the 7800X3D |

\* Measured on a 9800X3D (sheet 03), so slower CPUs gain less where they limit.

\** Against a Ryzen 5 7600X on an RTX 5090 at 1080p (sheet 14): the ceiling, not the result on an RX 9070 GRE.
The size varies by test: 9800X3D over 7800X3D +8% (video 165), +8-10% (video 02) or +15% (video 158); Siege 7800X3D +18% over the 5800X3D (video 160).
CS2 (varies a lot between runs) at highest settings: 7800X3D +5% (1% lows +13%), 9800X3D +9% (+18%); at competitive settings the 9800X3D leads a 7700X by 24% (video 66, RTX 4090).
On an RX 9070 in four games the 9800X3D leads a 7600X by 8% at 1080p and 3% at 1440p ultra (video 171).

**Not worth it:** an X3D for GPU-bound play (R$ 1,130-1,600 for single-digit gains), an RX 9070 XT only for Valorant or Fortnite Performance mode (inference), the 7700X3D (dearer and slower than the 7800X3D) and the 9850X3D (R$ 1,350 over the 9800X3D for 1%) (sheets 13, 14).

**Esports parts (same GPU as the 1080p build):** keep the base build; change the CPU only for Fortnite or a monitor above 240 Hz. Siege and Fortnite are the yardsticks; the index tables are in the analysis.
RAM stays a cheap 32GB (2x16) kit: DDR5-6000 CL38 while it is the cheaper one (R$ 4,239.99, sheet 13), else 5200 CL40.
6000 CL30 gives an X3D about 4% over 5200 CL40 (videos 145, 168) for over R$ 1,200; on a Ryzen 5 7600 it gives up to 12-17% when CPU-bound, which the GRE rarely lets happen (videos 167, 168, 171).

### Totals by CPU and GPU (R$)

| CPU platform | RX 9060 XT 16GB | RX 9070 GRE | RX 9070 XT |
|---|---|---|---|
| Ryzen 7 5800X3D (AM4) | 11,670.22 | 12,470.22 | 13,970.22 |
| Ryzen 5 7600 (AM5) | 12,736.31 | 13,536.31 | 15,036.31 |
| Ryzen 7 7800X3D (AM5) | 13,866.21 | 14,666.21 | 16,166.21 |
| Ryzen 7 9800X3D (AM5) | 14,336.21 | 15,136.21 | 16,636.21 |

X3D AM5 rows add the Gigabyte B850M Gaming X WiFi6E (R$ 1,299.90; video 27's ASRock warning) and DDR5-6000 CL38 (R$ 4,239.99).
The AM4 row uses the 5800X3D at R$ 1,899.99, MSI B550M Pro-VDH WiFi and DDR4-3200 (sheet 02); Pichau's JUNINHO coupon takes off R$ 190 (sheet 13).
The 7800X3D, 9800X3D, 5800X3D, Gigabyte board and DDR5-6000 prices are from 2026-11-23 (sheet 13); everything else is from 2026-11-19 and was not refreshed.
**Check the GPU first:** KaBuM!'s cheapest offers on 2026-11-23 were higher (9060 XT 16GB R$ 4,564.99, GRE R$ 8,931.78, 9070 XT R$ 7,318.44), and a different GPU price changes these verdicts.

## Shared parts (R$ 8,736.32)

| Part | Pick (R$) | Why |
|---|---|---|
| CPU | Ryzen 5 7600 (999.99) | Same gaming speed as the 7500F, which meupc.net lacks (video 19); the 9600X is only 3% cheaper per MaxMyBuild point and needs a non-ASRock board (sheet 09, video 78) |
| Cooler | Thermalright Phantom Spirit 120 SE (400.37) | No cooler from US$40 to US$100+ consistently beats it (videos 04, 07, 08); still untested by Hardware Busters and Cybenetics (sheet 11), and the cheaper tested ARCTIC Freezer 36 is weak on AMD in videos 08 and 84; 154 mm fits every case finalist (sheets 10, 12) |
| Motherboard | ASRock B850M Pro-A, mATX (899.99) | 8x 50A VRM, same board as the Pro RS without the larger heatsinks (video 14) |
| Memory | 32GB (2x16) DDR5-5200 CL40, Corsair CMK32GX5M2B5200C40 (4,190.00) | R$ 1,310 less than 6000 CL30 for 0.4-12% fewer FPS, least at GPU-bound 1080p/1440p (videos 145-149) |
| SSD | Lexar NM790 1TB (1,299.99) | Cheapest "performance" tier drive, almost half the WD SN850X (sheets 01, 02) |
| Case | Montech Air 903 Max (499.99) | Changed from the Montech XR: 51.2°C CPU / 71.2°C GPU vs 62.2 / 78.5 in TechPowerUp's gaming test, and 1.6 dBA quieter, for R$ 140 more; 180 mm cooler and 400 mm GPU clearance (sheets 10, 12). Lancool 207 still has no store price |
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
| GPU | RX 9060 XT 16GB (R$ 3,899.99, build R$ 12,636.31) | Budget below R$ 4,800 |
| GPU | RX 9070 XT | The R$ 4,799.99 GRE sells out |
| GPU | RX 9070 (R$ 5,799.99) | The 9070 XT costs over 15% more (video 82) |
| CPU | Ryzen 7 7800X3D (R$ 1,679.99) or 9800X3D (R$ 2,149.99) | CPU-bound games; see "Upgrade paths" (sheets 13, 14). The 7600X3D was not found on KaBuM! on 2026-11-23 |
| Motherboard | Gigabyte B850M Gaming X WiFi6E (R$ 1,378.89) | Ryzen 9000 or X3D: ASRock AM5 boards carry reports of dead Ryzen 9000 CPUs after the BIOS fix (videos 27, 78) |
| Platform | AM4: Ryzen 7 5800X3D (R$ 1,899.99) + B550 + DDR4 | R$ 1,066 less than the Ryzen 5 7600 platform for near-equal gaming speed, no upgrade path (video 31; sheets 02, 13, 14) |
| Case | Montech X5 (R$ 399.99) | Coolest finalist, 47.6°C CPU / 70.0°C GPU, but the loudest at 51.7 dBA under its own fan curve; 165 mm cooler limit (sheets 10, 12) |
| Case | Cooler Master MasterBox 600 (R$ 639.99) | 48.1 / 70.1°C at 46.3 dBA, R$ 140 over the Air 903 Max (sheets 10, 12) |
| Cooler | ARCTIC Freezer 36 (R$ 239.99) | R$ 160 cheaper and 99.00% of the FSP MP7 at 25 dBA on Hardware Busters (sheet 11), but weak on AMD in videos 08 and 84 |
| Power supply | Cooler Master MWE Gold 750 V3 (R$ 369.99, 5-year warranty) | Value: quieter and more efficient, but 65.5 mV 12V ripple (sheet 06) and its 850 W sibling reaches 86°C at 600 W in a 45°C hot box (sheet 07) |
| Power supply | Gamemax GX700 (R$ 379.99), Rise Mode Zeus 650 (R$ 354.90) | Value, both approved by TecLab (videos 106, 112) |
| Power supply | Montech Titan PLA 750W | Best 45°C hot-box result on record (sheet 07); sold out in Brazil on 2026-11-19 |

## Rejected

| Part | Why |
|---|---|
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
