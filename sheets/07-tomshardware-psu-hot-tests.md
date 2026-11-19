# 07 · Tom's Hardware: PSU reviews with a 45°C hot-box test

- **Source:** Tom's Hardware power supply reviews, which test every unit at 25°C and again in a hot box at about 45°C ambient
  - Montech Titan PLA 750W, 2026-08-26, E. Fylladitakis: https://www.tomshardware.com/pc-components/power-supplies/montech-titan-pla-750w-power-supply-review (sent by the user)
  - Cooler Master MWE Gold 850 V3, 2025-03-08: https://www.tomshardware.com/pc-components/power-supplies/cooler-master-mwe-gold-850-v3-power-supply-review
  - be quiet! System Power 11 550W, 2025-10-18: https://www.tomshardware.com/pc-components/power-supplies/be-quiet-system-power-11-550w-power-supply-review
- **Read on:** 2026-11-19 with `curl`; chart values were read from the chart images and are approximate (about ±1 unit)
- **Raw data:** `sources/sheets/20261119_tomshardware-psu-hot-tests/` (`summary.tsv`, `ripple-by-load.tsv`, `hot-box-charts.tsv`, `brazil-availability.tsv`)
- **Affiliate disclosure:** Tom's Hardware states it "may earn an affiliate commission" from purchases through its links.
- **Search for the sheet 05 units:** 95 PSU reviews on Tom's review listing, plus site searches, have no review of the XPG Kyber 750, Thermalright SG-750S, Cooler Master MWE Gold 750 V3 or Pichau Cluster.
  The two extra reviews here are the closest relatives: the 850 W model of the MWE Gold V3 series, and the 550 W model of the System Power 11 series.

## Why the hot box matters

The user's room reaches 40°C; Tom's hot box at about 45°C is the closest lab condition to that in any source here.
TecLab tests at 24-26°C (videos 93-144) and Cybenetics at 28-32°C (sheet 06).
Tom's reports primary and secondary **heatsink** temperatures, while TecLab reports a "hotspot" (on the Cluster, at the rectification stage, video 97), so the two sets of °C are not directly comparable.

## Summary

| Measurement | Montech Titan PLA 750W | CM MWE Gold 850 V3 | be quiet! System Power 11 550W |
|---|---|---|---|
| OEM, platform | Seasonic (Vertex), full-bridge LLC | Lite-On, half-bridge LLC | HEC, half-bridge, "decade-old" platform |
| Bulk capacitor | 2x Nippon Chemi-Con 330 µF | TK 680 µF | Teapo 330 µF |
| Fan | 135 mm FDB | 120 mm ball bearing | 120 mm sleeve bearing |
| Warranty | 10 years | 10 years (US) | 5 years |
| Price (US) | MSRP US$160; US$130 on sale; US$109 on the page | US$105 | about US$70 (€60) |
| Avg efficiency 25°C, 115V / 230V | 91.1% / 92.6% | 90.5% / 92.8% | 86.7% / 88.2% |
| **Avg efficiency 45°C, 115V / 230V** | 89.8% / 91.3% | 89.1% / 91.4% | 85.0% / 86.5% |
| 12V / 5V / 3.3V regulation | 0.5% / 0.2% / 0.2% | 0.8% / 2.2% / 2.5% | 1.7% / 2.1% / 2.0% |
| **Max ripple 12V / 5V / 3.3V** | **26 / 20 / 20 mV** | 52 / 22 / 22 mV | 48 / 30 / 30 mV |
| OCP 3.3V / 5V / 12V | 158% / 160% / 146% | 140% / 142% / 116% | 135% / 132% / 115% |
| OPP | 146% (hot) | 120% | 116% (hot) |
| Protections | all triggered correctly | all triggered correctly | all triggered correctly |

## Ripple by load (mV)

| Unit | Rail | 20% | 50% | 75% | 100% | CL1 | CL2 |
|---|---|---|---|---|---|---|---|
| Titan PLA 750W | 12V | 12 | 18 | 22 | 26 | 26 | 18 |
| Titan PLA 750W | 5V | 16 | 16 | 18 | 20 | 16 | 20 |
| Titan PLA 750W | 3.3V | 16 | 12 | 16 | 20 | 16 | 18 |
| MWE Gold 850 V3 | 12V | 24 | 30 | 34 | 52 | 50 | 28 |
| MWE Gold 850 V3 | 5V | 14 | 14 | 20 | 22 | 14 | 22 |
| MWE Gold 850 V3 | 3.3V | 12 | 14 | 18 | 22 | 14 | 22 |
| System Power 11 550W | 12V | 16 | 20 | 32 | 48 | 36 | 22 |
| System Power 11 550W | 5V | 18 | 14 | 24 | 30 | 20 | 30 |
| System Power 11 550W | 3.3V | 18 | 16 | 22 | 30 | 20 | 26 |

## Hot box (~45°C): heatsink temperature and noise, read from the charts

| Load | Titan PLA 750W primary / secondary | MWE Gold 850 V3 primary / secondary | System Power 11 550W primary / secondary |
|---|---|---|---|
| ~30-40 W | 57.5 / 61.7°C | 79 / 78°C | 67.3 / 66°C |
| 200 W | — | 73 / 72.5°C (at 180 W) | 72.3 / 70.5°C |
| 300 W | 64.5 / 69.5°C | — | — |
| 400 W | 63.7 / 68.3°C | 79 / 78°C | 79.5 / 77.5°C |
| 500-550 W | 67 / 71.5°C (500 W) | — | 86 / 84°C (550 W, full load) |
| 600 W | 69.5 / 75°C | 86 / 85°C | — |
| 700 W | — | 95 / 94°C | — |
| Full load | 77 / 82.5°C (750 W) | 112.5 / 111°C (850 W) | 86 / 84°C (550 W) |

| Load | Titan PLA 750W noise | MWE Gold 850 V3 noise | System Power 11 550W noise |
|---|---|---|---|
| ~150-170 W | 32.4 dBA | 34 dBA | — |
| 300 W | — | — | 40 dBA |
| 400 W | 37 dBA | 42 dBA | 43.7 dBA |
| 500 W | 44.5 dBA | 49 dBA | 49.7 dBA (550 W) |
| 600 W | 50 dBA | 54.5 dBA | — |
| Full load | 54.3 dBA (750 W) | 57.3 dBA (850 W) | 49.7 dBA (550 W) |

Titan PLA at 25°C, for scale: heatsinks 44 / 47.6°C at 400 W and 48 / 51.8°C at 750 W; noise 31.6 dBA at 225 W (fan off below), 34.5 dBA at 500 W, 46.5 dBA at 750 W.
Titan PLA hot-box losses: about 27 W at 50% load and 72 W at 100%.

## Reviewer conclusions

- **Titan PLA 750W:** Editor's Choice. "Thermal management that holds composure even under elevated ambient temperatures"; "no signs of thermal stress or output instability at any point during sustained high-load operation"; ripple "at or below 26 mV across all three rails" including hot full load. Only con: "Costly at full price"; also only two 6+2 pin PCIe connectors.
- **MWE Gold 850 V3:** "does not handle continuous high-load stress well, it is ideal for typical gaming and mid-range PC builds"; con: "Thermally stressed in harsh environments" and "High fan noise at max load". Internal temperatures "went very high" under prolonged high load but stayed below OTP, and it delivered full power above 45°C. Small heatsinks, components from makers "not commonly found in quality power supplies".
- **System Power 11 550W:** "cannot escape the fundamental constraints of its decade-old platform"; hot-box efficiency drop of about 1.7% "suggests thermal stress"; sleeve-bearing fan "more susceptible to wear under sustained high-temperature operation"; non-modular; 12V-2x6 limited to 300 W.

## Brazil availability (2026-11-19)

| Store | Unit | Status | PIX (R$) |
|---|---|---|---|
| TerabyteShop | Montech Titan PLA 750W White (also 850, 1000, 1200 W) | sold out | — |
| KaBuM! | Montech Titan PLA 1000W White | in stock, 3 left | 1,299.98 |
| Pichau | Montech Titan PLA | not found | — |

## Relevance to the build

- **Montech Titan PLA 750W** is the best-documented 750 W unit for a hot room in any source here: 77-82°C heatsinks at full load in a 45°C box, 26 mV of ripple, OPP at 146% hot. It is sold out in Brazil; the 1000 W model costs R$ 1,299.98, almost three times the Cluster (R$ 445.99, sheet 02).
- **MWE Gold 750 V3:** no review of this model. Its 850 W sibling, from the same OEM (Lite-On, sheet 06), reaches 79°C heatsinks at 400 W and 86°C at 600 W in the hot box, and 112°C at full load.
  The build draws about 300-450 W (inference, analysis "Power supply"), which is a larger share of a 750 W unit, so the 750 V3 likely runs hotter than the 850 V3 at the same watts (inference).
  The 850 V3's 52 mV of 12V ripple at full load is in line with the 750 V3's 65.5 mV on Cybenetics (sheet 06).
- **System Power 11 750W:** no review of this model; the 550 W sibling uses a Teapo bulk capacitor, a sleeve-bearing fan and an old HEC platform that loses about 1.7% efficiency in the hot box. Weak for a 40°C room (inference from the sibling).
- **Pichau Cluster 750W, XPG Kyber 750, Thermalright SG-750S:** not reviewed by Tom's Hardware.
