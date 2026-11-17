# 103 · Cooler Master GXIII 850W Gold (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench; Anderson Viana of Cooler Master Brazil joins in person)
- **Title:** REVIEW DA FONTE COOLER MASTER GXIII 850 - O TECLAB NA PAREDE!
- **URL:** https://www.youtube.com/watch?v=X1sZeVFDRwE
- **Date:** 2023-11-10
- **Duration:** 2:23:39
- **Format:** live stream
- **Test starts at:** about 0:38:40 (found in transcript, approximate).
  At 0:38:06 the creator reads the ambient temperature and at 0:38:42 the load goes on at 850 W; he says the run "started at 17:47" (wall clock).
  The 10-minute readings come at about 0:49:40, the 110% step at about 0:55:40, the overload run at about 1:05:00-1:15:00 and the teardown at about 1:55:00-2:20:00.
- **Transcript:** `sources/transcripts/20231110_review-da-fonte-cooler-master-gxiii-850-o-teclab-n_X1sZeVFDRwE/`
- **Caption note:** auto-generated Portuguese captions.
  Most bench readings were shown on screen (oscilloscope, test loader, thermal camera) and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.
  The description only says a large PSU maker contested an earlier result and links Anderson's channels.

## Context: why this is a retest

- An earlier TecLab live tested a GXIII 850 unit that came in **below the Gold efficiency requirement**; TecLab did not approve it, while saying it was well built and otherwise behaved well.
  That earlier live is not in this repo.
- Cooler Master Brazil disputed it as a unit fault and sent two more units, bought from a retailer abroad because the GXIII was not sold in Brazil yet.
  Anderson says the second unit was shipped the day after the first test, so there was no time to alter it.
- Conditions the creator set on camera: the unit is opened and filmed; once the GXIII reaches Brazilian retail (KaBuM, Pichau, Terabyte, Pato Louco), a store-bought unit must be opened to confirm the same parts.
  He adds that an OEM cannot build a one-off "TecLab unit" because it has to produce a minimum lot.
- The failed first unit goes back to Cooler Master so the factory can analyse it; the creator warns that it was already disassembled (solder and thermal interface may have been disturbed).

## Unit under test

| Item | Value |
|---|---|
| Wattage | 850 W |
| Efficiency rating | Gold ("o perfil Essa é gx3 né é gold") |
| Cybenetics | Not in the Cybenetics database at test time (checked live); 80 Plus status not confirmed on air |
| Standard | ATX 3.0 and PCIe 5.0 certified (creator's statement) |
| 12VHPWR | Native, with a **90° connector** at the GPU end; 16 AWG |
| Rail | Single 12 V rail (all 850 W available from one connector, limited only by the cable) |
| Topology | Active PFC, two bridge rectifiers, synchronous rectification on the 12 V (MOSFETs on the PCB underside, no large secondary heatsink), DC-DC module for 5 V and 3.3 V |
| Primary/secondary capacitors | Marked "TK", 105°C, on both sides; the creator thinks TK is Jamicon (about 90% sure, not confirmed), which he places at Capxon level |
| Solid capacitors | Several on the 12 V output and on the modular panel |
| Fan | Yate Loon ("ylon" in the captions), 135 mm, HDB (hydrodynamic bearing, which he equates with FDB) |
| PCB | Single-layer, with wire jumpers for interconnections |
| Modular panel | Linked to the main PCB by wires; busbars on the 12 V output |
| Protections listed | Not read from the box; shutdown under overload observed (see Results) |
| Warranty | **10 years** (Cooler Master message during the live; "on the box") |
| Price | Not sold in Brazil at test time; no price given |
| Sample origin | Sent by Cooler Master, bought at retail abroad; one of two units shipped |

## Test setup

| Item | Value |
|---|---|
| Load | Test loader (electronic load) |
| Input voltage | About 115 V (variac, adjusted from about 118 V; trimmed between 114 and 116 V) |
| Ambient | 24.3°C at start; 25°C at 24 minutes; the lab holds about 25 ± 1°C |
| Warm-up | About 10 minutes at 100% (15 minutes is "the correct" figure, but readings stop changing after 10-15 minutes) |
| Measurements | Efficiency and power factor, ripple per rail, hottest internal point (thermal camera) |
| Procedure | 100%, then 110% with no rest (about 20 minutes total), then overload until shutdown |
| Ripple limits | ATX: 120 mV on 12 V. TecLab cut-off: 60 mV on 12 V, 35 mV on the small rails |
| 110% rule | Engineering 10% safety factor, same as Cybenetics; TecLab is licensed to use the Cybenetics software |
| Temperature method | TecLab reads the internal hotspot; Cybenetics uses the air-in/air-out delta. A small rise from 100% to 110% means the unit is far from collapse |

## Results

### 100% load (850 W, 115 V, 24.3°C)

| Measurement | Value |
|---|---|
| Efficiency | About 87.6% ("with a decent margin" above Gold this time) |
| Power factor | 99.9% |
| 12 V | All 12 V readings very close to each other (DC-DC behaviour); exact values not spoken |
| 12 V ripple | 48 mV |
| 5 V ripple | About 11.8-12 mV |
| 3.3 V ripple | 16.2 mV |
| 5 VSB ripple | 13.6 mV |
| Hottest point | 83-84°C |

### 110% load (935-937 W, 115 V, 25°C)

| Measurement | Value |
|---|---|
| Efficiency | Just below 87% (about 0.8 point lower than at 100%) |
| Power factor | 99.9% |
| Voltages | Very close to 12 V, 5 V and 3.3 V |
| 12 V ripple | 58.5 mV (still under the 60 mV cut-off) |
| 5 V ripple | 16 mV |
| 3.3 V ripple | 26 mV |
| 5 VSB ripple | 16 mV |
| Hottest point | 86°C, then 87-88°C (+3 to 5°C over 100%) |

### Overload until shutdown

| Load | Overload | 12 V ripple | Other readings |
|---|---|---|---|
| About 1000 W | 17-18% | 62 mV | Efficiency 86.1% |
| About 1036 W | 21-22% | 65-67 mV | |
| About 1065 W | about 25% | about 70 mV | |
| About 1100 W | almost 30% | 72 mV | **Shut down** with no noise; restarted on its own |
| 1096 W | 29% | 74-75 mV | Efficiency 83%; power factor lower but above the 90% ATX floor |
| About 1107-1117 W | 30-31% | not spoken | Shut down again (Jackson pushed it a second time) |
| 1090 W | 28% | 76 mV | Running again after the restart |

- The creator suspects the shutdown is thermal protection (OTP) but does not confirm it.
- Ripple never got near 120 mV; he contrasts it with units whose ripple jumps to 250-300 mV at a "resonance" point.
- No hold-up, inrush, transient, crossload, 50°C or 90 V test was run.

## Teardown and build quality

- EMI filter: two X capacitors, four Y capacitors (two on the inlet), two coils, varistor, fuse ("complete EMI stage").
- Power switch does not carry the main current (it drives the PWM circuit).
- Heatsinks anodised purple with fins; the creator compares them with a plain aluminium heatsink from a cheaper unit.
- Two bridge rectifiers, shielded PFC coil, relay plus NTC thermistor for soft start and inrush limiting.
- PFC switches, boost diode, main high-frequency transformer, synchronous rectifiers under the PCB, DC-DC module, fan-control and PFC/PWM control boards.
- Thermal pad from the 12 V synchronous rectification to the case; busbars on the modular panel.
- Underside: many SMD parts, single-layer board.
- Unit-to-unit comparison of the two Cooler Master samples (tested unit vs. the earlier failed one):

| Difference | Tested unit | Earlier unit |
|---|---|---|
| Thermal camera right after the test | About 37°C | 27-28°C |
| Solid capacitors | Same count and capacitance, different sleeve colour (red vs. blue) | |
| EMI coil marking | L1 "2232" | "2248" / "2240" (captions unclear) |
| PFC coil marking | "Lon 2232" | "Lon 2302" |
| Layout | Visibly identical | |

- Jackson's reading: the coil changes may have been an efficiency fix; inductance would need desoldering to measure. The creator asks that units shipped to Brazil match the one that passed.
- Comparison with the GameMax GX850 (tested the day before): the GameMax has a double-layer PCB, no wired connections, SMD switching parts in front of the transformer, a more compact DC-DC and modular-panel capacitors soldered on the main PCB. The creator calls the GameMax "a more modern project".

## Other topics covered

- 0:01-0:05: Pichau Nidus 500 W ("excellent value") and Nidus 850 W ("very well built") recalled; a Pichau "Thunder" line was entering the market.
- 0:05-0:10: correction on an earlier remark: line filtering exists inside the PSU (the EMI stage); what a power strip lacks is real surge protection (fuse → varistors → gas discharge → transorb). Brazilian relay "stabilisers" add micro-surges; a US power conditioner is a different product.
- About 0:16-0:35: Anderson (Cooler Master) asked about a R$ 200 240 mm AIO that beat premium coolers in another creator's test. The creator: possible but very hard; hoses, pump, radiator material, mounting pressure, ambient and leak risk matter; "you get what you pay for". TecLab and Burti are building a controlled heat-source rig for AIO tests.
- XPG Kyber (SuperFrame) follow-up: XPG sent a unit for material analysis after TecLab found wrong capacitor and site information; shutting down by OTP is good, the problem was not holding the load long enough.
- The channel becomes live-only; edited cuts go to a separate channel.
- 80 Plus "is a lot of garbage" in the creator's view; TecLab follows Cybenetics.
- Single vs. multi rail (Jackson): multi-rail groups connectors per OCP rail; single rail is better for overclocking.
- Avoid PCIe Y-splitters; use one cable per GPU input.
- GPU hotspot: keep under about 90°C; NVIDIA cards throttle around 110°C. FurMark is only one test.
- Seasonic: rare in Brazil for about 5 years because prices were not competitive; Rio Touro once sold Seasonic-made units; a cheap Rio Touro with a voltage switch and no active PFC failed at TecLab.
- PSU picks asked live for a Ryzen 7 7600-class CPU plus RTX 4070 Ti: GXIII if available, the GameMax GX850 shown the day before, or the Pichau Nidus; prefer ATX 3.0 for the new connector and low-load efficiency rules.
- 500-650 W value picks asked live: Super Flower, some Cooler Master, Nidus 500, an "LZ XT 650" that did well (captions unclear); "judge a PSU by model, not brand"; Corsair CV disappointed, CX and RM were good.
- Upcoming: GameMax 600 W Gold, Thunder, Manser, Nidus, MSI units donated by viewers; "RAMC" teased as an upcoming project (captions unclear).
- Galax AIOs recommended by the creator (he works for Galax); Galax "Xtreme Tuner" phone app overclocking.
- Long personal history: Corsair hiring, overclocking leagues, Jackson as Galax national support manager.

## Creator's conclusions

- **Approved**: this unit met Gold efficiency with margin, kept ripple under 60 mV even at 110%, held stable voltages and a 99.9% power factor, ran cool for the class (83-88°C hotspot) and shut down instead of failing at about 30% overload.
- Criticism framed as "constructive": a Gold Cooler Master deserves a double-layer PCB and better capacitors (at least Elite or Teapo) than TK, which he believes to be Jamicon.
- The 10-year warranty compensates for those cost choices: "you can buy a GXIII".
- Between this and the GameMax GX850 he would lean to the GameMax on design, but price and warranty (10 years vs. about 3) decide.

## Relevance to the build

- Inference: an 850 W unit is oversized for a 140-310 W GPU plus a ~90 W Ryzen 5 7600-class CPU (roughly 300-450 W at the wall), so it would run at 35-55% load.
- Inference: an 83-88°C hotspot at full load in 24-25°C ambient leaves margin at half load in a 40°C room, but no 50°C or 90 V test was run.
- Inference: 105°C capacitors suit a hot room even if they are not tier-1; the 10-year warranty is the strongest point for Brazilian buyers.
- Not sold in Brazil when tested and no R$ price was given; check that the retail unit matches this one (coil markings above) before relying on this result.
- The earlier unit failed Gold efficiency, so lot variation is possible (both sides recorded: TecLab's first result and Cooler Master's "unit fault" claim).
