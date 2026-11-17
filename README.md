# pc-build-research

Research to pick the best-value gaming PC at 1080p, 1440p and 4K, based on benchmarks published by hardware reviewers.

> [!WARNING]
> **This repository records research, not current prices.**
> Every price quoted here is the price a reviewer stated in a video, in that video's country and on that video's date (mostly US dollars, US market).
> Hardware prices change from month to month and from region to region, and 2025-2026 saw large swings from the memory shortage.
> **Checking current prices in your own region before buying is your responsibility.**
> A pick that is the best value here can stop being one when local prices differ.

## Recommended builds

Shared parts: **Ryzen 5 7500F or 7600** (AM5, same gaming performance; buy the cheaper), **Thermalright Phantom Spirit 120 SE**, **ASRock B850 Pro-A** (ATX) or **B850M Pro RS** (mATX), **32GB DDR5-6000 CL30**, **1TB-2TB PCIe 4.0 TLC SSD** (e.g. WD SN850X, Kingston KC3000, Lexar NM790), **Lian Li Lancool 207** case (mesh front, bottom intake), **Pichau Cluster 750W** power supply (Gold, ATX 3.x).

| Resolution | GPU | Alternative |
|---|---|---|
| 1080p | Arc B580 12GB | RX 9060 XT 8GB only if priced near the B580; Arc B570 10GB to save money |
| 1440p | RX 9070 GRE 12GB | RX 9060 XT 16GB if clearly cheaper than the GRE; Arc B580 12GB to save money |
| 1440p high refresh | RX 9070 16GB | RX 9070 XT if it costs at most 15% more; an X3D instead of the 7500F/7600 to chase high FPS (7800X3D, or 7600X3D/7500X3D for value) |
| 4K | RX 9070 XT 16GB (XFX Mercury/Swift or Sapphire Nitro+/Pure for a hot room) | RX 9070 16GB |

ASRock AM5 boards carry reports of dead Ryzen 9000 CPUs, still after a BIOS fix (videos 27, 78); they stay the pick for a Ryzen 5 7500F/7600, but weigh a non-ASRock board if a Ryzen 9000 or X3D upgrade is planned.

Each pick, with the videos that support it, the disagreements between sources and the open items: [`analysis/build-recommendation.md`](analysis/build-recommendation.md).
Power supply: **Pichau Cluster 750W** for a hot room, Gamemax GX700/GX750 Gold or Rise Mode Zeus 650 for value; units to avoid and the TecLab bench data are in the analysis (videos 93-144). Wattage is sized by inference from GPU power draw (video 41).

## Layout

- `videos/`: one note per video, indexed in [`videos/README.md`](videos/README.md), with test setup, benchmark numbers, the creator's conclusions and relevance to the build.
- `sheets/`: one note per spreadsheet or other non-video source, indexed in [`sheets/README.md`](sheets/README.md).
- `analysis/`: the consolidated recommendations, each decision linked to the videos that support it.
- `sources/sheets/`: raw spreadsheet data as TSV, one folder per sheet snapshot.
- `sources/transcripts/`: original transcripts (`transcript.md`, plus `transcript.srt` with timestamps). Captions are auto-generated, so names and numbers may carry recognition errors.
- `AGENTS.md`: the workflow every agent follows when the user sends a video.
