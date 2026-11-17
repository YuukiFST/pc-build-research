# 127 · Montech Beta 650W (TecLab live test)

- **Channel:** TecLab (Ronaldo Buassali, Jackson on the bench)
- **Title:** REVIEW DA FONTE MONTECH BETA 650W! CHEGANDO NO MERCADO. SERÁ QUE PRESTA?
- **URL:** https://www.youtube.com/watch?v=gieQLlV18J4
- **Date:** 2023-12-05
- **Duration:** 1:44:15
- **Format:** live stream
- **Test starts at:** about 00:39:40 (found in transcript, approximate: the bench was still off at 00:37:22 and "4 minutes" had elapsed at 00:43:41). The unit is unboxed at about 00:19:06; stabilized 100% readings at 00:51:40, 110% at 00:54:48, overload at 01:06:21.
- **Transcript:** `sources/transcripts/20231205_review-da-fonte-montech-beta-650w-chegando-no-merc_gieQLlV18J4/`
- **Caption note:** auto-generated Portuguese. The first 15 minutes are a talk on case airflow and fan physics. Some on-screen readings were not spoken; the fan brand is mangled ("onua").

## Unit under test

| Spec | Value | Source / note |
|---|---|---|
| Model | Montech Beta 650 W (a white version also exists) | 00:20:44 |
| Rating | 80 Plus Bronze | 00:20:44 |
| Box claims | 24/7 operation, silent fan, "Japanese main capacitors", Intel and AMD compatible | 00:21:26 |
| Platform | simple design, Ronaldo guesses CWT-like | 01:19:14 |
| ATX 3.x / 12VHPWR | no (not mentioned) | |
| Modularity | non-modular; only the 24-pin is sleeved, the rest are bare coloured wires | 00:24:30 |
| Topology | active PFC, group regulation, 3.3 V derived from the 5 V rail (no DC-DC, no LLC) | 01:21:10 |
| Primary capacitor | Nichicon, 105°C | 01:19:33 |
| Secondary capacitors | "Sheng X" (captioned; likely ChengX, inference), low-cost | 01:19:46, 01:22:00 |
| PFC coil | shielded | 01:19:33 |
| Fan | 120 mm sleeve bearing; brand captioned "onua", the same make MSI uses; Ronaldo calls it a good brand | 01:18:44 |
| PCB | single layer | 01:19:02 |
| Protections | MOV, fuse, NTC thermistor; no temperature sensor seen; shut down only after 12 V collapsed (see overload) | 01:20:25, 01:22:45 |
| Cables | one PCIe cable with a split (2 connectors), criticized as one cable short for 650 W; split PCIe cable reached 36°C at 100% | 01:23:13, 00:53:50 |
| Power cord | Brazilian-standard cord included | 00:24:22 |
| Seal and serial | no factory seal on the box; serial on the unit (ending 148) differs from the box serial, spotted by a viewer | 00:23:51, 00:35:04 |
| Warranty | 3 years (printed on the box) | 01:18:21 |
| Price in R$ | not given; "aggressive prices" | 00:21:10 |
| Sample origin | bought at the Terabyte store and sent by Guilherme (Giga Games channel) | 00:19:18, 01:31:34 |

## Test setup

| Item | Value |
|---|---|
| Ambient | 25.8°C (TecLab holds 25 ± 1°C) |
| Input | 115 V |
| Profile | 100% (650 W) for 10+ minutes, 110% (715 W), then stepped overload until shutdown |
| Hotspot | thermal camera, plus cable temperatures |
| Cut-offs (TecLab) | 12 V not below 11.7 V (ATX 11.4 V); 12 V ripple 60 mV (good below 30 mV; ATX 120 mV); minor rails 35 mV (ATX 50 mV) |

## Results

### 100% load (650 W, 115 V, 25.8°C)

| Reading | Value |
|---|---|
| 12 V / 5 V / 3.3 V / 5VSB | all stable, 12 V "a bit below 12 V", around 11.85 V, all above 11.7 V |
| Efficiency | 83.8-83.9% (between Bronze and Silver) |
| Power factor | 99.6% |
| 12 V ripple | 52-53 mV (under TecLab's 60 mV, above the 30 mV "very good" mark) |
| 5 V ripple | 14 mV |
| 3.3 V ripple | 12 mV |
| 5VSB ripple | 25-26 mV (worst minor rail) |
| Cable temperature | 36°C (split PCIe cable) |
| Hotspot | 122°C |

### 110% load (715 W, 115 V)

| Reading | Value |
|---|---|
| Worst 12 V | 11.77 V |
| Efficiency | still Bronze |
| 12 V ripple | 68-69 mV (above TecLab's 60 mV, accepted for an overload step) |
| 5 V / 3.3 V ripple | "great" |
| 5VSB ripple | worst rail, still within TecLab's cut-off |
| Cable temperature | 39°C |
| Hotspot | 124-125°C |

### Overload ramp (115 V)

| Load | % over rating | Reading |
|---|---|---|
| 830-850 W | 25-31% | still within ATX limits; efficiency still at the 80 Plus line; 12 V above 11.4 V |
| 842 W | 30% | 12 V ripple reached the ATX 120 mV limit |
| 860 W | 32% | ripple high; 12 V fell below 11.3 V and the unit lost regulation |
| Next step | | shut down with 12 V at about 10.x V |
| After the trip | | alive; restarted and carried 820 W |
| Reserve | about 25-27% within ATX limits | |

The unit lost control before it shut down: TecLab wants a shutdown before the voltages leave the ATX window, but this does not fail the unit.
No 90 V, hold-up, transient or crossload test was run.

## Teardown and build quality

- Input: complete EMI filter (two plus two capacitors), MOV beside the coil and Y capacitors, fuse, NTC thermistor.
- Bridge rectifier heatsink screwed on (unlike a unit with a glued heatsink seen before), but with white thermal paste and no extended fins; Ronaldo thinks better heatsinking there would lower the high temperature cheaply.
- Shielded PFC coil, Nichicon 105°C bulk capacitor.
- Group-regulated secondary with "Sheng X" low-cost capacitors, small heatsinks, single-layer PCB, soldering OK.
- "A very simple design aimed at low cost."

## Other topics covered

- 00:00:43 Case airflow: comparing cases with different stock fans conflates fan and chassis; 2°C ambient differences matter; dual ball bearing fans are louder but durable; TechPowerUp's 35 dB normalization and use of Unigine Heaven for GPU overclocking are questioned. Galax cases are planned without fans to cut price.
- 00:22:01 "Japanese capacitor" is a loose label: JonnyGuru told Ronaldo many such parts are made in Malaysia or elsewhere; tier and build quality matter more than origin.
- 00:29:55 Coil whine is audible but not a defect; a hissing capacitor is more worrying.
- 00:31:02 Chat: efficiency peaks near 50% load; a Platinum unit is about 89% at 100% and 92% at 50% on 115 V; Platinum/Titanium units below 500 W barely exist because the market moved to 600-650 W (Galax had more orders for 650 W than 500 W).
- 00:39:41 A 10-year-old EVGA SuperNova G2 750 at 300-400 W can keep running; check 12 V in software and replace below 11.6-11.7 V.
- 00:47:01 The Super Flower 1000 W tested earlier was good, but later lots are unknown.
- 00:50:04 A Gigabyte 750 W lot was reported defective worldwide, but TecLab's retail unit was fine.
- 01:28:35 GameMax GP650 units vary in build; the newer GameMax GX line lists components and is Cybenetics certified.
- 01:33:02 Warranty depends on the unit serial; box and unit serials must match the invoice.
- 01:39:22 For a CX450 replacement: the older Pichau Nidus 500 (CWT, Cybenetics certified) did well; 450 W units are disappearing.

## Creator's conclusions

- Approved as a value unit: "it does what it promises", not "it is good".
- Positives: efficiency with margin even at 110%, power factor above 99%, balanced voltages around 11.85 V, ripple under ATX and TecLab limits (52-53 mV at 100%, 68-69 mV at 110%), adequate sizing with about 25% reserve.
- Negatives: high temperature (122-125°C hotspot) that better rectifier cooling could fix; only one split PCIe cable; serial on the unit not matching the box; no seal on the box; loss of regulation before the shutdown in the overload test.

## Relevance to the build

- Inference: the 122-125°C hotspot at 25°C ambient is the main problem for a 40°C room; at full load that becomes roughly 137-140°C, which ages capacitors quickly (Arrhenius rule, as TecLab explains).
- Inference: with a single split PCIe cable it suits GPUs of about 220 W or less; a 280-310 W card wants two separate PCIe cables.
- Inference: for this user, a unit with lower hotspot temperature and DC-DC regulation (for example the Galax GL650S line or a Gold-class unit) is the better pick at a similar price.
