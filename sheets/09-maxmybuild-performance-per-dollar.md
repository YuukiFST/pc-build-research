# 09 · MaxMyBuild: GPU and CPU performance per dollar and per watt

- **Sources:**
  - GPU performance per dollar (1080p, 1440p, 4K): https://www.maxmybuild.com/benchmarks/gpu-performance-per-dollar
  - GPU performance per watt: https://www.maxmybuild.com/benchmarks/gpu-performance-per-watt
  - CPU performance per dollar (1080p): https://www.maxmybuild.com/benchmarks/cpu-performance-per-dollar
  - Cross-check of the origin: Tom's Hardware "GPU Benchmarks Hierarchy" (https://www.tomshardware.com/reviews/gpu-hierarchy,4388.html, page modified 2026-11-18) and "CPU Benchmarks Hierarchy" (https://www.tomshardware.com/reviews/cpu-hierarchy,4312.html, page modified 2026-11-13)
- **Author:** MaxMyBuild, a PC-builder and price-comparison site (Denmark, CVR 45557863). It runs no tests of its own.
- **Read on:** 2026-11-19, US store view.
  `curl` returns the page text but not the tables: the data loads in the browser from a separate API, so the tables were read in the user's Chrome (`browser-use`), one page per resolution (`?resolution=1080p|1440p|4k`).
  The Tom's Hardware pages were read with `curl`.
- **Affiliate disclosure:** every row has a "Buy" link to a store; the site sells through retailer links and shows ads.
- **Raw data:** `sources/sheets/20261119_maxmybuild-benchmarks/`
  - `gpu-performance-per-dollar.tsv`: all 80 GPUs with the three scores, US$ price, performance per dollar and rank at each resolution, and performance per watt at 1440p with its rank
  - `cpu-performance-per-dollar.tsv`: all 128 CPUs with score, US$ price, performance per dollar and rank
  - `gpu-crosscheck-toms-tpu.tsv`: MaxMyBuild scores next to Tom's Hardware's raster table and TechPowerUp's FPS (sheet 03)
  - `brl-cost-per-score.tsv`: R$ per score point with the sheet 02 PIX prices (own calculation)

## Where the numbers come from

| Item | What the site states | Checked against Tom's Hardware on 2026-11-19 |
|---|---|---|
| GPU score | "Normalized performance indexes derived from Tom's Hardware's published GPU benchmark data", geometric mean FPS across games, RTX 5090 = 100, at 1080p, 1440p and 4K | 1440p and 4K land within 0.0-1.9 points of Tom's raster table (1080p Ultra / 1440p Ultra / 4K Ultra) for the cards below; **1080p does not match**: MaxMyBuild sits 8.7-10.2 points above Tom's 1080p Ultra for every RDNA 4 card. No date or version of the source data is given |
| CPU score | "Derived from Tom's Hardware's published CPU gaming benchmarks, run at 1080p with a top-tier GPU" | Matches Tom's "1080p Gaming Score" exactly for the 9850X3D (100), 9800X3D (97), 7800X3D (85.6), 9600X (72.6) and 7600X (67.3). The 7600X3D differs (79.3 vs Tom's 80.6). **The Ryzen 5 7600 and 7500F are not in Tom's current table**, so their scores (63.4, 61.0) have no visible origin |
| CPU reference | The chart says Ryzen 7 9850X3D = 100; the table caption says "Ryzen 9 9800X3D = 100" | The data has the 9850X3D at 100 and the 9800X3D at 97, so the caption is wrong |
| Price | "Prices updated at least once every 24 hours", live retailer data; US, Germany or UK | Read on 2026-11-19; the US prices are far above MSRP (RX 9070 GRE US$729.99 vs Tom's MSRP US$549.99) |
| Performance per dollar | Score ÷ price × 100, "our own calculation" | — |
| Performance per watt | Score ÷ **rated TDP** × 100, not measured power | — |

## GPU: build cards and alternatives (US prices, 2026-11-19)

| GPU | VRAM | TDP | Score 1080p | Score 1440p | Score 4K | US$ | Perf/$ 1080p (rank) | Perf/$ 1440p (rank) | Perf/$ 4K (rank) | Perf/W 1440p (rank) |
|---|---|---|---|---|---|---|---|---|---|---|
| **RX 9070 XT** | 16GB | 304W | 85.6 | 68.7 | 57.6 | 959.99 | 8.92 (12) | 7.16 (4) | 6.00 (1) | 22.60 (12) |
| RX 9070 | 16GB | 220W | 79.6 | 61.1 | 50.2 | 849.90 | 9.37 (10) | 7.19 (3) | 5.91 (2) | 27.78 (1) |
| **RX 9070 GRE** | 12GB | 220W | 69.0 | 50.6 | 42.7 | 729.99 | 9.46 (9) | 6.93 (5) | 5.85 (3) | 23.00 (9) |
| **RX 9060 XT 16GB** | 16GB | 160W | 58.4 | 40.9 | 31.6 | 749.99 | 7.79 (17) | 5.46 (16) | 4.21 (16) | 25.58 (2) |
| RX 9060 XT 8GB | 8GB | 150W | 55.7 | 36.1 | 27.0 | 559.99 | 9.94 (7) | 6.44 (10) | 4.83 (10) | 24.05 (4) |
| RTX 5070 | 12GB | 250W | 74.6 | 56.8 | 45.0 | 909.00 | 8.20 (16) | 6.25 (12) | 4.95 (8) | 22.72 (11) |
| RTX 5070 Ti | 16GB | 300W | 85.8 | 71.0 | 58.4 | 1,199.99 | 7.15 (28) | 5.92 (13) | 4.86 (9) | 23.66 (8) |
| RTX 5060 Ti 16GB | 16GB | 180W | 60.0 | 43.1 | 33.4 | 799.99 | 7.50 (22) | 5.39 (20) | 4.18 (17) | 23.96 (5) |
| Arc B580 | 12GB | 190W | 41.4 | 30.2 | 23.7 | 608.12 | 6.80 (32) | 4.96 (27) | 3.90 (23) | 15.87 (28) |

- Leaders: Arc B570 (US$289.99) at 1080p (12.64) and 1440p (8.48); RX 9070 XT at 4K (6.00); RX 9070 on performance per watt (27.78).
- Ranks count all 80 rows, including workstation cards scored 0.

## GPU: MaxMyBuild vs Tom's Hardware vs TechPowerUp (sheet 03)

| GPU | MMB 1080p | Tom's 1080p Ultra | MMB 1440p | Tom's 1440p Ultra | MMB 4K | Tom's 4K Ultra | TPU FPS 1080p | TPU FPS 1440p |
|---|---|---|---|---|---|---|---|---|
| RTX 5090 | 100.0 | 100.0% (203.8 FPS) | 100.0 | 100.0% (167.3) | 100.0 | 100.0% (110.8) | — | — |
| RX 9070 XT | 85.6 | 76.9% (156.6) | 68.7 | 69.7% (116.5) | 57.6 | 59.4% (65.8) | 156.5 | 118.6 |
| RX 9070 | 79.6 | 69.1% (140.9) | 61.1 | 62.1% (104.0) | 50.2 | 52.1% (57.7) | 146.4 | 109.3 |
| RX 9070 GRE | 69.0 | 59.2% (120.6) | 50.6 | 51.8% (86.6) | 42.7 | 41.8% (46.3) | 125.2 | 92.0 |
| RX 9060 XT 16GB | 58.4 | 48.2% (98.3) | 40.9 | 40.2% (67.3) | 31.6 | 31.7% (35.2) | 95.4 | 68.4 |
| RX 9060 XT 8GB | 55.7 | 45.7% (93.2) | 36.1 | 37.3% (62.5) | 27.0 | 26.8% (29.7) | 89.4 | 63.6 |
| RTX 5070 | 74.6 | 65.1% (132.6) | 56.8 | 57.6% (96.4) | 45.0 | 49.0% (54.3) | 136.4 | 101.3 |
| RTX 5060 Ti 16GB | 60.0 | 51.6% (105.2) | 43.1 | 43.9% (73.4) | 33.4 | 36.3% (40.2) | 100.0 | 72.6 |
| Arc B580 | 41.4 | 35.1% (71.5) | 30.2 | 30.3% (50.7) | 23.7 | 24.9% (27.6) | 72.2 | 53.6 |

Tom's MSRPs on that table: RX 9070 XT US$599.99, RX 9070 and RX 9070 GRE US$549.99, RX 9060 XT 16GB US$349.99, 8GB US$299.99, RTX 5070 US$549.99, RTX 5060 Ti 16GB US$429.99, Arc B580 US$249.99.

**Gaps computed from the table:**

| Pair | MMB 1080p | Tom's 1080p | TPU 1080p | MMB 1440p | Tom's 1440p | TPU 1440p |
|---|---|---|---|---|---|---|
| RX 9070 GRE over RX 9060 XT 16GB | +18.2% | +22.8% | +31.2% | +23.7% | +28.9% | +34.5% |
| RX 9070 over RX 9070 GRE | +15.4% | +16.7% | +16.9% | +20.8% | +19.9% | +18.8% |
| RX 9070 XT over RX 9070 GRE | +24.1% | +29.9% | +25.0% | +35.8% | +34.6% | +28.9% |

- **The three sources disagree on the GRE's lead over the 9060 XT 16GB:** TechPowerUp +31-35%, Tom's +23-29%, MaxMyBuild +18-24%.
  TechPowerUp publishes its 25 games, settings and test PC (sheet 03); MaxMyBuild publishes none, and its 1080p column does not match the source it names.
- **They agree within 3 points** on the RX 9070 over the GRE at 1440p (+19-21%) and on the XT over the GRE at 1440p within 7 points (+29-36%).

## CPU: build CPU and alternatives (1080p, US prices, 2026-11-19)

| Rank | CPU | Socket | TDP | Score (9850X3D = 100) | Tom's 1080p score | US$ | Perf/$ |
|---|---|---|---|---|---|---|---|
| 1 | Ryzen 5 7500F | AM5 | 65W | 61.0 | not listed | 108.00 | 56.48 |
| 2 | Ryzen 5 8400F | AM5 | 65W | 50.0 | — | 91.95 (OEM / tray) | 54.38 |
| 3 | Ryzen 7 7700 | AM5 | 65W | 68.5 | — | 127.49 (OEM / tray) | 53.73 |
| 4 | Ryzen 5 7600X | AM5 | 105W | 67.3 | 67.3% | 129.24 (OEM / tray) | 52.07 |
| 16 | Ryzen 5 9600X | AM5 | 65W | 72.6 | 72.6% | 172.55 | 42.07 |
| 24 | Ryzen 7 9700X | AM5 | 65W | 73.0 | — | 190.06 (OEM / tray) | 38.41 |
| 39 | Ryzen 7 7800X3D | AM5 | 120W | 85.6 | 85.6% | 245.00 (OEM / tray) | 34.94 |
| 43 | Ryzen 5 7600X3D | AM5 | 65W | 79.3 | 80.6% | 249.00 | 31.85 |
| 50 | Ryzen 5 5600X3D | AM4 | 105W | 65.3 | — | 219.99 | 29.68 |
| 58 | **Ryzen 5 7600** | AM5 | 65W | 63.4 | not listed | 225.99 | 28.05 |
| 70 | Ryzen 7 9800X3D | AM5 | 120W | 97.0 | 97% | 396.00 (OEM / tray) | 24.49 |
| 83 | Ryzen 7 9850X3D | AM5 | 120W | 100.0 | 100% | 454.00 | 22.03 |
| 86 | Ryzen 7 5700X3D | AM4 | 105W | 63.6 | — | 291.51 (OEM / tray) | 21.82 |

- "—" means the row was not looked up in Tom's table; "not listed" means Tom's table has no such CPU.
- Several US prices are OEM / tray listings, and the US Ryzen 5 7600 boxed price (US$225.99) sits above the 9600X (US$172.55); that, not the score, puts the 7600 at rank 58 of 128.
- Tom's street prices on 2026-11-13: 9850X3D US$419, 9800X3D US$400, 7800X3D US$339, 7600X3D US$250, 9600X US$177, 7600X US$159.

## Brazilian cost per score point (own calculation)

R$ = sheet 02 PIX price on 2026-11-19 ÷ MaxMyBuild score. Lower is better.

| Part | R$ (sheet 02) | R$ per point 1080p | R$ per point 1440p | R$ per point 4K |
|---|---|---|---|---|
| Arc B580 | 2,349.99 | 56.76 | 77.81 | 99.16 |
| RX 9060 XT 8GB | 3,399.99 | 61.04 | 94.18 | 125.93 |
| RX 9060 XT 16GB | 3,999.99 | 68.49 | 97.80 | 126.58 |
| **RX 9070 GRE** | 4,799.99 | 69.57 | 94.86 | 112.41 |
| RX 9070 | 5,799.99 | 72.86 | 94.93 | 115.54 |
| **RX 9070 XT** | 6,299.99 | 73.60 | 91.70 | 109.37 |
| **Ryzen 5 7600** | 999.99 | 15.77 | — | — |
| Ryzen 5 7600X | 1,068.99 | 15.88 | — | — |
| Ryzen 5 9600X | 1,111.00 | 15.30 | — | — |
| Ryzen 5 7600X3D | 1,489.99 | 18.79 | — | — |
| Ryzen 7 5700X3D (AM4) | 2,471.00 | 38.85 | — | — |

The Ryzen 5 7500F is not on meupc.net (sheet 02), so it has no R$ row.

## Relevance to the build

- **Weight:** MaxMyBuild is an aggregator. Its GPU scores at 1440p and 4K follow Tom's Hardware closely, its 1080p GPU scores do not, and its Ryzen 5 7600 and 7500F scores have no visible origin.
  TechPowerUp (sheet 03) and the videos stay the primary evidence; this sheet is a cross-check.
- **RX 9070 GRE (1080p and 1440p pick): confirmed at 1440p, a tie at 1080p.**
  At 1440p the GRE costs R$ 94.86 per point vs R$ 97.80 for the 9060 XT 16GB, the same direction as TechPowerUp (R$ 52.17 vs 58.48 per frame, sheet 03).
  At 1080p the 9060 XT 16GB costs 1.6% less per point (R$ 68.49 vs 69.57), because MaxMyBuild gives the GRE only +18.2% there vs +31.2% on TechPowerUp. The disagreement comes from the size of the gap, not from prices.
- **RX 9070 XT (1440p high refresh and 4K): confirmed.** It is the cheapest RDNA 4 card per point at 1440p (R$ 91.70) and 4K (R$ 109.37) in Brazil, and first per dollar at 4K in the US.
  On TechPowerUp the XT and the GRE cost about the same per 1440p frame (R$ 53.12 vs 52.17, sheet 03), so the sources agree that the XT does not lose value as the price goes up.
- **RX 9060 XT 16GB (budget alternative):** last of the RDNA 4 cards per point at 1440p and 4K in Brazil; agrees with keeping it only for a budget below the GRE.
- **Ryzen 5 7600: no contradiction that changes the pick.** In Brazil the 9600X costs 3% less per point (R$ 15.30 vs 15.77), within the noise of a score whose origin for the 7600 is unknown.
  The 9600X still needs a non-ASRock board (video 78), which adds R$ 479 (sheet 02).
- **Per watt:** the RX 9070 leads and the 9060 XT 16GB is second, but the ratio uses rated TDP, not measured power; TechPowerUp measured 244 W gaming on the GRE Pulse vs a 220 W rating here (sheet 03).
