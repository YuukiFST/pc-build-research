# 10 · TechPowerUp: case thermal and noise tests for the budget finalists

- **Sources:** TechPowerUp case reviews, one bench for every case:
  - Montech XR (2024-09-25): https://www.techpowerup.com/review/montech-xr/
  - Montech X5 (2025-07-31): https://www.techpowerup.com/review/montech-x5/
  - Montech Air 903 Base (2024-01-29): https://www.techpowerup.com/review/montech-air-903-base/
  - Montech Air 903 Max (2023-10-20): https://www.techpowerup.com/review/montech-air-903-max/
  - Cooler Master MasterBox 600 (2024-08-12): https://www.techpowerup.com/review/cooler-master-masterbox-600/
  - Lian Li Lancool 207 (2024-10-04): https://www.techpowerup.com/review/lian-li-lancool-207/
  - Secondary: Tom's Hardware reviews of the Montech XR Wood (2025-04-26) and the Lancool 207 Digital (2025-10-16), text only
- **Read on:** 2026-11-19 with `curl`; temperatures and noise were read from the chart images (`tpucdn.com/review/<slug>/images/thermal-performance-*-gaming.png`, `noise-level-load.png`), which print every value.
  The Montech X5 charts (the newest, 2025-07-31) hold every case below on one bench; the Lancool 207 charts give the same values for the cases they share.
- **Affiliate disclosure:** TechPowerUp carries ads and store links; the reviews do not state samples' origin on the pages read.
- **Raw data:** `sources/sheets/20261119_tpu-case-thermals/` (`gaming-stress-test.tsv`, `specs.tsv`)
- **Why a written source:** the Montech XR had no thermal test in this repo; GN only placed it behind the Lancool 207 without numbers (video 92).

## Method

| Item | Value |
|---|---|
| CPU | Intel Core i5-12600K, Thermal Grizzly contact frame (from the 207 review on) |
| Board, memory | ASUS ROG Strix Z790-F Gaming WiFi; Lexar Ares RGB 2x 16GB DDR5-6000 CL34 |
| GPU | PNY RTX 4080 XLR8 Triple Fan or PNY RTX 4070 Dual Fan (the X5 page lists the 4080 only) |
| CPU cooler | Fractal Design Lumen AIO, 240, 280 or 360 mm, mounted where the case allows |
| Fans | The case's own fans, run by the board's automatic curve; no noise normalization |
| Gaming test | Doom Eternal, 1080p, full details, VSync off, 30 minutes |
| Sensors | K-type probes placed "as closely as possible" to the CPU, GPU, M.2 SSD and chipset; a fifth probe reads the room |
| Result | Highest value in the run, **normalized to 20°C room temperature** |
| Noise | REED R8050 meter at 10 cm from the case edge, 45° angle, under load |

## Results (gaming test, °C at a 20°C room; noise under load)

| Case | CPU °C | GPU °C | Noise dBA | Max CPU cooler | Max GPU | mATX | Fans included | MSRP (US$) |
|---|---|---|---|---|---|---|---|---|
| Lian Li Lancool 217 ("Fan CPU Mode") | 45.2 | 71.2 | not read | — | — | — | — | — |
| **Montech X5** | **47.6** | **70.0** | 51.7 | 165 mm | 410 mm | yes | 3x 140 front ARGB, 1x 120 rear ARGB | 75 |
| **Cooler Master MasterBox 600** | 48.1 | 70.1 | 46.3 | 170 mm | 360 mm (410 without front radiator) | yes | 3x 140 front ARGB, 1x 120 rear ARGB | 99.99 |
| Lian Li Lancool 207 | 49.1 | 70.6 | 44.5 | 167 mm | 410 mm | yes | 2x 140 x 30 mm front, 2x 120 bottom | 79.99 |
| **Montech Air 903 Max** | 51.2 | 71.2 | 45.6 | 180 mm | 400 mm | yes | 3x 140 front, 1x 140 rear | 79.99 |
| NZXT H5 Flow RGB (2024) | 51.7 | 71.1 | 46.1 | — | — | — | — | — |
| **Montech Air 903 Base** | 51.7 | 73.1 | 46.5 | 180 mm | 400 mm | yes | 2x 140 front, 1x 140 rear | 65 |
| Montech XR Wood | 52.4 | 74.4 | 51.5 | — | — | — | — | — |
| Fractal Design North XL | 52.5 | 73.9 | 45.9 | — | — | — | — | — |
| Lian Li Lancool 216 RGB | 53.5 | 75.1 | 44.9 | — | — | — | — | — |
| Thermaltake Ceres 300 TG ARGB | 54.1 | 72.8 | 46.1 | — | — | — | — | — |
| Montech Sky Two GX | 54.3 | 74.3 | 45.3 | — | — | — | — | — |
| Montech Sky Two | 54.9 | 74.7 | 44.8 | — | — | — | — | — |
| Fractal Design North | 61.2 | 77.1 | 45.3 | — | — | — | — | — |
| **Montech XR** | **62.2** | **78.5** | 47.2 | 175 mm | 420 mm | yes | 2x 120 reverse (side), 1x 120 rear | 63.90 |
| Antec C8 | 70.1 | 74.4 | 46.7 | — | — | — | — | — |

- "—" means the spec was not looked up; bold rows are the finalists.
- The X5 chart's CPU range runs from 44.6°C (Fractal Meshify 3 Ambience Pro RGB) to 96.0°C (SilverStone SUGO 16); rows not listed here were not recorded.
- The Montech XR is in the bottom third on CPU and GPU temperature; the XR Wood, with a different fan set, runs 9.8°C cooler on the CPU but is 4.3 dBA louder.

## Reviewers' conclusions

- **Montech XR:** "quite the steal" at US$63.90, solid build, two glass panels, USB-C, reverse-blade intake fans; cons: the bottom magnetic dust filter falls off, thumb screws on the HDD cage, a roof AIO blocks the top edge of the board.
- **Lancool 207:** "chart-topping thermals while remaining one of the quietest systems on our test bench"; cons: plastic cable hooks, some parts bend easily, plastic and metal colours differ.
- **Air 903 Base:** Editor's Choice, "three 140 mm fans and that same well constructed, functional body as the 903 Max".
- **Tom's Hardware (secondary, a different method per review):** XR Wood cooled 280 W (CPU only) and 267.8 W (CPU + GPU) at 38.9 dBA, 287 W and 286.4 W at full fan speed, 46.6 dBA maximum (i9-14900K bench; the GPU result is a fan RPM, 1,467-1,678 RPM).
  Lancool 207 Digital: 294.3 W with GPU load at full speed, "our best result", GPU 62.5°C at full speed and 64.2°C at 38.9 dBA (RTX 4070 Ti Super, 295 W), 46 dBA maximum.

## Relevance to the build

- **The Montech XR runs hot.** At a 20°C room it reads 62.2°C CPU and 78.5°C GPU in the gaming test, 13.1°C and 7.9°C above the Lancool 207 and 11.0°C and 7.3°C above the Air 903 Max.
  Case air passes to the parts 1:1 (video 87), so a 40°C room adds about 20°C to these numbers: about 82°C CPU and 98°C GPU probe readings in the XR vs about 71°C and 91°C in the Air 903 Max (inference).
- The bench is not this build: an i5-12600K under an AIO and an RTX 4080/4070, not a Ryzen 5 7600 at 88 W (video 34) under an air tower and an RX 9070 GRE at about 245 W (sheet 03); the ranking transfers, the absolute values do not (inference).
- **Montech X5:** the coolest finalist, but the loudest of all six at 51.7 dBA under its automatic fan curve; a quieter curve would give up part of that lead, and TechPowerUp does not test at equal noise (inference).
- **Air 903 Max:** 2.1°C (CPU) and 0.6°C (GPU) behind the Lancool 207, 1.1 dBA louder, and 3.1°C / 1.1°C behind the MasterBox 600 while 0.7 dBA quieter.
- **Cooler height:** every finalist takes a 165 mm cooler or taller; the X5 is the tightest at 165 mm.
- **GPU length:** 360 mm or more in every finalist; the MasterBox 600 drops to 360 mm only with a front radiator.
- Brazilian prices: sheet 12.
