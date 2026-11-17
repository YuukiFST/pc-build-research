# 123 · Super Flower Leadex 550W (TecLab review)

- **Channel:** TecLab (Ronaldo Buassali, with Jackson on the bench)
- **Title:** REVIEW SUPERFLOWER LEADEX 550W
- **URL:** https://www.youtube.com/watch?v=a5TZQo6gVDo
- **Date:** 2021-08-07
- **Duration:** 36:10
- **Format:** edited video cut from a live stream (full live: https://www.youtube.com/watch?v=VORa5qeLsls); the unit won a viewer vote over other candidates
- **Test starts at:** about 00:08:43 (found in transcript: ambient read as 24.8°C and the start time announced as 22:33, with the reading taken at 22:48 after 15 minutes)
- **Transcript:** `sources/transcripts/20210807_review-superflower-leadex-550w_a5TZQo6gVDo/`
- **Caption note:** auto-generated Portuguese ("ponte" = fonte, "ritual"/"rip" = ripple, "de CDC" = DC-DC). Some on-screen readings were not spoken and are missing from the transcript.

## Unit under test

| Spec | Value | Source / note |
|---|---|---|
| Model | Super Flower Leadex 550 W, RGB version (white unit shown first; the tested unit has RGB) | 00:00-00:05 |
| Wattage | 550 W | |
| Efficiency class | measured between Gold and Platinum; Ronaldo says "it could be a Gold" (the exact certification is not spoken) | 00:16 |
| Platform | believed to be the same platform as the Leadex 650 W tested in the previous live, so oversized for 550 W; much heavier than many 650 W units | 00:02, 00:18 |
| Switches | an RGB button and an ECO (semi-passive fan) switch, in place of the old 115/230 V selector | 00:02 |
| Topology | active PFC, half-bridge LLC resonant, synchronous rectification, DC-DC daughterboard for the minor rails | 00:30 |
| Primary capacitor | Japanese, 105°C, 400 V; capacitance cut by the captions ("...setenta" µF) | 00:32:05 |
| Secondary capacitors | Japanese electrolytics plus solid (polymer) capacitors | 00:32 |
| Fan | fluid dynamic bearing, patented design (label captioned "S1352412L"/"...2412L"); Ronaldo says these fans last much longer | 00:02, 00:31:06 |
| Protections | full set listed on the box (including over-power); OPP trip observed at 710-711 W | 00:32, 00:22:18 |
| Modularity | modular panel with transparent acrylic connectors that light up with the RGB | 00:32 |
| Cables | 24-pin 60 cm; CPU 2x 8-pin (4+4) 70 cm; PCIe one cable with 2x 6+2 (split), 55 cm + 15 cm; SATA and Molex cables with 3-4 connectors each; 3-wire 5 V ARGB sync cable for the motherboard | 00:05:50 |
| Power cord | Brazilian-standard cord included | 00:05 |
| Warranty | 5 years in Brazil (Ronaldo thinks the global site lists 7) | 00:03, 00:33 |
| Price in R$ | not given; Ronaldo says it costs about R$150 more than a cheap 550 W unit and is not a value pick | 00:33 |
| Sample origin | not stated | |

## Test setup

| Item | Value |
|---|---|
| Ambient | 24.8°C; TecLab standard 25 ± 1°C |
| Input | 115 V (114.5 V at the 110% reading), chosen as the harsher condition |
| Profile | 100% for 15 minutes (stabilization) then readings; 110% (605 W); then overload steps until shutdown; then a 90 V low-line stress at 110% |
| Hotspot | thermal camera |
| Cut-offs (TecLab) | 12 V ripple 60 mV (ATX 120 mV); minor rails 35 mV (ATX 50 mV); 12 V not below 11.7 V |

## Results

### 100% load (550 W, 115 V, 24.8°C)

| Reading | Value | Note |
|---|---|---|
| 12 V | close to 12 V; exact value cut by captions | the Leadex 650 sat at 12.21 V |
| Efficiency | 88.4-88.5% | Ronaldo: closer to Platinum (89%) than Gold (87%) at 115 V |
| Power factor | 99.9% | |
| 12 V ripple | 13.1 mV | lower than the Leadex 650 |
| 5 V ripple | 8 mV | |
| 3.3 V ripple | 9.6 mV | |
| 5VSB ripple | captioned "99.7", probably 9.7 mV | not certain |
| Hotspot | 91-93°C | the Leadex 650 reached 95°C |

### 110% load (605 W, 114.5 V)

| Reading | Value |
|---|---|
| Efficiency | 88% |
| 12 V | rose slightly (DC-DC compensation upward) |
| 12 V ripple | 13.2-13.3 mV |
| Other ripple | almost unchanged |
| Hotspot | 102-103°C |

### Overload ramp (115 V)

| Load | % of rating | Reading |
|---|---|---|
| 660 W | 120% | efficiency 87.8%, 12 V 12.27 V, ripple 14 mV |
| 710 W | 129% | shut down after a few seconds (OPP), restarted on its own |
| 710-711 W | 129% | shut down again; trip point found at 710/711 W |

### 90 V low-line stress (110% load)

| Item | Value |
|---|---|
| Condition | 90 V input, 605 W (110%), about 5 minutes (Aris of Cybenetics recommends 3 minutes as already very aggressive) |
| Power factor | unchanged |
| Hotspot | about 129°C at the end |
| Outcome | survived, no shutdown, no failure |

No hold-up, transient or crossload test is reported.

## Teardown and build quality

- Input: Y capacitors, X capacitors, MOV, fuse, NTC thermistor; full EMI filter.
- Bridge rectifier shares the heatsink with the PFC switches; PFC coil.
- Half-bridge LLC (two coils and one capacitor), synchronous rectification with MOSFETs, small heatsinks thanks to the efficiency, DC-DC control board.
- Japanese 105°C primary capacitor, Japanese and solid capacitors on the secondary.
- Insulating sheet, a few jumper wires, excellent soldering, a shield isolating the PCB from the case; "the best we have seen on the market".

## Other topics covered

- RGB raises cost; TecLab does not value it but accepts many buyers do.
- ECO mode stops the fan at low load to extend fan life.
- TecLab ripple cut-off of 60 mV on 12 V is stricter than ATX (120 mV) and matches what Gamers Nexus uses.
- The overload and 90 V tests go beyond what the unit is sold for; the desired behaviour is a clean shutdown instead of runaway ripple, because users who overclock can more than double power draw.
- Ronaldo says a high-ripple PSU wears other components, and a low-quality PSU loses efficiency after 2-3 years while a unit like this keeps its characteristics.

## Creator's conclusions

- "Highly recommended"; it exceeded expectations.
- Reasons: efficiency between Gold and Platinum at 115 V, ripple "impeccable" (13 mV on 12 V), stable 12 V with slight upward compensation under load, clean OPP trip at 29% overload, survived 5 minutes at 90 V and 110%, top-tier components and build, 5-year warranty in Brazil.
- Not a value unit: it costs more than GameMax or PCYes class units, but saves energy and lasts longer.

## Relevance to the build

- Inference: a Ryzen 5 7600 (about 90 W) plus a GPU up to about 220 W stays near 60% of 550 W, where this unit is quiet and efficient; with a 280-310 W GPU, transient spikes make a 650 W unit the safer size.
- Inference: the 91-93°C hotspot at 25°C ambient and 129°C survival at 90 V/110% suggest good headroom for a 40°C room at normal gaming load.
- This 2021 sample is an older Leadex generation; check that the version sold in Brazil today is the same platform before relying on this result (inference).
