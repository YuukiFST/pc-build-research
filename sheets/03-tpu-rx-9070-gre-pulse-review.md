# 03 · TechPowerUp: Sapphire Radeon RX 9070 GRE Pulse review

- **Source:** TechPowerUp written review by W1zzard, https://www.techpowerup.com/review/sapphire-radeon-rx-9070-gre-pulse/
- **Published:** 2026-06-01 (page metadata 2026-06-02); the first review on TechPowerUp's 2026 GPU test suite
- **Read on:** 2026-11-19, with `curl` (pages 4, 30-41); chart values were read from the chart images
- **Raw data:** `sources/sheets/20260602_tpu-rx-9070-gre-pulse/` (`average-fps-25-games.tsv`, `temperatures-noise.tsv`, `clocks.tsv`)
- **Why a written source:** the user found no video that speaks RX 9070 GRE benchmark numbers (video 71 shows them on screen only), and pointed to TechPowerUp.

## Test setup

| Item | Value |
|---|---|
| CPU | Ryzen 7 9800X3D |
| Board | MSI X870E Carbon Wi-Fi, BIOS 7E49v1A95, Resizable BAR on |
| Memory | Thermaltake Toughram XG 2x 16GB DDR5-6200 28-36-36-76, UCLK 1:1 |
| OS | Windows 11 Pro 25H2, VBS on |
| Drivers | RX 9070 GRE 26.5.2 press driver; AMD 26.5.2 WHQL; NVIDIA 596.49 WHQL; Intel 101.8801 WHQL; comparison cards retested in May 2026 |
| Games | 25 titles (Alan Wake 2, AC Shadows, Baldur's Gate 3, Battlefield 6, Black Myth Wukong, Borderlands 4, Clair Obscur, CS2, Cyberpunk 2077, Crimson Desert, Death Stranding 2, F1 25, Forza Horizon 6, Ghost of Tsushima, God of War Ragnarök, Hogwarts Legacy, Kingdom Come 2, Monster Hunter Wilds, Resident Evil Requiem, Spider-Man 2, Stalker 2, Starfield, Star Wars Outlaws, The Last of Us Part 2, The Witcher 3) |
| Settings | Highest preset, native resolution (no upscaling), RT off; custom in-game scenes; cards heated before measuring |
| Comparison cards | Reference designs, or the closest card at reference clocks and power limit |
| Power | Card-only, measured at the PCIe slot and connectors, 40 samples per second; gaming = Cyberpunk 2077, Stalker 2 and Spider-Man 2 at 4K ultra, RT off |
| Noise | Open bench, passively cooled system; Unreal Engine 4 load at 60 FPS |

- Ambient temperature is not stated on the pages read.

## Average FPS, 25 games (selected cards; all 35 in the TSV)

| Card | 1080p | 1440p |
|---|---|---|
| RTX 5070 Ti 16GB | 162.5 | 124.8 |
| **RX 9070 XT 16GB** | **156.5** | **118.6** |
| **RX 9070 16GB** | **146.4** | **109.3** |
| RTX 5070 12GB | 136.4 | 101.3 |
| RX 7900 GRE 16GB | 126.7 | 94.0 |
| **Sapphire RX 9070 GRE Pulse 12GB** | **125.2** | **92.0** |
| RX 7800 XT 16GB | 115.6 | 85.6 |
| RTX 5060 Ti 16GB | 100.0 | 72.6 |
| **RX 9060 XT 16GB** | **95.4** | **68.4** |
| RX 9060 XT 8GB | 89.4 | 63.6 |
| **Arc B580 12GB** | **72.2** | **53.6** |

**Gaps computed from the table:**

| Pair | 1080p | 1440p |
|---|---|---|
| RX 9070 GRE over RX 9060 XT 16GB | +31.2% | +34.5% |
| RX 9070 over RX 9070 GRE | +16.9% | +18.8% |
| RX 9070 XT over RX 9070 GRE | +25.0% | +28.9% |
| RX 9070 XT over RX 9070 | +6.9% | +8.5% |
| RX 9060 XT 16GB over Arc B580 | +32.1% | +27.6% |

## Temperatures, noise and power (gaming load)

| Card | Idle GPU | Idle noise | GPU | Hotspot | Memory | Noise | Fan | Card power |
|---|---|---|---|---|---|---|---|---|
| Acer RX 9070 GRE Nitro | 34°C | fan stop | 56°C | 83°C | 84°C | 35.9 dBA | 1,742 RPM | 245 W |
| ASRock RX 9070 GRE Steel Legend | 35°C | fan stop | 54°C | 79°C | 68°C | 31.4 dBA | 1,464 RPM | 255 W |
| **Sapphire RX 9070 GRE Pulse** | 36°C | fan stop | **58°C** | **75°C** | **72°C** | **27.1 dBA** | 1,306 RPM | **244 W** |

- Pulse thermal run: GPU from 46°C to a 58°C peak; fan peaked at 36% (1,536 RPM), then settled at 29% (1,306 RPM); clock 2,939 MHz at start, 2,806 MHz at steady state; 0.997 V to 0.935 V.
- Power: gaming "around 250 W", idle 8 W, multi-monitor 19 W; two 8-pin connectors.
- Clocks: 2,991 MHz average over 25 games (2,791-3,235 MHz), memory 2,238 MHz; full table in `clocks.tsv`.

## Reviewer's conclusions

- Pros: good 1080p and 1440p performance, RT improved over RDNA 3, FSR 4, "excellent overclocking potential" (about +10% real performance), extremely quiet, 12GB "the right size for this segment", low idle and multi-monitor power, idle fan stop, HDMI 2.1b / DP 2.1a, PCIe 5.0.
- Cons: priced too close to alternatives; DLSS still ahead in upscaling, frame generation and game support; no raster gain over the RX 7900 GRE; some fan overshoot while warming up.
- 1440p is the optimal resolution; also good for high-refresh 1080p; native 4K "a stretch".
- Against other cards: 8% behind the RTX 5070, about 10% ahead of the RTX 3080 and RX 6900 XT, 28% ahead of the RTX 5060 Ti 8GB and 16GB; RT 6% ahead of the RX 7900 GRE.
- **VRAM: "At 1080p and 1440p, you won't run into VRAM limitations in any current game"** with 12GB.
- Prices (US, June 2026): RX 9070 GRE MSRP US$550, "starts at $550"; RTX 5070 US$630 at Newegg (US$560 in Europe); RX 9070 about US$600 in the US ("$50 more for 20% higher performance and 16 GB VRAM"); RTX 5060 Ti 8GB US$380 (US$310 in Europe). The GRE "should be much closer to $500".

## Relevance to the build

- **First spoken-number benchmark of the RX 9070 GRE in this repo.** It closes the "GRE rests on tier lists" open item (video 15).
- **Brazilian price per frame at 1440p** (sheet 02 PIX prices / 1440p FPS above): RX 9060 XT 16GB R$ 58.48, **RX 9070 GRE R$ 52.17**, RX 9070 R$ 53.06, RX 9070 XT R$ 53.12, Arc B580 R$ 43.84.
  At 1080p: 9060 XT 16GB R$ 41.93, GRE R$ 38.34.
  The GRE costs less per frame than the 9060 XT 16GB at both resolutions, so the 9060 XT 16GB is only for a budget that cannot reach R$ 4,800.
- **RX 9070 XT over RX 9070:** +8.5% at 1440p for 8.6% more money in Brazil, the same price per frame; video 82's 15% rule still picks the XT.
- **B580:** the cheapest per frame, but 53.6 FPS at 1440p and 72.2 FPS at 1080p over 2026 games at max settings agree with the user's call that it is too weak (videos 15, 57).
- **Heat:** the Pulse runs 58°C GPU, 75°C hotspot and 72°C memory at an unstated lab ambient, at 244 W.
  The build's Brazilian GRE is the **Gigabyte Gaming OC**, which TechPowerUp did not test; its temperatures stay an open item.
- **Disagreement:** the TechPowerUp test PC uses DDR5-6200 CL28 on a 9800X3D; the build's Ryzen 5 7600 with DDR5-5200 CL40 will trail these FPS where the CPU limits (videos 145-147).
