# 122 · Corsair CX650 650W (TecLab live test)

- **Channel:** TecLab (Ronaldo Buassali, with Jackson running the bench)
- **Title:** A polêmica Corsair CX650 que explode (tópico Clube do Hardware)
- **URL:** https://www.youtube.com/watch?v=SFEEUVMU1_s
- **Date:** 2020-07-31
- **Duration:** 2:14:10
- **Format:** live stream
- **Test starts at:** about 00:35:46 (found in transcript: the 650 W load is set, the 15-minute timer starts and ambient reads 24.3°C). The first 13 minutes are an RTX 2080 overclocking segment unrelated to the PSU; the unit is unboxed at about 00:28:48.
- **Transcript:** `sources/transcripts/20200731_a-polemica-corsair-cx650-que-explode-topico-clube_SFEEUVMU1_s/`
- **Caption note:** auto-generated Portuguese. Many readings are mangled ("ritual"/"rico" = ripple, "costela"/"cor série" = Corsair, "ponte" = fonte). Several on-screen readings were not spoken aloud and are missing from the transcript; ambiguous numbers are flagged in the tables.

## Context

The live was prompted by a Clube do Hardware forum thread ("Lote defeituoso? Tópico investigativo: fontes Corsair CX estourando", 15 pages, opened 6 June 2020) reporting Corsair CX units exploding.
TecLab tested one sealed retail CX650 to see whether it would fail on the bench.

## Unit under test

| Spec | Value | Source / note |
|---|---|---|
| Model | Corsair CX650 (2018 manufacture date read from the label at 01:47:03) | transcript |
| Wattage | 650 W | transcript |
| 80 Plus | Bronze | 01:23:22 |
| OEM | Ronaldo says the recent CX revisions are made by Great Wall | 00:17:13 |
| Modularity | the captions suggest semi-modular ("ser modular"); not confirmed on screen | 00:30 area, unclear |
| Topology | active PFC, half-bridge LLC resonant primary, DC-DC for minor rails (Ronaldo infers DC-DC from the tight regulation and shows the secondary monitor board) | 01:23:58, 01:39:05 |
| Secondary rectification | SMD rectifiers for the 12 V rail on the back of the PCB (synchronous rectification, inference from SMD MOSFETs) | 01:45:38 |
| Primary capacitor | Nippon Chemi-Con, 105°C | 01:40:36 |
| Secondary capacitors | Elite electrolytics, some solid capacitors (brand not readable), one Nichicon, one "Japanese" black capacitor | 01:41:47 |
| Fan | Hong Hua HA1225M12F-Z, 120 mm, rifle bearing (captions: "1225m 12 f12 ... z") | 01:37:01 |
| Connectors | 24-pin (20+4), 1x CPU 8-pin (4+4), 2x PCIe 6+2, SATA and Molex cables (count garbled by captions) | about 00:29-00:31 |
| Cables | thinner than the XPG unit tested earlier, but within standard gauge | 01:41:40 |
| Protections | OPP/OCP shutdown observed at about 830 W; MOV (surge protector) present; temperature sensor on the secondary heatsink; 12 V sensing on the monitor board | 01:22:04, 01:39:48, 01:42:30 |
| Warranty | 5 years | 01:22:47 |
| Price in R$ | not given | |
| Sample origin | sealed retail unit, serial ending 510, one of two units donated by Fernando of Combat Computadores (store); box serial matched the unit | 00:28:48, 01:11:25 |

## Test setup

| Item | Value |
|---|---|
| Bench | TecLab electronic load ("Load Max Power" software profile per PSU), oscilloscope for ripple, power analyzer, thermal camera for the hotspot |
| Ambient | 24.3°C at start, then about 25°C; TecLab holds 25 ± 1°C with a temperature-controlled room |
| Input | 115-116 V (115.16-115.17 V at the 100% reading, 115.37 V at 110%), the harsher condition versus 230 V |
| Profile | 100% load for 15 minutes, then 110% for 15 minutes, then stepped overload until shutdown |
| Pass criteria (TecLab) | 12 V no lower than 11.7 V (11.6 V is the edge); 12 V ripple cut-off 60 mV (ATX allows 120 mV); minor rails cut-off 35 mV (ATX allows 50 mV); efficiency must meet the advertised 80 Plus level at 115 V |

## Results

### 100% load (650 W, 115 V, about 25°C)

| Reading | Value | Note |
|---|---|---|
| 12 V | about 11.93 V | captioned "11 93"; Ronaldo says "not perfect"; further numbers "56 54" are unreadable |
| 5 V | close to 5 V (captioned "cinco ead3" and ".99") | exact values cut by the auto-captions |
| 3.3 V | captioned "32" | probably 3.32 V, not certain |
| 12 V ripple | 51 mV | within TecLab's 60 mV cut-off |
| Minor-rail ripple | average 18 mV on one rail (rail not clear) | captions garbled |
| Input power | 759.158 W at the wall for 650 W out | spoken |
| Efficiency | above 85%, "could be certified Silver" | 650 / 759.158 = 85.6% (own calculation); captions also show "85.4" and "86.36" with unclear referent |
| Hotspot temperature | 84-86°C | thermal camera |

### 110% load (715 W, 115.37 V, about 25°C)

| Reading | Value |
|---|---|
| 12 V | 12.04-12.05 V (worst deviation) |
| 3.3 V | 3.31 V |
| 12 V ripple | 70-72 mV (above TecLab's 60 mV cut-off at 100%, within ATX 120 mV) |
| Another rail ripple | 65 mV (rail unclear in captions) |
| Input power | about 840 W |
| Efficiency | about 85% ("still Silver"); 715 / 840 = 85.1% (own calculation) |
| Hotspot temperature | about 94°C |

### Overload ramp (115 V)

| Load | Reading |
|---|---|
| About 734 W | stable |
| Step with 36.3 A on 12 V | ripple 76 mV, efficiency 84.7% |
| 750 W | ripple about 89-90 mV, "still within the standard" (ATX 120 mV) |
| 800 W (about 24% over) | stable, voltages OK |
| 811 W | stable |
| About 830-831 W (about 28% over) | ripple peaked at 101 mV, then the unit shut down (OPP/OCP); it shut down again at 830-839 W on the retry |
| Failure | none: no smoke, no explosion; clean protective shutdown |

No 90 V, hold-up, transient or crossload test was run.

## Teardown and build quality

- Input: two Y capacitors on the AC connector, wire through a ferrite toroid, MOV (surge protector, "the part another brand removed"), X capacitor, full EMI filter; dual bridge rectifier.
- Primary: PFC coil and PFC switches; controller board; Nippon Chemi-Con 105°C bulk capacitor ("very welcome in a hot country like Brazil"); coil whine from a coil was noticed.
- Half-bridge LLC resonant converter; small secondary heatsinks because the 12 V rectifiers are SMD parts on the back of the PCB and make less heat.
- Secondary: Elite and solid capacitors, a Nichicon, a temperature sensor on the secondary heatsink, a 12 V sensing/monitor daughterboard.
- Single-sided PCB (traces on one side), uniform soldering, "good-looking".
- Manufacture date 2018.

## Other topics covered

- 00:17:13 Ronaldo's forum reply: he set up Corsair's warranty in Brazil in 2011 and left Corsair three years before; at 1-3% normal defect rates, a 20,000-unit import gives 200-600 defective units, and an exploding unit gets far more visibility than one that simply fails. He asks the community to collect lot numbers so the problem can be traced; he does not blame the design. No exploded CX passed through TecLab.
- He shows video of Corsair's lab with Aris (Cybenetics) and JonnyGuru, including an anechoic chamber, to argue Corsair does not design PSUs to explode; a bad lot (Great Wall, CWT or other OEM) is possible.
- 00:42:48 80 Plus criticism: the protocol allows a test room of 23 ± 5°C (18-28°C), which matters by the Arrhenius rule (electrolytic capacitor life doubles every 10°C cooler); the report is one page; there is no recertification, so a vendor can cheapen a certified part number afterwards. Cybenetics lists every component and bans products that change. Most 80 Plus certifications are done at 115 V.
- Good manufacturers test at 40-50°C ambient. TecLab tests at 25°C so results compare with the 80 Plus efficiency levels; it tests at 40°C only privately for manufacturers.
- Overload test rationale: overclocking can double power draw; a unit should shut down before ripple runs away, since high ripple can damage GPUs and memory.
- Fan bearings: sleeve is cheapest and wears fastest; rifle bearing is better and works in any orientation; fluid dynamic bearings are better still; Aris told TecLab the fan is usually the first part to fail. Ronaldo dislikes zero-RPM fan modes because start-stop cycling wears fluid-bearing fans.
- Chat answers: Super Flower is a genuine OEM and an honest maker; Cooler Master MWE 650 Bronze passed TecLab; Corsair SF450 not tested; a Redragon PSU was requested for a later live.
- Off-topic: an RTX 2080 at 5th place in the 3DMark Port Royal hall of fame; Jackson's electric-shock story during the lab wiring (220 V, 63 A).

## Creator's conclusions

- Approved and recommended: "a PSU we can recommend without worry" (01:24).
- Reasons: efficiency above the promised Bronze level at 100% and 110% (Silver-class), good power factor, all rails close to nominal (likely DC-DC), well-sized, and it shut down cleanly at about 28% overload instead of losing control.
- Weak points: ripple higher than the XPG tested earlier (a higher-rated unit), and the shutdown point could have been set lower, but that is a recommendation to the maker, not a reason to condemn it.
- The exploding units in the forum thread are more likely a bad lot than a design flaw; this one unit gives no evidence of a defect.
- Value depends on the Brazilian price versus 600-700 W competitors.

## Relevance to the build

- Inference: this is a 2018 CX650 tested in 2020; current CX units can be built on another platform, so the result does not transfer to a CX bought today.
- Inference: for a Ryzen 5 7600 (about 90 W) plus a 140-310 W GPU, system draw sits around 300-450 W, well under 650 W, where this unit was clean (12 V ripple 51 mV at full load).
- Inference: the 84-94°C hotspot at a 25°C room means a 40°C room adds roughly 15°C; a lower load (around 60-70% of rating) keeps that margin.
- The 12 V ripple of 70-72 mV at 110% fails TecLab's own 60 mV bar at that step, so a Gold unit with lower ripple is the better pick when the price gap is small (inference).
