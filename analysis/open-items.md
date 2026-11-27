# Open items

What no note or sheet answers yet, by part.
Each line is a topic to search in the written sources first and then to name to the user (AGENTS.md, Evidence rules).
Remove a line when a video or sheet answers it; the answer goes in the part's file.

## Transcripts

- Transcripts still missing for videos 03, 35, 155, 196, 242, 244, 246-248, 251, 261 and 308: list, attempts and retry steps in [`../videos/pending-transcripts.md`](../videos/pending-transcripts.md).
- TecLab live streams show most bench readings on screen only; rail voltages and many minor-rail ripple values are missing from notes 93 to 144. Reading them needs the video frames (no ffmpeg on this machine).
- Video 105 (`-VdiGNn8FEk`, Corsair CX600): music only, conclusion on screen. Video 126 (PCYes Electro V2 500W) has no captions and its forum thread is gone; dropped at the user's request.
- Video 144: the line name "Mac One" is as captioned and unconfirmed; check the real brand at KaBuM.
- Video 71 tests 55 games but its FPS are on-screen overlays only; reading them needs the video frames.

## CPU

- Ryzen 5 5500X3D (build A): temperature on the Phantom Spirit 120 SE at high ambient (the only figure is 62°C on a 360 mm AIO, video 272); FPS beside an RX 9070 GRE at 1080p against a Ryzen 5 7600 (videos 270 to 272 use top GPUs).
- Ryzen 5 7600 or 7600X against a Ryzen 5 5600X and a 7800X3D in 2026 releases (Control Resonant, Halo: Campaign Evolved, Mortal Shell 2), FPS and GPU usage at 1080p: the 5600X caps them at 60-80 FPS (videos 204, 208, 218) and only Gears of War: E-Day has a 7600 result (video 01).
- Fortnite Performance mode: 7600X against 7800X3D on a Radeon at 1080p; the Fortnite index rests on one 2024 GeForce test (video 172). CS2 is answered on an RX 7700 XT (video 274).
- Rainbow Six Siege on DDR5-5200 CL40 against 6000 CL30, on a 7600X and a 7800X3D: the Siege index assumes CL30 ([cpu-or-gpu-bound.md](cpu-or-gpu-bound.md)).
- Valorant and Overwatch: FPS and 1% lows on a Ryzen 5 7600, 5800X3D, 7800X3D and 9800X3D at 1080p competitive settings, with an RX 9060 XT or RX 9070 class GPU (a web search on 2026-11-23 found no reliable source).
- Six against eight cores of one generation at equal clock (7600X vs 7700X, 9600X vs 9700X, 7600X3D vs 7800X3D) in competitive games (CS2, Valorant, Fortnite, Siege, Marvel Rivals): PC latency in ms and 0.1% lows on Zen 4 or Zen 5. The user holds that eight cores are the minimum for latency (2026-11-27); the notes show 2-10% in FPS, 1-5 points in 1% lows under background load on Zen 3 (video 273) and one latency test, on 2020 parts, with no gap between six and eight cores (video 299; [cpu.md](cpu.md)). No trusted channel has such a test (searched 2026-11-27).
- Nvidia CPU overhead on AM4 X3D: video 83 skipped it. Zen 4 is measured in one game, Battlefield 6 (video 280).
- Ryzen 5 7600X temperature at high ambient and on a tower cooler against the 7600; the AIO figures are in [cpu.md](cpu.md) (video 279).
- Core i5-14600K/KF on DDR4-3200 CL16 against a 5800X3D, 1080p/1440p FPS and 1% lows; and VRM tests of cheap B760M DDR4 boards. Its power and temperature are measured on DDR5 only (videos 277, 278).
- Brazilian prices: Ryzen 5 7500F, 7500X3D and 5600X3D; a B860 or Z890 board for the Core Ultra 5 250K Plus; i5-12400F, 7400F, 9500F (no page read in sheet 15).

## GPU

- Gigabyte RX 9070 GRE Gaming OC (the only GRE near R$ 4,800): noise in dBA and the test ambient; its hotspot and memory temperatures are in video 288.
- RX 9070 (non-XT) partner cards: temperatures under load; videos 296 and 297 are unboxings that speak none. Whether the Asus Prime 9060 XT of video 295 is the two-heat-pipe Prime OC of video 62.
- RX 9070 GRE at 1080p in 2026 releases other than Gears of War: E-Day (video 293): Resident Evil Requiem, Forza Horizon 6, Control Resonant, Halo: Campaign Evolved, native ultra, FPS and 1% lows.
- RX 9070 GRE in Forza Horizon 6 at 1440p: which setting clears the 12GB limit (videos 220, 225, 288; video 294 sees no limit on a 12GB RTX 5070). Requiem clears at max with RT Normal on a 12GB RTX 5070 (video 298); the GRE itself is untested.
- RX 9070 GRE against RX 9060 XT 16GB: TechPowerUp +31-35%, Tom's +23-29%, MaxMyBuild +18-24% (sheets 03, 09); a third full-suite review at 1080p would settle the gap. Hardware Canucks adds +33% over 10 games at an unspoken resolution (video 300).
- Brazilian prices of the RTX 5060 Ti 16GB and RTX 5060: both are rejected on US prices only (video 23).
- MaxMyBuild (sheet 09): the origin of its Ryzen 5 7600 and 7500F scores, and why its 1080p GPU scores sit 9-10 points above Tom's 1080p Ultra.
- Measured end-to-end latency (ms) per GPU and CPU on current parts: video 45 shows it on screen only, and the one CPU test is from 2020 (video 299).

## Memory

- DDR5-5200 CL40 against DDR5-6000 CL36 on a Ryzen 5 7600X with an RX 9070-class GPU at 1080p/1440p (measured on a 9700X and a 9800X3D only, video 283), and whether the Corsair 5200 CL40 kit runs 6000 by hand.
- DDR5-6000 CL38 against 5200 CL40 on a Ryzen 5 7600X and a 7800X3D, 1080p esports, FPS and 1% lows.
- 16GB (2x8) against 32GB of DDR4-3200 on an AM4 X3D with an RX 9070 GRE, 1080p and 1440p FPS and 1% lows: both capacity tests here are DDR5 (videos 70, 74).

## Motherboard

- ASRock B850M Pro-A (the cheaper alternative, in no build since 2026-11-27): VRM temperature; only its sibling, the Pro RS, is measured (video 14).
- ASRock AM5 boards: whether CPU failures continue after July 2026 (video 78) and on which BIOS; BIOS 3.40 changed nothing in GN's test (video 286).
- MSI B550M Bazooka: Brazilian price. B550 VRM data is from 2020 (videos 25, 26).

## Cooler

- Thermalright Phantom Spirit 120 SE: no Hardware Busters review or Cybenetics report (sheets 08, 11). One bench with both it and the ARCTIC Freezer 36 on an AM5 CPU near 90-120 W would settle whether the R$ 165 cheaper Freezer 36 is enough; the 3°C gap is chained from two benches (videos 263, 265), and videos 08, 84 and sheet 11 disagree.

## Case

- Montech X5M, Phanteks G37A and Lancool 4: no thermal test (no TechPowerUp or Hardware Busters review found on 2026-11-19). The Lancool 207 had no store price on 2026-11-19 (sheet 02).
- Cases at equal noise and with an air tower: TechPowerUp runs each case on its own fan curve with an AIO (sheet 10). A noise-normalized test of the Montech X5, Air 903 Max and MasterBox 600 would settle the order; GN's 27 dBA charts hold none of them (videos 266, 267), and no trusted channel tests two of the three together (searched 2026-11-27).

## Power supply

- Pichau Cluster 750W at high ambient: no hot-box test exists (TecLab 24°C, Cybenetics 28-32°C plus OPP at 41.9°C); a Tom's Hardware-style 45°C run would settle it.
- Pichau Cluster 750W 5VSB ripple: 47.94 mV on Cybenetics against 13-14 mV at TecLab (sheet 06, video 97). The 850 W reads 15.7 mV at TecLab (video 311), on another unit. The decision follows Cybenetics ([psu.md](psu.md)); a third measurement would settle it.
- Current warranty of the Pichau Cluster 750W, Gamemax GX700 and Rise Mode Zeus 650.
- Cooler Master MWE Gold 750 V3: no test of its own at 45°C (sheets 06, 07); the one video on the series measures wall power only (video 313). Thermalright SG-750S: no data at all. be quiet! System Power 11 U 750W: only its 550 W sibling (sheet 07).
- Montech Titan PLA 750W: the best hot-box result here (sheet 07), sold out in Brazil on 2026-11-19; recheck stock and price.
- Duex Pulse 800W, Duex Pulse 850W (video 312) and C3Tech Gaming 650: Brazilian prices; and whether the "Duex Pulse Pro 800W" on sale is the unit of video 137 (video 140).
- XPG Kyber KYBER750G-BKCTW: confirm whether it is the first Kyber (85°C Teapo bulk cap) or the Kyber II (sheet 06). The 'Kyber SuperFrame' box is the first Kyber in TecLab's 2023 live (video 310), where the part number is not spoken.
- Only one 50°C hot-box test exists (video 109, on a unit outside the shortlist); no shortlisted unit has a hot-box or 90 V test.

## SSD

- Lexar NM790: speed, SLC cache size and temperature of the drive itself; sheet 01 links TOCP reviews but gives no numbers. Load times by interface and throttling on an unnamed drive are measured (videos 307, 309); no SSD test at high ambient.

## Monitor and settings

- Monitor: measured VRR range and LFC for the Gigabyte MO27Q2A, M27Q2 QD and AOC Q27G40XMN (the MO27Q28G is 48-280 Hz with LFC, video 302), how strong the VRR flicker is on each, a review of the MO27Q2A itself (video 301 tests its panel in other monitors), and OLED wear or brightness at 40°C ambient (videos 305 and 306 state no room temperature).
- RTSS Reflex limiter mode on Radeon: "one of the fastest" (video 256) against falls back to Async on AMD (video 241).

## Method reviews

Disagreements recorded with both sides but without a comparison of the test methods yet (AGENTS.md, Evidence rules):

- Sapphire Pulse RX 9070 XT temperatures (videos 75, 156, 289; [gpu.md](gpu.md)).
- The size of the gap between X3D generations (videos 02, 160; [cpu-or-gpu-bound.md](cpu-or-gpu-bound.md)).
- Memory speed on a non-X3D Zen 4 CPU (videos 145, 147; [memory.md](memory.md)).
- Marvel Rivals at native ultra on an RX 9070 (videos 225, 232; [games-2026.md](games-2026.md)).
- RTSS Reflex limiter on Radeon (videos 241, 256; [display-and-settings.md](display-and-settings.md)).
- Lian Li Lancool 207 at 27 dBA, two notes on one Gamers Nexus test (videos 92, 267; [case.md](case.md)).
## Prices

- Still missing on meupc.net: ATX B850 Pro-A, B850M Riptide WiFi, Lancool 207 (no store price), Thermalright Peerless Assassin 140 Black (not found, sheet 12); check KaBuM!, Pichau, Terabyte or AliExpress directly.
- Read PC Build Wizard's GPU, CPU, board and PSU lists, once the browser connection works (sheet 13).
