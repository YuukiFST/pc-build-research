# 06 · Cybenetics: 750 W power supply reports

- **Source:** Cybenetics PSU Performance Database, https://www.cybenetics.com/index.php?option=psu-performance-database, and the per-unit reports under `https://www.cybenetics.com/evaluations/psus/<id>/`
- **Read on:** 2026-11-19, through the user's Chrome (`curl` gets HTTP 403); the user sent the database link
- **Author:** Cybenetics Ltd (Cyprus), an independent PSU certification lab; certification is paid by the manufacturers, and the reports state which measurements are accredited
- **Raw data:** `sources/sheets/20261119_cybenetics-750w-psus/` (`database-115v.tsv`, `reports.tsv`)
- **Why:** sheet 05 found four cheaper 750 W units with no bench test in this repo

## Legend

- Database columns are at 115V (the database default); reports have a 115V/230V toggle, and both are recorded.
- **Total score** and **relative performance** are Cybenetics' overall ranking (reference: Corsair AX1600i = 100%); the rank is among 1,216 units at 115V.
- Tests run at 28-32°C ambient; OPP is also tested "hot" (37.7-43.5°C on these units).
- Hold-up time and OPP appear once per report page, without a voltage label; they are listed under 115V.
- Cybenetics measures no component temperatures besides the OTP trip point, so it does not replace TecLab's hotspot numbers (videos 93-144).

## Which units it covers

| Store unit (sheet 05) | Cybenetics entry | Match |
|---|---|---|
| Pichau Cluster 750W (current pick) | Pichau Gaming Cluster 750W, report 2500 (2024-07-08) | yes |
| Cooler Master MWE Gold 750 V3 (MPE-7506-ACAG-BBR) | Cooler Master GXII 750W (ATX v3.1) (MWE Gold 750 V3), report 2512 (2024-07-22) | yes by name; Cybenetics lists the V3 under its GXII twin |
| XPG Kyber 750W ATX 3.1 (KYBER750G-BKCTW) | XPG KYBER 750, report 2221 (2023-08-17); XPG KYBER II 750W, report 2993 (2025-10-07) | **unclear**: the store page says "KYBER SuperFrame", ATX 3.1, 12V-2x6, and never "II"; the first Kyber is the likelier match (inference) |
| Thermalright SG-750S | none; Thermalright's only entry is the TR-TGFX550 (SFX 550 W) | no data |
| be quiet! System Power 11 U 750W | none; only System Power U9 400-700 W from 2018 | no data |

## Database (115V)

| Rank | Model | Efficiency rating | Noise rating | Total score | Relative | Avg efficiency | Avg eff. 20-80 W | Eff. 2% | Avg noise dB(A) | Report date |
|---|---|---|---|---|---|---|---|---|---|---|
| 477 | XPG KYBER II 750W | Gold | A- | 83.4331 | 87.91% | 88.86% | 82.68% | 75.50% | 29.32 | 2025-10-07 |
| 603 | Cooler Master MWE Gold 750 V4 | Gold | A- | 81.9369 | 86.33% | 88.80% | 78.11% | 64.83% | 25.96 | 2026-10-07 |
| 815 | **Pichau Gaming Cluster 750W** | Gold | A- | 78.9153 | 83.15% | 88.37% | 82.08% | 66.75% | 27.51 | 2024-07-08 |
| 865 | Cooler Master GXII 750W (MWE Gold 750 V3) | **Platinum** | **A** | 78.0162 | 82.20% | 89.25% | 87.55% | 80.82% | **24.27** | 2024-07-22 |
| 922 | XPG KYBER 750 | Gold | A- | 76.3830 | 80.48% | 88.92% | 81.74% | 65.56% | 29.50 | 2023-08-17 |

The MWE Gold 750 V4 is on the list for reference; the store sells the V3.

## Reports

| Measurement | Cluster 750W | MWE Gold 750 V3 | Kyber 750 | Kyber II 750W |
|---|---|---|---|---|
| OEM | Kinpower | Lite-on | CWT | CWT (HPQ) |
| PCB | not listed | not listed | single-sided | double-sided |
| Bulk capacitor | not listed | not listed | **Teapo 400V 560uF, 2000h @ 85°C** | Toshin Kogyo 400V 470uF, 2000h @ 105°C |
| Cables | fully modular | fully modular | fixed | semi-modular |
| Fan | 120 mm rifle bearing, no semi-passive | 120 mm FDB, semi-passive | 120 mm FDB | 135 mm FDB |
| Avg efficiency 115V / 230V | 88.367% / 90.422% | 89.246% / 91.616% | 88.915% / 91.051% | 88.860% / 90.664% |
| Avg noise 115V / 230V (dBA) | 27.51 / 27.20 | 24.27 / 24.18 | 29.50 / 29.00 | 29.32 / 30.14 |
| Avg PF 115V / 230V | 0.987 / 0.963 | 0.989 / 0.976 | 0.977 / 0.932 | 0.994 / 0.981 |
| Efficiency at 2% load 115V / 230V | 66.754% / 65.367% | 80.816% / 77.328% | 65.565% / 64.598% | 75.495% / 75.460% |
| Standby power 115V / 230V (W) | 0.0422 / 0.0851 | 0.0921 / 0.1331 | 0.0449 / 0.0999 | 0.0258 / 0.0759 |
| **12V ripple, full load, 115V / 230V (mV)** | **29.52 / 30.20** | **65.50 / 58.91** | 40.73 / 40.50 | 30.64 / 30.42 |
| 5V ripple 115V / 230V (mV) | 25.11 / 24.33 | 18.81 / 18.04 | 22.01 / 22.29 | 12.73 / 14.90 |
| 3.3V ripple 115V / 230V (mV) | 25.18 / 24.83 | 17.44 / 17.04 | 21.39 / 23.25 | 14.85 / 18.27 |
| 5VSB ripple 115V / 230V (mV) | 47.94 / 46.09 | 15.46 / 14.78 | 39.18 / 37.81 | 14.30 / 15.47 |
| 12V load regulation 115V / 230V | 0.80% / 0.81% | 0.55% / 0.57% | 0.49% / 0.49% | 1.42% / 1.42% |
| 5V / 3.3V / 5VSB load regulation, 115V | 0.72% / 1.34% / 4.31% | 1.84% / 3.64% / 4.15% | 0.56% / 0.64% / 3.57% | 0.48% / 0.73% / 3.66% |
| Inrush current 115V (A) | 140.300 | 13.950 | 33.610 | 34.380 |
| Hold-up time / AC loss to PWR_OK (ms) | 21.7 / 18.9 | 22.7 / 19.0 | 15.3 / 13.7 | 18.8 / 14.7 |
| OPP, normal temperature | 963.15 W (128.42%) @ 28.1°C | 1,074.66 W (143.29%) @ 21.8°C | 137.36% @ 29.98°C | 1,030.9 W (137.45%) @ 27.7°C |
| **OPP, hot** | **924.66 W (123.29%) @ 41.9°C** | not tested | 129.09% @ 37.65°C | 889.91 W (118.65%) @ 43.5°C |
| OTP trip | 139°C @ heat sink | 126°C @ heat sink | not read | 106°C @ heat sink |

## Relevance to the build

- **Pichau Cluster 750W:** the lowest 12V ripple of the four (29.52 mV), a clean OPP at 41.9°C with 23% headroom, and a long hold-up; it agrees with TecLab's 21-22 mV and 923 W OPP (video 97). Weak points: 140 A inrush and a rifle-bearing fan with no semi-passive mode.
- **MWE Gold 750 V3:** quietest (24.27 dBA), most efficient and best at light load (Platinum at 115V), with a 5-year warranty and R$ 76 less (sheet 05).
  Its 12V ripple of 65.50 mV at 115V is more than twice the Cluster's and above TecLab's 60 mV pass line (videos 97, 117), and its OPP was not tested hot.
  Applying TecLab's threshold to a Cybenetics number is inference, since the two labs measure differently.
- **XPG Kyber 750:** Cybenetics lists the same 85°C Teapo bulk capacitor TecLab criticised (videos 93, 99), a single-sided PCB, and hold-up below the ATX 16 ms PWR_OK minimum (13.7 ms; the ATX figure is general knowledge). Avoid it for a 40°C room.
  The **Kyber II** fixes those parts (105°C capacitor, double-sided PCB) and ranks best of the group (83.43), but its PWR_OK hold-up is also short (14.7 ms), and the store unit is likely not a Kyber II.
- **Thermalright SG-750S, be quiet! System Power 11:** no Cybenetics data.
