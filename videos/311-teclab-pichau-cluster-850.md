# 311 · Pichau Cluster 850W (TecLab live test; Genesis and Stardust only shown)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench)
- **Title:** CHEGARAM AS NOVAS FONTES DO POMBO... SERÁ QUE PRESTAM?
- **URL:** https://www.youtube.com/watch?v=5PZ8RdiEDZM
- **Date:** 2024-11-22
- **Duration:** 1:46 (106 min)
- **Format:** live stream, about 159-176 viewers by the creator's count
- **Transcript:** `sources/transcripts/20241122_chegaram-as-novas-fontes-do-pombo-sera-que-prestam_5PZ8RdiEDZM/`
- **Caption note:** auto-generated Portuguese captions ("Kimpa" = King Power, "Toshikogil" = Toshin Kogyo, "Power Skydio" / "power schedule" = power excursion).
  Bench readings shown on screen and not spoken aloud are missing from the transcript.
- **Disclosure:** TecLab "participated with" the OEM on this design and the unit carries the TecLab seal.
  The creator says Pichau does not pay TecLab, that only Galax pays him, that he works for Galax, and that Pichau is a competitor of the Galax TecLab units.

## What was tested and what was only shown

- **Bench-tested:** one unit only, the **Pichau Cluster 850W** (850 W), opened from a sealed retail box during the live.
- **Shown, not tested:** Pichau Cluster (a second box, wattage not spoken), Pichau Genesis (wattage not spoken) and Pichau Stardust 650W.
  The creator says the other models may not behave the same and will be tested later.
- **The Cluster 750W, the builds' unit, is not in this live:** no figure here belongs to it, its 5VSB rail included.
- Also shown, untested: PCYes Electro units and a PCYes unit with Cybenetics certification, FSP Hydro PTM Pro 1200W (about 10 kg by the creator's estimate) and an FSP Hydro Ti, Catrox "Hyper Thunder" 850W and 1200W (TecLab took part in the project; seal on the box), Lian Li Edge, Cooler Master units, and two King Power cost-oriented prototypes, one for Duex and one labelled Pichau, not on sale yet.

## Unit under test

| Item | Value |
|---|---|
| Model | Pichau Cluster 850W |
| Wattage | 850 W |
| Rating | 80 Plus Gold; Cybenetics Gold (on the box) |
| Seal | TecLab seal on the box; "Open" tamper seal on the unit |
| OEM | King Power |
| Topology | Active PFC (shielded PFC coil, boost diode), half-bridge LLC resonant, synchronous rectification (MOSFETs, small secondary heatsink), DC-DC module for 5 V and 3.3 V |
| Primary capacitor | Nippon Chemi-Con 105°C (count and capacitance not spoken) |
| Secondary capacitors | Toshin Kogyo (TK), which the creator says can be made by Chengx; solid capacitors on 12 V and on the DC-DC; more capacitors on the modular panel |
| 12 V rail | 70.8 A spoken as the base current in the 160% excursion |
| Fan | HXR fan, rifle bearing (model code garbled by the auto-captions); plastic air-flow deflector |
| Input and EMI | Fuse, 4 Y capacitors, 2 X capacitors, 2 EMI coils, varistor (MOV), NTC thermistor, relay to de-energise the primary, dual bridge rectifier with thermal paste |
| Other build | Dual-layer PCB, many SMD parts, heatsink on the 5VSB stage, modular panel soldered straight to the main PCB, insulating sheet, solder called well done |
| Protections | Box lists OPP, SCP "and all protections" (not read out one by one); OPP observed working |
| Modularity | 100% modular |
| Cables | 12V-2x6 600 W, 16 AWG, 60 cm; 2 split PCIe 6+2 cables (4 connectors), flat 18 AWG, 60 cm to the first and 15 cm to the second; 2 CPU 4+4, flat, 70 cm; 3 SATA cables with 3 connectors each, 50 cm to the first and 15 cm between; 1 Molex cable with 3 connectors, 50 cm + 15 cm; 24-pin 20+4, 60 cm |
| Accessories | Portuguese manual, warranty certificate, cable pouch, Brazilian-plug AC cable |
| Warranty | Unknown: not on the box, and the creator says he does not know it |
| Price | Not stated |
| Sample origin | Sealed box from a batch Pichau sent; a new model with "no earlier units" |

## Test setup

| Item | Value |
|---|---|
| Input | 115.3 V (variac) |
| Ambient | 25.9°C before the run, 25.6°C during warm-up, 25.3°C at 100%, 25.5°C during the excursion; lab window 24-26°C |
| Warm-up | 10 minutes at 100% (TecLab used 15 before and saw no difference) |
| Temperature method | Thermal-camera hotspot inside the unit, not intake/exhaust air as Cybenetics measures |
| Procedure | 100%, 110% (mandatory 10% safety factor, same as Cybenetics), overload ramp to shutdown, ATX 3.x power excursion at 160/180/200%, teardown |
| Pass lines stated | 12 V ripple: ATX 120 mV, TecLab cut 60 mV, quality line under 30 mV; minor rails cut 35 mV; 12 V voltage: ATX 11.4 V, TecLab cut 11.7 V; Gold 87%, Platinum 89%, Bronze 82% efficiency |

## Results

### 100% load (850 W)

| Measurement | Value |
|---|---|
| 12 V outputs | 12.20, 12.09, 12.18, 12.29, 12.13 V |
| 5 V | 4.96 V |
| 3.3 V | 3.26 V |
| 5VSB | 5.03 V |
| Efficiency | 88.4% (also read as 88.3%) |
| Power factor | "Practically 100%" (number not spoken) |
| 12 V ripple | about 20-21 mV |
| 5 V ripple | 21 mV |
| 3.3 V ripple | about 12 mV |
| 5VSB ripple | Not spoken; the creator only says all rails are "very good" |
| Hotspot | 79-80°C |
| 12VHPWR cable | 33.7°C |

### 110% load (935 W)

| Measurement | Value |
|---|---|
| Voltages | "Very little difference" from 100% (values not spoken) |
| Efficiency | 87.4% (still Gold) |
| 12 V ripple | 20.1 mV |
| 5 V ripple | 21 mV |
| 3.3 V ripple | 12.4 mV average |
| **5VSB ripple** | **15.7 mV** |
| Hotspot | 85°C, then 87.2°C |
| Cable | 35.8°C |
| Power good | 115 ms |

### Overload ramp / OPP

| Load | Over rating | Spoken readings |
|---|---|---|
| 980 W, 1009 W, 1020 W | — | — |
| 1040 W | 22% | — |
| 1060 W | 25% | 12 V ripple 23 mV, then 21-22 mV; efficiency 85.6% ("still Silver") |
| 1089-1090 W | 28% | Voltages OK |
| 1097-1100 W | about 30% | 12 V ripple 23 mV |
| 1123 W | 32% | — |
| 1130 W | 33% | **Shut down**, clean; no damage |
| 1119 W | 33% | Restarted and ran; 12 V ripple 22-23 mV |

### ATX 3.x power excursion

| Test | Target | Spoken readings |
|---|---|---|
| 160% | 1360 W, 10 ms peaks over a 70 ms base at 850 W | Peak read as "1.000 1.300 e 86 W" (the auto-captions cut the number), then "close to 1350" and 1370 W; 114 A peak over 70.8 A base; 12 V held at 12.10 V, 12.16 V between peaks, a minimum of 11.66 V also read out |
| 180% | 1530 W, 1 ms peaks over an 11.5 ms base | 128-129 A average; 1,550 W (1.54 kW); minimum 12 V 12.05 V; ambient 25.5°C |
| 200% | 1700 W, 0.1 ms peaks over a 1.9 ms base | 1,728-1,730 W ("Jackson overshot it"); 144 A; 12 V "practically 12 V", above the 11.7 V and 11.4 V lines |

- Passed all three levels; the creator calls 160% the hardest because of the long 10 ms peaks.
- Not run in this live: hold-up time, inrush, crossload, 90 V input and a hot-box test.

## Other topics covered

- TecLab says it loses money on the lab (240 m² of rooms); only Galax pays the creator; it has no affiliate links and says stores raise prices after a unit passes.
- How a unit earns the seal: TecLab sends the OEM its ripple, power-good and component limits; the Gamdias units went back four times before approval.
- TecLab's own 1300 W unit is on a ship to Brazil; the Brazilian market tops out around 1200-1300 W, and King Power has 1500-1600 W projects coming.
- A Corsair unit on the bench gave more than 90 mV of 12 V ripple: within ATX, outside TecLab's 60 mV line.
- Of about 500 PSUs tested, fewer than 10% stayed as cool as this unit's 80°C, by the creator's count.
- Viewer advice: Galax Omega 650 (made by HHC), Gamemax GX and GX Pro, Gamdias 650, Rise Mode Zeus, Duex Pulse named as units that passed; the Galax TecLab units are made by Sohu (also Gamemax), the first Nidus 850 by CWT.
- Galax RTX 4080 warranty: 3 years, kept after opening the card if nothing is damaged.
- Hoff monitors: one model was withdrawn and a firmware issue was fixed with Pichau; TecLab has not measured any monitor.

## Creator's conclusions

- "Impeccable"; "we can approve it with our eyes closed".
- Gold efficiency even at 110% (87.4%), 12 V ripple 20-23 mV from 100% up to the 33% trip, minor rails 12-21 mV.
- 79-80°C hotspot at 100% is better than "not even 10%" of the units TecLab has tested.
- Clean shutdown at 1130 W (+33%), and a pass at 160%, 180% and 200% excursion with 12 V near 12 V.
- Good parts: Nippon Chemi-Con 105°C primary, TK and solid secondaries, LLC + DC-DC, modular design.

## Relevance to the build

- The builds use the **Cluster 750W** (`analysis/psu.md`), not the 850W tested here.
  That the 750W shares this platform is inference, made weaker by one part difference: video 97 reads a Nichicon primary on the 750W against the Nippon Chemi-Con read here.
- 5VSB ripple open item (47.94 mV on Cybenetics against 13-14 mV at TecLab, sheet 06 and video 97): **left open**.
  This live gives only the 850W's 5VSB at 110%, 15.7 mV, in line with TecLab's 750W figure; it does not test the 750W and so cannot settle the disagreement with Cybenetics.
- The 850W runs hotter than the 750W at TecLab: 79-80°C at 100% and 85-87.2°C at 110%, against 69-71 and 73-75°C in video 97.
  If the 750W shares the platform, the 750W is the cooler choice for a 40°C room (inference).
- Video 97 recalls the Cluster 850W shutting down at "about 1150-1180 W"; this live shows 1130 W.
- Warranty open item: left open; the creator did not know the Cluster's warranty at launch (2024-11).
- Hot-box open item: left open; the run was at 25.3-25.9°C.
