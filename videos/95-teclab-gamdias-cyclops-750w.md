# 95 · Gamdias Cyclops 750B 750W (TecLab live test)

- **Channel:** TecLab
- **Title:** REVIEW FONTE GAMDIAS 750W! A PRIMEIRA COM O SELO DE APROVAÇÃO TECLAB!
- **URL:** https://www.youtube.com/watch?v=tSf6jrDfllA
- **Date:** 2024-03-29
- **Duration:** 1:14:21
- **Format:** live stream
- **Test starts at:** 29:00 given by the user.
  The transcript shows the 748-750 W load applied at about 26:54 and the first ripple reading at about 27:55; 29:00 is when the creator comments on the stabilising efficiency.
  The 15-minute 100% load reading is taken at about 36:10.
- **Transcript:** `sources/transcripts/20240329_review-fonte-gamdias-750w-a-primeira-com-o-selo-de_tSf6jrDfllA/`
- **Caption note:** auto-generated Portuguese captions ("Ciclops", "Gâjas" / "Gandias" = Gamdias, "ripol" = ripple, "Sheng X" / "Xen X" = a Chinese capacitor maker, "Teapo" / "TAP" = Teapo).
  Bench readings shown on screen and not spoken aloud are missing from the transcript.

## Unit under test

| Item | Value |
|---|---|
| Model | Gamdias Cyclops 750B (line also has 550 W and 650 W; RGB-fan version also offered; six models launched in total) |
| Wattage | 750 W (chosen by a chat vote over the 550 W) |
| Rating | 80 Plus Bronze; certified by Cybenetics (the Cybenetics badge is not on this batch's box) |
| TecLab seal | First PSU sold in Brazil with the TecLab approval seal on the box |
| OEM | Max Power (also makes Intel-qualified products, per the creator) |
| Topology | Active PFC (boost) with two switchers, double forward (not LLC, not half bridge), DC-DC for 3.3 V and 5 V |
| Primary capacitor | Teapo, 105°C |
| Secondary capacitors | All Teapo, many solid (polymer) capacitors; no Sheng X found in this unit, although Gamdias said a batch used Sheng X |
| Fan | Hydraulic / fluid dynamic bearing (box says "DC brushless"); brand garbled by the captions ("Shing Shing") |
| Protections | Varistor (surge), thermistor (NTC), relay to disconnect the primary; OPP shuts down cleanly (see Results) |
| EMI filter | Present but missing two Y capacitors (the only criticism) |
| Modularity | Non-modular, native flat black cables, soldered to the PCB |
| Cables | 2x CPU 4+4 (68 cm, one with a 15 cm split), 1x PCIe 6+2 plus a split 6+2 (3 PCIe connectors, 55 cm), 1x Molex cable with 3 connectors, 2x SATA cables with 3 connectors each, 24-pin 55 cm; 18 AWG |
| Cooling | Heatsink with thermal paste on the bridge rectifier; large heatsinks; single-layer PCB with SMD parts on the top side |
| Warranty | 3 years |
| Accessories | Bubble wrap only; no gloves, screwdriver or Portuguese power cable |
| Price | Promised "under R$ 400"; announced in the live at R$ 339 (also R$ 336 seen), March 2024, launch promo |
| Retailers | Kabum, Terabyte, Pichau, Pato Louco, available from the following Monday |
| Sample origin | Sealed final retail unit (serial ending 46), not a sample |

## Test setup

- TecLab bench, operators Jackson and Burt; Paulo noted readings on paper.
- Room ambient 25°C ±1°C, held constant.
- Input 115 V (adjusted between 114.6 and 115.8 V); the creator says 115 V is the harshest case and TecLab does not test at 230 V, which draws about half the current.
- 15 minutes at 100% load (the 80 Plus duration) before the readings, then 110% load, then a ramp to shutdown.
- TecLab criteria stated: efficiency at or above the label (Bronze = 82%), with 0.2-point tolerance; 12 V ripple under 60 mV to approve (63-64 mV still passes), under 30 mV is "great"; minor rails under 35 mV (ATX limit 50 mV; ATX 12 V limit 120 mV); 12 V should stay above 11.7 V (ATX allows 11.4 V); 10% overload is mandatory engineering margin (Cybenetics uses the same); shutdown after 20% overload is the target.
- A full written report ("laudo") was promised for teclab.net.br.

## Results

### 100% load (750 W, 115 V, after 15 min)

| Measurement | Value |
|---|---|
| 12 V (four readings) | 12.15 / 12.2x / 12.17 / 12.18 V (the captions run two numbers together, "12.24.17"; the second is 12.2 or 12.24) |
| 5 V | 5.04 V |
| 5 VSB | 5.03 V |
| 3.3 V | 3.38 V |
| Power factor | 99.99 (0.9999) |
| Efficiency | 84.85% (fluctuating 84.8-84.9%; 85% at 115.8 V, 84.9% at 114.9 V; 86% while cold) |
| 12 V ripple | 34.9 mV (32 mV while cold) |
| 5 V ripple | 19.7 mV (18 mV while cold) |
| 3.3 V ripple | 15.5 mV (14-15 mV while cold) |
| 5 VSB ripple | 19.1 mV (20 mV while cold) |
| Cable temperature | 36.6°C |
| Hotspot temperature | 92°C |

### 110% load (825 W)

| Measurement | Value |
|---|---|
| 12 V | 12.15 / 12.20 / 12.16 / 12.16 V |
| 5 V / 5 VSB / 3.3 V | 5.04 / 5.03 / 3.38 V |
| Efficiency | 84.1% at 115 V |
| 12 V ripple | 42 mV |
| 5 V ripple | 21.5 mV |
| 3.3 V ripple | 16-17 mV |
| 5 VSB ripple | 20.8-21 mV |
| Cable temperature | 37.1-38.8°C |
| Hotspot temperature | 102-105°C (105°C the hottest seen) |

### Overload ramp / OPP

| Load | Over rating | Observation |
|---|---|---|
| 880 W | 17% | Running |
| 900 W | 20% | 12 V ripple 49 mV, voltages held |
| 917 W | 22% | Voltages held |
| 921 W | 23% | Shutdown, ripple about 50 mV at the trip; no damage |
| Restart | — | Came back on and ran at 882 W |

- Hold-up time, transient, crossload, 90 V and hot-box (50°C) tests: not run in this live.

## Teardown and build quality

- Full EMI filter components seen: X capacitor, coils, Y capacitor (under glue), varistor, relay; only one blue Y capacitor where two more were expected; TecLab asks for two extra Y capacitors in future batches.
- Bridge rectifier on a heatsink with thermal paste.
- Teapo 105°C primary capacitor; all-Teapo secondary with many solid capacitors; DC-DC minor rails with solid capacitors.
- Large heatsinks, single-layer PCB "almost perfect" per Jackson; no comment of bad soldering.
- Some viewers would object to the unshielded coil; the creator says it met spec, so it does not matter.

## Other topics covered

- 00:01:04: the first Galax TecLab Edition 900 W sample was shown (black PSU, white cables, final design, only the colour to change); TecLab chose 900 W because no 900 W units existed on the market (see video 93).
- 00:05:11: the Gamdias unit went back to the factory four times for fixes before approval; if a retail batch fails, TecLab says it will report it.
- 00:06:11: the creator works as a Galax representative; Gamdias is not his brand.
- 00:07:14: "Cybenetics is real, 80 Plus is garbage to me."
- 00:09:15-00:11:18: teclab.net.br will host each seal report and a forum for warranty complaints and feedback; partner mention of Adrenaline.
- 00:14:23-00:19:31 and 00:53:40-00:57:48: capacitor discussion.
  Past cases: a Kiber PSU sold different from the reviewed one; an MSI PSU swapped a 105°C capacitor for a worse 85°C one.
  TecLab bought an ESR/capacitor tester; primary bulk capacitors need an hour charged at 600 V for a rigorous test.
  Sheng X: the creator says it is the world's largest capacitor maker (about 4 billion per year), makes capacitors for Panasonic, Rubycon and Toshin Kogyo (TK, 2023 strategic cooperation), and appeared in the secondary of about 20 PSU brands TecLab tested; Aris (Cybenetics / TechPowerUp) is redoing his capacitor tier list after TecLab's input.
  Sheng X in the secondary is acceptable; Teapo in the secondary is not bad (also used by GameMax).
- 00:12:20: GameMax ships gloves and a screwdriver and is "doing excellent work".
- 00:25:52: TecLab has 10 years of public PSU testing; the market has improved and non-compliant brands are disappearing.
- 01:10:04: Super Flower Leadex III 750 W is a brand TecLab likes.
- 01:11:04: the Galax Omega PSU will be sold only at Pichau, which bought the whole stock.

## Creator's conclusions

- Approved with the TecLab seal; "excellent result, impeccable for the price".
- Efficiency 84.85% at full load against the 82% Bronze target: would pass Silver with the 0.2-point tolerance, so Gamdias under-rated it.
- Ripple close to TecLab's 30 mV "great" line at 100% and under 60 mV even at 110%; voltages practically identical at 100% and 110%.
- 23% power reserve with a clean shutdown, which is what TecLab asked the maker for.
- Only criticism: two missing Y capacitors in the EMI filter.
- "Not the best PSU on the market, but one of the best buys"; at R$ 339 it "should sell out" and is hard to compete with.

## Relevance to the build

- Inference: 750 W covers a 140-310 W GPU plus a Ryzen 5 7600-class CPU with wide margin (system DC load roughly 300-450 W), so this unit would run around 40-60% load, far below the 100% and 110% tested.
- The 105°C hotspot at 110% load in a 25°C room is the number to watch for a 40°C room; at this build's load the margin should be large (inference).
- No hot-box (50°C) or 90 V data in this live.
- Non-modular with a single PCIe cable plus split: fine for GPUs with one or two 8-pin inputs; no 12VHPWR / 12V-2x6 connector (inference from the cable list).
- At R$ 339 (March 2024 promo) it was a strong budget choice in Brazil; check current price.
