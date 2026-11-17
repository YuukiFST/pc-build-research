# pc-build-research

Research to pick the best-value gaming PC at 1080p, 1440p and 4K, based on benchmarks published by hardware reviewers.

> [!WARNING]
> **This repository records research, not current prices.**
> Every price quoted here is the price a reviewer stated in a video, in that video's country and on that video's date (mostly US dollars, US market).
> Hardware prices change from month to month and from region to region, and 2025-2026 saw large swings from the memory shortage.
> **Checking current prices in your own region before buying is your responsibility.**
> A pick that is the best value here can stop being one when local prices differ.

## Recommended builds

Shared parts: **Ryzen 5 7500F or 7600** (AM5, same gaming performance; buy the cheaper), **Thermalright Phantom Spirit 120 SE**, **ASRock B850 Pro-A** (ATX) or **B850M Pro RS** (mATX), **32GB DDR5-6000 CL30**, mesh-front case.

| Resolution | GPU | Alternative |
|---|---|---|
| 1080p | Arc B580 12GB | RX 9060 XT 8GB only if priced near the B580; Arc B570 10GB to save money |
| 1440p | RX 9070 GRE 12GB | RX 9060 XT 16GB if clearly cheaper than the GRE; Arc B580 12GB to save money |
| 1440p high refresh | RX 9070 16GB | An X3D instead of the 7500F/7600 to chase high FPS (7800X3D, or 7600X3D/7500X3D for value) |
| 4K | RX 9070 XT 16GB | RX 9070 16GB |

Each pick, with the videos that support it, the disagreements between sources and the open items: [`analysis/build-recommendation.md`](analysis/build-recommendation.md).
Power supply sizing is still an inference (no video yet).

## Layout

- `videos/`: one note per video, with test setup, benchmark numbers, the creator's conclusions and relevance to the build.
- `analysis/`: the consolidated recommendations, each decision linked to the videos that support it.
- `sources/transcripts/`: original transcripts (`transcript.md`, plus `transcript.srt` with timestamps). Captions are auto-generated, so names and numbers may carry recognition errors.
- `AGENTS.md`: the workflow every agent follows when the user sends a video.

## Videos

| # | Topic | Channel | Date | Note |
|---|---|---|---|---|
| 01 | Nvidia CPU overhead: RTX 5060 vs RX 9060 XT vs RTX 5070 | Hardware Unboxed | 2026-11-03 | [note](videos/01-nvidia-cpu-overhead-rtx5060-vs-rx9060xt.md) |
| 02 | Every 6- and 8-core Ryzen X3D | Hardware Unboxed | 2026-04-11 | [note](videos/02-every-ryzen-x3d-6-8-core.md) |
| 03 | 5800X3D vs 9800X3D with GPU data | Hardware Unboxed | 2026-11-17 | [note](videos/03-5800x3d-vs-9800x3d-real-world.md) |
| 04 | New air coolers of 2026 | Hardware Canucks | 2026-10-25 | [note](videos/04-best-new-air-coolers-2026.md) |
| 05 | Best coolers of 2025 | Gamers Nexus | 2025-11-29 | [note](videos/05-gn-best-cpu-coolers-2025.md) |
| 06 | RTX Spark N1X laptop | JayzTwoCents | 2026-10-28 | [note](videos/06-rtx-spark-laptop.md) |
| 07 | Air coolers for 9800X3D, 7800X3D and 5800X3D | Hardware Canucks | 2025-07-30 | [note](videos/07-air-coolers-for-x3d.md) |
| 08 | New air coolers (April 2025) | Hardware Canucks | 2025-04-13 | [note](videos/08-best-new-cpu-air-coolers-2025.md) |
| 09 | US$49 cooler vs expensive ones | JayzTwoCents | 2025-04-20 | [note](videos/09-49-dollar-cooler-vs-expensive.md) |
| 10 | B650 roundup: 35 boards | Hardware Unboxed | 2023-06-24 | [note](videos/10-b650-roundup-35-boards-2023.md) |
| 11 | New budget B650 boards | Hardware Unboxed | 2024-04-13 | [note](videos/11-budget-b650-roundup-2024.md) |
| 12 | 56 B650 boards: VRM | Hardware Unboxed | 2024-07-06 | [note](videos/12-b650-56-boards-vrm-2024.md) |
| 13 | B650 buying guide for Zen 5 | Hardware Unboxed | 2024-07-13 | [note](videos/13-b650-buying-guide-zen5.md) |
| 14 | B850 roundup under US$200 | Hardware Unboxed | 2025-08-25 | [note](videos/14-b850-roundup-sub-200.md) |
| 15 | GPU tier list for 2026 | ScatterVolt | 2026-11-07 | [note](videos/15-scattervolt-gpu-tier-list-2026.md) |
| 16 | Top 5 GPUs of 2025 | Hardware Unboxed | 2025-11-27 | [note](videos/16-hub-top-5-gpus-2025.md) |
| 17 | Best GPU for gaming in 2026 | PC Builder | 2026-04-04 | [note](videos/17-pc-builder-best-gpu-2026.md) |
| 18 | Best value GPUs, December 2025 | Vex | 2025-12-18 | [note](videos/18-vex-best-value-gpus-dec-2025.md) |
| 19 | Gaming CPU tier list for 2026 | ScatterVolt | 2026-11-15 | [note](videos/19-scattervolt-cpu-tier-list-2026.md) |
| 20 | Black Friday CPUs 2026 | PC Builder | 2026-11-05 | [note](videos/20-pc-builder-black-friday-cpus-2026.md) |
| 21 | Best Ryzen motherboards 2026 | PC Builder | 2026-09-17 | [note](videos/21-pc-builder-best-ryzen-motherboard-2026.md) |
| 22 | 5800X3D vs 14700K on DDR4 | Hardware Unboxed | 2026-07-22 | [note](videos/22-hub-5800x3d-vs-14700k-ddr4.md) |
| 23 | Black Friday GPUs 2026 | ScatterVolt | 2026-11-02 | [note](videos/23-scattervolt-black-friday-gpus-2026.md) |
