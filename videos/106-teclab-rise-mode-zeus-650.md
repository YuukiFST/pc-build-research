# 106 · Rise Mode Zeus 650 Bronze (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench)
- **Title:** REVIEW DA FONTE RISE 650W E O INACREDITÁVEL SELO "CHORA NA LINGUIÇA"
- **URL:** https://www.youtube.com/watch?v=C98_Rj2hnl0
- **Date:** 2024-05-31
- **Duration:** 1:02:13
- **Format:** live stream (short, opened without notice on a holiday)
- **Test starts at:** about 0:14:45 (found in transcript, approximate).
  At 0:14:45 the unit powers on at 614 W and is set to 650 W; at 0:15:38 the ambient is read.
  The 100% readings come at about 0:25:50-0:31:50, 110% at about 0:32:20-0:35:30, the overload run at about 0:39:20-0:42:00 and the teardown at about 0:43:00-1:02:00.
- **Transcript:** `sources/transcripts/20240531_review-da-fonte-rise-650w-e-o-inacreditavel-selo-c_C98_Rj2hnl0/`
- **Caption note:** auto-generated Portuguese captions; the model name comes out as "Zeus", "zeos" and "museus".
  Most bench readings were shown on screen (oscilloscope, test loader, thermal camera) and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.
- **Seal note:** the box carries the TecLab approval seal and a **"Chora na linguiça"** seal (TecLab slang for a unit that did a great job). This is an approval seal, not a "lixo total" (garbage) seal.

## Unit under test

| Item | Value |
|---|---|
| Model | Rise Mode Zeus 650 Bronze |
| Wattage | 650 W |
| Efficiency rating | None. "Bronze" is part of the name; no 80 Plus or Cybenetics certification. The owner told TecLab he only wants TecLab approval |
| Range | Four final models received: 550 W "Bronze", 650 W "Bronze", and two higher models named "Platinum" (the captions garble the wattages; 1000 W is heard) |
| Standard | ATX (no ATX 3.0 or PCIe 5.0 mentioned) |
| Modularity | Fully modular; separate modular panel |
| OEM | King Power, per the creator (also building for other Brazilian brands) |
| Topology | Active PFC, double forward with DC-DC for 5 V and 3.3 V |
| Primary capacitor | **Nippon Chemi-Con, 105°C** |
| Secondary capacitors | ChengX |
| Fan | Hydrodynamic bearing (contractual with TecLab); label read as "EFS-12E..." |
| Protections | Varistor, fuse, NTC thermistor for inrush; OPP/shutdown observed (see Results) |
| Serial number | None on this sample; Rise says its global warranty only requires an intact seal |
| Accessories | Portuguese manual, velvet bag, cable ties, Portuguese-plug power cable |
| Warranty | Not stated; the creator did not know it |
| Price | Not known; Rise prices are "very aggressive". Sold at KaBuM, in about 60 days (owner Eduardo in the chat) |
| Sample origin | Final retail-version samples sent by Rise Mode (DHL); an earlier 650 W prototype went back and forth several times |

### Cables

| Cable | Connectors | Length | Gauge |
|---|---|---|---|
| ATX 24-pin | 1 | 50 cm | 18 AWG |
| CPU EPS | 1x 4+4-pin | 55 cm | 18 AWG |
| PCIe (individual) | 1x 6+2-pin | 60 cm | 18 AWG |
| PCIe (split) | 2x 6+2-pin | 50 cm + 15 cm | 18 AWG |
| SATA | 2 cables, 3 connectors each | First connector at about 40-45 cm (captions: "40 5 cm"), then 15 cm | not spoken |
| Molex | 1 cable, 3 connectors | Same as SATA, 15 cm between | not spoken |

## Test setup

| Item | Value |
|---|---|
| Load | Test loader (electronic load) |
| Input voltage | 115 V (variac; drifts to 113 V under load and is reset) |
| Ambient | 24.9°C at start, 24.8°C at the 100% reading, 24.7°C at 110% |
| Warm-up | About 10 minutes at 100% |
| Measurements | Efficiency and power factor, ripple per rail, hotspot (thermal camera) |
| Procedure | 100%, 110% (10% safety margin), cool-down, then overload until shutdown |
| Ripple limits | ATX: 120 mV on 12 V, 50 mV on small rails. TecLab cut-off: 60 mV on 12 V, 35 mV on small rails |
| Bronze reference | 82% |

## Results

### 100% load (650.2 W, 115 V, 24.8°C)

| Measurement | Value |
|---|---|
| Efficiency | 83% ("closer to Silver than Bronze") |
| Power factor | 99.6% |
| Voltages | All very close to 12 V, 5 V and 3.3 V (DC-DC) |
| 12 V ripple | About 16 mV |
| 5 V ripple | 14.5 mV |
| 3.3 V ripple | 23 mV |
| 5 VSB ripple | 26 mV |
| Hotspot | 92-94°C |

### 110% load (715 W, 115 V, 24.7°C)

| Measurement | Value |
|---|---|
| Efficiency | At least 82% (Bronze level held) |
| Power factor | 99.6% |
| Voltages | Practically unchanged |
| 12 V ripple | 20.5 mV |
| 5 V ripple | Under half of 35 mV; value not spoken |
| 3.3 V ripple | 25 mV |
| 5 VSB ripple | Slightly worse, still under 35 mV |
| Hotspot | 102-103°C |

### Overload until shutdown

| Load | Overload | 12 V ripple | Notes |
|---|---|---|---|
| 772 W | 18% | 23-24 mV | A "36" was read first, then corrected as the 5 V rail |
| 807 W | 24% | 32 mV | |
| 812 W | 25% | not spoken | **Shut down**, restarted on its own |
| 807 W | 24% | 37-39 mV, then about 50 mV | Ripple waveform changing just before shutdown |
| 808-812 W | 24-25% | 43 mV | Shut down at 812 W at least twice; no damage |

- No hold-up, inrush, transient, crossload, 50°C or 90 V test was run.

## Teardown and build quality

- EMI: two Y and one X capacitor at the inlet, varistor, fuse, two coils, another X capacitor and two more Y capacitors: complete EMI stage.
- Bridge rectifier mounted on the primary heatsink with grey thermal paste.
- PFC coil, two PFC boost switches, primary switches; Nippon Chemi-Con 105°C bulk capacitor.
- DC-DC for 5 V and 3.3 V; ChengX secondary capacitors.
- Separate modular panel wired to the main board; tidy solder; insulation sheet under the PCB.
- The final unit's layout and fan area differ from the earlier prototype (which carried a misspelled TecLab logo).

## Other topics covered

- Conflict of interest stated by the creator: he works for Galax, whose Omega 650 (Cybenetics Bronze, HKC-made) competes with this unit; the Gamdias Cyclops 650 also carries the TecLab seal.
- TecLab-seal units so far: five Galax, three Gamdias, Rise Mode, GJ, Duex; TecLab-branded PSUs are being built by Sorhu, not King Power.
- A recent Aerocool unit (captions: "Dourado") promised Gold, did not deliver it, had 5 VSB ripple above 70 mV (ATX allows 50 mV) and only 6 months of warranty: not approved.
- Seal rules: a sealed model may only keep or improve its parts; examples of changed or misreported products: MSI (viewer André found an 85°C ChengX primary replacing a 105°C Teapo, spread through PC Build Wizard on X) and XPG Kyber.
- ChengX: the creator shows ChengX documents; it makes capacitors for Panasonic, Rubycon and TK and supplies HKC (Galax), Sorhu (GameMax), Great Wall (Corsair), Delta and others. Good on the secondary (lead time), not good on the primary. Ares (Cybenetics) is redoing his capacitor tier list partly because of TecLab's observations.
- 105°C capacitors are a TecLab requirement for Brazil; Arrhenius rule: every 10°C cooler doubles capacitor life.
- UPS question (Jackson): below 100 V a UPS switches to battery; an online, pure-sine-wave UPS is recommended because active PFC needs a clean sine.
- Rise Mode previously sold the "Atomic" line, which never passed.
- The GameMax 650 had sold out.

## Creator's conclusions

- **Approved; "deserves our seal"** and "chorou na linguiça": efficiency above the Bronze it names (83% at 100%), very low ripple (about 16-20 mV on 12 V), 99.6% power factor, a comfortable hotspot and a clean shutdown at 812 W (25% overload).
- Good parts for the class: Nippon Chemi-Con 105°C primary, varistor, inrush thermistor, DC-DC, hydrodynamic fan; ChengX on the secondary is acceptable.
- "Can easily be recommended"; expected to "shake the market" given Rise's prices.
- Caveats: one sample, no serial number on it; when retail units reach KaBuM, one must be bought and checked.

## Relevance to the build

- Inference: 650 W suits a 140-310 W GPU plus a ~90 W Ryzen 5 7600-class CPU (about 300-450 W), around 50-70% load.
- Inference: a 105°C Japanese primary capacitor and very low ripple are good signs for a 40°C room, but the hotspot already read 92-94°C at full load in 25°C ambient and no hot-box test was run, so keep the load well under 100%.
- Inference: OPP at about 812 W leaves only a 25% margin; fine for this build, tight for a 300 W+ GPU with transient spikes.
- No certification, ATX 3.0 or 12V-2x6 connector: an RTX 40/50 card would need an adapter.
- Price and warranty were not given; check KaBuM before buying, and prefer a unit whose internals match this teardown.
- Related: video 138 covers the Rise Mode Elektra 650 W.
