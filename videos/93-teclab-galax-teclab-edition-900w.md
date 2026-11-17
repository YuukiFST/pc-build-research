# 93 · Galax TecLab Edition 900W (TecLab live test)

- **Channel:** TecLab
- **Title:** REVIEW DA FONTE GALAX TECLAB EDITION 900W... MASSACROU!
- **URL:** https://www.youtube.com/watch?v=Odi9pXInO0c
- **Date:** 2024-09-12
- **Duration:** 2:16:30
- **Format:** live stream
- **Test starts at:** 36:22, given by the user; it matches the transcript ("temos aí a fonte em teste 900 w" at about 36:17).
  The 100% load readings are taken at about 44:48, after 10 minutes.
- **Transcript:** `sources/transcripts/20240912_review-da-fonte-galax-teclab-edition-900w-massacro_Odi9pXInO0c/`
- **Caption note:** auto-generated Portuguese captions ("hipo" / "rle" = ripple, "Power scur" = power excursion, "Eek" / "IEC").
  The creator praises the unit sarcastically ("porcaria", "lixo", "ridícula" all mean "excellent" here).
  Bench readings shown on screen and not spoken aloud are missing from the transcript.
- **Conflict of interest:** the creator (Ronaldo) works as a Galax representative in Brazil, and this unit carries the TecLab name; TecLab co-designed it.

## Unit under test

| Item | Value |
|---|---|
| Model | Galax TecLab Edition 900W ("T900" / "TL 900") |
| Line | 650 W Bronze, 750 W Gold, 900 W Gold, 1050 W Platinum, 1300 W Platinum; the 900, 1050 and 1300 W are ATX 3.1 (650 and 750 W and the 1300 W had not arrived yet) |
| Wattage | 900 W (chosen as "850 W plus 50 W of margin", since NVIDIA often recommends 850 W) |
| Rating | 80 Plus Gold (the creator dislikes 80 Plus; no Cybenetics rating) |
| Standards | ATX 3.1, PCIe 5.1; IEC 60950 and IEC 61000 certified; ISO 9001 (factory); operating temperature up to 40°C (per the manual, read at 2:13:00) |
| GPU connector | 12V-2x6 ("H++" marked), 600 W, 16 AWG, 65 cm |
| Modularity | Full modular |
| Platform | The GameMax GX Pro platform from DC (Digital Computer, GameMax's importer), improved; the OEM name is garbled by the captions ("da soru") |
| Topology | Full-range active PFC, LLC resonant half bridge, synchronous rectification, DC-DC for 5 V and 3.3 V; SMD primary and PFC switchers with little heatsinking |
| Primary capacitor | Nichicon 105°C, 680 µF, 400 V |
| Secondary capacitors | Teapo electrolytics plus many solid capacitors |
| Fan | 135 mm fluid dynamic bearing (FDB), 12 V 0.34 A, plastic blades interlinked at the tips, metal bracket |
| Protections | "Six levels of protection" claimed; thermal shutdown (designed to shut down by temperature during overload); varistor; NTC thermistor; relay; fuse |
| EMI filter | 3 X capacitors, 6 Y capacitors, 2 coils; double-pole power switch |
| Cables | 2x SATA with 3 connectors each (50 cm to the first, 15 cm between); 2x Molex with 3 connectors each (50 + 15 cm); 2x PCIe split 6+2 (four connectors, 18 AWG, 55 cm + 8 cm); CPU split 4+4 x2 (70 cm + 15 cm); 12V-2x6 600 W (65 cm, 16 AWG); 24-pin 20+4 (65 cm); 18 AWG peripherals |
| Cable weight | 750 g |
| AC cord | Brazilian ABNT plug, 1 mm² conductors |
| Accessories | Cable bag, Galax gloves, velcro straps, elastic strap, screws, Portuguese manual and warranty terms |
| Warranty | 60 months (5 years), confirmed on air and in the manual; the creator thinks the simpler models get 3 years |
| Price | Not known on the day; Kabum bought almost the whole production; expected at Kabum in about two weeks (September 2024) |
| Sample origin | Sealed retail unit from the single production run |

## Test setup

- TecLab bench, operators Jackson and Burt; oscilloscope on an HDMI monitor.
- Ambient 25.1°C.
- Input 115 V (the creator calls it the harshest condition).
- 10 minutes at 100% load, then 110%, then a ramp to shutdown without letting the unit cool (the first time TecLab did that), then ATX 3.1 power-excursion tests.
- Criteria stated: 12 V ripple cut line 60 mV, best units under 30 mV (ATX allows 120 mV); minor rails cut line 35 mV (ATX 50 mV); 12 V floor 11.7 V; 10% overload is mandatory; a hotspot rise under about 10°C from 100% to 110% means no thermal collapse; Gold = 87%, Platinum = 89% at 115 V.

## Results

### 100% load (900 W, 115 V, 10 min)

| Measurement | Value |
|---|---|
| 12 V readings | 12.03 / 12.04 / 12.01 / 12.01 / 11.99 / 12.01 V |
| 5 V, 3.3 V, 5 VSB | "perfect", centesimal precision (values not spoken) |
| Efficiency | 88.1-88.2% (88.14-88.2%, about 88.15%), varying with the mains |
| Power factor | 0.999, then 1.0 |
| 12 V ripple | 18.3 mV |
| 5 V ripple | about 7 mV (6-7 mV) |
| 3.3 V ripple | 6.8 mV |
| 5 VSB ripple | "ridiculous" (number not spoken) |
| Hotspot | 99-103°C, hottest 103°C at the bridge rectifier |

### 110% load (990 W)

| Measurement | Value |
|---|---|
| Voltages | Practically unchanged from 100% |
| Efficiency | Above 87% Gold with some margin (number not spoken) |
| 12 V ripple | 19.9-20 mV |
| 5 V ripple | about 7 mV or less |
| 3.3 V ripple | 6.9 mV |
| 5 VSB ripple | "ridiculously good" (number not spoken) |
| Hotspot | 106-109°C (a 6°C rise from 103°C) |
| Cable temperature | 32°C at the hottest point |

### Overload ramp / OPP (no cool-down)

| Load | Over rating | Efficiency | 12 V ripple | Note |
|---|---|---|---|---|
| 1050 W | 17% | 86.3% (still Silver) | 21 mV | |
| 1061 W | 18% | — | — | Input fell to 113 V and was raised |
| 1070 W | 19% | still Silver | 23.5-24 mV | |
| 1080 W | 20% | — | — | Voltages "perfect" |
| about 1083 W | 20% | — | — | Shutdown (captions say "1883 W"); restarted fine |
| 1084 W | 20.4% (captions say "2,5%") | — | — | Shutdown again on a slow ramp; the creator estimates the limit is set at about 20% |

- Power-good signal: 126 ms; the creator says Intel recommends 100-150 ms ("entre 100 e 50" in the captions).

### ATX 3.1 power excursion

| Test | Peak load | Pulse | Base | Current | Minimum 12 V |
|---|---|---|---|---|---|
| 160% | 1440 W nominal (peaks seen at 1500-1540 W) | 10 ms (1/100 s), repeated | — | "120 A" spoken | 11.88 V (TecLab floor 11.7 V) |
| 180% | about 1600 W peak, 135 A target | 1 ms | 11.5 ms at 900 W | 137 A average | 11.88 V |
| 200% | — | 0.1 ms (1/10,000 s) | 1.9 ms at 900 W | 150 A (156 A seen) | 11.89 V |

- Passed every excursion test without shutdown.
- Hold-up time, transient, crossload, 90 V and hot-box (50°C) tests: not run in this live.

## Teardown and build quality

- Clean layout with no hanging wires: the EMI section connects through a daughter PCB; the modular panel is reinforced for ground and current.
- Primary: Nichicon 105°C 680 µF 400 V bulk capacitor; dual bridge rectifier screwed to a small heatsink; PFC and primary switchers in SMD on a vertical board with a thermal pad; shielded PFC coil; LLC coil; SMD transformer section.
- Secondary: synchronous rectification switchers in SMD; Teapo electrolytics and solid capacitors; secondary filter coil; vertical DC-DC board for 5 V and 3.3 V with solid capacitors; PCB through the circuit rather than wire links.
- Relay to de-energise the primary at power-off; NTC thermistor for soft start (explained on air).
- "Galax" printed on the PCB; solder joints "so good they look absent".
- The creator joked he had asked for 85°C capacitors and no varistor to cut cost; the unit has the opposite (sarcasm).
- Only "complaints": no RGB and nothing on the box saying "gamer" (both jokes).

## Other topics covered

- 00:03:40-00:07:50: the line and its goals: handle ATX 3.x power excursions of 160-200% (1800 W bursts for the 900 W) and shut down by temperature.
- 00:08:53-00:16:11: TecLab has no stake in Kabum's own KBM PSUs; GameMax/DC helped import, legalise and handle warranty; GameMax remains a competitor; the price depends on the importer, not TecLab.
- 00:24:41-00:26:48: Gamdias Cyclops failures: 2-3 reports of primary failures from very low mains voltage, no PC damage, solved under warranty, out of many thousands sold; normal RMA rates are 1-3%; the Cyclops is still a good buy (see video 95).
- 00:29:55-00:33:05: why Seasonic, FSP and be quiet! are rare in Brazil: a 1000 W unit costs about 60% more than an equivalent from a value brand.
- 00:33:05: the Cooler Master fanless 850 W (about R$ 2500 abroad) had one of the best builds TecLab saw but failed TecLab's ripple line (about 50 mV on 3.3 V), while still meeting ATX.
- 01:06:35-01:13:53: judge models, not brands: Rise Mode Zeus good, Duex Pulse good, Corsair CV failed with 90+ mV ripple while other Corsair lines are excellent, Corsair units come from CWT or other OEMs, GameMax GX Pro very good, Pichau Nidus 650 and Nidus 850 passed; past cases of brands misusing one approval.
- 01:47:06-01:53:19: Cybenetics and 80 Plus test one sample once; Cybenetics is the only certification TecLab trusts (efficiency and noise, with internals and graphs listed), but it does not judge ripple.
- 01:53:19: an MSI MAG 650 tested by TecLab with 105°C capacitors was later found with 85°C ones.
- 01:55:21-01:58:29: 12V-2x6 versus 12VHPWR: recessed sense pins and larger contact area to prevent melting from poor contact (resistance falls with contact area).
- 02:03:45-02:12:00: XPG Kyber: the unit TecLab tested (possibly 750 W, made by Super Flower) had 85°C capacitors where 105°C were listed; TecLab rejects 85°C capacitors for Brazil's heat, citing that a capacitor's life doubles for every 10°C cooler.
- 02:04:47: a C3Tech 850 W running for 9 years with a Ryzen 5 3600X and an RTX 4060: "working is not the same as good"; old C3Tech units were very poor.
- 02:12:00: the creator forgot to mention the IEC certification in his conclusion and corrected it on air.

## Creator's conclusions

- Approved in every test; "stupidly good performance".
- Ripple under 20 mV on 12 V at 100% and about 7 mV on the minor rails; efficiency 88.15%, closer to Platinum than to its Gold label; 12 V within centesimal precision of 12 V.
- Hotspot rose only 6°C from 100% to 110%; clean OPP shutdown at about 20% over; passed 160%, 180% and 200% power excursion with 12 V never below 11.88 V.
- "A rival to Seasonic"; a GameMax GX Pro 1050 W is still an excellent choice, but this one "destroyed".
- Expected at Kabum in about two weeks.

## Relevance to the build

- Inference: 900 W is more than a 1080p/1440p build with a 140-310 W GPU and a Ryzen 5 7600-class CPU needs (roughly 300-450 W DC load), so the unit would run at 35-50% load with large thermal margin.
- The 12V-2x6 native cable suits current NVIDIA cards that use it.
- The 103-109°C hotspot was at full and 110% load in a 25°C room; at half load in a 40°C room the margin should remain wide, but no hot-box test was run (inference).
- The manual rates operation up to 40°C, which matches the user's room limit but not a case interior above it (inference).
- 5-year warranty in Brazil; price unknown at the time of the video; check Kabum.
- Conflict of interest: the reviewer represents Galax and the unit carries his lab's name; the numbers are live measurements, but weigh the verdict with that in mind.
