# pc-build-research

Research to pick the best-value gaming PC at 1080p, 1440p and 4K, based on benchmarks published by hardware reviewers.

> [!WARNING]
> **This repository records research, not current prices.**
> Every US$ price is the price a reviewer stated in a video, in that video's country and on that video's date (mostly US market); every R$ price is a one-day snapshot from meupc.net (sheet 02), except one store promotion (sheet 04).
> Hardware prices change from month to month and from region to region, and 2025-2026 saw large swings from the memory shortage.
> **Checking current prices in your own region before buying is your responsibility.**
> A pick that is the best value here can stop being one when local prices differ.

## Recommended builds

Every part below was on sale on [meupc.net](https://meupc.net/build) on 2026-11-19; prices are the PIX price that day ([sheet 02](sheets/02-meupc-brazil-prices-2026-11.md)), except the RX 9060 XT 16GB, priced at TerabyteShop the same day ([sheet 04](sheets/04-terabyte-rx-9060-xt-prime-oc-price.md)).
Parts the site lacked (Ryzen 5 7500F, ASRock B850 Pro-A ATX, B850M Riptide WiFi, Lian Li Lancool 207) were replaced with equivalents backed by the same videos.

Shared parts (R$ 8,596.32): **Ryzen 5 7600** (R$ 999.99), **Thermalright Phantom Spirit 120 SE** (R$ 400.37), **ASRock B850M Pro-A** (mATX, R$ 899.99), **32GB (2x16) DDR5-5200 CL40** Corsair Vengeance CMK32GX5M2B5200C40 (R$ 4,190.00; DDR5-6000 CL36 R$ 4,655.00, CL30 R$ 5,499.99), **Lexar NM790 1TB** PCIe 4.0 TLC (R$ 1,299.99), **Montech XR** case (R$ 359.99), **Pichau Cluster 750W** power supply (Gold, ATX 3.x, R$ 445.99).

| Resolution | GPU (R$) | Alternative | Build total (R$) |
|---|---|---|---|
| 1080p | RX 9070 GRE 12GB (4,799.99) | RX 9060 XT 16GB (3,899.99, build R$ 12,496.31) if the budget stops below R$ 4,800 | 13,396.31 |
| 1440p | RX 9070 GRE 12GB (4,799.99) | RX 9060 XT 16GB to save R$ 900; RX 9070 XT if the R$ 4,799.99 GRE sells out | 13,396.31 |
| 1440p high refresh | RX 9070 XT 16GB (6,299.99) | RX 9070 (5,799.99) if the XT costs over 15% more; an X3D CPU to chase high FPS (7600X3D R$ 1,489.99); DDR5-6000 CL36 for R$ 465 more | 14,896.31 |
| 4K | RX 9070 XT 16GB (6,299.99) | A cooler 9070 XT model for a hot room (7,099.99, see below) | 14,896.31-15,696.31 |

Within one GPU chip, the card model changes FPS by only 4-6% (14 RX 9070 XT cards, video 75).
The model is named below only where it changes the price or the cooling, which matters in a 40°C room:

- **RX 9070 GRE:** only the Gigabyte Gaming OC costs R$ 4,799.99; every other GRE costs R$ 6,494 or more, above an RX 9070 XT (sheet 02).
  Its temperatures are unmeasured, and the Gigabyte Gaming RX 9070 XT had one of the hottest hotspots and was among the loudest cards (video 75).
- **RX 9060 XT 16GB:** Asus Prime OC at R$ 3,899.99 PIX on TerabyteShop, a Black November promotion with 8 units left on 2026-11-19 (sheet 04); otherwise R$ 3,999.99 (Sapphire Pulse, PowerColor Reaper, Asus Dual White, sheet 02).
  No 9060 XT model has measured temperatures; the Prime has two heat pipes (video 62), and the Asus Prime RX 9070 XT ran among the hottest cards (video 75).
- **RX 9070 XT:** XFX Swift or PowerColor Reaper at R$ 6,299.99; the Reaper is untested.
  For a hot room, the XFX Mercury OC (R$ 7,099.99) had the coolest hotspot, 76°C at 21°C ambient; the Swift runs 79°C but 4-6% slower; PowerColor Hellhound (R$ 6,399.99) was the best US value; avoid the ASRock Steel Legend and Gigabyte Gaming (video 75).

The GRE averages 125.2 FPS at 1080p and 92.0 at 1440p over 25 games of 2026, 31-35% over the RX 9060 XT 16GB, and still costs less per 1440p frame in Brazil than the 9060 XT on promotion, R$ 52.17 vs R$ 57.02 (TechPowerUp, [sheet 03](sheets/03-tpu-rx-9070-gre-pulse-review.md); [sheet 04](sheets/04-terabyte-rx-9060-xt-prime-oc-price.md)).

The **Arc B580 is no longer recommended**: about 60 FPS at 1440p (video 15), 15-34% behind even the RX 9060 XT 8GB (videos 16, 56), and weak in Unreal Engine games (video 57).
The RX 9060 XT 8GB (R$ 3,399.99) saves only R$ 500 over the 16GB on promotion, so it is out too.

DDR5-5200 CL40 instead of 6000 CL30 saves R$ 1,310 and costs 0.4-12% in games, depending on how CPU-bound they are (videos 145-149); it stays for the 1080p and 1440p builds, and the 1440p high-refresh build takes DDR5-6000.

ASRock AM5 boards carry reports of dead Ryzen 9000 CPUs, still after a BIOS fix (videos 27, 78); they stay the pick for a Ryzen 5 7600, but a Ryzen 9000 or X3D upgrade goes with the Gigabyte B850M Gaming X WiFi6E (R$ 1,378.89).
AM4 (Ryzen 7 5700X3D + B550 + DDR4) costs R$ 495 less for CPU, board and RAM than AM5 with the DDR5-5200 kit with near-equal gaming performance (videos 31, 33), at the cost of the upgrade path.

Each pick, with the videos that support it, the disagreements between sources and the open items: [`analysis/build-recommendation.md`](analysis/build-recommendation.md).
Power supply: **Pichau Cluster 750W** for a hot room, Gamemax GX700 Gold or Rise Mode Zeus 650 for value; units to avoid and the TecLab bench data are in the analysis (videos 93-144). Wattage is sized by inference from GPU power draw (video 41).
Cheaper 750 W units were on Black Friday sale ([sheet 05](sheets/05-psu-750w-store-prices.md)); Cybenetics data ([sheet 06](sheets/06-cybenetics-750w-psus.md)) keeps the Cluster ahead for a hot room, with 29.5 mV of 12V ripple and a clean OPP at 41.9°C.
The Cooler Master MWE Gold 750 V3 (R$ 369.99, 5-year warranty) is quieter and more efficient but has 65.5 mV of ripple, so it is the value alternative; avoid the XPG Kyber 750 (85°C bulk capacitor); the Thermalright SG-750S has no test data, and the be quiet! System Power 11 is weak in a 45°C hot box on its 550 W sibling ([sheet 07](sheets/07-tomshardware-psu-hot-tests.md)).
The Montech Titan PLA 750W has the best 45°C hot-box result of any source here (sheet 07), but it was sold out in Brazil on 2026-11-19.

## Layout

- `videos/`: one note per video, indexed in [`videos/README.md`](videos/README.md), with test setup, benchmark numbers, the creator's conclusions and relevance to the build.
- `sheets/`: one note per spreadsheet or other non-video source, indexed in [`sheets/README.md`](sheets/README.md).
- `analysis/`: the consolidated recommendations, each decision linked to the videos that support it.
- `sources/sheets/`: raw spreadsheet data as TSV, one folder per sheet snapshot.
- `sources/transcripts/`: original transcripts (`transcript.md`, plus `transcript.srt` with timestamps). Captions are auto-generated, so names and numbers may carry recognition errors.
- `AGENTS.md`: the workflow every agent follows when the user sends a video.
