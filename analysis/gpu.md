# GPU

The GPU picks, their models and the rejected cards.
What 2026 releases demand is in [games-2026.md](games-2026.md); the Arc B580 detail is in [gpu-arc-b580.md](gpu-arc-b580.md).
Prices are the 2026-11-23 ones in `data/prices.tsv` (sheet 15) unless a line says otherwise.

GPUs are judged on native rendering (user's rule, 2026-11-27).
Upscaled (DLSS, FSR, XeSS) and frame-generation figures below are context, labelled as such, and decide no pick; frame-generation FPS does not improve responsiveness (video 240).

## Decision

| Role | Pick (R$) | Why |
|---|---|---|
| 1080p, 1440p, 4K (builds A, B) | RX 9070 XT 16GB (6,299.99) | 156.5 FPS at 1080p and 118.6 at 1440p over 25 games (sheet 03); 60-81 FPS at native 1440p max settings in the heaviest 2026 releases (video 225); within 4% of the RTX 5070 Ti at native 4K (video 80) |
| Beside an X3D up to R$ 15,000, and in the cheapest build (builds C, D) | RX 9070 GRE 12GB (4,799.99) | 125.2 and 92.0 FPS (sheet 03); the cheapest RDNA 4 card per 1440p frame, R$ 52.17 (sheets 02, 03) |
| GPU-bound play for R$ 500 less | RX 9070 16GB (5,799.99) | 146.4 FPS at 1080p and 109.3 at 1440p (sheet 03), 56-75 in the heaviest 2026 releases (video 225), 224 W against the XT's 310 W (video 41), R$ 53.06 per frame |
| Floor | RX 9060 XT 16GB (3,999.99) | 95.4 and 68.4 FPS (sheet 03); meets every recommended tier of the 2026 releases |

- **Price per frame is flat across the three RX 9070 cards** (R$ 52.17, 53.06 and 53.12 per 1440p frame, sheets 02, 03), so the pick follows the frame rate the use needs, not the ratio.
- **GPU temperature does not decide a pick on its own (the user's rule, 2026-11-27):** it is recorded per model below, but CPU temperature is the critical one, because the builds also pick the cooler. A model is avoided for a reviewer's warning or a fault, not for a few degrees.
- **Sources disagree on the XT at 1440p.** ScatterVolt calls the RX 9070 "where you want to stop" for 1440p and the XT "a 4K GPU" (video 23); Daniel Owen names the RX 9070 the best 1440p value and skips the XT (video 222). Hardware Unboxed buys the XT when it costs up to 15% more (video 82), and in November 2026 wants at least a 10% saving before buying the non-XT, which is about 10% slower (video 196); here the RX 9070 saves about 8% (R$ 500), and the XT is 7-12% faster (videos 82, 225; 8.5% in sheet 03). The builds take the XT; the RX 9070 is the pick for less heat.
- **Sources disagree on 12GB at 1440p.** TechPowerUp's 25-game suite hits no VRAM limit (sheet 03); the 2026 releases do, with RT ([games-2026.md](games-2026.md)).
- **Sources disagree on the GRE's lead over the RX 9060 XT 16GB:** TechPowerUp +31% and +35% (sheet 03), Tom's Hardware +23% and +29%, MaxMyBuild +18% and +24% (sheet 09), Daniel Owen +28% over 29 tests of 2026 games (video 220), Hardware Canucks +33% over 10 games (video 300), Hardware Unboxed "a little over 30%" at an unspoken resolution (video 196). **Which method to follow:** the three sources that ran their own tests agree at +28% to +35% (sheet 03, videos 220, 300), and Tom's sits a little lower. MaxMyBuild derives its scores from Tom's and they do not match Tom's own (sheet 09), so it is dropped. The builds use +28-35%.

**Models.**

| GPU | Model (R$) | Why |
|---|---|---|
| RX 9070 XT | XFX Swift (6,299.99) | Measured: 79°C hotspot and the coolest memory, 74°C, at 21°C ambient; it runs cool by clocking lower and is 4-6% slower (video 75) |
| RX 9070 XT, hot room | XFX Mercury OC (7,099.99 on 2026-11-19, sheet 02) | Coolest hotspot, 76°C, and among the fastest, but memory at 82°C (video 75) |
| RX 9070 GRE | Gigabyte Gaming OC (4,799.99) | The only GRE below an RX 9070 XT; the next costs R$ 6,494.10 (sheet 15). Measured: 75°C peak hotspot and 66°C memory at 1,300 RPM, "slightly louder" than the Sapphire Pulse at 74°C, 72°C and 950 RPM (video 288; no dBA, ambient not spoken). Other GRE cards span 75-83°C at the hotspot (sheet 03) |
| RX 9060 XT 16GB | The cheapest; at equal price the XFX Swift or the Asus Prime | Hotspot / memory / VRM at 21°C ambient: XFX Swift 69 / 80 / 71°C, Asus Prime 70 / 82 / 62°C, ASRock Steel Legend 79 / 85 / 75°C, Sapphire Nitro+ 79 / 84 / 75°C (video 295); Sapphire Pulse 79°C hotspot and 85°C memory at about 16 dBA (video 290). Memory is the tight limit, and the Swift runs it 10-12°C cooler than the Nitro+ (videos 291, 292). The Asus Prime of video 62 has two heat pipes |
| RX 9070 | Any at the listed price | No model has a measured temperature; videos 296 and 297 are unboxings that speak none |

- **Avoid:** ASRock Steel Legend and Gigabyte Gaming RX 9070 XT (hottest hotspots, among the loudest; video 75); the PowerColor Reaper XT for a hot room (40 mm two-slot cooler; 81°C hotspot, 82°C memory and an 87°C VRM at 21°C, the hottest VRM of either roundup; videos 191, 289). A second retail Gigabyte Gaming OC XT read 86°C at the hotspot against 88°C for the first (video 289). The Sapphire Nitro+ and ASRock Taichi use 12V-2x6, which GN dislikes at this power (video 191).
- **Sources disagree on the Sapphire Pulse XT:** hottest GPU average (62°C) and an 86°C VRM in video 75, "ample thermal headroom" in video 156. It is also the card with 90°C memory in that roundup (video 289).
- The PowerColor Hellhound XT (R$ 6,399.99 on 2026-11-19, sheet 02) is the US best value in video 75 but weak in noise-normalized thermals.
- A card model changes FPS by only 4-6% within one chip (video 75).

**Power and the 40°C room.**
The XT draws 310-311 W in every GN test (videos 41, 157) and averages 309 W with spikes to 426 W (video 156); partner cards ask for 750-900 W supplies (video 191).
The RX 9070 draws 224 W (video 41) and the GRE Pulse 244 W in another lab (sheet 03). With the CPU, a GRE system draws 332 W in Star Wars Outlaws, 11 W below an RX 9070 and 111 W below the XT (video 288). An RX 9060 XT 16GB draws 169-180 W (videos 290, 291).
XT hotspots of 76-85°C at 21°C become roughly 95-104°C at 40°C (inference); a -100 mV undervolt was stable on every card and worth 2-6% on the XT and 5-12% on the 9070 (video 82), and in a hot room it should be used without raising board power (inference).

**Rejected.**

| GPU | Why |
|---|---|
| RX 9060 XT 8GB (3,499.99) | R$ 500 below the 16GB; 13 of 19 games use over 8GB at 1080p ultra (video 57). Hardware Unboxed's November 2026 entry pick is an 8GB RTX 5060 Ti, on a US gap of US$500 vs US$750-810 for the 16GB cards (video 196); video 57 measures VRAM use and video 196 prices, and the Brazilian gap is R$ 500, so the rejection follows video 57 |
| Arc B580 (2,349.99) | 72.2 FPS at 1080p and 53.6 at 1440p (sheet 03); the RX 9060 XT 8GB is 27-34% faster on a 10-game average (video 56); weak in Unreal Engine games in an upscaled comparison (video 57). It is the cheapest card per frame (R$ 43.84 at 1440p, sheet 03) and still fits no budget cell. User's call, 2026-11-19 |
| RTX 5070 Ti (9,299.99) | 4-5% over the RX 9070 XT (video 80, sheet 03) for 48% more; "technically on par" for nearly 50% more in the US, one of HUB's strongest "do not buy" calls (video 196) |
| RTX 5070 12GB (6,099.99 on KaBuM!, sheet 13) | 12GB, and about 5% over the GRE for 27% more (videos 220, 225, 228, 288; +5% for +23% in the US, video 196); the RX 9070 is 8-9% faster at native 1080p and 1440p over 17 games (video 155) |
| RTX 5060, RTX 5060 Ti 16GB, RTX 5050 | Rejected on US prices (video 23); no Brazilian price is recorded, so this is open |

## RX 9060 XT 16GB against its rivals

**Over the RTX 5060 (raw performance and pairing):**
- 10-game average (video 01, which tests the 8GB card): 9060 XT +2% on a 9800X3D, +8% on a Ryzen 5 7600, +24% (avg) and +36% (1% low) on a Ryzen 5 5500.
- The RTX 5060 runs PCIe x8. With VRAM spilling (Horizon Zero Dawn) the 9060 XT was up to 61% faster on PCIe 4.0 and over 2x on PCIe 3.0 (video 01). The 9060 XT's full x16 link helps on older boards (video 15).
- On a Ryzen 5 7600 the RTX 5070 is only 7% ahead of the 9060 XT on average (video 01).
- At 1440p the 9060 XT becomes the bottleneck before a 5800X3D, even in Space Marine 2 (video 03).
- AMD has the lowest CPU driver overhead in 2026, at worst about 6% (video 15).

**Over the RTX 5060 Ti 16GB:** the 5060 Ti is 9-10% faster at 1440p across 15 DLSS 4/FSR 4 games, native or upscaled, a sample the creator says favours GeForce (the day-one review had +1%), while costing 25-30% more in July 2025 (US$450-480 vs US$360-370); the 9060 XT "is still the go-to card" (video 61). DLSS 4 looks better and is in more games; FSR 4 is missing from many older games (video 61).
- 9060 XT 16GB power: about 175 W in games, vs 210-220 W for an RX 7700 XT it matches in raster (video 62, Asus Prime). No temperature numbers ("under control").
- In ray tracing (averages that mix upscaled runs) the 9060 XT 16GB beats the RTX 5060 8GB by 42% at 1080p and 64% at 1440p on average (1% lows +71% / +98%); the 5060 Ti 16GB is 25-31% ahead of it in RT (video 62).

**16GB over 8GB:**
- The 9060 XT 16GB on PCIe 3.0 beat the 8GB on PCIe 5.0 in every game tested at 1440p with upscaling (Indiana Jones +47%, Ratchet & Clank about +20%); the 8GB on PCIe 3.0 was "unusable" in almost every game (Spider-Man 2: 16GB +115% avg, +175% 1% lows) (video 65).
  This matters for the AM4 alternative and for budget boards that drop the GPU slot to x8 when a second slot is used: PCIe 4.0 x8 has PCIe 3.0 x16 bandwidth (video 65).
- On a 5800X3D (PCIe 4.0, DDR4-3600) the 16GB scored as on a 9800X3D, while the 8GB lost another 11% in one game (video 65).
- 13 of 19 games use over 8GB at 1080p ultra (video 57).
- PCIe with a 16GB card: the RX 9070 on PCIe 3.0 loses up to 12% in 1% lows at 1440p and 9% at 4K, with averages about equal; PCIe 5.0 over 4.0 adds 4% (RX 9070) to 14% (RTX 5070) in Battlefield 6 at 1440p (video 73). PCIe matters once VRAM spills, as in video 65; with 16GB the cost is small (video 73).
- 16GB is the minimum when spending over US$400 (video 16).
- The 9060 XT 8GB is close to the 16GB at 1080p but the gap grows at 1440p and with RT, where it loses to the B580 (video 15).

## US price drift of the RX 9060 XT 16GB

| Date | 9060 XT 16GB price (US) | Source |
|---|---|---|
| Jun 2025 | US$350 MSRP, often sold out; recommended | video 62 |
| Jul 2025 | US$360-370 (Asus Prime US$440) | video 61 |
| Nov 2025 | US$350, best pick in its tier | video 16 |
| Dec 2025 | US$370 (was 350), "the only card in this range that makes sense" | video 18 |
| May 2026 | US$440, "the only pick under US$500" | video 234 |
| Jul 2026 | US$420-430, Daniel Owen's favourite over the US$550 GRE | videos 220, 222 |
| Nov 2026 | about US$500-600, "just not worth it" | video 15 |
| Nov 2026 | US$650, "US$300 above MSRP" | video 23 |
| Nov 2026 (26th) | US$750, 114% over the US$350 MSRP; the GRE costs US$730 | video 196 |

## Brazilian price per frame and the GRE

**Decision rule against the Brazilian price:**
- 9060 XT 16GB still priced well below a 9070 GRE: buy the 9060 XT 16GB.
- 9060 XT 16GB costing about as much as a 9070 GRE 12GB (about US$530 in video 15): buy the **9070 GRE**. It has 75% of the 9070 XT's cores and is near 100 FPS at 1440p ultra; it is the creator's new default recommendation (video 15). TechPowerUp measured 92.0 FPS (sheet 03).
- Tight budget: the **RX 9060 XT 16GB** is the floor of the build. The Arc B580 is no longer a budget pick ([gpu-arc-b580.md](gpu-arc-b580.md)).
- Brazil, 2026-11-19: 9060 XT 16GB R$ 3,999.99 vs 9070 GRE R$ 4,799.99, a 20% premium, with the GRE in only one model at that price (sheet 02).
  Same day, TerabyteShop sold the Asus Prime OC 9060 XT 16GB at R$ 3,899.99 PIX in a Black November promotion with 8 units left; the GRE premium becomes 23.1% (R$ 900) (sheet 04).
- **TechPowerUp 2026 suite (sheet 03, 25 games, max settings, 9800X3D):** 1440p average FPS 9060 XT 16GB 68.4, 9070 GRE 92.0, RX 9070 109.3, RX 9070 XT 118.6, Arc B580 53.6; 1080p 95.4, 125.2, 146.4, 156.5, 72.2.
  R$ per 1440p frame (sheet 02 prices): 9060 XT 16GB 58.48 (57.02 at the sheet 04 promotion), **GRE 52.17**, 9070 53.06, 9070 XT 53.12. The GRE is the value pick at both 1080p and 1440p; the 9060 XT 16GB only saves absolute money.
  GRE Pulse: 58°C GPU, 75°C hotspot, 72°C memory, 27.1 dBA, 244 W gaming, idle 8 W; ASRock Steel Legend 54 / 79 / 68°C, 31.4 dBA, 255 W; Acer Nitro 56 / 83 / 84°C, 35.9 dBA, 245 W (lab ambient not stated). About +10% from overclocking.
- **MaxMyBuild cross-check (sheet 09, 2026-11-19):** an aggregator whose GPU scores claim Tom's Hardware as the source; at 1440p and 4K they match Tom's raster table within 2 points, at 1080p they sit 9-10 points above it, and no date or method is published.
  R$ per score point (own calculation, sheet 02 prices): 1440p GRE 94.86 vs 9060 XT 16GB 97.80, RX 9070 94.93, **RX 9070 XT 91.70**; 1080p GRE 69.57 vs **9060 XT 16GB 68.49**.
  It confirms the GRE over the 9060 XT 16GB at 1440p and the XT for 1440p high refresh and 4K (cheapest RDNA 4 card per point at both, first per dollar at 4K in the US).
  **Disagreement on the GRE's lead over the 9060 XT 16GB:** TechPowerUp +31.2% at 1080p and +34.5% at 1440p (sheet 03), Tom's +22.8% / +28.9%, MaxMyBuild +18.2% / +23.7% (sheet 09).
  With MaxMyBuild's gap the two cards tie per point at 1080p in Brazil (the 9060 XT 16GB is 1.6% cheaper); with TechPowerUp's the GRE is 8.6% cheaper per frame.
  The pick stays on TechPowerUp, which publishes its games, settings and test PC; MaxMyBuild publishes none.
- The sources disagree on the B580's CPU driver overhead: still present on slow CPUs in December 2025 (video 18) vs fixed by November 2026 (video 15). Video 56 (September 2025) reconciles them: driver 7028 removed it in 8 of 10 games on a Ryzen 5 5600, but a Ryzen 5 2600 still loses 9-40% and Horizon Zero Dawn Remastered still loses 21% on the 5600. With a Ryzen 5 7600 this matters little either way.
- The sources disagree on the 9060 XT 8GB's lead over the B580: 15-20% (video 16) vs 27-34% on the 10-game average, by CPU (video 56).

## RDNA 4 against GeForce and each other

- RX 9070 vs RTX 5070 at launch MSRP (US$550 vs US$549): the 9070 is 0-18% ahead in 4K raster and 6-15% at 1440p/1080p in most games; the 5070 wins heavy RT by 46-57% (Black Myth: Wukong) and its 12GB runs out in Cyberpunk RT at 4K (video 41).
  Ancient Gameplays, June 2025, 17 games native: the 9070 is +9% at 1080p and +8% at 1440p at stock (+6% and +5% overclocked), up to +33-35% in Black Ops 6, while the 5070 wins S.T.A.L.K.E.R. 2, Kingdom Come 2 (+7% at 1440p) and CS2 at 1440p and 4K (+14% at 4K). In RT the 9070 leads Cyberpunk at 1440p, Resident Evil 4 (+20%) and The Witcher 3 (+27% 1% lows); the 5070 leads Alan Wake 2 path tracing by 13%. The RX 9070 cost US$599 against US$549 (video 155).
- RX 9070 XT vs RX 9070: about 9-12% faster for about 9% more money at MSRP; the XT draws about 86 W more (video 41).
- RX 9070 XT vs RTX 5070 Ti: about equal in native raster; the 5070 Ti wins heavy RT by 41-110% (video 42, one tester; the creator wants to retest a 1% low result).
- RTX 5060: performs like an RTX 3070 / 4060 Ti, 8GB on PCIe x8; the RX 9070 is 75-96% faster where quoted (video 29).
- RX 9070 XT vs RTX 5070 Ti at 1440p: matches it in F1 24, Horizon Zero Dawn, Hellblade 2, Starfield and Cyberpunk for US$150 less; the 5070 Ti wins Cyberpunk RT Overdrive by a wide margin and has better DLSS and efficiency (videos 47, 48). Agrees with videos 41 and 42.
- RX 9070 XT vs RTX 5070: 15% faster on average with 16GB vs 12GB, for US$50 more; RX 9070 vs RTX 5070: about 5-10% ahead, but optimum would pay the US$50 for the XT (video 47).
- Upscaled 1440p comparisons, 9800X3D, October-November 2025 (videos 63, 64):

  | Pair (1440p geomean) | Native | FSR 4 / DLSS 4 Quality | Source |
  |---|---|---|---|
  | RX 9070 XT over RTX 5070 (23 games) | +24% | +22% | video 63 |
  | RX 9070 XT over RX 9070 (23 games) | +10% | +8% | video 63 |
  | RTX 5070 Ti over RX 9070 XT (22 games) | +5% | +2% | video 64 |
  | RTX 5070 Ti over RX 9070 (22 games) | +15% | +9% | video 64 |

  US street prices: 9070 US$550, 5070 US$550, 9070 XT US$650 (MSRP 600), 5070 Ti US$750. HUB calls the RX 9070 the best deal of the three in October (video 63) and "the real winner" against the 5070 Ti, 20% cheaper per frame (video 64). This supports the RX 9070 for 1440p high refresh.
  One upscaling step closes the gap: a 9070 on Balanced matches a 9070 XT on Quality (video 63) and a 5070 Ti on Quality (video 64).
  The 5070 Ti still wins Cyberpunk ultra RT (+13% at Quality, +24% 1% lows), Stellar Blade and Spider-Man 2 (video 64), matching videos 42 and 48.
- **2026 updates (videos 80, 82):**
  - RX 9070 XT vs RTX 5070 Ti, 52 games, May 2026: 5070 Ti ahead by about 1.5% at 1440p (1% lows 108 vs 107) and about 4% at native 4K (84 vs 81 FPS); the 2025 55-game test had the 9070 XT 5% behind. The 5070 Ti wins RT-heavy titles (Indiana Jones RT +56%, F1 25 RT +20-24%, Doom path tracing +63% at 31 FPS, "unplayable on both"); the 9070 XT wins Call of Duty and several raster titles. Prices: 9070 XT US$710 vs 5070 Ti from US$980, almost 40% more; the creator would accept 20% and buys the 9070 XT "every time" (video 80).
  - RX 9070 XT over RX 9070, 52 games, August 2026: +12% at both 1440p and 4K (launch review: +9% / +14%, video 63), largest with heavy RT at 4K (Spider-Man 2 +29%). US prices: 9070 from US$630 (commonly 650), XT about US$720-730, about 11% more. Rule: buy the XT at a premium of 15% or less, else the 9070 (video 82).
  - Tuning: -100 mV undervolt, VRAM 2,700 MHz and +10% board power were stable on every card tested, worth +5-12% on the 9070 and +2-6% on the XT (video 82). In a 40°C room, undervolt without raising board power (inference).
- RTX 5070 Ti launch (GN, February 2025): "do not buy"; MSRP US$750 but partner cards US$850-900+; performs like an RTX 4080; 264 W in FFXIV 4K; 29.2 dBA; temperatures on screen only (video 81). It draws less than the 9070 XT's 310 W (video 41), but the 2026 price gap keeps the 9070 XT the 4K pick (videos 80, 81).
- **Nvidia CPU overhead (video 83, October 2026, 9800X3D and Ryzen 5 5600, 1080p/1440p native):** on the 9800X3D the 9070 XT and 5070 Ti tie at high presets and the 9070 XT is 4% ahead at low; on the 5600 the 9070 XT is 4% ahead at high and 9% at low (the captions make the 4%/9% sentence ambiguous). Worst case Battlefield 6 Low: the 5070 Ti leads by 20% on the 9800X3D at 1080p, but on the 5600 the 9070 XT leads by 22% (1080p) and 33% (1440p). The creator calls the overhead "not very" serious and relevant only to "Zen 3 and older". The 7500F/7600 (Zen 4) were not tested; expect the impact between the two CPUs tested (inference).
  Agrees with video 79: on a Ryzen 5 5600 in Siege, an RX 9070 gave 32% more FPS than an RTX 5090.
- Against an RTX 5090 the 9070 XT is far behind (+61% for the 5090 at native 1440p high), but wins some 1% lows at low settings and Space Marine 2 upscaled, from Nvidia's driver overhead even on a 9800X3D (video 59). The overhead should be at least as large on a 7500F/7600 (inference).
- **Power disagreement:** optimum puts the 9070-series Red Devil cards "around the 300 W mark", read at the wall and in software (video 47); GN measured 224 W for the RX 9070 and 310 W for the RX 9070 XT at the cables (video 41). GN's measurement is the more direct one.

## Upscaling and frame generation

- Frame generation: use it only above about 60 FPS input and never in competitive games (video 49), so compare GPUs on native frame rates.
  Video 58 disagrees on the input floor: its creator uses XeSS 3x from a 40-50 FPS base in single-player games, by feel and without latency numbers; it agrees on avoiding 4x artifacts in shooters. XeSS multi frame generation on a discrete Arc needed an unofficial driver mod in February 2026 (video 58).
- Upscaler ranking at 1080p: DLSS 4, FSR 4, then DLSS 3 tied with XeSS XMX, XeSS DP4A, and FSR 3 last (video 57). XeSS Quality renders at a 1.7x scale vs 1.5x for DLSS/FSR Quality (video 57).

## Partner cards, temperature and power

- **RX 9070 XT partner cards (video 75, July 2025, 14 cards, F1 25 4K for 1 h at 21°C):** games differ by only 4-6% between cards; GPU average 51°C (XFX Mercury, Asus TUF) to 62°C (Sapphire Pulse); hotspot 76°C (Mercury) to 79°C (XFX Swift, Quicksilver), most cards 80-85°C; memory 74-90°C; VRM 57-86°C. Picks: XFX Mercury (US$780), Sapphire Nitro+ (US$770) and Pure (US$740); best value PowerColor Hellhound (US$750); least desirable ASRock Steel Legend and Gigabyte Gaming (hottest hotspot, among the loudest). The XFX Swift (US$720) runs cool by clocking lower and is 4-6% slower. Prices US$715-850 vs a US$600 MSRP.
  At 40°C ambient the 80-85°C hotspots become roughly 100°C (inference), so the cooler choice matters more than the 4-6% FPS gap.
- RX 7900 XT (GN, October 2023): beats the RTX 4070 Ti in raster by double digits and loses RT by 3-9%; Hellhound 330 W, hotspot 84°C, ambient not stated (video 76). RX 7900 GRE (March 2024, US$549): competes with the RTX 4070, 4 games only, no power or temperature data (video 77). Both are old data and mostly sold used now (inference).
- The Arc B580 Limited Edition runs at 62°C at 21°C ambient (video 53); the RTX 5070 Ti runs in the low 60s °C at 21°C ambient (video 48) and the RTX 5080 peaks at 65°C at 25°C ambient (video 49). For a 40°C room the 9070's lower draw means less heat in the room (inference).
- **RX 9070 efficiency (video 152, April 2025):** in Alan Wake 2 the RX 9070 matches the RX 7900 XT at 260 W vs 380 W, and draws over 100 W less than the RX 6950 XT while beating it by up to 17% (1080p), 18% (1440p) and 23% (4K); in RT it is 21-23% ahead of the 7900 XT, which it ties in raster. No temperatures spoken. The 7900 GRE in that video is the old RDNA 3 card, not the RX 9070 GRE. Lower draw at equal FPS means less heat in a 40°C room (inference).
- **RX 9070 XT vs RTX 5080 (video 150, April 2025):** the 9070 XT reaches up to 93% of the 5080 at 1080p and 88% at 1440p; the 5080 is "up to 27% faster" for "up to 40% more" money. RDNA 4 RT nearly caught RDNA 3 raster gaps (Cyberpunk RT 1440p: 9070 XT +24% over the 7900 XTX), but path tracing still favours Nvidia (Alan Wake 2: 5080 +54% at 1440p). 16GB fell short only in Space Marine 2 with 4K textures. An undervolted 9070 XT "below 300 W, 250, 260" still performs "decently well". Early-driver issues then: CS2 at 1440p/4K and Black Ops 6 frame generation.
- RX 9070 XT launch reviews: within 5-6% of the RTX 5070 Ti at 4K raster while the 5070 Ti is 22-62% more efficient (video 157); in The Last of Us at 4K the RX 9070's 1% lows are 23% above the RTX 5070's (video 156). Video 71 tests 55 games but shows its FPS on screen only.
- **Nvidia driver overhead reaches Zen 4:** on a Ryzen 5 7600 in Battlefield 6 multiplayer the RX 9070 XT is 5-10% ahead of the RTX 5080 at 1080p low and about 10% at 1080p ultra; the 5080 leads only from 1440p ultra up, and the margin is about the same on a Ryzen 5 5600. The RX 9060 XT 16GB beats the RTX 5060 Ti 16GB by 8-10% at 1080p there and loses by 6% at 1440p ultra (video 280). With four cores the overhead costs more: a quad-core trails by 14% on an RTX 3090 against 4% on an RX 6900 XT (video 275).
- **RX 9070 GRE review (video 288, 9800X3D, native):** 84 FPS at 1440p over 15 games, the same as the RX 7900 GRE; 5-6% behind the RTX 5070, 16-17% behind the RX 9070 and 25-26% over the RTX 5060 Ti 16GB. With RT over 7 games it is 10% behind the RTX 5070 at 1440p and 17% behind the RX 9070, and in Forza Horizon 6 at extreme with RT it falls 9% behind the 16GB RX 7900 GRE, which the creator puts down to VRAM. At US$550 he says it should cost US$500 at most.
- **RX 9070 GRE CPU scaling (video 300, 10 games, resolution not spoken):** from a 9800X3D to a Ryzen 5 5600X the GRE loses about 5% on average and the RX 9070 and RTX 5070 7-10%; Baldur's Gate 3 plateaus on the 5600X; CS2 shows no CPU scaling on these cards. The RX 9070 is 23% over the GRE there, against 19-20% in video 288 and 17-19% in sheet 03.
- **RX 9060 XT 16GB reviews (videos 290, 295):** 70 FPS at native 1440p over 18 games, 1% behind the RTX 5060 Ti 16GB, and 6% behind at 1080p (video 295); the RX 9070 is 52-79% above it in GN's suite, and the RTX 5060 8GB drops to a 21 FPS 0.1% low in Cyberpunk at 1080p with RT medium where the 16GB card holds (video 290).
- **Forza Horizon 6 (video 294):** the RX 9070 XT trails the RTX 5070 Ti by 4% at 1440p Extreme with RT and by 12-20% without, which Hardware Unboxed suspects is a driver problem.
- Avoid list in November 2026 (video 23): RTX 5050 (US$400), RTX 5060 (US$440), RTX 5060 Ti 16GB, RTX 5070 (US$900), RTX 5070 Ti (US$1,350), RTX 5080 (US$2,000).
  Hardware Unboxed, 2026-11-26 (video 196): RX 9070 GRE US$730 is the value pick, +25% over the RTX 5060 Ti 16GB (US$810) for about 10% less; RX 9070 and 9070 XT both about US$980, so the XT; RTX 5070 Ti from US$1,440; RTX 5080 US$2,200, 125% over the 9070 XT for 16% more at 4K. He advises not buying a GPU now if it can wait.
