# 14 · TechPowerUp: CPU gaming performance, temperature and power

- **Source:** TechPowerUp Ryzen 7 7700X3D review, https://www.techpowerup.com/review/amd-ryzen-7-7700x3d/ (pages 3, 16, 17, 19, 20, 22)
- **Published:** 2026-07-16. **Read on:** 2026-11-23 with `curl`; values read from the chart images
- **Raw data:** `sources/sheets/20260716_tpu-ryzen-7-7700x3d/cpu-gaming.tsv`
- **Setup:** RTX 5090, highest settings, 2x16GB DDR5-6000 CL28 on AM5, Asus X870E Crosshair Hero, Windows 11 25H2 with VBS. The AM4 test system was not captured. The setup lists a Noctua NH-D15 and an Arctic Liquid Freezer III 420; which one the temperature chart uses, and the ambient, were not captured.
- The Ryzen 5 7600 is not in the charts; the 7600X stands in for it (they tie at 1080p, video 34).

## Results

| CPU | 1080p FPS | 1440p FPS | 1080p 1% low | CS2 1080p | CS2 1% low | Gaming °C | Gaming W |
|---|---|---|---|---|---|---|---|
| Ryzen 7 9850X3D | 216.9 | 182.8 | 163.0 | 689.0 | 437.2 | 68.9 | 103 |
| Ryzen 7 9800X3D | 214.5 | 181.3 | 161.4 | 681.3 | 435.2 | 60.3 | 80 |
| Ryzen 9 9950X3D | 207.1 | 176.3 | 156.1 | 687.2 | 430.2 | 68.3 | 127 |
| Ryzen 7 7800X3D | 198.8 | 171.6 | 150.5 | 657.6 | 415.8 | 67.2 | 58 |
| Ryzen 7 7700X3D | 192.6 | 168.6 | 147.6 | 634.1 | 415.2 | 54.9 | 51 |
| Ryzen 9 9950X | 189.6 | 166.5 | 141.1 | 650.3 | 397.3 | 72.0 | 134 |
| Ryzen 7 9700X | 188.0 | 164.7 | 139.6 | 665.5 | 402.4 | 53.9 | 77 |
| Core Ultra 7 270K Plus | 185.6 | 165.5 | 141.5 | 594.6 | 346.5 | 56.9 | 115 |
| Core i9-14900K | 185.3 | 164.3 | 138.8 | 597.1 | 364.8 | 70.1 | 168 |
| Core Ultra 9 285K | 184.6 | 164.2 | 141.6 | 599.6 | 360.4 | 59.8 | 112 |
| Ryzen 5 9600X | 182.8 | 160.5 | 132.2 | 657.8 | 386.1 | 59.4 | 75 |
| Core i7-14700K | 181.6 | 162.0 | 135.4 | 580.5 | 347.0 | 78.6 | 180 |
| Ryzen 7 5800X3D | 180.9 | 161.4 | 135.2 | 606.0 | 384.9 | 65.3 | 63 |
| Core Ultra 5 250K Plus | 180.8 | 162.4 | 138.0 | 580.2 | 341.3 | 50.2 | 83 |
| Ryzen 7 7700X | 179.5 | 160.1 | 134.6 | 620.8 | 369.4 | 63.3 | 92 |
| Ryzen 9 7950X | 179.3 | 161.3 | 134.6 | 577.6 | 347.4 | 65.8 | 131 |
| Ryzen 7 7700 | 179.1 | 159.3 | 135.1 | 628.1 | 380.8 | 58.0 | 78 |
| Core Ultra 7 265K | 179.0 | 161.3 | 136.1 | 562.9 | 324.3 | 55.4 | 95 |
| Ryzen 5 7600X | 176.4 | 157.4 | 129.7 | 624.7 | 367.6 | 69.8 | 89 |
| Core Ultra 5 245K | 169.7 | 154.5 | 127.8 | 500.5 | 278.7 | 46.3 | 70 |

**Gaps over the Ryzen 5 7600X (computed):**

| CPU | 1080p | 1080p 1% low | 1440p | CS2 | CS2 1% low |
|---|---|---|---|---|---|
| 5800X3D | +2.6% | +4.2% | +2.5% | -3.0% | +4.7% |
| 7800X3D | +12.7% | +16.0% | +9.0% | +5.3% | +13.1% |
| 9800X3D | +21.6% | +24.4% | +15.2% | +9.1% | +18.4% |

## Cross-check: NoobFeed, Ryzen 7 9800X3D vs Ryzen 5 7600X by GPU

https://www.noobfeed.com/hardware/amd-ryzen7-9800x3d-vs-ryzen5-7600x-cpu-gpu-analysis (four games).
A TechSpot article with the same title and test answered HTTP 403, so the original was not read, and NoobFeed contradicts itself on the RX 9070 in one game: low weight.

| 9800X3D lead, 4-game average | RTX 5090 | RTX 5080 | RX 9070 | RX 9060 XT 16GB |
|---|---|---|---|---|
| 1080p medium | +37% | +20% | +8% | +5% |
| 1440p medium | +29% | +10% | +7% | not stated |
| 1080p ultra | +26% | +10% | +8% | not stated |
| 1440p ultra | +11% | +9% | +3% | not stated |

## Relevance to the build

- With an RTX 5090 the CPU gaps are a ceiling. They shrink to 3-8% with an RX 9070, matching video 79 (5800X3D 9% behind the 9800X3D at 1080p on an RX 9070).
- A 5800X3D matches a 7600X, so both suffice for GPU-bound play.
- CS2 at highest settings separates CPUs less than competitive settings do: the 9800X3D leads a 7700X by 24% there (video 66).
- The 9800X3D reads 60.3°C against 67.2°C for the 7800X3D while drawing 22 W more; video 30 warns that Zen 5 sensor placement makes the two not directly comparable.
