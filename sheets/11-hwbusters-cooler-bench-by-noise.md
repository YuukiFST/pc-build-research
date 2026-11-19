# 11 · Hardware Busters Cooler Bench at 20-35 dBA, and the Cybenetics cooler database

- **Sources:**
  - "Best Cooler Picks 2026", Cooler Bench table with its noise buttons (20, 25, 30, 35 dBA): https://hwbusters.com/best_picks/best-cpu-cooler-picks-hardware-busters/
  - Cybenetics cooler reports, `https://www.cybenetics.com/evaluations/coolers/<id>/`, the "Report" link of each bench row
  - Hardware Busters site search (`hwbusters.com/?s=`) for "Phantom Spirit", "Peerless Assassin 120" and "Thermalright"
- **Author:** crmaris (Aristeidis Bitziopoulos), who also runs Cybenetics; Cybenetics certification is paid by manufacturers (sheet 06)
- **Read on:** 2026-11-19 through the user's Chrome (`browser-use`): the table was read from the page after clicking each noise button.
  The Cybenetics report titles were read with `fetch()` from inside a Cybenetics page for IDs 1-140; `curl` gets HTTP 403 there (AGENTS.md).
- **Affiliate disclosure:** Amazon affiliate links (tag `hwbusters-20`).
- **Raw data:** `sources/sheets/20261119_hwbusters-coolers/` (`cooler-bench-amd-air-by-noise.tsv`, all 24 coolers at 20/25/30/35 dBA; `cybenetics-cooler-reports.tsv`, the 50 titled reports)
- Method, full-speed results and the tier list: sheet 08 (Ryzen 9 7900X, 25°C chamber, Prime95, performance relative to the FSP MP7 ARGB).

## Air coolers at 25 dBA and 30 dBA (Ryzen 9 7900X, 25°C)

Performance relative to the FSP MP7 ARGB (= 100%); US$ is the Amazon.com price on the page; blank means the cooler cannot reach that noise level at full fan speed.

| Cooler | Perf. 25 dBA % (rank) | CPU °C / MHz 25 dBA | Perf. 30 dBA % (rank) | CPU °C / MHz 30 dBA | Noise 100% dBA | US$ | Height mm |
|---|---|---|---|---|---|---|---|
| CPS PCCooler RZ820 Display | 106.77 (1) | 93.4 / 5181 | 107.06 (1) | 92.9 / 5185 | 40.6 | 119.90 | 169 |
| Noctua NH-D15 G2 LBC | 103.95 (2) | 95.2 / 5169 | 104.39 (2) | 94.2 / 5176 | 36.6 | 159.95 | 168 |
| Cooler Master V8 ACE 3DHP Black (AMD) | 103.23 (3) | 94.8 / 5172 | 103.70 (3) | 94.3 / 5178 | 37.9 | 118.93 | 168 |
| **Thermalright Peerless Assassin 140 Black** | **102.49 (4)** | 95.3 / 5149 | **103.50 (4)** | 94.8 / 5165 | 32.7 | 42.39 | 158 |
| Cooler Master Hyper 612 Apex | 102.40 (5) | 95.1 / 5167 | 101.15 (5) | 95.2 / 5165 | 35.7 | 88.84 | 159 |
| Noctua NH-D15 | 100.86 (6) | 95.3 / 5149 | 100.18 (6) | 95.3 / 5146 | 32.3 | 109.95 | 165 |
| FSP Technology MP7 ARGB | 100.00 (7) | 95.2 / 5136 | 100.00 (7) | 95.2 / 5143 | 39.6 | 50.00 | 153 |
| Enermax ETS-TD60 Digital ARGB | 99.42 (8) | 95.2 / 5143 | 97.90 (12) | 95.3 / 5140 | 35.0 | 43.49 | 159 |
| **ARCTIC Freezer 36 Black** | **99.00 (9)** | 95.3 / 5131 | **98.95 (8)** | 95.2 / 5137 | 30.5 | 30.54 | 159 |
| FSP Technology NP5 ARGB | 98.55 (10) | 95.2 / 5121 | 98.28 (10) | 95.2 / 5125 | 31.1 | 30.00 | 152 |
| be quiet! Dark Rock Pro 6 | 98.13 (11) | 95.1 / 5133 | 97.32 (14) | 95.1 / 5135 | 36.5 | 109.90 | 169 |
| **Cooler Master Hyper 212 3DHP Black** | **97.85 (12)** | 95.1 / 5127 | — | — | 29.5 | 28.33 | 158 |
| be quiet! Pure Rock Pro 3 | 96.45 (13) | 95.3 / 5111 | 97.88 (13) | 95.2 / 5129 | 33.8 | 54.90 | 155 |
| Thermalright Assassin X 120 Refined SE ARGB | 96.34 (14) | 95.1 / 5108 | 96.41 (17) | 95.1 / 5115 | 30.0 | 18.90 | 149 |
| Cooler Master V4 Alpha 3DHP Black | 96.21 (15) | 95.1 / 5110 | 98.29 (9) | 95.1 / 5129 | 29.9 | 27.15 | 161 |
| Scythe MUGEN 6 Black Edition | 95.86 (16) | 95.3 / 5098 | 96.62 (15) | 95.3 / 5111 | 34.6 | 52.00 | 154 |
| ARCTIC Freezer 36-S | 95.60 (17) | 95.2 / 5105 | 97.91 (11) | 95.2 / 5127 | 39.3 | 19.99 | 156 |
| Thermalright Assassin Spirit 120 V2 Plus | 94.97 (18) | 95.2 / 5104 | 96.42 (16) | 95.2 / 5117 | 34.5 | 19.90 | 154 |
| **Cooler Master Hyper 212 3DHP Black ARGB** | **94.24 (19)** | 95.1 / 5089 | — | — | 29.3 | 27.98 | 158 |
| be quiet! Pure Rock 3 | 93.96 (20) | 95.1 / 5084 | 93.94 (20) | 95.1 / 5093 | 29.4 | 37.90 | 154 |
| Noctua NH-D12L chromax.black | 93.63 (21) | 95.3 / 5106 | 94.03 (19) | 95.4 / 5109 | 30.5 | 109.95 | 145 |
| Ocypus Delta A62 EX WH Digital | 87.84 (22) | 95.1 / 5020 | 94.80 (18) | 95.1 / 5097 | 41.5 | 37.00 | 164 |
| CPS PCCooler RZ700D | 87.00 (23) | 95.2 / 5011 | 87.81 (21) | 95.1 / 5032 | 37.4 | 69.99 | 160 |
| Ocypus Iota A62 | 86.64 (24) | 95.1 / 5006 | 87.11 (22) | 95.2 / 5017 | 39.1 | 39.99 | 158 |

- The 20 and 35 dBA columns are in the TSV; 11 coolers have no 35 dBA result and the two Hyper 212 3DHP have no 30 dBA result, because their fans cannot get that loud.
- At 25 dBA every air cooler ends between 93.4 and 95.3°C and 5,006-5,181 MHz, a 3.5% clock spread; at 30 dBA 92.9-95.4°C and 5,017-5,185 MHz.

## Which Thermalright and ARCTIC coolers have a test

| Cooler | Hardware Busters review | Cybenetics report |
|---|---|---|
| Thermalright Phantom Spirit 120 SE | none | none |
| Thermalright Phantom Spirit 120 EVO | none | none |
| Thermalright Peerless Assassin 120 (any version) | none | none |
| Thermalright Peerless Assassin 140 Black | yes ("Is It For Real?") | report 80 |
| Thermalright Assassin X 120 Refined SE ARGB | bench only | report 110 |
| Thermalright Assassin Spirit 120 V2 Plus | bench only | report 109 |
| ARCTIC Freezer 36 Black | bench only | report 89 |
| ARCTIC Freezer 36-S | bench only | report 117 |

The Cybenetics IDs 1-140 hold 50 titled cooler reports; none is a Phantom Spirit or a Peerless Assassin 120.

## Relevance to the build

- **The Phantom Spirit 120 SE still has no Hardware Busters or Cybenetics test** at any noise level, so this bench cannot rank it.
  Its evidence stays the videos: no cooler from US$40 to over US$100 consistently beats it (videos 04, 07), and none of 2025's new coolers beat it on a Ryzen 5 7600X (video 08).
- **Tested coolers near its class:** the Peerless Assassin 140 Black is fourth at 25 and 30 dBA (102.49% and 103.50%), the best price per performance among the top five; the ARCTIC Freezer 36 Black is ninth and eighth (99.00% and 98.95%) at 30.5 dBA maximum.
- **The sources disagree on the Freezer 36 on AMD.** Hardware Busters puts it within 1% of the FSP MP7 at 25 and 30 dBA on a 7900X (this sheet).
  Hardware Canucks says it "struggles" on the 7600X all-core test and sits outside the 3°C group in AMD gaming (video 08); GN says it "fell behind on the 200 W AMD bench" while tying for best on Intel (video 84).
- **The two Hyper 212 3DHP versions differ by 3.6 points** at 25 dBA (97.85% Black, 94.24% Black ARGB) and stay under 30 dBA even at full speed.
- **Fit:** every cooler above is 169 mm or shorter; the Phantom Spirit 120 SE is 154 mm (meupc.net spec, sheet 12); the finalist cases take 165-180 mm (sheet 10).
- **Transfer to this build (inference):** the bench loads a 7900X to 176-205 W in a 25°C chamber; a Ryzen 5 7600 draws 88 W (video 34), so every cooler here keeps it far from the 95°C limit at 25°C, and the ranking among them matters less than noise and price.
  A 40°C room adds about 15°C to the chamber result.
