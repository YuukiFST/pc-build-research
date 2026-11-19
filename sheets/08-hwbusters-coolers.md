# 08 · Hardware Busters: Noctua NH-D15 review and the AMD Cooler Bench

- **Sources:**
  - "Noctua NH-D15 - Still Worthy, 10 Years After Its Release?", 2024-07-05, 10 pages: https://hwbusters.com/cooling/noctua-nh-d15-still-worthy-10-years-after-its-release/ (sent by the user)
  - "Best Cooler Picks 2026" with the Cooler Bench table and the CPU Cooler Tier List, data of 2026-10-27: https://hwbusters.com/best_picks/best-cpu-cooler-picks-hardware-busters/
- **Author:** crmaris (Aristeidis Bitziopoulos), who also runs Cybenetics; the bench is the Cybenetics cooler database (THETA rating), and Cybenetics certification is paid by manufacturers (sheet 06)
- **Read on:** 2026-11-19 through the user's Chrome; `curl` fails the TLS handshake (`schannel: SEC_E_UNSUPPORTED_FUNCTION`). Chart values were read from the chart images, which print their numbers.
- **Affiliate disclosure:** Amazon affiliate links (tag `hwbusters-20`); the site states they do not raise the price.
- **Raw data:** `sources/sheets/20261119_hwbusters-coolers/` (`cooler-bench-amd-air.tsv`, `tier-list.tsv`, `nh-d15-review-amd-7900x.tsv`)

## Method

| Item | Value |
|---|---|
| Ambient | Climate chamber held at 25°C ±0.5°C, 30% ±4% RH |
| AMD system | Ryzen 9 7900X (195-200 W max), ASUS TUF X670E-PLUS (bench) / TUF X570-PLUS (NH-D15 review), DDR5-6000 2x16GB, Seasonic Vertex 1200W |
| Intel system | i9-13900K at PL1/PL2 250 W (NH-D15 review); Core Ultra 9 285K (current bench) |
| Load | Prime95 small FFTs, 20 min per test, 10 min cool-down, at least two runs averaged |
| Noise | Hemi-anechoic chamber, 6 dBA floor; tests at 20/25/30/35 dBA and full fan speed |
| Overall performance | (CPU watts / CPU °C) × CPU MHz, relative to a reference cooler |
| Paste | Arctic MX-4 |

## Noctua NH-D15 (2024-07-05)

| Spec | Value |
|---|---|
| Heatpipes, fans | 6x; 2x NF-A15 PWM, 1500 RPM, SSO2 bearing |
| Max noise (spec) | 24.6 dBA |
| Dimensions, weight | 150 x 165 x 161 mm, 1,320 g |
| Price, warranty | US$110 (chromax.black US$120; NH-D15 G2 US$150), 6 years |
| Measured noise at full speed | 32.3 dBA |
| THETA rating (2026-10-03) | Gold, Air, AMD AM5 |

**AMD Ryzen 9 7900X, relative performance (NH-D15 = 100%):**

| Cooler | 20 dBA | 25 dBA | 30 dBA | Full speed |
|---|---|---|---|---|
| Arctic Liquid Freezer III 420 A-RGB | 115.23 | 116.03 | 119.22 | 120.87 |
| Arctic Liquid Freezer III 360 A-RGB | 112.23 | 109.71 | 116.26 | 116.5 |
| Arctic Liquid Freezer III 280 A-RGB | 103.85 | 105.39 | 107.32 | 107.66 |
| Enermax LIQMAXFLO 360mm | 99.88 | 105.17 | 106.73 | 107.93 |
| **Noctua NH-D15** | **100** | **100** | **100** | **100** |
| Scythe MUGEN 6 Black Edition | 93.92 | 95.05 | 96.47 | 97.5 |
| Noctua NH-D12L chromax.black | 90.23 | 92.84 | 93.88 | 94.08 |

**AMD Ryzen 9 7900X at 30 dBA:**

| Cooler | CPU °C | MHz | W |
|---|---|---|---|
| Arctic Liquid Freezer III 420 A-RGB | 89.68 | 5,238.42 | 205 |
| Arctic Liquid Freezer III 360 A-RGB | 90.89 | 5,223.34 | 203.19 |
| Arctic Liquid Freezer III 280 A-RGB | 92.6 | 5,214.63 | 191.42 |
| Enermax LIQMAXFLO 360mm | 93.09 | 5,204.35 | 191.75 |
| Noctua NH-D15 | 95.28 | 5,145.77 | 185.98 |
| Scythe MUGEN 6 Black Edition | 95.26 | 5,111.07 | 180.58 |
| Noctua NH-D12L chromax.black | 95.37 | 5,108.75 | 176.02 |

CPU temperature at 20 dBA: 92.01 (LF III 420) to 95.74°C (LIQMAXFLO); at full speed: 88.89 (LF III 420) to 95.28°C (NH-D15).
The reviewer: AMD CPUs "operate at high temperatures under high loads", so temperature alone means little; frequency and power show the difference.
Intel i9-13900K at 30 dBA: NH-D15 second among air coolers behind its chromax.black sibling (104.81%); at full speed fourth, behind louder coolers (Corsair A115 39 dBA, Scythe Mugen 6 Black 34.6 dBA, NH-D15 32.3 dBA).
Verdict: still "top performance", can handle over 300 W Intel CPUs; cons: expensive, large, RAM clearance.

## Cooler Bench: 24 air coolers on the Ryzen 9 7900X (data of 2026-10-27)

Performance relative to the FSP MP7 ARGB (= 100%); price is the current Amazon.com price; CPU °C and MHz under Prime95.

| # | Cooler | THETA | Perf. % | Perf./$ % | CPU °C | MHz | Noise 100% dBA | US$ | Height mm |
|---|---|---|---|---|---|---|---|---|---|
| 1 | CPS PCCooler RZ820 Display | Titanium | 105.88 | 44.15 | 92.0 | 5205 | 40.6 | 119.90 | 169 |
| 2 | Cooler Master V8 ACE 3DHP Black (AMD) | Platinum | 103.64 | 43.57 | 92.6 | 5200 | 37.9 | 118.93 | 168 |
| 3 | Noctua NH-D15 G2 LBC | Platinum | 103.16 | 32.25 | 93.0 | 5193 | 36.6 | 159.95 | 168 |
| 4 | FSP Technology MP7 ARGB | Gold | 100.00 | 100.00 | 94.0 | 5177 | 39.6 | 50.00 | 153 |
| 5 | **Thermalright Peerless Assassin 140 Black** | Platinum | 99.48 | 117.34 | 94.5 | 5166 | **32.7** | 42.39 | 158 |
| 6 | Cooler Master Hyper 612 Apex | Gold | 98.68 | 55.54 | 94.8 | 5176 | 35.7 | 88.84 | 159 |
| 7 | Enermax ETS-TD60 Digital ARGB | Silver | 98.09 | 112.77 | 95.0 | 5174 | 35.0 | 43.49 | 159 |
| 8 | Ocypus Delta A62 EX WH Digital | Silver | 97.85 | 132.23 | 95.1 | 5165 | 41.5 | 37.00 | 164 |
| 9 | Noctua NH-D15 | Gold | 97.72 | 44.44 | 95.3 | 5164 | 32.3 | 109.95 | 165 |
| 10 | ARCTIC Freezer 36 Black | Silver | 95.79 | 156.83 | 95.2 | 5145 | 30.5 | 30.54 | 159 |
| 11 | ARCTIC Freezer 36-S | Silver | 95.55 | 239.00 | 95.2 | 5146 | 39.3 | 19.99 | 156 |
| 12 | Scythe MUGEN 6 Black Edition | Silver | 95.25 | 91.59 | 95.3 | 5139 | 34.6 | 52.00 | 154 |
| 13 | be quiet! Pure Rock Pro 3 | Silver | 95.24 | 86.74 | 95.2 | 5140 | 33.8 | 54.90 | 155 |
| 14 | FSP Technology NP5 ARGB | Silver | 95.20 | 158.66 | 95.2 | 5138 | 31.1 | 30.00 | 152 |
| 15 | be quiet! Dark Rock Pro 6 | Silver | 95.05 | 43.24 | 95.1 | 5148 | 36.5 | 109.90 | 169 |
| 16 | Thermalright Assassin Spirit 120 V2 Plus | Silver | 94.87 | 238.37 | 95.2 | 5142 | 34.5 | 19.90 | 154 |
| 17 | Cooler Master V4 Alpha 3DHP Black | Silver | 94.25 | 173.57 | 95.1 | 5129 | 29.9 | 27.15 | 161 |
| 18 | Cooler Master Hyper 212 3DHP Black | Silver | 93.64 | 165.27 | 95.1 | 5127 | 29.5 | 28.33 | 158 |
| 19 | Thermalright Assassin X 120 Refined SE ARGB | Silver | 92.45 | 244.58 | 95.1 | 5115 | 30.0 | 18.90 | 149 |
| 20 | Noctua NH-D12L chromax.black | Bronze | 91.98 | 41.83 | 95.2 | 5124 | 30.5 | 109.95 | 145 |
| 21 | Cooler Master Hyper 212 3DHP Black ARGB | Silver | 91.11 | 162.82 | 95.1 | 5108 | 29.3 | 27.98 | 158 |
| 22 | be quiet! Pure Rock 3 | Bronze | 90.08 | 118.83 | 95.1 | 5093 | 29.4 | 37.90 | 154 |
| 23 | CPS PCCooler RZ700D | — | 87.38 | 62.42 | 95.2 | 5068 | 37.4 | 69.99 | 160 |
| 24 | Ocypus Iota A62 | — | 86.16 | 107.73 | 95.1 | 5049 | 39.1 | 39.99 | 158 |

**CPU Cooler Tier List 2026 (added 2026-06-25):**

| Tier | Coolers |
|---|---|
| S, class-leading | ARCTIC Liquid Freezer III Pro 360; Ocypus Sigma L36 BK ARGB 360mm; PCCooler RZ820 Display; **Thermalright Peerless Assassin 140 Black**; DeepCool Infinity Series LT720 360mm |
| A, excellent | CM MasterLiquid 360 Atmos; ARCTIC LF III 420 A-RGB; **DeepCool AK400**; CM Hyper 612 APEX; Noctua NH-D15 G2; ARCTIC LF III 360 A-RGB; ARCTIC LF III 280 A-RGB; CM MasterAir MA824 Stealth; FSP MP7 ARGB; EK-Nucleus AIO CR360 Lux D-RGB |
| B, very good / best value | Noctua NH-D15; **ARCTIC Freezer 36 (Black)**; Corsair A115; Scythe MUGEN 6 Black Edition; ARCTIC Freezer 36-S; Noctua NH-D12L chromax.black; DeepCool Assassin IV; be quiet! Dark Rock Elite; Corsair iCUE H170i Elite LCD XT |

## Relevance to the build

- **No Thermalright Phantom Spirit 120 SE** in the bench, the tier list or the review; asked about the Phantom Spirit 120 EVO in 2024, the author answered "I haven't tested it yet".
- On a 7900X drawing 176-205 W, all 24 air coolers end within 92.0-95.3°C and 5,049-5,205 MHz, a 3% clock spread: AM5 boosts until it reaches its temperature limit, so the cooler changes clocks a little, not temperature.
  The Ryzen 5 7600 draws 88 W (video 34), under half of that, so any mid-range tower here keeps it out of that limit at 25°C (inference); a 40°C room adds about 15-18°C (inference, analysis "Cooler").
- Same-maker alternatives with data: Thermalright Peerless Assassin 140 Black (S tier, 99.48%, 32.7 dBA, US$42.39) and ARCTIC Freezer 36 (B tier, 95.79%, 30.5 dBA, US$30.54). Their Brazilian prices were not checked.
- AIOs only pull ahead clearly at 7900X power (Liquid Freezer III 360: +10-17% over the NH-D15); GN's video 28 agrees on the LF III and this build does not need one (analysis "Cooler").
