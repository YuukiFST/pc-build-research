# Build recommendations by resolution

Updated 2026-11-27, based on videos 01 to 260 (196, 242, 244, 246-248 and 251 pending) and sheets 01-15 (`sheets/`).
Videos 17, 20 and 21 (PC Builder, recommendations without benchmarks) were removed at the user's request.

> **Prices:** US$ prices are the US prices quoted in a video on that video's date.
> Build totals by budget use meupc.net on 2026-11-23 (sheet 15); see "Builds by budget" and the matrix in `builds.md`.
> Other R$ prices are the PIX prices on meupc.net on 2026-11-19 (sheet 02), a one-day snapshot of the Brazilian market; the RX 9060 XT 16GB is the TerabyteShop promotion price the same day (sheet 04).
> Hardware prices change over time and by region, so check current local prices before buying.

> **Native rendering (user's rule, 2026-11-27):** GPU picks use native FPS. Upscaled (DLSS/FSR/XeSS) and frame-generation figures stay in the notes but do not decide a pick; frame-generation FPS does not improve responsiveness (video 240). Sections written before this date may still quote upscaled figures as context.

## Builds by resolution

The CPU platform, cooler, motherboard and memory are shared; the GPU changes with resolution.
Every part below is on meupc.net with a store price on 2026-11-19 (sheet 02); parts the site lacks were replaced with equivalents from the same videos.

| Resolution | GPU (R$, sheet 02) | CPU | Evidence |
|---|---|---|---|
| **1080p** | RX 9070 GRE 12GB (Gigabyte Gaming OC, R$ 4,799.99); RX 9060 XT 16GB (Asus Prime OC, R$ 3,899.99 on promotion, sheet 04) if the budget stops below R$ 4,800 | Ryzen 5 7600 | Changed on 2026-11-19 (second time): the GRE averages 125.2 FPS at 1080p over 25 games vs 95.4 for the 9060 XT 16GB (+31%), and costs less per frame in Brazil, R$ 38.34 vs R$ 40.88 at the promotion price (R$ 41.93 at R$ 3,999.99) (sheets 02-04); TechPowerUp rates it good for high-refresh 1080p. The Arc B580 left the picks as too weak for current games (user's decision; 72.2 FPS at 1080p, sheet 03); see "Arc B580: dropped from the picks". The 9060 XT 8GB saves only R$ 500 over the 16GB on promotion (R$ 600 at the sheet 02 price; sheets 02, 04), and 13 of 19 games use over 8GB at 1080p ultra (video 57). |
| **1440p** | RX 9070 XT 16GB (R$ 6,299.99, build C); RX 9070 GRE 12GB (Gigabyte Gaming OC, R$ 4,799.99) at the high preset; RX 9060 XT 16GB to save R$ 900 (R$ 3,899.99 on promotion, sheet 04) | Ryzen 5 7600 | Changed on 2026-11-27 for 2026 releases: at native 1440p max settings the 9070 XT gets 58-84 FPS, the GRE 46-84 and the 9060 XT 16GB 36-61, and 12GB falls short in Resident Evil Requiem, Forza Horizon 6 and Black Ops 7 with RT (videos 220, 225, 232); the XT costs within 2.5% of the GRE per frame (sheet 15, videos 220, 225). See "What 2026 releases demand from the GPU". Before: the GRE at 92.0 FPS over TechPowerUp's 25 games at max settings, 34.5% over the 9060 XT 16GB, with no VRAM limit in that suite (sheet 03); the creator's top 1440p pick (videos 15, 23). Only the Gigabyte GRE sits near R$ 5,000 (sheet 02). |
| **1440p high refresh** | RX 9070 XT 16GB (R$ 6,299.99); RX 9070 16GB (R$ 5,799.99) if the XT premium passes 15% | Ryzen 5 7600; an X3D to chase high FPS | Changed on 2026-11-19: the XT is 12% faster over 52 games and worth it at a premium of 15% or less (video 82); in Brazil it costs 8.6% more than the 9070 (sheet 02), and TechPowerUp's 2026 suite puts it 8.5% ahead at 1440p (118.6 vs 109.3 FPS), the same price per frame (sheet 03). The 9070 does about 140 FPS at 1440p medium (video 15). X3D choice: 7800X3D top of SS tier at 171 FPS (video 19) vs the 7600X3D (R$ 1,489.99, sheet 02) getting "most of" the 7800X3D (video 43); see the CPU section. |
| **4K** | RX 9070 XT 16GB: XFX Swift (R$ 6,299.99) or XFX Mercury OC (R$ 7,099.99) for a hot room | Ryzen 5 7600 | 9070 XT is the value pick (videos 16, 18), "the only high-end card worth buying" at about US$800 (video 23). Within 4% of the RTX 5070 Ti at native 4K over 52 games while the 5070 Ti costs about 40% more (video 80). For the heat: Mercury has the coolest hotspot (76°C) and is among the fastest; Swift runs at 79°C hotspot with cool memory but is 4-6% slower; PowerColor Hellhound (R$ 6,399.99) is the US best value but weak in noise-normalized thermals; avoid the ASRock Steel Legend and Gigabyte Gaming (video 75). The PowerColor Reaper (R$ 6,299.99) was not in video 75. At native 4K the CPU stops limiting the GPU (video 03), but with DLSS Balanced the 9800X3D is still 17-21% ahead of a 7700X (video 66). |

**Power supply by resolution:** 650-750 W 80 Plus Gold for 1080p/1440p builds; 750-850 W for the RX 9070 XT build.
GPU board power measured by GN: RX 9070 224 W, RX 9070 XT 310 W, RTX 5070 231 W (video 41).
Pick for a hot room: **Pichau Cluster 750W** (R$ 445.99, sheet 02; hotspot 69-75°C at 100-110% in TecLab's lab, clean OPP, native 12VHPWR; video 97); value alternatives Cooler Master MWE Gold 750 V3 (R$ 369.99 on sale, 5-year warranty; 65.5 mV ripple on Cybenetics, sheets 05, 06), Gamemax GX700 (R$ 379.99) and Rise Mode Zeus 650 (R$ 354.90) (videos 106, 112; sheet 02). Wattage still sized by inference; unit quality now from TecLab bench tests (videos 93-144).

The rest of this file is the evidence behind the shared parts and the 1440p choice the user needs.

## Builds by budget

The matrix (R$ 5,000 to 20,000 by use) and its parts are in `builds.md`; prices in sheet 15. The decisions behind it:

- **Base CPU on AM5:** the 7600X at R$ 1,049.99, R$ 110 under the 7600 (sheet 15) and 2-3% faster over 12 games (video 187). Its higher heat in a 40°C room is not measured here; the Phantom Spirit stays.
- **Up to R$ 10,000:** Ryzen 5 5600 + GRE + 16GB DDR4 (R$ 9,868.83) over 5600 + RX 9060 XT 16GB + 32GB (R$ 9,621.99, 512GB SSD): the GPU sets the frame rate at 1440p (video 79) and 16GB holds in 12 of 13 games (video 74). Radeon suits the slow CPU (videos 01, 79, 83).
  **Other side:** video 79 says a 5600 can disappoint even with an RX 9070, and the creator of video 74 prefers 32GB at normal prices; video 160 rejects AM4 for new builds.
- **5500X3D (R$ 1,476.00):** +R$ 646 over the 5600, above a 5600X by 14-23% (video 36, see video 69), but it does not fit beside the GRE under R$ 10,000.
- **DDR4 gaming CPU, candidate:** the Core i5-14600KF (R$ 1,299.99) matches the 5800X3D (R$ 1,899.99) in games (video 195; video 31: 5800X3D +2% medium, equal at the highest presets), and CPU + board cost R$ 768.91 less (sheet 15).
  **Other side:** video 31 tested the 14600K on fast DDR5. On DDR4-3600 CL14 the 14700K only ties the 5800X3D and the 14600K is at most 10% slower (video 22); 14th-gen gaming loses about 16% from DDR5-7200 to DDR4 (video 22), and the 5800X3D uses about 20% less gaming power than a 14700K.
  It does not replace build G until DDR4-3200, power and VRM data exist. LGA1700 is also a dead platform.
- **5700X (R$ 999.99):** a bit faster than the 5600 (video 195), but it takes build A to R$ 10,038.83, over the cap.
- **Wait or buy:** video 195 advises waiting for Nova Lake (Q1 2027) and Zen 6; NAND fell about 20% in recent weeks.
- **4K CPU choice:** a 9800X3D is +3% over a 7600X or 5800X3D on an RTX 5090 (video 194, satire with real data; agrees with videos 79, 171).
- **RX 9070 XT models:** the Nitro+ and Taichi use 12V-2x6, which GN dislikes at this power; the Reaper is a 41 mm two-slot card with no measured temperature (video 191).
- **7800X3D:** 84°C in Cinebench all-core and full gaming speed on the cheapest AM5 boards (video 192); its CS:GO loss to the 7700X (-19%) predates CS2.
- **Rejected low-cost CPUs:** 8400F, 12400F and 225F (videos 187, 189, 190), 5500 (video 01).
- **Up to R$ 15,000 the 9070 XT fits** (R$ 14,919.75): +29% FPS at 1440p over the GRE for R$ 1,500 (sheet 03), +28% over 29 tests of 2026 games with 16GB where 12GB runs short (videos 220, 225, 232). It is the 1440p pick for 2026 releases; the GRE stays the 1080p and esports pick.
- **Above R$ 15,000:** only an X3D for CPU-bound 1440p has support. An RTX 5070 Ti costs R$ 3,000 more than a 9070 XT (48%) for about 4-5% (video 80, sheet 03).

## User build (1080p, 1440p at most, 40°C ambient)

User constraints: plays at 1080p, 1440p at most, in a city where ambient temperature often reaches 40°C.
Brazilian prices: meupc.net PIX prices on 2026-11-19 (sheet 02).

### Parts

| Part | Pick (R$, sheet 02) | Alternative |
|---|---|---|
| CPU | **Ryzen 5 7600** (AM5, R$ 999.99); the 7500F is not on meupc.net | Ryzen 5 9600X (R$ 1,111.00, 11% more, inside video 19's rule) only with the non-ASRock board below; AM4 Ryzen 7 5700X3D (R$ 2,471.00) saves only about R$ 500 now (see "AM4 vs AM5 in Brazil") |
| GPU | **Radeon RX 9070 GRE 12GB**, Gigabyte Gaming OC (R$ 4,799.99) | RX 9060 XT 16GB (Asus Prime OC R$ 3,899.99 on promotion, sheet 04; R$ 3,999.99 otherwise) to save; RX 9070 XT (R$ 6,299.99) if the Gigabyte GRE sells out or for 1440p native ultra in 2026 releases (see "What 2026 releases demand from the GPU"). Not the Arc B580 (see GPU section) |
| Cooler | **Thermalright Phantom Spirit 120 SE** (R$ 400.37); kept on 2026-11-19 (sheets 11, 12) | ARCTIC Freezer 36 (R$ 239.99) to save R$ 160, tested on Hardware Busters but weak on AMD in videos 08 and 84; Peerless Assassin 120 Black (R$ 512.13) only if it drops below the SE (video 84) |
| Motherboard | **ASRock B850M Pro-A** (mATX, R$ 899.99); the ATX B850 Pro-A is not on meupc.net | ASRock B850M Pro RS (R$ 1,418.86) for its larger VRM heatsinks; ASRock B850M Steel Legend WiFi (R$ 1,748.90) for Wi-Fi in place of the B850M Riptide WiFi (video 14); **Gigabyte B850M Gaming X WiFi6E** (R$ 1,378.89) for a Ryzen 9000 or X3D (videos 14, 27, 78) |
| Memory | **32GB (2x16) DDR5-5200 CL40**, Corsair Vengeance CMK32GX5M2B5200C40 (R$ 4,190.00), chosen by the user for value | Corsair Vengeance DDR5-6000 CL36 (R$ 4,655.00, R$ 465 more) for 1440p high refresh or an X3D; DDR5-6000 CL30 (R$ 5,499.99) costs R$ 1,310 more. Cost of 5200: about 0-12% depending on how CPU-bound the game is (videos 145, 147; see Memory) |
| SSD | **Lexar NM790 1TB** (LNM790X001T-RNNNG, R$ 1,299.99), sheet 01 "performance" tier | ADATA Legend 900 1TB (R$ 1,339.99); Kingston KC3000 2TB (R$ 2,999.99) for 2TB. Avoid QLC and variant-lottery models (sheet 01) |
| Power supply | **Pichau Cluster 750W** (R$ 445.99; Gold, ATX 3.x, lowest hotspot of the 650-850 W units TecLab tested; 1-year warranty at review) (video 97) | Cooler Master MWE Gold 750 V3 (R$ 369.99 on sale, 5-year warranty, quieter but 65.5 mV ripple; sheets 05, 06); Gamemax GX700 (R$ 379.99, video 112); Rise Mode Zeus 650 (R$ 354.90, video 106); avoid XPG Kyber 750 (85°C bulk cap, sheet 06), Montech AP650, Corsair CV650, Gigabyte P650B (videos 129, 117, 120) |
| Case | **Montech Air 903 Max** (R$ 499.99, sheet 12); changed from the Montech XR on 2026-11-19 (sheet 10) | Montech X5 (R$ 399.99) if noise matters less; Cooler Master MasterBox 600 (R$ 639.99); buy the Lancool 207 if it returns near its last price, R$ 619.89 (video 92; sheets 10, 12) |

**Total (PIX, 2026-11-19, sheets 02, 12):** shared parts R$ 8,736.32; with the RX 9070 GRE **R$ 13,536.31**, with the RX 9060 XT 16GB R$ 12,636.31 on the sheet 04 promotion (R$ 12,736.31 at R$ 3,999.99), with the RX 9070 XT R$ 15,036.31.

## Evidence by decision

### GPU: RX 9060 XT, and which version

**Over the RTX 5060 (raw performance and pairing):**
- 10-game average (video 01): 9060 XT +2% on a 9800X3D, +8% on a Ryzen 5 7600, +24% (avg) and +36% (1% low) on a Ryzen 5 5500.
- The RTX 5060 runs PCIe x8. With VRAM spilling (Horizon Zero Dawn) the 9060 XT was up to 61% faster on PCIe 4.0 and over 2x on PCIe 3.0 (video 01). The 9060 XT's full x16 link helps on older boards (video 15).
- On a Ryzen 5 7600 the RTX 5070 is only 7% ahead of the 9060 XT on average (video 01).
- At 1440p the 9060 XT becomes the bottleneck before a 5800X3D, even in Space Marine 2 (video 03).
- AMD has the lowest CPU driver overhead in 2026, at worst about 6% (video 15).

**Over the RTX 5060 Ti 16GB:** the 5060 Ti is 9-10% faster at 1440p across 15 DLSS 4/FSR 4 games, native or upscaled, a sample the creator says favours GeForce (the day-one review had +1%), while costing 25-30% more in July 2025 (US$450-480 vs US$360-370); the 9060 XT "is still the go-to card" (video 61). DLSS 4 looks better and is in more games; FSR 4 is missing from many older games (video 61).
- 9060 XT 16GB power: about 175 W in games, vs 210-220 W for an RX 7700 XT it matches in raster (video 62, Asus Prime). No temperature numbers ("under control").
- In ray tracing the 9060 XT 16GB beats the RTX 5060 8GB by 42% at 1080p and 64% at 1440p on average (1% lows +71% / +98%); the 5060 Ti 16GB is 25-31% ahead of it in RT (video 62).

**16GB over 8GB:**
- The 9060 XT 16GB on PCIe 3.0 beat the 8GB on PCIe 5.0 in every game tested at 1440p with upscaling (Indiana Jones +47%, Ratchet & Clank about +20%); the 8GB on PCIe 3.0 was "unusable" in almost every game (Spider-Man 2: 16GB +115% avg, +175% 1% lows) (video 65).
  This matters for the AM4 alternative and for budget boards that drop the GPU slot to x8 when a second slot is used: PCIe 4.0 x8 has PCIe 3.0 x16 bandwidth (video 65).
- On a 5800X3D (PCIe 4.0, DDR4-3600) the 16GB scored as on a 9800X3D, while the 8GB lost another 11% in one game (video 65).
- 13 of 19 games use over 8GB at 1080p ultra (video 57).
- PCIe with a 16GB card: the RX 9070 on PCIe 3.0 loses up to 12% in 1% lows at 1440p and 9% at 4K, with averages about equal; PCIe 5.0 over 4.0 adds 4% (RX 9070) to 14% (RTX 5070) in Battlefield 6 at 1440p (video 73). PCIe matters once VRAM spills, as in video 65; with 16GB the cost is small (video 73).
- 16GB is the minimum when spending over US$400 (video 16).
- The 9060 XT 8GB is close to the 16GB at 1080p but the gap grows at 1440p and with RT, where it loses to the B580 (video 15).

**Price drift is the open risk:**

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

**Decision rule against the Brazilian price:**
- 9060 XT 16GB still priced well below a 9070 GRE: buy the 9060 XT 16GB.
- 9060 XT 16GB costing about as much as a 9070 GRE 12GB (about US$530 in video 15): buy the **9070 GRE**. It has 75% of the 9070 XT's cores and is near 100 FPS at 1440p ultra; it is the creator's new default recommendation (video 15).
- Tight budget: the **RX 9060 XT 16GB** is the floor of the build. The Arc B580 is no longer a budget pick (see "Arc B580: dropped from the picks").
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
- The sources disagree on the B580's gap to the 9060 XT 8GB: 15-20% (video 16) vs 27-34% on the 10-game average, by CPU (video 56).

#### Arc B580: dropped from the picks (2026-11-19)

The user judges the Arc B580 too weak for current games, and the evidence already recorded here points the same way:

| Evidence | Source |
|---|---|
| About 60 FPS average at 1440p across a large game aggregate | video 15 |
| 15-20% slower than the RX 9060 XT 8GB | video 16 |
| 27-34% slower than the RX 9060 XT 8GB on the 10-game average, by CPU | video 56 |
| 7 Unreal Engine titles in the bottom 10 against the RTX 5050; Mafia: The Old Country -24%, below 60 FPS with upscaling; The Alters -13%, Arc Raiders -8 to -10% | video 57 |
| XeSS missing in some 2025 games (Kingdom Come Deliverance 2), falling back to FSR 3 / 2.2, "very bad at 1080p" | video 57 |
| Weak or broken in Gears 5 (-34%), Halo Infinite (-31%), Black Ops 6 and Rainbow Six Siege (-22%), Starfield frame times, Hunt: Showdown stutter, Skull and Bones (does not load) | videos 52, 55 |

- **The other side:** ScatterVolt ranks the B580 top of S tier as the "budget hero" at about US$300 (video 15), and HUB found the choice against a US$270-300 9060 XT 8GB "difficult" after driver 7028 (video 56).
  That verdict is about value at a US$250-300 budget; this build's floor is now the RX 9060 XT 16GB.
- **Brazil, 2026-11-19:** B580 from R$ 2,349.99 (ONIX) vs R$ 3,999.99 for the 9060 XT 16GB, 70% more (sheet 02).
  The B580 stays only as a last resort for a budget that cannot reach the 9060 XT 16GB; the Arc B570 and RX 9060 XT 8GB leave the build too.
- The launch data below stays for reference.

#### Arc B580 in detail (videos 51-56)

All launch reviews tested on a Ryzen 7 9800X3D at the US$249-250 MSRP of December 2024, against the RTX 4060 (US$300) and RX 7600 (US$250).

| Measure | Result | Source |
|---|---|---|
| vs RTX 4060, 1080p | +7% (12 games); -1% (50 games) | videos 53, 55 |
| vs RTX 4060, 1440p | +14% (12 games); +20% (LTT's games); +5% (50 games) | videos 53, 51, 55 |
| vs RX 7600 | +8% at 1080p, +21% at 1440p | video 53 |
| vs RTX 5050 (Dec 2025, both US$250), 1080p | +14% native, +11% at equal render resolution, 1% lows +23% (16 games) | video 57 |
| Cost per frame at 1440p | 27% cheaper than the 4060 at launch; about 21% after the 50-game retest | videos 53, 55 |
| Ray tracing | 18-20% behind the 4060, 55% ahead of the 7600 (6 games, upscaled) | video 53 |
| VRAM (12GB vs 8GB) | The Last of Us 1440p: +29% avg, +110% 1% lows; Horizon Forbidden West 1440p: +56% avg, +113% 1% lows; 4060 frame-time spikes over 120 ms in Cyberpunk RT | videos 53, 55, 52 |
| Gaming power | 190 W rated; 141-170 W vs 121-126 W for the 4060; about 50 W over the 4060; about 135 W in Cyberpunk 1440p RT | videos 52, 53, 54 |
| Transients and PSU | 241 W spike in F1; one 8-pin; LTT recommends 600 W+ | video 51 |
| Idle power | about 35 W vs 11 W for the 4060 | video 52 |
| Temperature (Limited Edition) | GPU 62°C, memory 70°C, 2,850 MHz at 21°C ambient, closed case; hotspot never above 76°C (ambient not stated) | videos 53, 51 |

- The lead grows with resolution: it is a 1440p card more than a 1080p one (videos 52, 53, 55).
  At 1080p even a 9800X3D shows overhead in some games: Dragon Age Veilguard -15%, Space Marine 2 -16% vs the 4060 at 1080p but ahead at 1440p (video 55).
- Unreal Engine titles are a weak spot: all 7 sat in the bottom 10 vs the RTX 5050, worst Mafia: The Old Country (-24%) (video 57).
- Weak games: Gears 5 (-34%), Halo Infinite (-31%), Black Ops 6 and Rainbow Six Siege (-22%), Starfield (bad frame times), Hunt: Showdown (stutter), Skull and Bones (does not load) (videos 52, 55). Competitive shooters favour the 4060 (video 55).
- Resizable BAR is mandatory (video 51); every AM5 board supports it (general knowledge).
- Drivers at launch: 2 issues found by GN vs over 40 at the Alchemist launch (video 52); HUB rates stability "good, not flawless" and wants a 20% discount over the 4060/7600 to cover the risk (videos 53, 55).
- After the fix, HUB calls the choice between a US$250 B580 and a US$270 9060 XT 8GB "difficult", and would pick the B580 if the 9060 XT costs US$300 (video 56). In November 2026 the 9060 XT 8GB costs about US$500 (video 23); the B580 was the 1080p pick on that basis until 2026-11-19, when it was dropped (see above).
- Keep a B580 on driver 7028 or newer: the fix is per game (video 56).
- **40°C ambient:** 62°C at 21°C ambient becomes roughly 80°C at 40°C (inference). The 35 W idle draw adds heat to a hot room (inference from video 52's number).
- The sources disagree on the 8GB 9060 XT: best sub-US$300 pick in late 2025 (videos 16, 18) vs "top of C tier, overpriced" (video 15) and "basically a 5060 with x16, avoid" at US$500 (video 23) in November 2026.
  The disagreement tracks price, not performance.
- Budget cards in November 2026 (video 23): Arc A750 about US$200 (the creator's favourite budget card), Arc B570 US$290 (about US$260 on sale), Arc B580 near US$300.
- RX 9070 vs RTX 5070 at launch MSRP (US$550 vs US$549): the 9070 is 0-18% ahead in 4K raster and 6-15% at 1440p/1080p in most games; the 5070 wins heavy RT by 46-57% (Black Myth: Wukong) and its 12GB runs out in Cyberpunk RT at 4K (video 41).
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
- Frame generation: use it only above about 60 FPS input and never in competitive games (video 49), so compare GPUs on native frame rates.
  Video 58 disagrees on the input floor: its creator uses XeSS 3x from a 40-50 FPS base in single-player games, by feel and without latency numbers; it agrees on avoiding 4x artifacts in shooters. XeSS multi frame generation on a discrete Arc needed an unofficial driver mod in February 2026 (video 58).
- Upscaler ranking at 1080p: DLSS 4, FSR 4, then DLSS 3 tied with XeSS XMX, XeSS DP4A, and FSR 3 last (video 57). XeSS Quality renders at a 1.7x scale vs 1.5x for DLSS/FSR Quality (video 57).
- **RX 9070 XT partner cards (video 75, July 2025, 14 cards, F1 25 4K for 1 h at 21°C):** games differ by only 4-6% between cards; GPU average 51°C (XFX Mercury, Asus TUF) to 62°C (Sapphire Pulse); hotspot 76°C (Mercury) to 79°C (XFX Swift, Quicksilver), most cards 80-85°C; memory 74-90°C; VRM 57-86°C. Picks: XFX Mercury (US$780), Sapphire Nitro+ (US$770) and Pure (US$740); best value PowerColor Hellhound (US$750); least desirable ASRock Steel Legend and Gigabyte Gaming (hottest hotspot, among the loudest). The XFX Swift (US$720) runs cool by clocking lower and is 4-6% slower. Prices US$715-850 vs a US$600 MSRP.
  At 40°C ambient the 80-85°C hotspots become roughly 100°C (inference), so the cooler choice matters more than the 4-6% FPS gap.
- RX 7900 XT (GN, October 2023): beats the RTX 4070 Ti in raster by double digits and loses RT by 3-9%; Hellhound 330 W, hotspot 84°C, ambient not stated (video 76). RX 7900 GRE (March 2024, US$549): competes with the RTX 4070, 4 games only, no power or temperature data (video 77). Both are old data and mostly sold used now (inference).
- The Arc B580 Limited Edition runs at 62°C at 21°C ambient (video 53); the RTX 5070 Ti runs in the low 60s °C at 21°C ambient (video 48) and the RTX 5080 peaks at 65°C at 25°C ambient (video 49). For a 40°C room the 9070's lower draw means less heat in the room (inference).
- **RX 9070 efficiency (video 152, April 2025):** in Alan Wake 2 the RX 9070 matches the RX 7900 XT at 260 W vs 380 W, and draws over 100 W less than the RX 6950 XT while beating it by up to 17% (1080p), 18% (1440p) and 23% (4K); in RT it is 21-23% ahead of the 7900 XT, which it ties in raster. No temperatures spoken. The 7900 GRE in that video is the old RDNA 3 card, not the RX 9070 GRE. Lower draw at equal FPS means less heat in a 40°C room (inference).
- **RX 9070 XT vs RTX 5080 (video 150, April 2025):** the 9070 XT reaches up to 93% of the 5080 at 1080p and 88% at 1440p; the 5080 is "up to 27% faster" for "up to 40% more" money. RDNA 4 RT nearly caught RDNA 3 raster gaps (Cyberpunk RT 1440p: 9070 XT +24% over the 7900 XTX), but path tracing still favours Nvidia (Alan Wake 2: 5080 +54% at 1440p). 16GB fell short only in Space Marine 2 with 4K textures. An undervolted 9070 XT "below 300 W, 250, 260" still performs "decently well". Early-driver issues then: CS2 at 1440p/4K and Black Ops 6 frame generation.
- Avoid list in November 2026 (video 23): RTX 5050 (US$400), RTX 5060 (US$440), RTX 5060 Ti 16GB, RTX 5070 (US$900), RTX 5070 Ti (US$1,350), RTX 5080 (US$2,000).

### What 2026 releases demand from the GPU (2026-11-27)

The user asked that the builds follow what current GPU-bound games demand.
Videos 199-239 (Daniel Owen, April-September 2026) test 2026 releases on this build's GPU classes; videos 197, 198 and 202 are Hardware Unboxed Q&As on GPU and PC aging.
All FPS are on a Ryzen 7 9800X3D unless stated; most game tests read the on-screen counter, so treat single figures as about ±5 FPS (inference).
Video 196 (Hardware Unboxed, Top 5 GPUs, November 2026) is still missing: its captions returned HTTP 429.

**Official requirements (the "high 1440p" tier is where this build sits):**

| Game (engine) | Recommended | High / 1440p 60 | Top tier | Source |
|---|---|---|---|---|
| Control Resonant | 1440p Balanced upscaling, 60 FPS medium: RTX 3060 Ti / RX 6700 XT, 8GB | RT medium 1440p Balanced: RTX 4070 Ti / RX 9070, 10GB | Path tracing 4K: RTX 5080, 12GB | videos 201, 227 |
| Gears of War: E-Day (UE5, hardware RT required) | 1080p 60 medium with upscaling: RX 9060 / RTX 5050, 6GB | 1440p 60 high: RX 9060 XT / RTX 5060, 8GB, Ryzen 5 5600 | 4K 60 ultra: RTX 5070 Ti / RX 7900 XT, 12GB, 7800X3D | video 203 |
| Fable | 1200p 60 or 1440p 30 medium: RX 9060 XT / RTX 5060, 8GB, Ryzen 5 5600 | 1440p 60 high: RX 9070 / RTX 5070, 12GB | 4K 60 ultra: RTX 5080, 16GB | video 206 |
| Halo: Campaign Evolved (UE5) | 1440p 60 medium: RX 7600 XT / RTX 3070, 8GB | 4K 60 high: RX 9070 / RTX 3080 Ti, 12GB, 32GB RAM | 4K 60 ultra: RTX 4080 | video 226 |
| Subnautica 2 (UE5) | 1440p 60 medium: RX 6700 XT / RTX 3070 | 1440p 60 high: RX 6900 XT / RTX 4070, 12GB, 32GB RAM | 4K 60 high: RTX 5070 Ti, 16GB | video 237 |
| The Blood of Dawnwalker (UE5; August chart assumes Balanced upscaling) | — | 1440p 60 high: RX 7600 XT / RTX 4060, 8GB, Ryzen 7 5700X (April: RTX 4070 Ti / RX 7800 XT, native) | 4K 60 ultra: RX 9070 / RTX 4070 Ti, 12GB, 7800X3D | videos 209, 238 |
| AC Black Flag Resynced (Anvil, all tiers upscaled) | 1080p 60 medium Balanced, hardware RT: RX 6600 XT / RTX 3060 12GB | 1440p 60 high Quality: RX 6800 XT / RTX 3080, Ryzen 5 5600X | 4K 60 ultra, extended RT: RX 7900 XTX / RTX 4090 | video 239 |
| Phantom Blade Zero (UE5) | 1440p 60 with upscaling: RX 6700 XT / RTX 3060 Ti, 8GB, Ryzen 5 5600X | RT 1080p 60: RTX 5060 | Path tracing 4K 60: RTX 5080 | video 210 |
| Silent Hill Townfall (UE5) | 4K 30 high, Balanced: RX 7800 XT / RTX 3080, 32GB RAM | — | — | video 215 |
| Beast of Reincarnation (UE5) | 1080p 60 medium, Performance upscaling: RX 6700 XT / RTX 3060 12GB | — | — | video 214 |

- Most targets now assume upscaling (videos 201, 203, 209, 210, 214, 239); Gears probably means dynamic resolution (video 203). Daniel Owen calls the CPU and RAM columns overstated in several (videos 203, 226, 237, 238).
- The RX 9060 XT 16GB meets every recommended tier; the RX 9070 (and so the 9070 XT) is named for the 12GB "high" tiers of Fable, Halo and Dawnwalker (videos 206, 209, 226). The 9070 GRE has the 12GB but about 17% less speed than the 9070 (video 225), so it sits at the edge of those tiers (inference).
- Measured against a spec: the 9070 XT gets 89 FPS native at 1440p high in AC Black Flag, well above the RTX 3080 tier (videos 221, 239); the RTX 3060 beats Beast of Reincarnation's 1080p spec without Performance upscaling (video 213). The specs look conservative where tested.

**Measured at 1440p, native rendering (user's rule: no upscaling or frame generation):**

| Game, preset | RX 9060 XT 16GB | RX 9070 GRE | RX 9070 XT | Source |
|---|---|---|---|---|
| Resident Evil Requiem, max + RT | 39 | 50 | 71 | videos 220, 224 |
| Forza Horizon 6, Extreme + RT | 39 | 48 | 60-69 | videos 220, 224, 235 |
| Forza Horizon 6, Extreme, RT off | 71 | — | — | video 235 |
| Crimson Desert, ultra | 50 | 65 | 81 | videos 220, 224 |
| Battlefield 6, Overkill | 61 | 84 | — | video 220 |
| Clair Obscur, Epic | 36 | 46 | 60 | videos 220, 224 |
| Control Resonant, ultra, RT off | mid-40s (low preset over 60) | — | 84 | videos 205, 199 |
| Gears of War: E-Day beta, ultra / high / medium | — | — | 60 / 83 / 93 | video 211 |
| Halo: Campaign Evolved, ultra / high | upper 30s / 50-60 | — | 58 / 74 | videos 218, 217 |
| AC Black Flag Resynced, ultra high + RT extended / high + RT standard | — | — | 64 / 89 | video 221 |
| Mortal Shell 2, high | about 60 | — | — | video 208 |
| 007 First Light, ultra / low | about 50 / about 70 | — | — | video 230 |
| Subnautica 2, high / Epic | — (RTX 5060 Ti 16GB: 40s-50 / about 30) | — | upper 80s-90s / mid-40s | video 233 |

**Measured at 1080p, native:** only the 9060 XT class is tested. RX 9060 XT 16GB: Control Resonant ultra mostly over 60 (video 205); Forza Horizon 6 max + RT 56, Extreme 93 (video 235). RTX 5060 Ti 16GB: Subnautica 2 high in the 70s, Epic about 40 (video 233).

- Averages at 1440p over 29 tests: the GRE is +28% over the 9060 XT 16GB (video 220), the RX 9070 +20% over the GRE and the 9070 XT +28% (video 225), matching TechPowerUp's +18.8% / +28.9% (sheet 03).
- **Reading:** at native 1440p max settings in 2026 games the 9060 XT 16GB gets 36-61 FPS, the GRE 46-84 and the 9070 XT 58-84. Only the 9070 XT holds about 60 at native ultra in nearly every 2026 title; the GRE needs the high preset in the heaviest (Resident Evil Requiem, Forza Horizon 6 with RT, Clair Obscur). Native high gains 28-39% over ultra on the XT (Gears 60 to 83, Halo 58 to 74, AC Black Flag 64 to 89; videos 211, 217, 221) at little visual cost, and is Daniel Owen's sweet spot (videos 211, 217, 233).
- At 1080p the GRE is about 28% above the 9060 XT (video 220, measured at 1440p), so 1080p native ultra at 60+ is likely on the GRE (inference).
- Specs that assume upscaling understate native needs: native 1440p 60 needs roughly a tier above the listed card (inference).

**12GB on the GRE: now a limit at 1440p max + RT.** This revises "12GB hits no VRAM limit at 1440p" (sheet 03, TechPowerUp's 25-game suite, which has none of these games).
- Resident Evil Requiem max + RT native: GRE 50, RX 9070 65, XT 71 (video 225); the RTX 5070 (12GB) 49 vs the 9070's 65, with 13GB allocated on the 9070 (video 232).
- Forza Horizon 6 Extreme + RT: GRE 74 vs 9070 102 with FSR 4 Balanced, the only GRE-vs-9070 figure for this game and upscaled, so the native gap is not measured (video 225); with frame-time spikes; the GRE's lead over the 9060 XT falls to 13-23% from the usual 26-39% (video 220). The 12GB RTX 4070 and 5070 also spike there (videos 219, 223).
- Black Ops 7 max + ray reconstruction: RX 9070 84 vs RTX 5070 46, almost 14GB allocated on the 9070 (video 232).
- Native fix: a lower RT or texture setting (inference; videos 219 and 229 cleared Resident Evil Requiem only with DLSS Balanced, which also cuts VRAM use). Forza Horizon 6 needs lower RT (inference from video 225). Crimson Desert, Clair Obscur and Battlefield 6 show no limit on the GRE (video 225).
- 8GB fails in 3 of 5 2026 games at 1440p (Resident Evil Requiem 47 vs 75, Forza Horizon 6 38 vs 70, Pragmata broken lighting), agreeing with video 57 (video 231).

**Radeon-specific risks in 2026 releases:**
- No FSR 4 in Beast of Reincarnation (FSR 3 only, video 213), 007 First Light (old FSR, video 230) and Subnautica 2 (no FSR, video 233). Under the native rule this only removes a fallback.
- Heavy RT and path tracing: Control Resonant RT high, RTX 5070 Ti +39%, measured only with Balanced upscaling (video 199); Cyberpunk path tracing +46% (video 224); path tracing locked to Nvidia in Resident Evil Requiem, Pragmata and Control's top tier (videos 199, 224, 232).
  With RT off or medium the 9070 XT ties or beats the 5070 Ti: 1440p overall 5070 Ti +1% (video 224), Gears +3-12% to the XT (video 211), Halo a tie (video 217), AC Black Flag XT ahead (video 221).
  **Disagreement:** Forza Horizon 6 at launch has the two tied native at 1440p (60 vs 60) and the 5070 Ti +4% at 4K without RT (79 vs 82) (video 235), while video 224 a month later has the XT ahead (69 vs 68 native); a patch or driver change is the likely cause (inference).
  The RTX 5070 Ti costs 48% more in Brazil (sheet 15); every creator here still calls the 9070 XT the better value (videos 198, 222, 224, 234).

**CPU: the Ryzen 5 5600 class caps 2026 releases at about 60-80 FPS.**

| Game | Ryzen 5 5600X limit | Source |
|---|---|---|
| Gears of War: E-Day beta | 60-70 FPS, CPU near 100% | video 212 |
| Control Resonant | 60-70 FPS, GPU use 60-78% | video 204 |
| Halo: Campaign Evolved | 70-80 FPS on an RTX 4070 Super | video 218 |
| Mortal Shell 2 | about 80 FPS in NPC-heavy scenes | video 208 |
| 007 First Light | 75-80 FPS at low settings | video 230 |
| WARDOGS | into the 70s in crowds | video 200 |
| Beast of Reincarnation | into the 40s while loading assets | video 213 |
| Corsair Cove | 60-70 with DLSS, fine for a city builder | video 216 |
| Subnautica 2 | not the limit with an RTX 3060 at 1080p | video 233 |

- Build A (Ryzen 5 5600 + GRE): at native 1440p ultra the GRE (46-84) is the limit first; the 5600 cap bites at 1080p or the high preset, where the GRE passes 60-80 (inference).
- Even a 9800X3D caps Gears at about 120-130 FPS, a CPU limit measured with upscaling on (video 212). No Ryzen 5 7600 was tested in these games.

**Value against these demands (US prices from the videos, Brazil from sheet 15):**
- Daniel Owen's US verdicts: the GRE should cost US$500 or less, against US$550; at US$430 he prefers the 9060 XT 16GB, and the RX 9070 at US$580-600 is "strictly better value" (videos 220, 225); he would take the RTX 5070 over the GRE in the US (video 228). His July guide names the RX 9070 the best 1440p value and skips the 9070 XT at US$690 (video 222); in May he rated the 9070, 9070 XT and 5070 all defensible (video 234).
- Brazil (2026-11-23, own calculation): GRE R$ 4,799.99 vs 9060 XT 16GB R$ 3,999.99 is +20% money for +28% FPS; RX 9070 R$ 5,799.99 is +20.8% for +20%, a tie per frame with 16GB; 9070 XT R$ 6,299.99 is +31.3% for +28%, about 2.5% worse per frame; RTX 5070 R$ 6,099.99 (sheet 13) is +27% for +5% (videos 220, 225, 228).
- How long the build lasts: a part falls out once it drops below the PS6 cross-generation level; Hardware Unboxed sees no 9070 XT at US$500 by the end of 2027 and next-generation GPUs 12-18 months away, so buying now is reasonable (videos 198, 202).

**Effect on the picks (2026-11-27):**
- **1440p: the RX 9070 XT (build C) becomes the 1440p pick, not the GRE.** Judged on native rendering (user's rule), it is the only card here that holds about 60 FPS at ultra in the 2026 games above, has 16GB for the RT presets that break 12GB, and costs within 2.5% of the GRE per frame in Brazil.
  The GRE (build B) stays the 1440p option at the high preset; the RX 9070 (R$ 5,799.99) is the middle step, the GRE's price per frame with 16GB.
- **1080p: the GRE stays.** The 9060 XT already reaches about 60 native at 1080p ultra in Control and Forza (videos 205, 235), and the GRE is 28% above it.
- **Build A:** fine for 60 FPS targets; above 80 FPS in 2026 UE5 games the 5600 is the limit (table above).

### CPU: Ryzen 5 7600 (7500F where sold)

**7500F vs 7600 vs 9600X (video 19, US$ November 2026, 1080p averages):**

| CPU | Tier | Price | FPS |
|---|---|---|---|
| Ryzen 5 7500F | SS, best FPS per dollar | 120 | about 130 |
| Ryzen 5 7600 | C | 150 | 132 |
| Ryzen 5 7600X | B (bottom) | 170 | 135 |
| Ryzen 5 9600X | A | 170-180 (under 150 on sale) | 145 |

- **Brazil, 2026-11-19 (sheet 02):** the 7500F is not on meupc.net; Ryzen 5 7600 R$ 999.99, 7600X R$ 1,068.99, 9600X R$ 1,111.00, 7600X3D R$ 1,489.99.
  The 9600X costs 11% more than the 7600, inside the "about US$20 more" rule below, but it is Ryzen 9000, the family in the ASRock death reports (video 78): take it only with a non-ASRock board such as the Gigabyte B850M Gaming X WiFi6E (R$ 1,378.89, R$ 479 more than the ASRock B850M Pro-A).
  With a GPU-bound 1080p/1440p build (video 03), that R$ 590 total is better spent on the GPU (inference).
- **MaxMyBuild CPU value chart (sheet 09, 1080p, scores from Tom's Hardware, 9850X3D = 100):** 7500F 61.0, 7600 63.4, 7600X 67.3, 9600X 72.6, 7600X3D 79.3, 7800X3D 85.6, 9800X3D 97.0.
  In Brazil (own calculation, sheet 02 prices) the 9600X costs R$ 15.30 per point, the 7600 R$ 15.77 and the 7600X R$ 15.88, a 3% spread; the 7600X3D R$ 18.79.
  The 9600X's +14.5% score for +11.1% price agrees with video 19 (about 10% faster); it does not overturn the pick, since the 7600's score is not in Tom's current table (origin unknown) and the 9600X adds R$ 479 for a non-ASRock board.
  In the US view the 7600 ranks 58 of 128 only because its US boxed price (US$225.99) sits above the 9600X (US$172.55); the 7500F ranks first.
- The 7600 is "a 7500F with integrated graphics and a stock cooler" (video 19).
  This build uses an aftermarket cooler, so the stock cooler adds nothing; the iGPU helps only for troubleshooting without a GPU (general knowledge).
- The 7500F class shows a mild bottleneck with an RX 9070 / RTX 5070 at 1080p and none at 1440p (video 19).
- The 9600X is about 10% faster than the 7600 and worth it under US$150 (video 19).
- The 9600X is 3-6% faster than the 7600X across 12 games, at US$185 like the 7600 in September 2025; the 7600 includes a box cooler, the 9600X does not (video 44).
- The 7600 draws 88 W all-core (PPT), ties the 7600X at 1080p, and PBO adds 2-4% in productivity and about nothing in games (video 34).
  GN calls the Wraith Stealth box cooler "just not that good" and recommends an aftermarket cooler for PBO or a cramped case (video 34).
- Six cores are enough: in Battlefield 6 multiplayer on an RTX 5090 the 8-core 9700X is only 4-10% ahead of the 6-core 9600X at the same clock, and the 6-core 7600X is almost 40% faster than the 8-core 5800X (video 72). The two extra cores of a 7800X3D over a 7600X3D look worth up to about 10% (inference from video 72).
- Zen 5 adds little for gaming: the 9700X is 3% over the 7700X and the 9950X about 1% over the 7950X (videos 67, 68); HUB's September 2024 pick was the 7700X or 7800X3D over the 9700X (video 60). Windows 11 24H2 lifted the 9700X 7% on average (video 60); no video tests whether Zen 4 gains the same.
- PBO on a 9950X adds about 1% in games for 15% more power (video 68), matching the 7600's 2-4% in productivity and about nothing in games (video 34). Leaving PBO off loses nothing in a 40°C room (inference).
- Moving from a single-CCD chip such as a 7600 to a dual-CCD Ryzen 9 can lose a lot of performance without a fresh Windows install; single-CCD and X3D upgrades need only the chipset driver (video 68). Core parking setup applies only to dual-CCD parts (video 67).
- HUB names the 7500F, 7600 and 7600X the best-value gaming CPUs in November 2024 (video 66).
- Ancient Gameplays (video 151, June 2024, RX 7900 XTX): the 7500F is up to 29% faster than a 5600X on DDR4-3200 across 14 games, and the 7600 non-X is "even better" for "like 20 bucks more". The Ryzen 5 8400F (16 MB L3) loses to the 5600X in CS2 (-33%), MW2 (-18%) and LoL (-27%): skip it as a cheaper AM5 chip.
- HUB's December 2024 pick for a new build is the Ryzen 5 7600 or the 7500F from AliExpress: almost 20% faster in games than an i5-12400F on DDR5 and almost 30% on DDR4; a full system costs US$890 vs US$730 (20% more), and cost per frame ties at worst (video 85). The 9600X and 9700X were poor gaming buys at that date's prices (video 85); video 19 (November 2026) accepts the 9600X under US$150, so the verdict tracks price.
- GN's 2024 awards: 9800X3D best for gaming (US$480; +26.9% over the 7800X3D in Baldur's Gate 3); 7600X3D most efficient (43 W in Baldur's Gate 3); 5700X3D best upgrade (US$180-230, within 10 points of the 5800X3D); Ryzen 5 5500 "not good enough" (video 86). GN's mid-range award went to the 12700KF (US$190) for mixed use, naming the 5700X3D for gaming only (video 86).
- **Sources disagree on AM4:** HUB calls AM4 and LGA1700 dead platforms in December 2024 (video 85), while videos 31, 33 and 36 treat the 5700X3D as valid after the DDR5 price rise; the dates explain most of it (inference).
- Ryzen 9 5900XT (August 2024): a slightly slower 5950X for US$10 less; the i7-13700K is 34% faster over 13 games; HUB's AM4 gaming order is 5700X3D, 5800X3D, then 5700X (video 91). Not a gaming pick.
- Intel does not change the pick: the 9700X trails the 14700K by 3% across 42 games on 24H2 while the 14700K draws 171 W vs 84 W in Baldur's Gate 3 (video 60); the 265K trails the 14700K by 8% in games and HUB's cost per frame favors the 7700X by 35% (video 38), and GN recommends the 7800X3D or 5700X3D for gaming over it (video 37); the 14700K reaches 284 W all-core (video 39); the 270K Plus is about 3% over the 9700X in games while drawing 35-58% more, and the creator would pay US$80 more for a 7800X3D on AM5 (video 40).
- Z890 boards start at US$190 (ASRock Z890 Pro-A, no Wi-Fi) or US$210-230 with Wi-Fi in January 2025; none overheated with a 285K at 239-289 W (video 46). An ASRock B850M Pro RS cost US$130 ten months later (video 27).

- The Ryzen 5 7600X delivers over 70% of a 9800X3D's performance for under half the price; the 9800X3D costs 67% more per frame (video 03).
- A 9060 XT-class GPU cannot use a top CPU at 1080p ultra or at 1440p (video 03).
- AM5 is officially supported through 2027+ (video 12), which leaves a path to an X3D later.
  LGA1851 is replaced in 2027 (video 19).

**Which X3D for high refresh (sources disagree):**
- 7800X3D: top of SS tier, US$330-340, 171 FPS; 9800X3D top of S at about US$420 and 194 FPS (video 19).
- 7800X3D over 7600X3D: 0% (FFXIV), 5.4% (Stellaris), 7.2% (F1 24), 9% (BG3), 19% (Starfield) for US$150-180 more; GN says the 7600X3D gets "most of" the 7800X3D (video 43). The 7800X3D pulls clearly ahead only in CPU-heavy games like Starfield.
- 9800X3D over 7800X3D: +3.4% to +26.9% per game, about 16% in CPU-heavy titles; worth it only near price parity (video 30).
- Upscaling brings the CPU limit back: on an RTX 4090 at 4K with DLSS Balanced the 9800X3D is 17-21% ahead of the 7700X (Space Marine 2 +21%, Hogwarts +33%, ACC over +60%; The Last of Us +1.4%) (video 66). 1440p with upscaling renders near 1080p, so the 1080p CPU gaps apply there (inference). 7800X3D owners need not upgrade (video 66).
- 1080p CPU tests predict ageing: the 5800X3D tied the 5800X at 4K DLSS in 2022 games but was 25% ahead in 2024 games (video 66).
- 7700X3D vs 7800X3D: the 7800X3D is 5% faster single-thread and 7% multi-thread, and the 7700X3D is "very close" in most games; at July 2026 US prices the 7800X3D costs only US$10 more (US$340 vs US$330), and the creator calls the 7700X3D a good buy only at US$299 or less (video 35).
- Gaming power: 7600X3D 34-43 W, 7800X3D 43-69 W, 9800X3D 54-99 W (videos 30, 43); 7700X3D about 80 W vs 140-150 W for the Core Ultra 5 250K Plus (video 35). Lower draw helps in a 40°C room (inference).
- ASRock boards and X3D chips: see the motherboard section before planning an X3D upgrade.

**5700X3D (AM4) alternative:**
- The 5800X3D matches or beats the 7500X3D in BF6 and ARC Raiders and loses in bandwidth-sensitive games (Spider-Man 2 -17%, Marvel Rivals -11 to 14%) (video 02).
- The 5800X3D is end of life; the 5700X3D is the AM4 option (video 07).
- No upgrade path.
- The 5600X3D matches the 7500F in games for about US$100 more and is an AM4 upgrade only (video 19).
- 5500X3D (GN, August 2025): level with or slightly above a Ryzen 5 7600 in F1 24 and FFXIV; the 5700X3D is 2-10% ahead, the 5600X3D about 9-11%, the 5800X3D 14-24%, the 9800X3D 37-53%. It runs 3,950 MHz, 50 MHz short of spec. No power or temperature data (video 69).
  **Brazilian price:** about US$240-250 converted at one Brazilian retailer at launch, about US$200 in August 2025 (video 69), vs US$178 on AliExpress in June 2026 (video 36).
  The sources differ on its standing: about a 7600 (video 69) vs the 7600X up to 12% faster at 1080p (video 36); different CPUs, games and memory.
- The 5800X3D (US$350) and Core i7-14700K (US$370) tie on DDR4-3600 at 177 FPS (12-game average); both make sense only for someone who already owns DDR4, not for a new build (video 22).
- Gaming gap to AM5 is near zero: the 5800X3D is 1% behind the 9600X at medium and level at ultra, and the 5700X3D is 5% behind the 5800X3D (video 31, January 2026). A stock 7500F gives 94% of the 5700X3D; a tuned 7500F is up to 8% ahead and the 7600X 10-12% ahead (video 33). The 5700X3D beats the 7600X in Baldur's Gate 3 and trails in Siege (video 32).
- 5800X3D scaling (HUB, August 2025, 4 games): about equal to the 7600X on the 4-game geomean (-3% average, -6% 1% lows on an RTX 5090 at 1080p/1440p); up to almost 30% over a Ryzen 5 5600; 23-30% behind the 9800X3D at 1080p on the 5090. With an RX 9070 or 9060 XT 16GB at 1440p almost every game was GPU limited, so AM4 X3D and a 7600-class CPU give the same FPS at this build's GPU tier; Space Marine 2 stays CPU limited (9800X3D 130 FPS, 5800X3D and 7600X about 90 FPS at 1080p medium). The creator rates the 5800X3D/5700X3D fine up to an RTX 5080 or 4090 (video 79).
- The winner flips by game: AM4 X3D in cache-heavy games (BG3, ACC, MSFS), DDR5 in bandwidth-heavy games, and Zen 4 has better 1% lows in several games (videos 31, 33).
- Across generations of X3D the gap is larger: the 7700X3D is 30% ahead of the 5700X3D at 1080p (16-game average on an RX 7900 XTX), but at 1440p the 5700X3D still averages 150 FPS (video 35).
- **5800X3D on DDR4 vs new DDR5 CPUs (video 154, Lock Gamer, July 2026, RTX 5090, 1080p low/medium):** DDR4-3600 on X570 vs a 9600X, 9700X and Core Ultra 7 265K on DDR5-6000. The 5800X3D wins or ties most games (Alan Wake 2 160 / 116 vs 9700X 147 / 111; Battlefield 6 157 / 112 vs 147 / 109; Starfield 10-25% ahead) and loses Fortnite, The Last of Us Part II (265K 177 / 137) and Horizon Forbidden West; the overall gap is 4-6%, which the creator expects to vanish under a GPU limit. Productivity favours AM5 (Cinebench R24 single-thread 40-45% behind).
- **5800X3D vs 7700X (video 153, November 2022, RX 6800, 1080p):** the 7700X on DDR5-6000 only edges the 5800X3D (Far Cry 6 +8 FPS avg, +11 FPS 1% low) and loses Spider-Man; in Hitman 3 its lead grows from +8 FPS on CL36 to +17 FPS on CL32, the same timing sensitivity as videos 145-146. Stock 7700X hit 94.5°C multi-core; a fixed all-core 100 MHz under boost cut 15°C single-core and 14°C multi-core with no loss, a useful tweak for a 40°C room (the 7600 draws far less, inference).
- Every creator recommends AM5 for a new build because of the upgrade path (videos 31, 32, 33), but in June 2026 a cheap AM4 system cost about what the DDR5 alone cost, which makes it "a valid stopgap until RAM prices fall" (video 36).
- B550 boards for a 5700X3D (2020 tests, Ryzen 9 at 140 W): MSI B550M Pro-VDH WiFi (best value) and ASRock B550M Pro4; MSI B550M Bazooka is the coolest cheap board. Avoid the Asus Prime B550M-A (103-109°C) and the Gigabyte B550M DS3H, which the creator rules out for high ambient (video 25). At US$180: B550 Tomahawk, Gaming Edge WiFi, Aorus Pro; the Aorus Elite runs 7-17°C hotter than the Pro (video 26).
  These are 2020 prices and BIOS; a 5700X3D needs a newer BIOS (general knowledge).

**AM4 vs AM5 in Brazil (sheet 02, PIX, 2026-11-19):**

| Platform | CPU + board + 32GB RAM | Total (R$) |
|---|---|---|
| AM5, DDR5-6000 CL30 | Ryzen 5 7600 999.99 + ASRock B850M Pro-A 899.99 + DDR5-6000 CL30 5,499.99 | 7,399.97 |
| AM5, DDR5-6000 CL36 | same with DDR5-6000 CL36 4,655.00 | 6,554.98 |
| AM5, DDR5-5200 CL40 (pick) | same with DDR5-5200 CL40 4,190.00 | 6,089.98 |
| AM4 | Ryzen 7 5700X3D 2,471.00 + MSI B550M Pro-VDH WiFi 920.75 + DDR4-3200 CL16 2,203.15 | 5,594.90 |

- AM4 saves R$ 495 against the AM5 pick with DDR5-5200 (R$ 960 against DDR5-6000 CL36, R$ 1,805 against CL30) for near-equal gaming performance (videos 31, 33); the MSI B550M Pro-VDH WiFi was the best-value B550 in 2020 tests (video 25).
- AM5 keeps the upgrade path (videos 12, 31, 32, 33), and DDR5 bought now carries over to a later X3D; AM4 is "a valid stopgap until RAM prices fall" (video 36).
- The pick stays AM5, since every creator recommends it for a new build; with the DDR5-5200 kit the AM4 saving shrinks to about R$ 500, which no longer pays for losing the upgrade path (inference).
  The 5700X3D on PCIe 4.0 with a 16GB GPU loses little (video 65); with the 12GB GRE, spill is less likely at 1080p/1440p (inference).

**Avoid:** Ryzen 5 5500 (PCIe 3.0, games like a 3600, worsens Nvidia overhead) (video 01).

### CPU-bound or GPU-bound: where the next R$ goes (2026-11-23)

The README "Upgrade paths" tables hold the builds; this is the evidence.

- **GPU-bound: a 5800X3D is enough.** It is about a 7600X on the 4-game geomean (video 79), within 1% of a 9600X over 14 games (video 31) and 2.6% ahead of a 7600X at 1080p (sheet 14).
  With an RX 9070 it trails the 9800X3D by 9% at 1080p, and with a 9060 XT 16GB at 1440p all CPUs tie (video 79).
  A 9070 XT gains 25-29% over the GRE (sheet 03) for R$ 1,500, against 3-8% from a 9800X3D over a 7600X on an RX 9070 (sheet 14) for R$ 1,600.
- **Exceptions:** Space Marine 2 stays CPU-limited (9800X3D 130 FPS vs about 90 at 1080p medium, video 79). GeForce cards lose more on a slower CPU: in Hitman from a 9800X3D to a 7600 the RTX 5070 drops 44% and the 9060 XT 25% (video 01).
- **Esports: the Ryzen 5 7600 + RX 9070 GRE is the default (changed again on 2026-11-23); the X3D is a step for named games only.**
  On an RX 9070, faster than the GRE, a 9800X3D ties a 7600X in Siege at 1080p medium (about 500 FPS each, derived) and Marvel Rivals, and leads by 8% on the 4-game average, all of it from Space Marine 2 (video 171, matching video 79). The GPU is the limit, so an X3D buys nothing there.
  **Where the X3D pays:** Fortnite 1080p end game +50% average and +65% 1% lows, from an RTX 4070 + 7800X3D against a 4070 Ti + 7600 (video 172), and CS2 a little at 1080p medium (video 172). The GeForce driver overhead inflates the Fortnite figure (inference).
  **Other side:** the creator says the Siege benchmark is less CPU-demanding than real matches (video 171); the user prefers it as a yardstick. Low settings and a 360 Hz monitor would raise the gain (inference).
- **Which X3D: the 7800X3D.** With the GRE it costs R$ 14,666.21, R$ 1,129.90 over the base. The 9800X3D adds R$ 470 for Siege +4-5%, Fortnite +8%, CS2 +5-13%, Rivals +1%, +8% average over 45 and 12 games (videos 165, 175; RTX 4090/5090); on a GRE less (inference).
  **Other side:** video 158 measures +15% and sheet 14 up to +8.9 points over a 7600X. The 9800X3D gains only for 360 Hz and up.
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

  The table chains tests from 2025 and 2026 and from different benches, so treat each step as about ±5% (inference).
  GN in Siege on an older bench: 7600 "just over 600" (video 34), 7800X3D 622, 9800X3D 643, GPU-limited (video 30); 7600X3D is cut in the captions (video 43). Patches differ, so these do not chain.

  **Siege on the GRE (inference):** a 9060 XT gives just under 340 FPS and an RX 9070 about 500 (video 171). The GRE is 31-35% over the 9060 XT (sheet 03), so about 445-460, GPU-limited. A 7600X reaches about 500 on Radeon, so it has about 10% to spare in the benchmark. Real matches load the CPU more (video 171), which can eat that margin.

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
- **Esports RAM: do not pay for faster memory.** DDR5-5200 CL40 to 6000 CL30 gives an X3D about +4% (videos 145, 168) and a 7700X +12-17% (videos 145, 167, 168). CL30 costs about R$ 1,260-1,310 more (sheets 02, 13), more than the whole 7800X3D step.
  Timings count more than frequency: 6000 CL40 loses 6-12% to CL30 on a 7700X (video 167), and in CS2 6000 CL40 and 5600 CL38 are only a few percent behind CL30 on a 9700X (video 166). So the 6000 CL38 kit is bought only because it is R$ 30 cheaper (sheet 13), and 5200 CL40 is equivalent on an X3D (inference).
  Keep 32GB as 2x16GB. No test here measures 6000 CL38 or any kit on a 7600 with a GRE.
- **Latency between CPUs is small:** 5800X3D vs 7950X3D about 1 ms in Overwatch 2, and 0.5 ms vs a 7950X in Valorant, on an RTX 4090 (video 164).
- **CS2:** 9800X3D 626 vs 7700X 505 FPS at competitive settings (video 66); 9800X3D +10% over the 7800X3D at medium (video 02). The 5800X3D stops scaling at about an RTX 4070 (video 45). The GPU also matters: +14% from the 9070 to the XT at 1440p medium (video 82).
- **Fortnite:** Performance mode hits a CPU limit of about 700 FPS on a 9800X3D, where the 9070 XT edges an RTX 5090 by 3% at 1440p; Epic with Lumen runs at 76 FPS native 1440p, GPU-bound (video 59).
- **Benchmark quality (user's note):** CS2 and Valorant vary a lot between runs, so their figures are indicative; Rainbow Six Siege in its benchmark is the better esports yardstick.
  Siege: 7800X3D +18% over the 5800X3D (649 vs 548 FPS, RTX 4090 1080p, video 160; the user names the game); 9850X3D about 60% over the 5800X3D (video 02); on an RX 9070 at 1080p medium the 5800X3D about matches a 7600X, and at 1440p medium all CPUs tie (video 79).
- **X3D generations, sources disagree on size:** 7800X3D over 5800X3D +18% (video 160), +20-24% (video 02), +31% (video 161); 9800X3D over 7800X3D +8-10% (video 02), +15% (video 158), +8% (video 165), 0 to about 20% by game (video 159).
- **The 5800X3D in GPU-bound play:** the 7800X3D lead shrinks to 12% at 1440p and 4% at 4K on an RTX 4090, and Fortnite Epic ties (video 160); Cyberpunk at 1440p high is GPU-limited on an RTX 4090 (video 159). On a slower 9070 XT the gap shrinks further (inference).
  HUB still rejects AM4 for a new build when the 7800X3D platform costs 35-40% more (video 160); here it costs 44% more than the 5800X3D's, and the 7600 platform 21% more (sheets 02, 13).
- **Valorant:** over 500 FPS at 4K max on a 9070 XT (video 80); no CPU FPS scaling recorded, latency in video 164. Video 01 says the CPU matters more than the GPU.
- **Overwatch:** GPU-sensitive at Epic (video 80); no CPU FPS scaling recorded, latency in video 164. CPU-bound at low settings is general knowledge.
- **Platform:** 5800X3D 1,899.99 + B550M 920.75 + DDR4 2,203.15 = R$ 5,023.89 vs R$ 6,089.98 for the 7600 platform, R$ 1,066.09 less (sheets 02, 13). This reopens AM4 for GPU-bound play and updates "AM4 vs AM5 in Brazil" above; AM5 stays the default for its upgrade path.
- **Memory:** DDR5-6000 CL38 is R$ 30 below 5200 CL40 at KaBuM! (sheet 13); a 7800X3D gains about 4% from 6000 CL30 over 5200 (video 145). The CL38 kit itself is untested here.
- **Heat:** sheet 14 reads 60.3°C (9800X3D) and 67.2°C (7800X3D) in games, video 158 agrees the 9800X3D is easier to cool, video 159 finds them about equal with 15-25 W more from the 9800X3D; a 40°C room adds about the ambient difference (inference).

### Latency and competitive play

Video 45 (optimum, June 2026) ranks parts by how much they improve responsiveness: GPU, monitor refresh rate, analog keyboard, mouse, CPU; mousepad, headphones and RAM last.
It speaks the ranking and claims; the latency and FPS charts are on screen only.

- **GPU first:** a faster GPU lowers latency even at low settings and even when the CPU caps the frame rate, because each frame renders faster and the displayed frame is more recent (video 45). This supports spending most of the budget on the GPU.
- **CPU sets the frame-rate ceiling** in CPU-bound esports: in CS2 a Ryzen 5 3600 gains nothing from an RTX 3060 to an RTX 5090, and a 9850X3D with an RTX 5070 beats a 5800X3D or 7500X3D with an RTX 5090 in FPS (video 45). For competitive high-refresh play, the X3D option matters more.
- Bottleneck check: GPU usage below about 90% in a game with no frame cap means the CPU is the limit (video 45).
- **Monitor:** below 240 Hz "you really are missing out"; 360 Hz is the point of diminishing returns; 540 Hz still looks smoother (50% more frames than 360 Hz), though the single-frame latency gain is under 1 ms (video 45). The build has no monitor pick yet.
- **RAM:** "grab a 32 gig 6000 MHz kit and call it a day" on AM5 (video 45), which matches the build.
- Frame generation adds latency: never use it in competitive games (video 49).

### Frame pacing, VRR and FPS limiters (settings, not parts; 2026-11-27)

Videos 241-260 (Hardware Accent, March-November 2026, plus optimum's 2019 video 250) change no part pick; they set how to run the build and how to read 1% lows.
Most of the creator's own measurements are on screen only; the spoken numbers are below. Several tests used an RX 7900 XTX and a 7800X3D (videos 256, 260), so they apply to Radeon.
Videos 242, 244, 246, 247, 248 and 251 still have no transcript (HTTP 429 on 2026-11-27).

**Reading 1% lows in this repo:**
- Averages agree across tools; 1% lows do not. The Steam overlay measures at the CPU side, FrameView at the GPU side, RTSS at whatever point is set; CapFrameX takes its graph from RTSS and its numbers from PresentMon (video 254).
  Gaps between tools: 6 FPS in a stable game, about 55 FPS in Cyberpunk 2077, "almost double" in Dead Space (video 259).
- So compare 1% lows only inside one reviewer's chart, never across channels, tools or operating systems (videos 254, 259). The 1% lows quoted from different videos in this file are context, not a ranking.
- Low 1% lows at the same average can come from frames that arrive too early (1% highs), not from slow hardware: CS2 uncapped averaged over 1000 FPS with a 1% low under 500, and an 800 cap raised the 1% low (video 241).
  Uncapped and capped 1% lows are not comparable: Cyberpunk uncapped ran 250-300 FPS with 30-40 FPS 1% lows (video 260).
- Read gaps in milliseconds: 217.4 to 160 FPS is 1.6 ms, 86 to 66.5 FPS is 3.4 ms (video 250); see also video 240.
- RTSS's default frame-start point makes its own cap look perfect; set the calculation point to frame presentation for honest 1% lows (video 258). A flat frame-time graph can still hide VRR refresh swings: check the monitor's live refresh readout (video 245).
- Background load lowers 1% lows: OBS and Chrome or YouTube tabs are the worst, then HWiNFO and many Afterburner sensors (videos 252, 258, 260). Run-to-run variance was about 10 FPS (video 258).
- VRAM overlays disagree (about 9GB in Afterburner vs over 17GB in Windows/Steam at 4K) and do not show what a game needs; only an 8GB vs 16GB version of one card answers that (videos 257, 258), as video 231 does.

**Settings for a Radeon + FreeSync build:**

| Setting | Evidence | Source |
|---|---|---|
| FreeSync on, FPS capped a few frames under the maximum refresh (116 on 120 Hz, about 114 on 144 Hz) | VRR alone measured 20 ms end-to-end; an uncapped 120 on a 144 Hz screen went above 120 Hz | videos 255, 256 |
| One limiter only | Stacking RTSS Async and V-Sync gives perfect numbers and "crazy latency" | video 254 |
| Single-player: RTSS | Async with passive waiting off gave the most even 120 FPS (video 260); Front Edge Sync held ±1 Hz at a 58 cap where Async jumped (video 258), at about +4 ms (Battle Nonsense, quoted in video 258) | videos 258, 260, 241 |
| Latency: RTSS Async 25 ms vs VRR alone 20 ms; Front Edge Sync and Special K Normal add more; Special K low-latency mode is near Async | OSRTT end-to-end tester, RX 7900 XTX | video 256 |
| RTSS Reflex mode | "One of the fastest" in video 256; falls back to Async on AMD in video 241 | **disagree** |
| In-game limiter | Best latency, worst pacing: ±10 Hz swings at a 120 cap on 144 Hz (video 253); uneven 1% lows (video 260) | videos 253, 260 |
| AMD FRTC | Held 1-2 Hz but latency "as heavy as V-Sync" (video 253) | video 253 |
| Radeon Chill | Same latency with V-Sync on or off | video 256 |
| V-Sync | Almost free below the maximum refresh, about 3x the latency at it (video 256); 180 ms at 30 Hz (video 253). On a fixed 60 Hz screen V-Sync is "twice as smooth" as no sync, a locked 60 needs about 75 FPS of headroom, and 50 FPS is "a disaster" (video 243) | videos 243, 253, 256 |
| Competitive games | No cap below the GPU limit; cap only in single-player (videos 245, 250); a faster GPU lowers latency (video 45) | videos 45, 245, 250 |
| Framepacer (paid, early access on Steam) | Feels "almost identical" to RTSS Front Edge Sync and held VRR refresh within about 1 FPS where an in-game 60 cap was "quite unstable"; no ms spoken; Radeon support not stated | video 249 |
| Without VRR | Cap at an integer fraction of refresh: 120/60/40/30 on 120 Hz, 72 or 36 on 144 Hz | video 249 |
| 30 or 40 FPS games | RTSS Front Edge Sync, VRR on, highest refresh mode, controller; 40 FPS is "night and day" over 30 | video 257 |

- Stutter checklist: watch the GPU hotspot, not the edge (60°C edge can be 100°C hotspot, and a repaste fixed a 100°C hotspot), confirm the GPU runs at x16, plug the mouse and keyboard into USB 2.0, and expect VRR stutter with two monitors connected (videos 252, 257). In a 40°C room the hotspot check matters more (inference).
- Fixed refresh without VRR: latency per click at 60 FPS spread from 1 to 33 ms; VRR made it consistent (video 256).

**Monitor (still not picked):** FreeSync with LFC, so 30 FPS shows as 60 or 90 Hz (videos 243, 255, 257); 144 Hz or more so a 120 FPS cap sits inside the range (video 255); check reviews for VRR flicker, common even on high-end monitors (video 243). FreeSync Premium includes LFC (general knowledge). Video 45 still sets 240 Hz as the esports floor.

**Monitor candidates (video 262, Monitors Unboxed buying guide, 2026-10-04; specs and US prices spoken, no measurements):**
- G-Sync Pulsar (360 Hz IPS, clearest motion) is out: it needs an Nvidia GPU and the build uses an RX 9060 XT (video 262).
- Budget QD-OLED: check the panel; the 240 Hz 400-nit panel is worth about 25% less than a 1,000-nit one (video 262). At KaBuM! on 2026-11-27 the limited Gigabyte GO27Q24 was R$ 3,999.99 PIX and the full-brightness 280 Hz MO27Q2A R$ 4,499.99, an 11% gap, so the MO27Q2A is the better buy by that rule (video 262 prices note).
- Mid-range: Gigabyte MO27Q28GR/MO27Q28G 280 Hz tandem W-OLED, about US$450, with a dark gray banding lottery (video 262); the matte MO27Q28G-SA was R$ 4,999.99 PIX at KaBuM!.
- Cheaper: AOC Q27G40XMN (180 Hz VA, 1,152-zone mini LED, US$200, not found at KaBuM!) and Gigabyte M27Q2 QD (210 Hz IPS, about US$160, R$ 1,999.99 PIX at KaBuM!); LCD also avoids OLED burn-in for static apps (video 262).
- Still unmeasured for any candidate: VRR range, LFC and VRR flicker (videos 243, 255), and OLED behaviour in a 40°C room.

### Cooler: Phantom Spirit 120 SE, not the box cooler

- No cooler from US$40 to over US$100 consistently beats the Phantom Spirit 120 SE (videos 04 and 07).
- Phantom Spirit 120 EVO: 85°C vs 95°C for the Noctua NH-U12S (US$100) on an i9-14900K at 253 W (video 09).
- At 38 dB every cooler tested holds a Ryzen 5 7600X at 82°C or less (video 08), in a normal room.
- Below 90°C AM5 CPUs hold maximum clocks; the cooler does not change FPS (video 07).
- Arctic Liquid Freezer III 360: 46.7°C over ambient at 200 W, GN's best noise-normalized cooler in February 2024, US$130 (280: US$120) (video 28). The video tests no air coolers.
  A 7500F/7600 draws 88 W (video 34), far below 200 W, so the data does not justify an AIO for this build; the LF III is the AIO to look at if one is ever needed (inference).
- **Older GN rankings (videos 84, 88, 90):** best overall 2024 ID-Cooling Frozen A720 (US$55, 55.2°C over ambient at 200 W, 1°C ahead of the Peerless Assassin 120); best cheap SE-214-XT (US$15, 58°C over ambient at 123 W, cannot hold 250 W); best at equal noise Liquid Freezer III and Noctua NH-D15 G2 (US$150) (video 84). In 2023 the Thermalright Peerless Assassin (US$34) was best overall at 56°C over ambient at 200 W (video 88). The 2022 Deepcool AK400 (US$35) sat within error of the Assassin Spirit and NH-U12S Redux, 58-59°C over ambient at 123 W (video 90); Deepcool was banned from the US market in 2024 (video 84).
  None tests the Phantom Spirit 120 SE by name; the Phantom Spirit EVO did not beat the Peerless Assassin 120 and has louder fans (video 84). The Peerless Assassin 120 is the equal alternative if priced lower in Brazil.
  Single towers sit about 58-60°C over ambient at 123 W (videos 84, 88, 90), roughly 98-100°C in a 40°C room, past AM5's 95°C limit (inference); a 7500F/7600 at 88 W stays below that, but a dual tower keeps the margin.
- **Hardware Busters Cooler Bench (sheet 08, 24 air coolers, Ryzen 9 7900X at 176-205 W, 25°C chamber):** every air cooler ends at 92.0-95.3°C and 5,049-5,205 MHz, a 3% clock spread, because AM5 boosts to its temperature limit. The Phantom Spirit 120 SE is not in it.
  Tested relatives: Thermalright Peerless Assassin 140 Black (S tier, 99.48% of the reference, 32.7 dBA, US$42.39), ARCTIC Freezer 36 (B tier, 95.79%, 30.5 dBA, US$30.54), DeepCool AK400 (A tier). At 88 W (video 34) the 7600 sits far below that load, which agrees with "the cooler does not change FPS" (video 07; inference).
- **Hardware Busters bench at real-use noise (sheet 11, 7900X, 25°C):** at 25 dBA the Peerless Assassin 140 Black reaches 102.49% of the FSP MP7 (fourth of 24), the ARCTIC Freezer 36 Black 99.00% (ninth), the Cooler Master Hyper 212 3DHP Black 97.85% and its ARGB version 94.24%; at 30 dBA 103.50%, 98.95% and no result for the Hyper 212 3DHP, which cannot get that loud.
  Every air cooler ends at 93.4-95.3°C and within a 3.5% clock spread at 25 dBA.
  The Phantom Spirit 120 SE, the Phantom Spirit 120 EVO and the Peerless Assassin 120 have no Hardware Busters review and no Cybenetics report (50 reports checked, sheet 11).
  **Disagreement on the Freezer 36 on AMD:** within 1% of the FSP MP7 on Hardware Busters' 7900X (sheet 11) vs "struggles" on a 7600X (video 08) and "fell behind on the 200 W AMD bench" (video 84).
- **Decision (2026-11-19): keep the Phantom Spirit 120 SE (R$ 400.37, sheet 12).** The best written data (sheet 11) still does not cover it.
  The cheaper tested coolers in Brazil are the ARCTIC Freezer 36 (R$ 239.99, 99.00% at 25 dBA) and the Cooler Master Hyper 212 3DHP (R$ 189.99, 94.24-97.85% at 25 dBA by version, unclear which one meupc.net lists); the Peerless Assassin 140 Black is not sold on meupc.net.
  The Freezer 36 meets the "tested and cheaper" bar on Hardware Busters, but two videos that test it next to the Phantom Spirit place it behind on AMD (videos 08, 84), while no video places anything ahead of the Phantom Spirit (videos 04, 07, 08); with the sources split, the R$ 160 saving does not outweigh the direct evidence for the current part.
  The Phantom Spirit is 154 mm tall (sheet 12), under every case finalist's limit (165-180 mm, sheet 10).
- **40°C ambient:** CPU temperature rises with ambient (GN reports "over ambient", video 05). That adds about 15-18°C to lab numbers and erases the box cooler's margin.
  The box cooler (Wraith Stealth) figures are general knowledge, not from the videos.

### Motherboard: ASRock B850 with power stages

- **Brazil, 2026-11-19 (sheet 02):** the ATX B850 Pro-A and the B850M Riptide WiFi are not on meupc.net.
  Replacements: **ASRock B850M Pro-A** (R$ 899.99), "the same board as the Pro RS without the larger heatsinks", 8x 50A (video 14); B850M Pro RS R$ 1,418.86; B850M Steel Legend WiFi (R$ 1,748.90), the white Riptide with the same 12x 60A (video 14).
  A Ryzen 5 7600 draws 88 W (video 34), far below the 9950X load the Pro RS held at 77°C (video 14), so the smaller heatsinks should not matter even at 40°C (inference).
  Non-ASRock pick for a Ryzen 9000 or X3D: Gigabyte B850M Gaming X WiFi6E (R$ 1,378.89; 10x 60A, no power limit, video 14; "next best mATX", video 27). The ASRock B850M-X costs R$ 1,699.00, more than the Pro RS, and has a 160 W limit (video 27): skip it.
- AMD ended B650 production; B850 is the default going forward (video 14).
- ASRock B850 Pro RS: 54°C with a Ryzen 9 9950X. The B850 Pro-A (US$140) has the same 14x 80A VRM and placed at the top (video 14).
- ASRock B850M Pro RS: 77°C with no power limit (video 14). In November 2025 it costs US$130 and is the creator's "best value B850", running a 9950X with no power limit; the B850 Pro-A "can handle the 9950X with ease" (video 27).
- **40°C ambient:** tests run at 21°C. The creator says avoid boards over 90°C "especially in a warm climate" (video 10), so the pick stays among boards measured at about 80°C or less.
- With a Ryzen 5 the VRM barely affects performance, but a board that sustains a Ryzen 9 keeps the upgrade path (videos 11 and 14).
- **ASRock and X3D chips:** video 27 recommends ASRock AM5 boards only to buyers who will never use an X3D, because it is unclear the failures are fixed and other CPUs are reportedly dying too.
  With a 7500F/7600 this does not apply. If the plan includes an X3D upgrade, it weighs against ASRock; update the BIOS before installing one either way.
- ASRock's entry B850 boards (captions garble the names) have a 160 W hard limit, irrelevant for a Ryzen 5 (video 27).
- ASRock B850 Challenger WiFi (ATX, two x16 slots): 70°C with no limit, expected US$180 (video 27).
- X870/X870E: all 20 boards passed at 50-76°C, but the cheapest costs US$200-220, not worth it for this build (video 24).
  HUB's July 2026 update agrees: every ATX X870 board ran its VRM at 48-62°C at 21°C (only the MSI X870I Edge Ti EVO ITX reached 86°C); picks are the ASRock X870 Live Mixer WiFi (US$190, probably a sale price, about US$230 normally), MSI MAG X870E Gaming Plus Max WiFi (US$240) and Gigabyte X870 Aorus Elite WiFi 7 (US$230). Avoid the ASRock X870 Taichi Creator, whose four "Ultra USB Power" ports shut off together above 4.5 W until a restart. The cheapest good X870 costs about US$50 more than the B850 Pro-A and adds USB4, Wi-Fi 7 and M.2 slots, no FPS (video 78).
- **ASRock CPU deaths, update (video 78):** over 100 reported Ryzen 9000 failures on ASRock 600/800-series boards; ASRock traced them to its own default TDC/EDC settings and released a BIOS fix (the captions garble the version), but failures are still reported after it, and HUB could not reproduce the problem. This widens video 27's warning beyond X3D chips to Ryzen 9000 in general. A Ryzen 5 7500F/7600 is Ryzen 7000 and is not named in the reports; update the BIOS before first boot either way.

**Avoid:**
- Asus Prime B850M-K (128°C) and Prime B850 Plus WiFi (110°C) (video 14).
- Gigabyte B850 Gaming WiFi 6 (150 W limit, 85°C), Gigabyte B850M Eagle WiFi 6E (91°C) (video 14); both again on the avoid list (video 27).
- MSI Pro B850M-P WiFi (140 W limit, 121°C without it) (video 14); over 120°C without its limit (video 27).
- Asus B850 Max Gaming WiFi W (over 100°C) and Sapphire Pulse B850M (150 W hard limit) (video 27).
- B650: every Asus Prime B650, Gigabyte B650M Gaming WiFi, B650M K, B650M D3HP, B650M C V2, MSI Pro B650M-P/B, ASRock B650M-H/M.2+ (videos 11, 12 and 13).

### Memory

- DDR5-6000 CL30 worked on every B850 tested. DDR5-8000 failed on 4 boards (video 14).

**Capacity: 32GB, with 16GB as a stopgap:**
- 16GB matched 32GB and 64GB in 12 of 13 games at 4K on a 9800X3D + RTX 5090 with Chrome and Discord open; Mafia: The Old Country needs about 20GB and ran "really terrible" on 16GB (video 74).
- 16GB matched 32-64GB in every spoken result on an RTX 5070 at DDR5-6000 CL36, except Need for Speed at 4K with apps open (video 70).
- An 8GB GPU changes the answer: in Spider-Man 2 with 16GB RAM the 16GB RX 9060 XT gave +35% average and +70% 1% lows over the 8GB card, which leaned on system RAM; in Marvel Rivals 16GB RAM spilled to the page file (video 74).
- 8GB RAM is not viable: every game stuttered (video 74), and three games would not launch (video 70).
- Both creators call 32GB the sweet spot and 16GB acceptable for a tight budget (videos 70, 74).
- Rule for the build: keep 32GB; if DDR5 prices force 16GB (2x8), pair it only with a 12GB+ GPU and plan to replace the kit later, since four sticks run slower on AM5 (general knowledge). Four sticks also gave odd results in video 70.
- GN reports RAM up to 500% pricier than a month earlier (video 05), and the memory crisis also lifted 16GB GPU prices (video 15). **This may tip the balance to AM4.**

| Date | 32GB DDR5 | 32GB DDR4 | Source |
|---|---|---|---|
| Dec 2025 | about US$350 (16GB 2x8 about US$200) | — | video 74 |
| Jul 2026 | from US$400 | from US$190 | video 22 |
| 2026-11-19 (Brazil) | R$ 4,190.00 DDR5-5200 CL40 (Corsair Vengeance, pick); R$ 4,655.00 DDR5-6000 CL36; R$ 5,499.99 DDR5-6000 CL30; R$ 6,459.99 Kingston Fury Beast 6000 CL30 | R$ 2,203.15 (Corsair Vengeance LPX 3200 CL16) | sheet 02 |

- In Brazil a 16GB (2x8) DDR5-6000 CL30 kit costs R$ 5,354.50, almost the price of 32GB (sheet 02), so the 16GB stopgap saves nothing there; buy 32GB.
- **Pick changed on 2026-11-19 to DDR5-5200 CL40** (Corsair Vengeance CMK32GX5M2B5200C40, R$ 4,190.00; the gray CMK32GX5M2B5200Z40 is R$ 4,033.53 at a single store), at the user's call on value: R$ 1,310 less than DDR5-6000 CL30 and R$ 465 less than 6000 CL36 (sheet 02).
  Timings 40-40-40-77 at 1.25 V; meupc.net does not say whether either kit carries an EXPO profile.
**DDR5 speed on Zen 4 (videos 145-149):**

| Source | CPU, GPU | Comparison | Result |
|---|---|---|---|
| video 145 (HUB, 2024) | Ryzen 7 7700X, RTX 4090, 1080p | DDR5-5200 (spec) vs 6000 CL30 | **+12%** for 6000 over 13 games; +17-22% in Hogwarts, Spider-Man, Homeworld 3, Baldur's Gate 3; Hogwarts 1% lows +29% |
| video 145 | Ryzen 7 7800X3D, same | same | +4% |
| video 146 (AG, 2023) | Ryzen 7 7700X, RX 7900 XTX | 4800 CL38 to tuned 6000 CL30 | 17-27% in CPU-bound games; average about 20 FPS at 1080p, +13% at 1440p; 5200 CL40 figures on screen only |
| video 147 (eTeknix, 2022) | Ryzen 5 7600X, RTX 3090 | DDR5-5200 vs 6000 | **+0.4%** game average; +8.3% in Cyberpunk; Shadow of the Tomb Raider lower on 6000 |
| video 167 (HUB, 2023) | Ryzen 7 7700X, RTX 4090, 1080p | 5200 CL36 vs 6000 CL30 | +12% over 8 games; 6000 CL40 loses 6-12% to CL30; tuned 5200 close to tuned 6000 |
| video 168 (HUB, 2023) | 7950X3D / 7700X, RTX 4090, 1080p | 5200 CL40 vs 6000 CL30 | **+4% / +17%** over 7 games |
| video 166 (HUB, 2025) | Ryzen 7 9700X | 5600 CL38 to 8000 and 6000 CL26-CL40 | CS2: a few percent; CL26 typically 4-5% over CL30 |
| video 148 (LTT, 2026) | 9800X3D, 9950X, 14900K, 285K | 4800 to 8400 | "almost no difference" at typical settings; no numbers spoken |
| video 149 (Jayz, 2024) | i9-13900K, RTX 4080 Super | 4800 CL40 vs 7200 CL34 | Shadow of the Tomb Raider -7% at 1080p, -5% at 1440p, 0% at 4K; nothing once RT made it GPU-bound |

- **Sources disagree on a non-X3D Zen 4 CPU:** about 12% in CPU-bound 1080p tests on an RTX 4090 (video 145) vs 0.4% on a 7600X with an RTX 3090 (video 147).
  The gap tracks how CPU-bound the test is: the slower the GPU and the higher the resolution, the smaller the loss (videos 145, 146, 149).
- The Ryzen 5 7600 is non-X3D Zen 4 like the 7700X and 7600X, so expect it inside that 0-12% range, near the low end with an RX 9060 XT 16GB or RX 9070 GRE at 1080p/1440p, and toward the high end at 1440p high refresh (inference).
- **An X3D upgrade later cuts the gap to about 4%** (video 145; "maybe 5% at most", video 146; video 148), so the DDR5-5200 kit ages well with an X3D.
- **Price decides at 2026 prices:** both 2022-2024 "buy 6000 CL30" verdicts rest on a small premium (videos 145, 146); at a US$200-300 premium LTT can no longer recommend fast RAM (video 148), and in Brazil the 6000 CL30 kit costs 31% more (sheet 02).
- **Rule:** keep DDR5-5200 CL40 for the 1080p/1440p builds with the 9060 XT 16GB or 9070 GRE; at 1440p high refresh with the 9070 XT, where the CPU sets the frame rate (video 45), take DDR5-6000 CL36 (R$ 465 more) or CL30.
- Untested here: the DDR5-5200 CL40 vs 6000 CL36 gap on its own (video 146 shows the configs on screen only), and whether this 5200 kit runs 6000 by hand.


### SSD

- Sheet 01 (an SSD spreadsheet for the Brazilian market, updated 2026-11-15) is the only storage source so far. It rates drives by row colour, without published numbers, and its store links pay the author a commission.
- **Pick:** a 1TB-2TB PCIe 4.0 TLC drive from the "performance" tier.
  With DRAM: WD SN850X, Kingston KC3000 / Fury Renegade, Samsung 990 Pro. HMB but still "performance": Lexar NM790, HikSemi Future / Future Lite, Redragon Blaze, Teamgroup MP44 (not MP44L), WD SN7100 (sheet 01).
- **Avoid for the system drive:** the "bulk storage / secondary" tier, mostly QLC (Netac NV7000-Q, Crucial P3 / P3 Plus, Samsung 870 QVO, Kingston NV2 2TB-4TB), and the Kingston NV3 and Teamgroup MP44L, whose parts vary by batch (sheet 01).
- **PCIe 5.0:** the sheet's best Gen5 drive is the Samsung 9100 Pro (sheet 01). That Gen5 adds little to game loading over Gen4 and runs hot enough to want a heatsink in a 40°C room is general knowledge, not tested by any source here.
- Prices: the sheet's Amazon BR prices are from July 2024, before the memory shortage (video 05), so they only show the ladder between models.
- **Brazil, 2026-11-19 (sheet 02), 1TB "performance" tier:** Lexar NM790 R$ 1,299.99 (LNM790X001T-RNNNG; the RNNNU SKU costs R$ 1,899.00), ADATA Legend 900 R$ 1,339.99, Samsung 990 Pro R$ 1,978.37, Kingston KC3000 R$ 2,035.06, Kingston Fury Renegade R$ 2,324.68, WD SN850X R$ 2,498.99, WD SN7100 R$ 2,591.75.
  2TB: KC3000 R$ 2,999.99, Legend 900 R$ 3,349.00, SN850X R$ 3,599.00; NM790 2TB has no store price.
  Pick the **NM790 1TB**: the cheapest "performance" drive, almost half the SN850X.

### Power supply

Evidence: 52 videos (93-144), almost all TecLab live bench tests from Brazil (2016-2026), so models and R$ prices are Brazilian-market.
GPU board power: RX 9070 224 W, RX 9070 XT 310 W, RTX 5070 231 W (video 41); Arc B580 141-170 W in games, 241 W transient, 600 W+ PSU recommended (videos 51, 52); Ryzen 5 7600 88 W all-core (video 34).
Estimated peak draw of the build: about 300-450 W depending on the GPU (inference), so a 650-750 W unit runs near 50-65% load.

**Pick: 650-750 W, 80 Plus Gold (or a measured Gold-level Bronze), LLC + DC-DC, 105°C Japanese or Nichicon primary capacitor, a clean OPP shutdown in TecLab's ramp, and the lowest hotspot available.**
Bought at 220 V where the outlet allows: at 50% load the CM MWE 650 White reads 91.3-91.6% at 230 V vs 89.6% at 115 V (video 104).

**How TecLab judges** (videos 97, 117): 12 V ripple under 60 mV to pass and under 30 mV for "excellence" (ATX allows 120 mV); minor rails under 35 mV (ATX 50 mV); 0.2-point efficiency tolerance; 110% load is mandatory; then a ramp until the unit shuts down, where a clean OPP shutdown passes and burning, smoke or losing regulation without shutting down fails.
Tests run at 115 V and about 24-26°C ambient. Only video 109 runs a 50°C chamber, and only videos 104, 109, 121 and 123 test 90 V input.

**Conflicts of interest:** the TecLab hosts work for or with Galax (videos 93, 94, 98, 100, 102, 125, 97), TecLab co-designed the Galax TecLab Edition (videos 93, 94), the Galax GL500S (video 125) and the "Mac One" line (video 144), advised the King Power OEM behind the Pichau Cluster (video 97), and its seal on Gamdias boxes is paid (video 102).
Galax and Pichau results are TecLab's own measurements, but weigh their verdicts with that in mind.

#### Candidates for this build (650-850 W)

| Unit | Rating | Eff. at 100% | 12 V ripple 100% / 110% | Hotspot 100% / 110% | Overload | R$ (date) | Verdict | Video |
|---|---|---|---|---|---|---|---|---|
| **Pichau Cluster 750W** | Gold, ATX 3.x, native 12VHPWR | 88.8-88.9% | 21-22 / 23 mV | **69-71 / 73-75°C** | clean OPP 923 W (+23%); 200% excursion passed | not stated (2025-03); 1-year warranty | "impeccable" | 97 |
| Galax TecLab Edition 900W | Gold, ATX 3.1, 12V-2x6 | 88.15% | 18.3 / 20 mV | 103 / 109°C | clean OPP ~1083 W (+20%) | KaBuM exclusive, no price (2024-09); 5 y | approved | 93 |
| Gamemax GX700 | Gold, ATX 2.x | 88.3-88.4% | 37.6 / 40 mV | 94-97 / 102-104°C | shutdown ~1080 W (+55%), restarted | not stated (2024-01) | "super aprovada" | 112 |
| Gamemax GX750 | Gold, modular | 87.1-87.2% | 30-31 mV | 103-105 / 107-108°C | shutdown 1065 W (+42%) | 489.99 KaBuM (2023-12-07) | approved | 113 |
| Gamemax GX600 | Gold, DC-DC | "near Platinum" | 58.5 / 63.8 mV | 85 / 92°C | clean ~1000 W (+66%) | about 369 viewer offer (2023-11) | approved | 116 |
| Gigabyte P750GM | Gold | about 89% | 24.5 mV / n.s. | 85-87 / 92.8°C | safe shutdown 895 W (+19%) | not stated (2021-08) | approved | 108 |
| Super Flower Leadex III Gold 650 | Gold, modular, 5 y | 88.5-88.7% | 23-25 mV | 109-111 / 118-119°C | clean OPP 850 W (+31%); 110% at 90 V passed | 721-747 Terabyte (2021-01) | "exemplar" | 121 |
| MSI MAG A850GL | Gold, ATX 3.0 | 88.2-88.3% | 32-35 mV | 117-121°C | 200% excursion passed | 589.91-709 KaBuM (2024-01/03) | approved | 114 |
| Rise Mode Zeus 650 | no cert ("Bronze" in name), King Power, DC-DC | 83% | 16 / 20.5 mV | 92-94 / 102-103°C | shutdown 812 W (+25%) | KaBuM, no price (2024-05) | approved + "Chora na linguiça" seal | 106 |
| Gamdias Cyclops 750B | Bronze + Cybenetics, non-modular | 84.85% | 34.9 / 42 mV | 92 / 105°C | clean OPP 921 W (+23%) | 339 launch (2024-03) | approved, paid TecLab seal | 95 |
| Duex Pulse 800W | Cybenetics Gold, ATX 2.x | 88.6-88.7% | 20-22 mV | 70 / 74°C | clean ~1095 W | not stated (2024-09); pre-production sample | "with eyes closed" | 137 |
| Galax Omega 850W | Cybenetics Gold, ATX 3.0, 5 y | 89.7-89.9% | 28.5 / 30.9 mV | 82-84°C | clean OPP 1306 W (+54%) | Pichau exclusive, no price (2024-03) | "impeccable" | 100 |
| Pichau Nidus 850W | Gold, CWT, 12VHPWR | 87.7% | under 20 mV | 95-96 / 105-106°C | clean OPP ~1100 W | 849 (2023-05-19) | "with honours" | 101 |

- **Best match for a 40°C room: Pichau Cluster 750W** (video 97): the lowest hotspot of the 650-850 W units, Nichicon 105°C primary, LLC + DC-DC, clean OPP and native 12VHPWR. Weak points: 1-year warranty at review time, and TecLab advised its OEM. Duex Pulse 800W shares the OEM and runs as cool (70 / 74°C) but lacks 12VHPWR (video 137).
- **Value alternatives:** Gamemax GX700/GX750 Gold (videos 112, 113) and the Rise Mode Zeus 650 with low ripple and a Chemi-Con primary (video 106); Gamdias Cyclops 750B at R$339 for a tight budget (video 95).
- **Brazilian prices quoted in the videos are 2021-2025 and stale.** On 2026-11-19 meupc.net listed the Pichau Cluster 750W at R$ 445.99, Gamemax GX700 R$ 379.99, Rise Mode Zeus 650W R$ 354.90 and MSI MAG A850GL R$ 699.00; the Gamemax GX750 had no store price, and the Duex Pulse 800W, Galax Omega 850W, Leadex III Gold 650 and Gamdias Cyclops 750B were not listed (sheet 02).
  meupc.net lists only the Duex Pulse **Pro** line, which no video here tests, so it does not replace the Pulse 800W.
- **Cheaper 750 W units (sheet 05, 2026-11-19, Black Friday prices):** Thermalright SG-750S R$ 339.99 (Gold, 1 y), Cooler Master MWE Gold 750 V3 R$ 369.99 (Gold, 5 y), be quiet! System Power 11 U 750W R$ 379.99 (Bronze, 5 y), XPG Kyber 750W R$ 389.99 (Gold, 1 y), all R$ 56-106 below the Cluster.
  None has a TecLab test; Cybenetics covers two of them (sheet 06), and the Cluster stays the hot-room pick.
- **Cybenetics, 750 W, 115V (sheet 06):**

| Unit | Avg efficiency | Noise | 12V ripple, full load | OPP hot | Hold-up / PWR_OK | Bulk cap | Score (rank of 1,216) |
|---|---|---|---|---|---|---|---|
| **Pichau Cluster 750W** | 88.37% | 27.51 dBA | **29.52 mV** | **123.29% @ 41.9°C** | 21.7 / 18.9 ms | not listed | 78.92 (815) |
| Cooler Master MWE Gold 750 V3 (as GXII 750W) | 89.25% (Platinum) | **24.27 dBA** | **65.50 mV** | not tested | 22.7 / 19.0 ms | not listed | 78.02 (865) |
| XPG Kyber 750 | 88.92% | 29.50 dBA | 40.73 mV | 129.09% @ 37.65°C | 15.3 / 13.7 ms | **Teapo, 85°C** | 76.38 (922) |
| XPG Kyber II 750W | 88.86% | 29.32 dBA | 30.64 mV | 118.65% @ 43.5°C | 18.8 / 14.7 ms | Toshin Kogyo, 105°C | 83.43 (477) |

- The Cluster's Cybenetics ripple and OPP agree with TecLab's 21-22 mV and 923 W (video 97); its weak points there are a 140 A inrush and a rifle-bearing fan without semi-passive mode (sheet 06).
- The MWE Gold 750 V3 is quieter and more efficient, but its 12V ripple is over twice the Cluster's and above TecLab's 60 mV pass line (videos 97, 117; applying one lab's threshold to another lab's number is inference), and its OPP was not tested hot.
  It is the value alternative with the longest warranty, not a hot-room upgrade.
- The Kyber 750 report confirms the 85°C Teapo bulk capacitor TecLab criticised (videos 93, 99) and a 13.7 ms PWR_OK hold-up, under the ATX 16 ms minimum (general knowledge): avoid it.
  The Kyber II fixes the capacitor but the store unit (KYBER750G-BKCTW, "KYBER SuperFrame") is probably the first Kyber (inference).
- Thermalright SG-750S and be quiet! System Power 11 have no Cybenetics entry.
- **Tom's Hardware hot box, about 45°C (sheet 07):** the closest lab condition to a 40°C room in any source here; it reports heatsink temperatures, not TecLab's hotspot, so the °C do not compare across labs.
  - Montech Titan PLA 750W (Seasonic): 77 / 82.5°C heatsinks at 750 W, 26 mV max ripple, OPP 146% hot, 10-year warranty, Editor's Choice. Sold out at TerabyteShop on 2026-11-19; the 1000 W model costs R$ 1,299.98 at KaBuM!.
  - MWE Gold 850 V3 (same Lite-On series as the 750 V3): 79°C heatsinks at 400 W, 86°C at 600 W, 112.5°C at 850 W; 52 mV ripple; "thermally stressed in harsh environments". At the build's 300-450 W, the 750 V3 carries a larger share of its rating and likely runs hotter (inference).
  - System Power 11 550W: old HEC platform, Teapo bulk cap, sleeve-bearing fan, 86°C heatsinks at full load, efficiency down 1.7% in the hot box. The 750 W model is untested (inference from the sibling).
  - No Tom's review exists for the Pichau Cluster, XPG Kyber 750, Thermalright SG-750S or MWE Gold 750 V3.

#### 40°C and low-voltage evidence

- The only hot-box test: Gamemax GX 850 at 50°C ambient. Hotspot reached 156°C near 92 V, 12 V ripple lost control at 90 V, and the unit died at about 1,040-1,080 W after about 18 minutes; at 115 V it held 87-88% at 850 W. The XPG Kyber 850 in the same chamber spiked to 200-300 mV ripple at 90 V and 144°C, then shut itself down and survived (video 109).
- At 25°C the same kind of unit's hotspot rose about 45-50°C going from 115 V to 90 V (video 109).
- Leadex III Gold 650 and Leadex 550 held 110% load at 90 V for about 5 minutes (hotspot 141-143°C and about 129°C) (videos 121, 123).
- Inference: in a 40°C room the case air passes heat 1:1 to the parts (video 87), so units that already sit above about 110°C at 100% in TecLab's 25°C lab (MSI A850GL 117-121°C, Montech Beta 650 122°C, Gamer Ninja 148-150°C at 110%) leave the least margin; running the PSU at 50-65% load and on 220 V lowers both heat and stress.

#### Avoid (failed or weak in TecLab's tests)

| Unit | Problem | Video |
|---|---|---|
| Montech AP650 | 12 V ripple about 100 mV at 100%, 150 mV at 110%, 141-174°C, collapse at 860 W with no shutdown; not approved | 129 |
| Corsair CV650 | 12 V ripple 93-94 mV (101-103 mV at 110%); fails TecLab's 60 mV line, passes ATX | 117 |
| Aigo Storm S500 | 12 V ripple 60-70 mV, 3.3 V over 50 mV, 5VSB 90-100 mV: fails the ATX standard; no MOV | 114 |
| Gigabyte P650B (rev 2.0) | rectifier bridge not touching its heatsink: hotspot 162-165°C at 100%, 180-190°C at 110%; lost control at about 820 W | 120 |
| Gamemax GP 650 | burned at about 830 W after a shutdown at about 790 W | 115 |
| Redragon RGPS 500 | no OPP; died at about 730 W with a shorted, unheatsinked bridge rectifier | 135 |
| Pichau Nidus 550L | no OTP; died at about 710 W and lost 5VSB; hotspot 128°C at 110% | 119 |
| Riotoro Venom 600, "RB" 650 W | Venom: no active PFC (PF 0.807), 143 mV; RB: smoke at 440 W | 130 |
| Cooler Master MasterWatt 550 | 68-72 mV ripple; fell to 10.9 V at 700 W without shutting down | 132 |
| Montech Beta 650, Gamer Ninja GN-650 | value-only verdicts: 122-125°C (Beta), 148-150°C at 110% (GN-650) | 127, 128 |
| XPG Pylon 650 | ripple 78-94 mV, out of control past +21%; later batch has 12-13 secondary caps vs 21 in a 2021 sample | 118, 130 |

#### Disagreements and caveats

- **Corsair CX650 "explodes" (Clube do Hardware thread):** TecLab's 2018 unit passed with a clean OPP at about 830 W and no explosion (video 122); the forum reports are the other side and are not tested here.
- **Gigabyte P750GM:** TecLab approved it and calls the Gamers Nexus explosion reports a batch problem (video 108); GN's own video is not in this repo.
- **XPG Pylon 650:** TecLab measured 78-82 mV, above Aris's (Cybenetics) 56.7 mV, possibly from a capacitor change between batches (videos 118, 130).
- **Component swaps:** retail Deepcool DA500 caps differ from the Cybenetics sample (video 133); XPG admitted an 85°C primary cap in the Kyber 750 advertised as 105°C (video 99). Certifications do not lock the internals (video 97).
- **"Bronze" in the name is not a certification:** Rise Mode Zeus 500/550/650 carry no 80 Plus listing (videos 106, 124, 136).
- **Wattage overkill is not needed:** an RTX 5090 averages about 510 W in Cyberpunk with 1,200 W transient peaks (video 141); the GPUs in this build draw 140-310 W (videos 41, 51), so 650-750 W is enough (inference).

### Case and airflow

- **Best tested: Lian Li Lancool 207**, the pick wherever it is sold (US$80, 2x140 front and 2x120 bottom intake under the GPU). At full fan speed it ties the Antec Flux Pro: CPU 38°C / P-cores 42°C, GPU 38.2°C, GPU memory 41°C over ambient, VRM 21°C and RAM 17°C, the best GN has measured. At equal noise (27 dBA at 1 m) the Flux Pro wins; the 207 reads CPU 41 / 45°C there (video 92).
  Weak points: the tool-less side panel closes only with tidy cables, and the PSU has little clearance above the desk (video 92).
- **Brazil, 2026-11-19 (sheet 02):** the Lancool 207 has no store price on meupc.net (last lowest R$ 619.89 PIX at KaBuM! on 2026-10-25); the Antec C8, Flux Pro and Phanteks XT Pro have none either.
  Available: **Montech XR** (R$ 359.99), which GN placed behind the 207 among sub-US$100 cases without numbers (video 92); Fractal Design North (R$ 1,599.99), GN's best overall (video 92); Montech X5 (R$ 399.99) and Lancool 217 (R$ 999.99) have no thermal test here.
  Superseded on 2026-11-19 by the TechPowerUp data below: the Montech XR is no longer the pick.
- **TechPowerUp case bench (sheet 10, gaming test, i5-12600K + RTX 4080/4070, normalized to a 20°C room):** Montech XR 62.2°C CPU / 78.5°C GPU / 47.2 dBA; Lancool 207 49.1 / 70.6 / 44.5; Montech Air 903 Max 51.2 / 71.2 / 45.6; Air 903 Base 51.7 / 73.1 / 46.5; Montech X5 47.6 / 70.0 / 51.7; Cooler Master MasterBox 600 48.1 / 70.1 / 46.3.
  This closes "Montech XR thermals": it sits in the bottom third of TechPowerUp's chart, 13.1°C (CPU) and 7.9°C (GPU) behind the Lancool 207, which agrees with GN placing it behind the 207 (video 92).
  The X5 is the coolest finalist but the loudest at 51.7 dBA under its own fan curve; the Air 903 Max is within 1.5°C / 0.6°C of the 207 at 1.1 dBA more.
  In a 40°C room these become about 82°C CPU and 98°C GPU probe readings in the XR vs about 71°C and 91°C in the Air 903 Max (inference: +20°C on TechPowerUp's 20°C baseline, video 87).
- **Decision (2026-11-19): Montech Air 903 Max, R$ 499.99 PIX (sheet 12).** R$ 140 over the XR buys 11.0°C (CPU) and 7.3°C (GPU) less and 1.6 dBA less noise; it takes a 180 mm cooler, a 400 mm GPU and mATX boards (sheet 10).
  The Montech X5 (R$ 399.99) runs 3.6°C / 1.2°C cooler than the Air 903 Max but 6.1 dBA louder on its own curve; with noise a stated priority, the Air 903 Max wins (inference: no equal-noise test exists).
  The MasterBox 600 (R$ 639.99) is 3.1°C / 1.1°C cooler for R$ 140 more and 0.7 dBA louder. The Lancool 207 (49.1 / 70.6°C, 44.5 dBA) stays the best tested case but has no store price.
- Antec C8 ARGB (US$150; about US$100 without fans): excellent GPU, weak CPU in its stock layout. Fractal North / North XL: best overall, price cut by the captions. Avoid the Corsair 6500D/6500X (US$200, later about US$150), worse than the C8 (video 92).
- 2025 previews without thermal tests: Montech X5 ATX (US$70-75, 3x140 + 1x120), Montech X5M mATX (US$60, 4x120), Phanteks G37A (US$60, 3x120), Lian Li Lancool 4 (US$130, 6 fans), Thermalright TRM10 and Lian Li Vector 100 Mini (US$45, no fans); pre-tariff target prices (video 89). GN says a new case at US$60 or less loses to a used one (video 92).
- **Airflow rules:** mesh front plus bottom intake over a ventilated shroud wins GN's tests (video 92). Aim for neutral to slightly positive pressure, with intake fans spinning faster than exhaust; check with incense smoke at the panel gaps (video 87).
- **40°C ambient:** case air temperature passes to the parts 1:1 (video 87). GN's deltas plus 40°C give about 78°C CPU and GPU at full fan speed and about 81°C CPU at 27 dBA, under GN's 200-250 W test load; a 7500F/7600 at 88 W should run lower (inference).

## Not affecting the build

- RTX Spark laptop: poor for gaming, US$3,499 with performance near a desktop RTX 5060 (video 06).
- Used GTX 1080 Ti: about RTX 4060 / RX 6600 XT performance with no RT hardware, at about 280 W; US$150-200 used in the US in April 2024 (video 50). Not a pick: it is less efficient than the RDNA 4 cards in a 40°C room, and Brazilian used prices are unchecked.

## Open items

- [ ] Transcripts still missing for videos 03, 35, 155, 196, 242, 244, 246-248, 251 and 261: list, attempts and retry steps in [`../videos/pending-transcripts.md`](../videos/pending-transcripts.md).

- [x] Brazilian prices: collected from meupc.net on 2026-11-19 (sheet 02); re-check before buying, since they change daily.
- [ ] Brazilian prices still missing on meupc.net: Ryzen 5 7500F, 7500X3D, 5600X3D, ATX B850 Pro-A, B850M Riptide WiFi, Lancool 207 (no store price), Thermalright Peerless Assassin 140 Black (not found, sheet 12), i5-12400F, 7400F, 9500F (no page read in sheet 15); check KaBuM!, Pichau, Terabyte or AliExpress directly.
- [x] Compare total AM5 cost with AM4 in Brazil: AM4 is R$ 495 cheaper than the AM5 pick with DDR5-5200 on 2026-11-19 (sheet 02); see "AM4 vs AM5 in Brazil". B550 VRM data is from 2020 (videos 25, 26).
- [x] Memory speed on non-X3D Zen 4: videos 145-149 (0.4-12% from DDR5-5200 to 6000 CL30, by how CPU-bound the test is).
- [ ] Memory: DDR5-5200 CL40 vs DDR5-6000 CL36 spoken on a Ryzen 5 7600/7500F with a mid-range GPU at 1080p/1440p; and whether the Corsair 5200 CL40 kit runs 6000 by hand.
- [x] Montech XR thermals: TechPowerUp measured 62.2°C CPU / 78.5°C GPU in its gaming test at 20°C, 13.1°C / 7.9°C behind the Lancool 207 (sheet 10).
- [ ] If an X3D upgrade is planned: pick a non-ASRock B850 with good VRM data, given video 27's warning.
- [ ] Video 35 (`T-FbG2oW0JA`): the note uses the transcript the user pasted; fetch the official one with the script once YouTube stops returning HTTP 429 (still 429 with `--lang en` on 2026-11-17).
- [ ] Video 155 (`Grq-yoIzRNA`, Ancient Gameplays, RX 7800 XT vs RTX 5070 vs RX 9070): transcript blocked by HTTP 429 on 2026-11-19; fetch and write the note.
- [x] RX 9070 GRE benchmarks: TechPowerUp's Sapphire Pulse review, 25 games (sheet 03).
- [ ] Gigabyte RX 9070 GRE Gaming OC (the only GRE near R$ 4,800) temperatures and noise: TechPowerUp tested the Sapphire Pulse, ASRock Steel Legend and Acer Nitro only.
- [ ] (superseded) RX 9070 GRE benchmarks: video 152 tests the old RX 7900 GRE, not the 9070 GRE; video 71 tests 55 games but its FPS are on-screen overlays only, not in the transcript. Read them from the video frames or find a review that speaks them.
- [x] HUB's announced RX 9070 XT vs RTX 5070 Ti driver-overhead test (video 59): now video 83, but it tests only a 9800X3D and a Ryzen 5 5600.
- [ ] Nvidia CPU overhead on Zen 4 (7500F/7600) and on AM4 X3D: video 83 skipped both.
- [ ] If buying an ASRock board with a planned Ryzen 9000 upgrade: confirm the newest BIOS and whether failures continue (video 78).
- [x] Moot since the B580 left the picks (2026-11-19). Arc B580 (PCIe 4.0 x8, video 52) on a PCIe 3.0 slot: untested here; relevant to the AM4 alternative. On PCIe 3.0 its x8 link equals PCIe 2.0 x16 bandwidth (lane math from video 73), so expect losses once VRAM spills (inference).
- [ ] Windows 11 24H2 gain on Zen 4 (7500F/7600): video 60 tests only the 9700X and 14700K.
- [ ] AMD GPU temperatures under load: RX 9070 XT partner cards now covered (video 75); RX 9070, 9070 GRE (the Gigabyte Gaming OC is the only one near R$ 5,000, sheet 02) and 9060 XT partner cards are still untested here, including the Asus Prime OC 9060 XT 16GB on promotion (two heat pipes, video 62; sheet 04); the PowerColor Reaper 9070 XT was missing from video 75.
- [x] Moot since the B580 left the picks (2026-11-19). Arc B580 overhead on a Ryzen 5 7500F/7600 after driver 7028: video 56 tested only a 5600, 2600 and 9800X3D.
- [ ] Monitor: no video tests monitors yet; video 45 gives the refresh-rate guidance (240 Hz floor, 360 Hz diminishing returns) and videos 243, 249, 255 the VRR needs (FreeSync with LFC, 144 Hz or more, no VRR flicker). Video 262 lists 1440p candidates but measures nothing; a review with measured VRR flicker, VRR range and LFC for the candidates (Gigabyte MO27Q2A, MO27Q28G, M27Q2 QD, AOC Q27G40XMN) is still missing, as is evidence on OLED burn-in or brightness in a 40°C room.
- [ ] Measured end-to-end latency (ms) per GPU/CPU: video 45 shows it on screen only.
- [x] Brazilian SSD prices for the sheet 01 picks: sheet 02 (2026-11-19).
- [ ] SSD measurements: sheet 01 links TOCP reviews but gives no numbers; Gen5 vs Gen4 load times and SSD temperatures are untested here.
- [ ] Power supply bench tests for the cheaper 750 W units in sheet 05: Thermalright SG-750S has no data at all; be quiet! System Power 11 U 750W only through its 550 W sibling (sheet 07); Cooler Master MWE Gold 750 V3 has Cybenetics data (sheet 06) and an 850 W sibling hot-box test (sheet 07), but no test of its own at 45°C.
- [ ] Cooler: Thermalright Phantom Spirit 120 SE has no Hardware Busters review or Cybenetics report (sheets 08, 11); a noise-normalized test of the Phantom Spirit 120 SE vs the ARCTIC Freezer 36 on an AM5 CPU near 88 W would settle whether the R$ 160 cheaper Freezer 36 is enough (videos 08, 84 and sheet 11 disagree).
- [ ] Pichau Cluster 750W at high ambient: no hot-box test exists (TecLab 24°C, Cybenetics 28-32°C plus OPP at 41.9°C); a Tom's Hardware-style 45°C run would settle it.
- [ ] Montech Titan PLA 750W: the best hot-box result here (sheet 07), sold out in Brazil on 2026-11-19; recheck stock and price.
- [ ] XPG Kyber KYBER750G-BKCTW: confirm whether it is the first Kyber (85°C Teapo bulk cap) or the Kyber II (sheet 06).
- [ ] Power supply: current warranty for the Pichau Cluster 750W, Gamemax GX700 and Rise Mode Zeus 650 (prices now in sheet 02); the Gamemax GX750 and Gamdias Cyclops 750B are not on sale on meupc.net.
- [ ] Power supply: only one 50°C hot-box test exists (video 109, on a unit outside the shortlist); no shortlisted unit has a hot-box or 90 V test.
- [ ] TecLab live streams show most bench readings on screen only; rail voltages and many minor-rail ripple values are missing from notes 93-144. Reading them needs the video frames (no ffmpeg on this machine).
- [ ] Video 105 (`-VdiGNn8FEk`, Corsair CX600): music only, conclusion on screen. Video 126 (PCYes Electro V2 500W) has no captions and its forum thread is gone; dropped at the user's request.
- [ ] Video 144: the line name "Mac One" is as captioned and unconfirmed; check the real brand at KaBuM.
- [ ] Cases: the Montech X5 is now tested (sheet 10); the X5M, Phanteks G37A and Lancool 4 still have no thermal test (no TechPowerUp or Hardware Busters review found on 2026-11-19); the Lancool 207 had no store price on meupc.net on 2026-11-19 (sheet 02).
- [ ] Cases at equal noise: TechPowerUp runs each case on its own fan curve; a noise-normalized test of the Montech X5 vs Air 903 Max would show whether the X5's 3.6°C CPU lead survives at 45 dBA.
- [ ] MaxMyBuild (sheet 09): the origin of its Ryzen 5 7600 and 7500F scores, and why its 1080p GPU scores sit 9-10 points above Tom's 1080p Ultra; ask the site or find the Tom's table version it used.
- [ ] RX 9070 GRE vs RX 9060 XT 16GB gap: TechPowerUp +31-35%, Tom's +23-29%, MaxMyBuild +18-24% (sheets 03, 09); a third full-suite review at 1080p would settle whether the GRE still wins per R$ at 1080p.
- [ ] Cooler Master Hyper 212 3DHP on meupc.net (MAY-T2HP-217PA-R1, R$ 189.99): confirm whether it is the "Black" (97.85% at 25 dBA) or the "Black ARGB" (94.24%) that Hardware Busters tested (sheets 11, 12).
- [x] Rainbow Six Siege benchmark: 7600X, 5800X3D and 9800X3D on an RX 9070 and 9060 XT (videos 79, 171); the 7800X3D is missing, but the 9800X3D above it already ties the 7600X.
- [ ] Valorant and Overwatch: FPS and 1% lows on Ryzen 5 7600, 5800X3D, 7800X3D and 9800X3D at 1080p competitive settings, with a 9060 XT or 9070 class GPU (a web search on 2026-11-23 found no reliable source).
- [ ] CS2 at low settings and Fortnite Performance mode: 7600 vs 7800X3D on an RX 9070 GRE, RX 9070 or other Radeon at 1080p, to show whether it limits an X3D.
- [ ] DDR5-6000 CL38 vs 5200 CL40 on a Ryzen 5 7600 and a 7800X3D, 1080p esports, FPS and 1% lows.
- [x] Refresh GPU, AM4 board and DDR4 prices on meupc.net: sheet 15 (2026-11-23).
- [ ] Ryzen 5 5600 with 16GB (2x8) DDR4-3200 vs 32GB, on a GRE or RX 9070, 1080p and 1440p FPS and 1% lows; and a 5600 in Fortnite end game.
- [ ] Core i5-14600K/KF on DDR4-3200 CL16 vs 5800X3D and Ryzen 5 5600, 1080p/1440p FPS, 1% lows, gaming power and temperature; and VRM tests of cheap B760M DDR4 boards.
- [ ] Ryzen 5 7600X temperature and power at high ambient against the 7600.
- [ ] Read PC Build Wizard's GPU, CPU, board and PSU lists, once the browser connection works (sheet 13).
- [ ] Video 03 has no official transcript: fetch it once captions appear (`PGd7VKud2h0`; `no-captions`, then HTTP 429 with `--lang en` on 2026-11-27).
- [ ] Videos 242 (`LhjloQ-ORnE`), 244 (`kfCP0ANSkj8`), 246 (`yyvq7Oc6uhQ`), 247 (`GilGUPfVg8I`), 248 (`pKGG9L2apvM`) and 251 (`P61t2kQVkj4`), Hardware Accent on frame pacing, VRR and limiter latency: `no-captions`, then HTTP 429 with `--lang en` three times on 2026-11-27; numbers reserved.
- [ ] RTSS Reflex limiter mode on Radeon: "one of the fastest" (video 256) vs falls back to Async on AMD (video 241).
- [ ] Video 196 (`82bO2SCuvdk`, Hardware Unboxed, Top 5 Best GPUs, November 2026): `no-captions`, then HTTP 429 with `--lang en` on 2026-11-27; number reserved, write the note once the transcript downloads.
- [ ] RX 9070 GRE at 1080p in 2026 releases (Resident Evil Requiem, Forza Horizon 6, Control Resonant, Gears of War: E-Day, Halo: Campaign Evolved), native ultra, FPS and 1% lows: videos 220-228 test 1440p only.
- [ ] Ryzen 5 7600 (or 7600X) against the Ryzen 5 5600 in 2026 UE5 releases (Gears of War: E-Day, Control Resonant, Halo: Campaign Evolved) with an RX 9070-class GPU, 1440p with FSR 4: the 5600X caps them at 60-80 FPS (videos 204, 212, 218).
- [ ] RX 9070 GRE in Forza Horizon 6 and Resident Evil Requiem at 1440p high + RT medium: which setting clears the 12GB limit (videos 220, 225).
