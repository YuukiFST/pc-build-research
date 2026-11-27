# Open items

What no note or sheet answers yet, by part.
Each line is a topic to search in the written sources first and then to name to the user (AGENTS.md, Evidence rules).
Remove a line when a video or sheet answers it; the answer goes in the part's file.

## Transcripts

- Transcripts still missing for videos 03, 35, 155, 196, 242, 244, 246-248, 251 and 261: list, attempts and retry steps in [`../videos/pending-transcripts.md`](../videos/pending-transcripts.md).
- TecLab live streams show most bench readings on screen only; rail voltages and many minor-rail ripple values are missing from notes 93 to 144. Reading them needs the video frames (no ffmpeg on this machine).
- Video 105 (`-VdiGNn8FEk`, Corsair CX600): music only, conclusion on screen. Video 126 (PCYes Electro V2 500W) has no captions and its forum thread is gone; dropped at the user's request.
- Video 144: the line name "Mac One" is as captioned and unconfirmed; check the real brand at KaBuM.
- Video 71 tests 55 games but its FPS are on-screen overlays only; reading them needs the video frames.

## CPU

- Ryzen 5 5500X3D (build A): temperature on a single-tower cooler at high ambient (the only figure is 62°C on a 360 mm AIO, video 272); FPS beside an RX 9070 GRE at 1080p against a Ryzen 5 7600 (videos 270 to 272 use top GPUs).
- Ryzen 5 7600 or 7600X against a Ryzen 5 5600X and a 7800X3D in 2026 releases (Control Resonant, Halo: Campaign Evolved, Mortal Shell 2), FPS and GPU usage at 1080p: the 5600X caps them at 60-80 FPS (videos 204, 208, 218) and only Gears of War: E-Day has a 7600 result (video 01).
- Fortnite Performance mode: 7600X against 7800X3D on a Radeon at 1080p; the Fortnite index rests on one 2024 GeForce test (video 172). CS2 is answered on an RX 7700 XT (video 274).
- Rainbow Six Siege on DDR5-5200 CL40 against 6000 CL30, on a 7600X and a 7800X3D: the Siege index assumes CL30 ([cpu-or-gpu-bound.md](cpu-or-gpu-bound.md)).
- Valorant and Overwatch: FPS and 1% lows on a Ryzen 5 7600, 5800X3D, 7800X3D and 9800X3D at 1080p competitive settings, with an RX 9060 XT or RX 9070 class GPU (a web search on 2026-11-23 found no reliable source).
- Six against eight cores of one generation at equal clock (7600X vs 7700X, 9600X vs 9700X, 7600X3D vs 7800X3D) in competitive games (CS2, Valorant, Fortnite, Siege, Marvel Rivals): PC latency in ms and 0.1% lows on Zen 4 or Zen 5. The user holds that eight cores are the minimum for latency (2026-11-27); the notes show 2-10% in FPS, 1-5 points in 1% lows under background load on Zen 3 (video 273) and no latency figure ([cpu.md](cpu.md)). No trusted channel has such a test (searched 2026-11-27).
- Nvidia CPU overhead on AM4 X3D: video 83 skipped it. Zen 4 is measured in one game, Battlefield 6 (video 280).
- Ryzen 5 7600X temperature at high ambient and on a tower cooler against the 7600; the AIO figures are in [cpu.md](cpu.md) (video 279).
- Core i5-14600K/KF on DDR4-3200 CL16 against a 5800X3D, 1080p/1440p FPS and 1% lows; and VRM tests of cheap B760M DDR4 boards. Its power and temperature are measured on DDR5 only (videos 277, 278).
- Brazilian prices: Ryzen 5 7500F, 7500X3D and 5600X3D; a B860 or Z890 board for the Core Ultra 5 250K Plus; i5-12400F, 7400F, 9500F (no page read in sheet 15).

## GPU

- Gigabyte RX 9070 GRE Gaming OC (the only GRE near R$ 4,800): temperatures and noise. TechPowerUp tested the Sapphire Pulse, ASRock Steel Legend and Acer Nitro only (sheet 03).
- RX 9070 and RX 9060 XT partner cards: temperatures under load, including the Asus Prime OC 9060 XT 16GB (two heat pipes, video 62); the PowerColor Reaper 9070 XT was missing from video 75.
- RX 9070 GRE at 1080p in 2026 releases (Resident Evil Requiem, Forza Horizon 6, Control Resonant, Gears of War: E-Day, Halo: Campaign Evolved), native ultra, FPS and 1% lows: videos 220-228 test 1440p only.
- RX 9070 GRE in Forza Horizon 6 and Resident Evil Requiem at 1440p high + RT medium: which setting clears the 12GB limit (videos 220, 225).
- RX 9070 GRE against RX 9060 XT 16GB: TechPowerUp +31-35%, Tom's +23-29%, MaxMyBuild +18-24% (sheets 03, 09); a third full-suite review at 1080p would settle the gap.
- Brazilian prices of the RTX 5060 Ti 16GB and RTX 5060: both are rejected on US prices only (video 23).
- MaxMyBuild (sheet 09): the origin of its Ryzen 5 7600 and 7500F scores, and why its 1080p GPU scores sit 9-10 points above Tom's 1080p Ultra.
- Measured end-to-end latency (ms) per GPU and CPU: video 45 shows it on screen only.

## Memory

- DDR5-5200 CL40 against DDR5-6000 CL36 on a Ryzen 5 7600X with an RX 9070-class GPU at 1080p/1440p (measured on a 9700X and a 9800X3D only, video 283), and whether the Corsair 5200 CL40 kit runs 6000 by hand.
- DDR5-6000 CL38 against 5200 CL40 on a Ryzen 5 7600X and a 7800X3D, 1080p esports, FPS and 1% lows.
- 16GB (2x8) against 32GB of DDR4-3200 on an AM4 X3D with an RX 9070 GRE, 1080p and 1440p FPS and 1% lows: both capacity tests here are DDR5 (videos 70, 74).

## Motherboard

- ASRock B850M Pro-A: VRM temperature; only its sibling, the Pro RS, is measured (video 14).
- ASRock AM5 boards: whether CPU failures continue after July 2026 (video 78) and on which BIOS; BIOS 3.40 changed nothing in GN's test (video 286).
- MSI B550M Bazooka: Brazilian price. B550 VRM data is from 2020 (videos 25, 26).

## Cooler

- Thermalright Phantom Spirit 120 SE: no Hardware Busters review or Cybenetics report (sheets 08, 11). One bench with both it and the ARCTIC Freezer 36 on an AM5 CPU near 90-120 W would settle whether the R$ 165 cheaper Freezer 36 is enough; the 3°C gap is chained from two benches (videos 263, 265), and videos 08, 84 and sheet 11 disagree.
- Cooler Master Hyper 212 3DHP on meupc.net (MAY-T2HP-217PA-R1): confirm whether it is the "Black" (97.85% at 25 dBA) or the "Black ARGB" (94.24%) that Hardware Busters tested (sheets 11, 12).

## Case

- Montech X5M, Phanteks G37A and Lancool 4: no thermal test (no TechPowerUp or Hardware Busters review found on 2026-11-19). The Lancool 207 had no store price on 2026-11-19 (sheet 02).
- Cases at equal noise and with an air tower: TechPowerUp runs each case on its own fan curve with an AIO (sheet 10). A noise-normalized test of the Montech X5, Air 903 Max and MasterBox 600 would settle the order; GN's 27 dBA charts hold none of them (videos 266, 267), and no trusted channel tests two of the three together (searched 2026-11-27).

## Power supply

- Pichau Cluster 750W at high ambient: no hot-box test exists (TecLab 24°C, Cybenetics 28-32°C plus OPP at 41.9°C); a Tom's Hardware-style 45°C run would settle it.
- Pichau Cluster 750W 5VSB ripple: 47.94 mV on Cybenetics against 13-14 mV at TecLab (sheet 06, video 97).
- Current warranty of the Pichau Cluster 750W, Gamemax GX700 and Rise Mode Zeus 650.
- Cooler Master MWE Gold 750 V3: no test of its own at 45°C (sheets 06, 07). Thermalright SG-750S: no data at all. be quiet! System Power 11 U 750W: only its 550 W sibling (sheet 07).
- Montech Titan PLA 750W: the best hot-box result here (sheet 07), sold out in Brazil on 2026-11-19; recheck stock and price.
- Duex Pulse 800W and C3Tech Gaming 650: Brazilian prices; and whether the "Duex Pulse Pro 800W" on sale is the unit of video 137 (video 140).
- XPG Kyber KYBER750G-BKCTW: confirm whether it is the first Kyber (85°C Teapo bulk cap) or the Kyber II (sheet 06).
- Only one 50°C hot-box test exists (video 109, on a unit outside the shortlist); no shortlisted unit has a hot-box or 90 V test.

## SSD

- SSD measurements: sheet 01 links TOCP reviews but gives no numbers; Gen5 against Gen4 load times and SSD temperatures are untested here.

## Monitor and settings

- Monitor: a review with measured VRR flicker, VRR range and LFC for the candidates (Gigabyte MO27Q2A, MO27Q28G, M27Q2 QD, AOC Q27G40XMN), and evidence on OLED burn-in or brightness in a 40°C room. Video 262 lists the candidates but measures nothing.
- RTSS Reflex limiter mode on Radeon: "one of the fastest" (video 256) against falls back to Async on AMD (video 241).

## Prices

- Still missing on meupc.net: ATX B850 Pro-A, B850M Riptide WiFi, Lancool 207 (no store price), Thermalright Peerless Assassin 140 Black (not found, sheet 12); check KaBuM!, Pichau, Terabyte or AliExpress directly.
- Read PC Build Wizard's GPU, CPU, board and PSU lists, once the browser connection works (sheet 13).
