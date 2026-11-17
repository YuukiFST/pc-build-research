# 125 · Galax GL500S 500W (TecLab live test)

- **Channel:** TecLab (Ronaldo Buassali, Jackson on the bench)
- **Title:** REVIEW DA GALAX GL500S ... CUSTO X BENEFÍCIO QUE NÃO DECEPCIONA!
- **URL:** https://www.youtube.com/watch?v=X0OKqc41Ppc
- **Date:** 2024-03-08
- **Duration:** 1:27:48
- **Format:** live stream
- **Test starts at:** 00:25:59 (found in transcript: "Tá em 500 W, 18:48", the clock time of the load start); 100% readings at 00:37:22, 110% at 00:42:32, overload at 00:52:12
- **Transcript:** `sources/transcripts/20240308_review-da-galax-gl500s-custo-x-beneficio-que-nao-d_X0OKqc41Ppc/`
- **Caption note:** auto-generated Portuguese, unusually clean for this channel. Some on-screen readings (exact rail voltages) were not spoken.
- **Conflict of interest:** Ronaldo works for Galax, and TecLab (Ronaldo, Jackson, Burti) co-designed the Galax PSU line with Galax's engineer Donald; Jackson also works at Galax. Read the verdict with that in mind.

## Unit under test

| Spec | Value | Source / note |
|---|---|---|
| Model | Galax GL500S | 00:20:05 |
| Wattage | 500 W | |
| Rating | Cybenetics Bronze (Galax does not buy 80 Plus) | 00:15:52, 00:22:46 |
| Line | GL500S and GL650S (non-ATX 3.0); GLX 850/1000/1200 (ATX 3.0, Omega line) | 00:20:05 |
| Positioning | cheapest Galax PSU, designed by TecLab for the lowest possible cost | 00:10:10 |
| OEM | HKC (also builds for Thermaltake); described as the same platform as a GameMax unit | 00:05:44, 00:19:40 |
| ATX 3.x / 12VHPWR | no | 00:20:15 |
| Modularity | non-modular, flat cables | 00:22:01, 00:50:53 |
| Topology | active PFC, double forward (LLC is reserved for the 850-1200 W models), DC-DC for 5 V and 3.3 V | 01:07:21, 01:08:02 |
| Primary capacitor | Teapo, 105°C | 01:07:03 |
| Secondary capacitors | all Teapo, many of them; two solid capacitors on the 3.3 V output | 01:07:32, 01:12:22 |
| Fan | Galax-specified fan with a "hydraulic" (fluid) bearing from Shenzhen Beyond Technologies; not opened to confirm | 01:05:42 |
| PCB | single layer with jumper wires | 01:07:32 |
| Protections | MOV, fuse, NTC thermistor; OPP trip at 648-650 W (30%) | 01:06:21, 00:54:30 |
| Cables (all 18 AWG) | PCIe 1 cable, split, 65 cm + 15 cm; 24-pin 65 cm; CPU 4+4 75 cm; Molex 1 cable x 3 (55 cm + 15 cm); SATA 1 cable x 4 (55 cm + 15 cm) | 01:03:10 |
| Power cord | Brazilian-standard cord included, plus cable ties and screws | 00:21:23 |
| Serial number | yes, sealed unit with serial | 00:20:41 |
| Warranty | 3 years in Brazil (GL650S also 3 years; larger models 5 years) | 01:01:13 |
| Price in R$ | not set yet; expected near the Pichau Nidus, "maybe R$10 more"; exclusive to Pichau, which bought the whole first production; arrival expected around 10-12 April 2024 | 00:51:00, 00:37:03 |
| Sample origin | one of 10 units pulled from the production lot sold to Pichau, shipped by courier and opened by Brazilian customs | 00:18:33 |

## Test setup

| Item | Value |
|---|---|
| Ambient | 25.3°C (TecLab holds 25 ± 1°C) |
| Input | 115 V |
| Profile | 100% (500 W) for about 11 minutes, 110% (550 W), then stepped overload until shutdown |
| Hotspot | thermal camera (hottest point), plus cable temperatures |
| Method note | TecLab measures stability at 100% and 110% only, not cross-load regulation |
| Cut-offs (TecLab) | 12 V ripple 60 mV (good below 30 mV; ATX 120 mV); minor rails 35 mV (ATX 50 mV) |

## Results

### 100% load (500 W, 115 V, 25.3°C)

| Reading | Value |
|---|---|
| 12 V / 5 V / 3.3 V | "perfect", 12 V slightly above 12 V; exact values not spoken |
| Efficiency | 84.5% early, 83.9% at 11 minutes (needs 82%; "closer to Silver") |
| Power factor | 99.9% (99.99% early) |
| 12 V ripple | 17.4 mV early, 18.9 mV at 11 minutes |
| 5 V ripple | 16.8 mV |
| 3.3 V ripple | below 17.5 mV ("the same", less than half the 35 mV cut-off) |
| 5VSB ripple | 21 mV |
| Cable temperature | 37-39°C |
| Hotspot | 89-90°C |

### 110% load (550 W, 115 V)

| Reading | Value |
|---|---|
| Rail voltages | practically unchanged, slight upward compensation |
| Efficiency | 83% (1.1 points above the 82% line) |
| 12 V ripple | below 20 mV |
| 5 V ripple | practically unchanged |
| 3.3 V ripple | 18-19 mV |
| 5VSB ripple | rose by 1-2 mV |
| Cable temperature | 37-38°C, hottest spot 40-41°C |
| Hotspot | 94 / 96 / 97°C (97°C final) |

### Overload ramp (115 V)

| Load | % over rating | Reading |
|---|---|---|
| 576 W | 15% | stable |
| 621 W | 24% | efficiency 82.3%, 12 V ripple 21.2 mV |
| 636 W | 27.2% | stable |
| 640 W | 28% | 12 V ripple 21.9 mV |
| 643-645 W | 29% | stable |
| 648-650 W | 30% | shut down (OPP) |
| After the trip | | did not restart at first; restarted with 600 W load, 12 V ripple 12-13 mV then 20 mV (unit cooled) |
| Failure | none |

No 90 V, hold-up, transient or crossload test was run; the power-excursion rig is used only for ATX 3.0 units.

## Teardown and build quality

- Input: two Y capacitors on the connector, fuse, MOV, two X capacitors, two EMI coils and two more Y capacitors: complete EMI filter.
- Bridge rectifier on a heatsink with thermal paste; unshielded PFC coil; NTC thermistor next to the bulk capacitor.
- Teapo 105°C primary; DC-DC secondary with a lot of Teapo capacitance ("why the ripple is so low").
- Thermal pad under the DC-DC switches, insulation barrier and rubber insulator, many SMD monitoring parts on the back, good soldering.
- Criticisms: single-layer PCB with jumpers (no performance effect, but dual-layer would be better) and poor paint inside the case. The same two points were raised on the GL650S.

## Other topics covered

- 00:02:50 Duex: after TecLab pressure over GPUs that had been used before sale, Duex extended the warranty from 1 to 2 years for all buyers of those cards.
- 00:07:11 Old GPU chips are still manufactured (GT 710, GTX 1050 Ti made in 2022); the GT 210 was Brazil's best-selling GPU the year before.
- 00:11:42 White label vs OEM; Corsair, Cooler Master, Thermaltake and XPG are not manufacturers; CWT builds for XPG, Corsair and the Pichau Nidus.
- 00:17:43 The TecLab seal requires not changing internals; Gamdias, Rise Mode, Duex and possibly GameMax want it. Recent component swaps were found at MSI (MAG), XPG (Kyber, Pylon).
- 00:23:00 For new PSUs of 850 W and above, buy ATX 3.0 with the 12VHPWR/12V-2x6 connector; older-standard units should cost less. RTX cards up to the 4070 use normal connectors; Super models and up use the new one.
- 00:32:41 Seasonic does not build for Corsair (Corsair uses HEC, Great Wall, CWT, Flextronics); Seasonic and Super Flower are small factories; Teapo lead times are long; ChengX supplies Rubycon, Panasonic and Toshin and is strong on secondary-side parts.
- 00:28:24 A 650-700 W Corsair CV with a single split PCIe cable was criticized in an earlier live.
- 01:13:20 Chat: BRX PSUs failed TecLab tests; last year's Duex units (DX 500/600) do not pass; R$100 PSUs lack protections and waste energy and are out of scope.
- 01:22:10 Galax PSUs are sealed; opening voids the warranty; clean with compressed air while blocking the fan.

## Creator's conclusions

- "Hyper approved"; results "impeccable", even better than the GL650S because the design has more headroom.
- Reasons: very low ripple (under 20 mV on 12 V at 100% and 110%), efficiency well above the 82% line, 99.9% power factor, voltages that barely move between 100% and 110%, hotspot under 100°C at 110%, clean OPP shutdown at exactly 30% overload, DC-DC design with Teapo capacitors and full EMI filter.
- The first samples (August 2023) were "terrible"; the production unit followed TecLab's corrections.
- Ronaldo knows of no other value PSU that does what this one does.

## Relevance to the build

- Inference: 500 W is enough only for a Ryzen 5 7600 plus a GPU of about 140-200 W (for example an RTX 4060-class card); a 260-310 W GPU calls for the GL650S or larger.
- Inference: the 89-97°C hotspot at 25°C leaves limited headroom at full load in a 40°C room; at 60-70% load it is fine.
- Related notes: TecLab tests of the Galax Omega 1200 and 850 (videos 98 and 100) cover the larger models of the same family.
- The Galax/TecLab relationship means this is not an independent review; look for a third-party test before treating it as proof (inference).
