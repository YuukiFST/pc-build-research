# 97 · Pichau Cluster 750W (TecLab live test)

- **Channel:** TecLab
- **Title:** TESTE DA FONTE PICHAU CLUSTER 750W - SERÁ QUE EXPLODIU?
- **URL:** https://www.youtube.com/watch?v=sq2mGAlone8
- **Date:** 2025-03-17
- **Duration:** 2:07:07
- **Format:** live stream, with Juninho (Pichau marketing) in the studio
- **Test starts at:** about 53:53, given by the user (approximate); it matches the transcript, where the 100% load readings are read out from 52:49 to about 56:00 and the efficiency at about 53:53.
  The 750 W load itself was applied around 23:14 ("coloca para fritar o pombo"); the unit had run about 20-30 minutes at full load before the readings.
- **Transcript:** `sources/transcripts/20250317_teste-da-fonte-pichau-cluster-750w-sera-que-explod_sq2mGAlone8/`
- **Caption note:** auto-generated Portuguese captions ("Kim Power" = King Power, "Power scur" = power excursion, "riple" / "ripo" = ripple, "TK" = Toshin Kogyo).
  The creator's "uma vergonha" about the temperature is sarcasm for an excellent reading.
  Bench readings shown on screen and not spoken aloud are missing from the transcript.
- **Disclosure:** TecLab advised the OEM on this design; the creator says Pichau pays TecLab nothing. The creator is a Galax representative and calls Pichau a competitor.

## Unit under test

| Item | Value |
|---|---|
| Model | Pichau Cluster 750W |
| Wattage | 750 W |
| Rating | 80 Plus Gold; Cybenetics certified (level not clearly spoken; the captions garble it at 1:42:36) |
| Seal | TecLab seal on the box |
| Standards | "New ATX" (tested against ATX 3.0 power excursion), native 12VHPWR cable |
| OEM | King Power (also makes Duex Pulse) |
| Manufacture date | About November 2024 (sticker on the unit) |
| Topology | Active PFC (boost diode, shielded PFC coil), half-bridge LLC resonant, synchronous rectification for 12 V, DC-DC for 5 V and 3.3 V |
| Primary capacitor | Nichicon 105°C |
| Secondary capacitors | Solid (polymer); Toshin Kogyo (TK) on 5 VSB |
| Fan | 120 mm rifle bearing (box label read on air) |
| Heatsinks | Gold-coloured heatsinks on the bridge rectifier, PFC, half bridge and 12 V rectification |
| EMI and protection parts | Fuse, 4 Y capacitors, 2 X capacitors, 2 EMI coils, varistor, dual bridge rectifier, relay to de-energise the primary, NTC thermistor |
| Modularity | Modular panel (cables detached on air) |
| Cables | 3 SATA cables with 3 connectors each (50 cm to the first, 15 cm between); 1 Molex cable with 3 connectors (same lengths); 24-pin 20+4, 59 cm; 12VHPWR 600 W, 60 cm, 16 AWG; 2 CPU 4+4, 70 cm, 18 AWG; 2 PCIe split 6+2 (4 connectors), 60 cm + 15 cm, 18 AWG |
| Accessories | Carry bag, Brazilian-standard AC cable, cable ties, manual, safety warnings, warranty certificate |
| Warranty | 1 year per the Pichau site at the time; TecLab asked Pichau to consider extending it |
| Price | Not stated |
| Sample origin | Retail unit from Pichau stock (Pichau already paid for the batch) |

## Test setup

- TecLab bench, operator Jackson; oscilloscope and a programmable load for ATX 3.x power excursion.
- Ambient 24.3°C (lab kept at 25°C ±1°C).
- Input 115 V (confirmed on air while reading efficiency).
- Summary procedure only: 100% load, 110% load, ramp to shutdown, then 160/180/200% power excursion; no 10/20/50% steps, hold-up, inrush or crossload in this live (the creator says TecLab does those only for makers).
- Criteria stated: 12 V ripple under 60 mV to pass, under 30 mV is excellence (ATX 120 mV); minor rails under 35 mV (ATX 50 mV); 0.2-point efficiency tolerance; 10% overload mandatory (same as Cybenetics).

## Results

### 100% load (750 W, about 20-30 min)

| Measurement | Value |
|---|---|
| 12 V, 5 V, 5 VSB, 3.3 V | Slightly above nominal, "centesimal" stability (values not spoken) |
| Efficiency | 88.8-88.9% (Gold needs 87%; within tolerance of Platinum) |
| Power factor | 99.6 (0.996) |
| 12 V ripple | 21-22 mV |
| 5 V ripple | 26 mV |
| 3.3 V ripple | 11.5 mV |
| 5 VSB ripple | 13 mV |
| Hotspot (rectification) | 69-71°C |
| Cable temperature | 32°C |

### 110% load (825 W)

| Measurement | Value |
|---|---|
| Voltages | A very small drop, still above nominal |
| Efficiency | "Closer to 89% than 87%" (number not spoken) |
| Power factor | 99.6 (0.996), unchanged |
| 12 V ripple | 23 mV |
| 5 V ripple | 26 mV |
| 3.3 V ripple | under 35 mV (number not spoken) |
| 5 VSB ripple | 14 mV |
| Hotspot | 73-75°C |
| Cable temperature | 35°C |

### Other readings

| Measurement | Value |
|---|---|
| Power-good time | 120 ms (ATX standard per the creator) |
| Efficiency at about 246-250 W | "93" spoken at 1:03:11 (likely an on-screen value; not explained) |
| Cybenetics 12 V ripple (Aris, quoted by the creator) | Under 30 mV, matching TecLab's 25-26 mV figure mentioned at 1:51:05 |

### Overload ramp / OPP

| Load | Over rating | Efficiency | 12 V ripple | 12 V | Note |
|---|---|---|---|---|---|
| 904 W | 20% | 87.8% | 26 mV | 12.15 / 12.12 V | |
| about 905-910 W | 20-21% | — | — | — | First shutdown |
| 922 W | 23% | — | — | — | Restarted and ran |
| 923 W | 23% | above 87% | under 30 mV | — | Clean shutdown, no damage |

### ATX 3.x power excursion

| Test | Target peak | Applied peak | Pulse | Current | 12 V |
|---|---|---|---|---|---|
| 160% | 1200 W | 1234 W, then 1210 W | 10 ms peaks (a 70 ms interval is also mentioned) | — | Fell from 12.2 V to 12.1 V |
| 180% | 1350 W | 1380-1390 W, then 1350 W | 1 ms peak, 11.5 ms base at 62.5 A | 112-113 A peak (112.6 A average) | 12.03 V |
| 200% | 1500 W | 1550 W | 0.1 ms | — | 12.05 V, then 12.02-12.03 V |

- Passed all three excursion levels.
- Hold-up time, transient, crossload, 90 V and hot-box (50°C) tests: not run.

## Teardown and build quality

- Input: switch, fuse, 2 Y capacitors, X capacitor, two EMI coils, a second X capacitor, varistor, dual bridge rectifier with a small gold heatsink, 2 more Y capacitors.
- Shielded PFC coil, PFC switchers and boost diode; relay and thermistor for soft start.
- Half-bridge LLC with the second LLC coil; Nichicon 105°C primary.
- Secondary: synchronous rectification for 12 V, DC-DC module (5 V outer, 3.3 V inner), solid capacitors, TK capacitor on 5 VSB.
- Double-layer PCB with conformal coating on the solder side; copper bars reinforcing the modular panel; several capacitors on the modular panel.
- Verdict on build: "impeccable, nothing to say"; Nichicon primary plus solid secondary.

## Other topics covered

- 00:02:28-00:04:33: Galax plans world-record overclocking with an RTX 5090 D and a Ryzen 9 9950X3D; Brazilian customs (Receita Federal) strike since November delays imports.
- 00:08:41-00:10:45 and 00:25:21-00:41:21: 12VHPWR / 12V-2x6 melting debate.
  The creator says a properly seated connector on a good PSU with a certified cable does not melt; der8auer's case used a non-certified cable its maker later withdrew; Aris (Hardware Busters / Cybenetics) measured RTX 5090 load balancing as fine.
  PCI-SIG allows 150 W per 8-pin Mini-Fit Jr (3 x 12 V pins at about 8.5-9 A each), so 600 W needs four of them; 12V-2x6 has sense pins that report capacity and larger contact area ("H++").
  A 5090 needs 575-600 W; a GPU support bracket is advised for 5080/5090-class cards.
  At 1:39:25: an RTX 5090 load step from 588 W to 1237 W in 302 µs, measured with a PCAT.
- 00:37:03-00:39:12: RTX 5000 missing-ROP units are a warranty case; an RTX 5070 roughly equals an RTX 4070 Super in raster; GT 710 and GT 210 are the best-selling GPUs in Brazil.
- 00:13:56-00:16:59: King Power history: it once made poor PSUs; Aris sent it to TecLab, which asked for no 85°C capacitors, a varistor, no sleeve-bearing fans, 12 V ripple under 60 mV, LLC, DC-DC and properly pasted heatsinks.
  The Galax TecLab Edition is made by a different OEM (see videos 93 and 94).
- 00:18:07-00:22:14: an OEM's minimum order is about 1000 units; component swaps after approval are the main risk (the MSI 650 W with an 85°C Sheng X capacitor replacing a 105°C Teapo); 80 Plus does not list internals.
- 00:42:21-01:16:44: warranty debate.
  Pichau gives 1 year; the Nidus 850 also started at 1 year and was raised after 8 months.
  Galax gives 3 years on small units and 5 years on the GLX models.
  The creator and Juninho argue that warranty length does not prove quality (Juninho's Seasonic-made XFX Gold ran 13 years on a 1-year warranty).
- 00:44:24-00:48:42: judge PSUs by model, not brand: Rise Mode Zeus good versus Atomic poor; Corsair CV had 90+ mV ripple; CWT made the Pichau Nidus 850 and Corsair's HX; Seasonic has limited production capacity.
- 00:49:43: Pichau's Voyager One case mold cost "almost R$ 1 million".
- 01:17:44: the creator knows only Clamper as a good surge-protector brand in Brazil; NHS plans one.
- 01:42:36: no Cluster 500 W or 650 W yet, because reaching Cybenetics Gold at low wattage raises cost.
- 01:57:12: the Cluster 850 W was tested earlier and shut down at about 1150-1180 W; Duex Pulse shares the OEM.
- 01:58:15-02:01:21: an EVGA 1200 W P2 (2018) or a 10-year-old Corsair RM1000 is fine for an RTX 3080-class card but not recommended for an RTX 5080/5090; suggested new-ATX 1000 W units: Galax 1000/1200, Pichau Genesis, Rise Mode 1000, Duex Pulse 1000.
- 01:23:01: an old-standard PSU is OK for an RTX 5080 if it is good and the cable is well seated; the 5090 is the case that needs the new standard.
- 02:03:25: the i7 14700K is a better buy than the i9 14900K.
- 01:16:44: TecLab earns about R$ 800-1,000 per month from YouTube.

## Creator's conclusions

- Approved "with much dignity"; "impeccable".
- Efficiency 88.8-88.9% at full load, closer to Platinum than to its Gold label.
- 12 V ripple 21-23 mV at 100-110%, under TecLab's 30 mV excellence line; minor rails 11.5-26 mV.
- Hotspot only 69-75°C at 100-110%, "impressive" cooling.
- 23% power reserve with a clean shutdown, ripple under 30 mV and efficiency still above 87% at the trip.
- Passed ATX 3.x power excursion at 160%, 180% and 200% with 12 V never below 12.02 V.
- The only negative raised by viewers is the 1-year warranty, which the creator says does not change the technical verdict.

## Relevance to the build

- Inference: 750 W fits a 1080p/1440p build with a 140-310 W GPU and a Ryzen 5 7600-class CPU (roughly 300-450 W DC load) with wide margin; it would run at 40-60% load.
- The 69-75°C hotspot at 100-110% load in a 24°C room is the lowest of the TecLab units in videos 93-97, a good sign for a 40°C room; no hot-box test was run (inference).
- Native 12VHPWR cable plus two split PCIe cables covers both new and old GPUs.
- Risk: only 1 year of warranty in Brazil at the time (March 2025); check whether Pichau extended it and check the current price.
- The rifle-bearing fan is a step below the fluid-dynamic fans of the Galax TecLab and Gamdias units (videos 93-95); the creator calls it acceptable.
