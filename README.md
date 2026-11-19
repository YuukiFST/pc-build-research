# pc-build-research

Best-value gaming PC for 1080p and 1440p in a 40°C room in Brazil, picked from hardware reviewers' benchmarks.

> [!WARNING]
> R$ prices are PIX prices from 2026-11-19 (meupc.net, [sheet 02](sheets/02-meupc-brazil-prices-2026-11.md), plus store promotions in sheets 04-05); US$ prices are what a reviewer quoted on the video's date.
> Prices change monthly: check current local prices before buying.

## Builds

| Resolution | GPU | Build total (R$) | Why |
|---|---|---|---|
| 1080p | RX 9070 GRE 12GB (R$ 4,799.99) | 13,396.31 | 125.2 FPS vs 95.4 for the 9060 XT 16GB over 25 games (+31%); cheaper per frame, R$ 38.34 vs 40.88 (sheets 03, 04); MaxMyBuild's smaller +18% gap makes them tie per R$ (sheet 09), but it publishes no method |
| 1440p | RX 9070 GRE 12GB (R$ 4,799.99) | 13,396.31 | 92.0 FPS vs 68.4 (+34.5%) for 23% more money; R$ 52.17 vs 57.02 per frame; 12GB hits no VRAM limit at 1440p (sheet 03); top 1440p pick (videos 15, 23); MaxMyBuild agrees, R$ 94.86 vs 97.80 per score point (sheet 09) |
| 1440p high refresh | RX 9070 XT 16GB (R$ 6,299.99) + DDR5-6000 CL36 | 15,361.31 | XT 12% faster over 52 games, worth it at ≤15% premium (video 82); costs 8.6% more than the RX 9070 (sheet 02); cheapest RDNA 4 card per score point at 1440p, R$ 91.70 (sheet 09); CPU-bound, so faster RAM pays (videos 45, 145-149) |
| 4K | RX 9070 XT 16GB (R$ 6,299.99) | 14,896.31 | Within 4% of the RTX 5070 Ti at native 4K, which costs about 40% more (video 80); first per dollar at 4K on MaxMyBuild, R$ 109.37 per score point in Brazil (sheet 09) |

## Shared parts (R$ 8,596.32)

| Part | Pick (R$) | Why |
|---|---|---|
| CPU | Ryzen 5 7600 (999.99) | Same gaming speed as the 7500F, which meupc.net lacks (video 19); the 9600X is only 3% cheaper per MaxMyBuild point and needs a non-ASRock board (sheet 09, video 78) |
| Cooler | Thermalright Phantom Spirit 120 SE (400.37) | No cooler from US$40 to US$100+ consistently beats it (videos 04, 07); 24 air coolers on a 200 W Ryzen 9 7900X differ by only 3% in clock (sheet 08), and the 7600 draws 88 W (video 34) |
| Motherboard | ASRock B850M Pro-A, mATX (899.99) | 8x 50A VRM, same board as the Pro RS without the larger heatsinks (video 14) |
| Memory | 32GB (2x16) DDR5-5200 CL40, Corsair CMK32GX5M2B5200C40 (4,190.00) | R$ 1,310 less than 6000 CL30 for 0.4-12% fewer FPS, least at GPU-bound 1080p/1440p (videos 145-149) |
| SSD | Lexar NM790 1TB (1,299.99) | Cheapest "performance" tier drive, almost half the WD SN850X (sheets 01, 02) |
| Case | Montech XR (359.99) | Lancool 207 has no store price; GN places the XR behind it among sub-US$100 cases, without numbers (video 92) |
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
| GPU | RX 9060 XT 16GB (R$ 3,899.99, build R$ 12,496.31) | Budget below R$ 4,800 |
| GPU | RX 9070 XT | The R$ 4,799.99 GRE sells out |
| GPU | RX 9070 (R$ 5,799.99) | The 9070 XT costs over 15% more (video 82) |
| CPU | Ryzen 5 7600X3D (R$ 1,489.99) | Chasing high FPS at 1440p high refresh (videos 19, 43) |
| Motherboard | Gigabyte B850M Gaming X WiFi6E (R$ 1,378.89) | Ryzen 9000 or X3D: ASRock AM5 boards carry reports of dead Ryzen 9000 CPUs after the BIOS fix (videos 27, 78) |
| Platform | AM4: Ryzen 7 5700X3D + B550 + DDR4 | R$ 495 less for near-equal gaming speed, no upgrade path (videos 31, 33) |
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

Every decision with its full evidence, source disagreements and open items: [`analysis/build-recommendation.md`](analysis/build-recommendation.md).

## Layout

- `videos/`: one note per video, indexed in [`videos/README.md`](videos/README.md).
- `sheets/`: one note per non-video source (spreadsheet, review, store price), indexed in [`sheets/README.md`](sheets/README.md).
- `analysis/`: the consolidated recommendations, each decision linked to its sources.
- `sources/`: raw data (`sheets/` as TSV, `transcripts/` as Markdown and SRT; captions are auto-generated).
- `AGENTS.md`: the workflow every agent follows.
