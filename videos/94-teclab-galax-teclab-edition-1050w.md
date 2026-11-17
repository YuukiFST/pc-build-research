# 94 · Galax TecLab Edition 1050W (TecLab live test)

- **Channel:** TecLab
- **Title:** REVIEW DA FONTE GALAX TECLAB 1050W... DO JEITO QUE A GENTE ESPERAVA!
- **URL:** https://www.youtube.com/watch?v=nMFwg4cUDx8
- **Date:** 2024-10-28
- **Duration:** 1:45:38
- **Format:** live stream
- **Test starts at:** about 21:28, found in transcript ("Ajustar aqui 1050 W", then "Tá aí, fonte no teste" at 21:46).
  The 100% load readings are taken at about 31:12, after the 10-minute stabilisation.
- **Transcript:** `sources/transcripts/20241028_review-da-fonte-galax-teclab-1050w-do-jeito-que-a_nMFwg4cUDx8/`
- **Caption note:** auto-generated Portuguese captions ("Power Scurdle" / "Power Skank" = power excursion, "Solu" / "Hulk" = the OEM, "SuperFrame" = Superframe).
  The creator's mock outrage ("que vergonha", "indecência", "porcaria de tensão") is sarcasm for excellent readings.
  The microphone was off from about 55:44 to 58:21, so that stretch has no speech.
  Bench readings shown on screen and not spoken aloud are missing from the transcript.
- **Conflict of interest:** the creator (Ronaldo) works as a Galax representative, and this unit carries the TecLab name; TecLab co-designed it.

## Unit under test

| Item | Value |
|---|---|
| Model | Galax TecLab Edition 1050W ("TL 1050") |
| Line | 650 W Bronze, 750 W Gold, 900 W Gold (video 93), 1050 W Platinum, 1300 W (not yet tested) |
| Wattage | 1050 W ("1000 W plus 50 W of margin"; 1300 W instead of 1200 W follows the same idea) |
| Rating | 80 Plus Platinum, certification ID 6966 on the back, registered under the OEM or GameMax; no Cybenetics (the Galax Omega line has Cybenetics) |
| Other certification | IEC (pointed out by Jackson at 1:24:04) |
| Standards | ATX 3.1, 12V-2x6 connector |
| Platform | GameMax GX Pro base from the same OEM ("Solu" in the captions), with TecLab changes: ATX 3.1 and PFC-based temperature shutdown |
| Topology | Active PFC with SMD switchers, half-bridge LLC resonant (two switchers), synchronous rectification on a vertical PCB, DC-DC for 3.3 V and 5 V; small heatsinks; a small heatsink on the synchronous rectifiers that the 900 W lacks |
| Primary capacitor | Nichicon 105°C, 1000 µF, 400 V |
| Secondary capacitors | All Teapo plus solid capacitors; Teapo on 5 VSB; more capacitors on the modular panel |
| Fan | Fluid dynamic bearing, blades joined by a ring |
| EMI and protection parts | Input coil, fuse, double-pole switch, 3 X capacitors, 6 Y capacitors, second coil, varistor, dual bridge rectifier with heatsink, shielded PFC coil, relay to de-energise the primary, NTC thermistor for soft start |
| Modularity | Full modular; dual-layer PCB, reinforced solder and copper bars on the modular panel |
| PCIe / GPU cables | 2x single PCIe 6+2 (55 cm, 18 AWG), 1x split PCIe 6+2 (55 cm + 8 cm), 1x 12V-2x6 600 W (64 cm, 16 AWG); the panel has only four sockets for these, so you choose split, single or 12V-2x6 |
| CPU cables | 2x 4+4, 70 cm, 18 AWG (Jackson measured them as not split; Ronaldo had earlier said "two CPU split 4+4") |
| Other cables | 24-pin 20+4 flat, 65 cm; 3 SATA cables (one with 2 connectors, two with 4; 50 cm to the first, 15 cm between); 1 Molex cable with 3 connectors (45 cm + 15 cm) |
| Accessories | Carry bag, 1 mm² AC cable, gloves, screwdriver, cable organiser, velcro straps, Galax sticker, screws, Portuguese manual and warranty terms |
| Warranty | Not stated in this video (video 93: 5 years) |
| Price | Not known; Kabum bought the whole production and was expected to list it that week (October 2024) |
| Sample origin | Sealed retail unit, received long before the test |

## Test setup

- TecLab bench, operators Jackson and Burt.
- Ambient 24.5-24.6°C; the creator says TecLab holds 25°C ±1°C, against 18-28°C allowed by 80 Plus.
- Input 115 V (stated in video 93 for the same procedure; not repeated here).
- 10 minutes at 100% to stabilise, then 110%, then a ramp to shutdown, then ATX 3.x power excursion at 160%, 180% and 200%.
- Not done in lives: voltage regulation across loads, crossload, hold-up time, inrush (only in paid professional tests for makers).
- Criteria stated: 12 V ripple cut line 60 mV, under 30 mV is best (ATX 120 mV); minor rails cut line 35 mV (ATX 50 mV); 12 V floor 11.7 V (ATX allows 11.4 V); Gold 87%, Platinum 89%, Titanium 90%.

## Results

### 100% load (1050-1051 W, after 10 min)

| Measurement | Value |
|---|---|
| 12 V | 12.00 V ("exactly 12" at the centesimal level) |
| 3.3 V | 3.36 V |
| 5 V | "perfect" (value not spoken) |
| Efficiency | 89.4% (89.0-89.5% while stabilising) |
| Power factor | 99.99 (0.9999) |
| 12 V ripple | 14.2 mV (first misread on air as 140) |
| 5 V ripple | 7.9 mV (7.6-8 mV early) |
| 3.3 V ripple | 8.0-8.1 mV (7.6-7.7 mV early) |
| 5 VSB ripple | 7.3 mV (7.2 mV early) |
| Cable temperature | 35.4°C |
| Hotspot | 100-101°C |

### 110% load (1155 W)

| Measurement | Value |
|---|---|
| 12 V | Dropped 0.01 V, still 12 V |
| Efficiency | 88.4% |
| 12 V ripple | 15 mV |
| 5 V ripple | 8.2 mV |
| 3.3 V ripple | 8.3-8.4 mV |
| 5 VSB ripple | 7.5 mV |
| Cable temperature | 36.6°C |
| Hotspot | 104-109°C (an 8°C rise from 101°C) |

### Overload ramp / OPP

| Load | Over rating | Efficiency | 12 V ripple | Hotspot | Note |
|---|---|---|---|---|---|
| 1205 W | 15% | — | — | — | |
| 1230 W | 17% (the creator says 15%) | — | — | — | |
| 1260 W | 20% | — | 16 mV | — | |
| 1300-1317 W | 24-25% | 87% (still Gold) | 17 mV | 113°C | The creator says it rose 13°C at about 1350 W |
| 1354 W | 29% | — | — | — | |
| 1372 W | 31% | 86.6% | 20 mV | — | Clean shutdown |

### ATX 3.x power excursion

| Test | Target peak | Applied peak | Pulse | Current | Minimum 12 V |
|---|---|---|---|---|---|
| 160% | 1680 W | 1720-1780 W (1749 W seen) | 10 ms (1/100 s), continuous | — | 12.02 V spoken while showing the minimum |
| 180% | 1890 W (also said 1860 W) | about 1900 W, then 1873 W | 1 ms | 157 A spoken | 11.97 V, then 11.95 V |
| 200% | 2100 W | 2130 W at 186 A, then 2040 W, then 2100 W | 0.1 ms (1/10,000 s) | 175 A target, 185-186 A measured | 11.93 V, 11.89 V, settling at 11.88 V |

- Passed all three excursion levels without shutdown.
- Hold-up time, transient, crossload, 90 V and hot-box (50°C) tests: not run.

## Teardown and build quality

- Input: coil, fuse, a vertical PCB to the AC socket, double-pole switch, Y capacitors before and after the coil, X capacitors, varistor: a complete EMI stage.
- Dual bridge rectifier with a heatsink; shielded PFC coil; relay; thermistor.
- PFC and LLC switchers in SMD, so the unit needs far smaller heatsinks than a traditional design.
- Nichicon 105°C 1000 µF 400 V bulk capacitor, called large for a 1050 W unit (said sarcastically as "vagabundo").
- Secondary: synchronous rectification MOSFETs on a vertical PCB, DC-DC board for 3.3 V and 5 V, Teapo and solid capacitors.
- Dual-layer PCB with SMD management circuitry, heavily reinforced solder, copper bars on the modular panel.
- Versus the 900 W: different modular panel with more capacitors and copper reinforcement, and a small heatsink on the synchronous rectifiers.

## Other topics covered

- 00:02:19-00:06:32: 80 Plus criticism: no cable-length or temperature standard; in 2015 TecLab showed a Silverstone certified with native cables under a modular-cable part number; 80 Plus charges about US$ 6,000 per unit; Cybenetics lists the OEM, 80 Plus does not.
- 00:14:43-00:17:46: why 1050 W: cards like the RTX 4070 tier ask for 850 W or more, and running further from the limit helps efficiency, ripple and temperature.
- 00:17:46-00:19:51: the MSI capacitor swap story (85°C instead of 105°C, Teapo versus Sheng X); Aris of Cybenetics visited Sheng X while updating his capacitor tier list.
- 00:19:51: TecLab earns about R$ 1,500-1,800 per month from YouTube.
- 00:30:08: Galax Omega 500 W and 650 W are simple value units (Teapo, heatsinks, varistor) to fight Rise Mode, Duex, entry Corsair and Cooler Master; Omega 850, 1000 and 1200 W are new-ATX and "heavy-duty".
- 00:42:32: an overclocked i9-9900K with an RTX 2080 Ti went from 450 W to over 900 W (Corsair Link); one maker's PSU reached 2 V of ripple when overloaded.
- 00:45:34-00:46:35: Kabum has the units exclusively; Rodrigo "Caramujo" of GameMax is moving to other projects.
- 00:47:38: no recent data on the Corsair CX650 or a 750 W rival; Galax Omega restocks arrive in batches at Pichau.
- 00:58:21: Super Flower Leadex Platinum 1000 W: good maker, prefer an ATX 3.x model; TecLab claims to have introduced Super Flower to Brazil.
- 01:10:39-01:30:16: Superframe SF G1000M: Terabyte listed it as "TecLab approved"; TecLab does not approve or "homologate" PSUs; it tested the CWT-made Superframe 850 W (G850M, September 2022) of the same project, not the 1000 W, and does not know if current units are still CWT.
  A Superframe 500 W showed a Cybenetics seal that does not apply to it; Cybenetics and Terabyte were correcting that.
- 01:19:58: a Corsair 750-760 W Platinum (captions garbled: "X 760") is still fine for an RTX 4070 and a Ryzen 7 5800X3D upgrade.
- 01:20:58: "Lite" in Galax names means an entry model inside a line, still checked against minimum specs.

## Creator's conclusions

- Approved; "exactly what we expected", "impeccable".
- Efficiency 89.4% at full load, about halfway between Platinum and Titanium; 88.4% at 110%.
- Ripple 14-15 mV on 12 V and about 8 mV on the minor rails, "grade 10".
- Voltage stability "grade 10": 12.00 V at 100% and 110%, never below 11.88 V even at 200% power excursion.
- Hotspot rise of 8°C from 100% to 110%; clean shutdown at 1372 W (31% over).
- "Not the best PSU in the world", but the goal was a modern LLC unit with good components at a price people can pay, not a R$ 2,500-3,000 Seasonic Prime rival.

## Relevance to the build

- Inference: 1050 W is oversized for a 1080p/1440p build with a 140-310 W GPU and a Ryzen 5 7600-class CPU (roughly 300-450 W DC load); it would run at 30-45% load.
- The 900 W sibling (video 93) is the closer fit if the user wants this line; neither is needed below about 650-750 W of real demand (inference).
- Hotspot 101-109°C at 100-110% in a 25°C room; no hot-box data, so the 40°C room margin rests on the low load share (inference).
- Price unknown at the time; Kabum exclusive.
- Conflict of interest: the reviewer represents Galax and the unit carries his lab's name.
