# 107 · Pichau Nidus 650L Bronze (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench)
- **Title:** REVIEW FONTE PICHAU NIDUS 650L - SERÁ QUE VAI EXPLODIR?
- **URL:** https://www.youtube.com/watch?v=zulthZhVJao
- **Date:** 2023-11-13
- **Duration:** 1:37:33
- **Format:** live stream
- **Test starts at:** about 0:27:00 (found in transcript, approximate).
  At 0:25:22 the serial number is shown and cables connected; at 0:27:07 the unit starts at 607 W and is set to 650 W; the creator says the run started at "18:39, 18:40" (wall clock).
  The 100% readings come at about 0:30:00 and 0:39:45-0:44:00, 110% at about 0:44:10-0:47:40, the overload run at about 0:54:00-0:58:00 and the teardown at about 1:05:00-1:19:00.
- **Transcript:** `sources/transcripts/20231113_review-fonte-pichau-nidus-650l-sera-que-vai-explod_zulthZhVJao/`
- **Caption note:** auto-generated Portuguese captions.
  Most bench readings were shown on screen (oscilloscope, test loader, thermal camera) and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.
  The stream lost audio and video briefly during the teardown.

## Unit under test

| Item | Value |
|---|---|
| Model | Pichau Nidus 650L ("Nidus Helix" read on the box; "L" = Light, the entry line per Pichau's Gabriel in the chat) |
| Wattage | 650 W |
| Efficiency rating | 80 Plus Bronze (82% required). Not Cybenetics-certified, unlike the earlier Nidus 500 and 850 |
| Standard | ATX (no ATX 3.0 or PCIe 5.0 mentioned) |
| Modularity | Non-modular, flat cables |
| OEM | Unknown to the creator; not the OEM of the earlier Nidus units |
| Topology | Active PFC; **not DC-DC**, although the voltages were so stable he first assumed it was |
| Primary capacitor | **Nichicon, 105°C** (tier 1) |
| Secondary capacitors | "Hankong" / "Hanje con" (spelling unclear in the captions), 105°C, unknown low-cost brand; only a Clube do Hardware thread mentions it |
| Fan | Closed-frame, bearing unknown; the creator guesses rifle bearing and will ask Pichau |
| Fan control | Temperature sensor glued to the heatsink |
| PCB | Dual-layer, SMD parts on both sides; insulation sheet and standoffs under the board |
| Protections | Inrush NTC thermistor present; OPP/shutdown observed. Varistor: the creator first lists "varistor present" and later criticises "the lack of a varistor"; the transcript contradicts itself |
| Manufacture date | August 2023 (label); shipped by sea, about 60 days |
| Warranty | Unknown on air; viewers (Giga Games, Marcelo Neves) complain it is short and say other brands give at least 3 years |
| Price | Not known by the creator |
| Sample origin | Retail unit with the Pichau seal, provided by Giga Games |

### Cables

| Cable | Connectors | Length |
|---|---|---|
| ATX 24-pin | 1 | 55 cm (box) |
| CPU EPS | 2 (8-pin, one as 4+4 split) | 65 cm and 55 cm (box; captions unclear which is which) |
| PCIe | 2x 6+2-pin | not spoken |
| SATA | 7 connectors | 45 cm + 15 cm + 15 cm (75 cm total) |
| Molex | 2x 4-pin | not spoken |

## Test setup

| Item | Value |
|---|---|
| Load | Test loader (electronic load) |
| Input voltage | 115 V |
| Ambient | 25.5°C |
| Warm-up | About 10-13 minutes at 100% |
| Measurements | Efficiency and power factor, ripple per rail, hotspot (thermal camera) |
| Procedure | 100%, 110% without cooling, cool-down, then overload until shutdown |
| Ripple limits | ATX: 120 mV on 12 V, 50 mV on small rails. TecLab cut-off: 60 mV on 12 V, 35 mV on small rails |
| Voltage cut-off | TecLab: 12 V must stay above 11.7 V |
| Efficiency tolerance | Bronze needs 82%; TecLab accepts down to 81.8% for unit variation |
| Environment chamber | TecLab owns a chamber that reaches 60-65°C (cost "not less than R$ 50,000"); **not used** in this test |

## Results

### 100% load (650.6 W, 115 V, 25.5°C)

| Measurement | Value |
|---|---|
| Efficiency at start | 82.4% |
| Efficiency after warm-up | 82.1-82.2% (about 82.15%) |
| Power factor | 99.6% |
| 12 V | Worst reading 12.02-12.03 V |
| 5 V, 5 VSB, 3.3 V | Very close to nominal; values not spoken |
| 12 V ripple | 40 mV (about 66% of the TecLab cut-off) |
| 5 V ripple | 15.2 mV |
| 3.3 V ripple | "Well below 35 mV"; value not spoken |
| 5 VSB ripple | OK; value not spoken |
| Hotspot (bridge rectifier) | 113-114°C |

### 110% load (715 W, 115 V)

| Measurement | Value |
|---|---|
| Efficiency | Dropped to 80 Plus White level (80%+), exact value not spoken |
| 12 V | Dropped, still above 11.7 V and "very close to 12 V" |
| 12 V ripple | 60-66 mV, settling around 64 mV (at the cut-off; accepted because it is an overload step) |
| 3.3 V and 5 V ripple | Below 50 mV |
| Hotspot | 128-130°C (about +15°C) |

### Overload until shutdown (after a cool-down)

| Load | Overload | 12 V ripple | Notes |
|---|---|---|---|
| 757-762 W | 16-17% | Low (unit cooled down) | |
| 775-788 W | 19-21% | Rising | |
| 800 W | 23% | Rising on its own as it heats | Efficiency 79.4% |
| 820 W | 26% | | |
| 837 W | 29% | | |
| 860 W | 32% | 90 mV | Still under 120 mV |
| About 850-860 W | 31-32% | Jumped past 140 mV | **Shut down**; restarted at 860 W |
| About 860 W (second attempt) | 32% | About 140 mV | Shut down again as it heated; no damage, voltage held |

- The creator reads the repeated shutdown as over-temperature protection ("OTP").
- No hold-up, inrush, transient, crossload, 50°C or 90 V test was run.

## Teardown and build quality

- Complete EMI filter; shielded PFC coil.
- Primary: Nichicon 105°C bulk capacitor next to the main heatsink (the hottest area).
- Secondary: low-cost "Hankong" 105°C capacitors; ripple still held at 40 mV, probably through capacitance and count.
- Good heatsinks; temperature sensor on the heatsink for fan control.
- Dual-layer PCB, tidy solder, insulation with standoffs from the case.
- Three screws without seals and one warranty-seal screw, plus a side seal.

## Other topics covered

- TecLab becomes a live-only channel; cuts go to a separate channel. A viewer group ("vaquinha", organised by João Cavalete) buys popular PSUs for testing.
- History with Pichau: years ago Pichau bought the same environment chamber as TecLab on its advice; Pichau is "probably the largest system integrator in Brazil".
- The earlier Nidus 500 W (good value) and Nidus 850 W ("memorable") are recalled; see video 101 for the 850.
- OEM vs. white label: a white label is an OEM's ready design with another brand's sticker; it is not automatically bad. Defence of the Liketec "Unreal" case against "cheap copy" mockery.
- 80 Plus: tests at 23 ± 5°C (18-28°C), does not check cable length or components, and costs about US$ 6,000; the creator calls it "a sale of indulgences" and prefers Cybenetics.
- XPG Kyber statement pending; Cooler Master GXIII retest (see video 103).
- Overclocking can double power: a 9900K plus RTX 2080 Ti went from 440-450 W to 900 W on a 750 W unit (measured with Corsair Link in an earlier live).
- GameMax: the GX850 Gold impressed; a viewer's GameMax 500 W is not recommended for an RTX 4060 Ti 16 GB; older GameMax models had varied platforms.
- For an 850 W upgrade (5800X3D plus RTX 3070 Ti): Nidus 850 or GameMax GX850, both ATX 3.0 and PCIe 5.0; worth about R$ 100 more for the new generation.
- Single vs. multi rail on the Corsair HX1000: keep single rail.
- Plans for 2024: monitor testing with colour and NVIDIA latency equipment.
- Pato Louco and Pichau recommended as reliable stores.

## Creator's conclusions

- **Approved** "with honour": met its Bronze promise (82.15%) with a small margin, 40 mV ripple, very stable voltages, high but controlled temperature (113-114°C rising only to about 130°C at 110%) and a working shutdown at about 30% overload without dying.
- Positives: Nichicon 105°C primary, all capacitors 105°C, inrush protection, good heatsinks.
- Suggestions for a next revision: better secondary capacitors and a varistor (surge protection).
- "A value product that meets its specs honourably"; recommendable if the price is right. Not a premium unit.

## Relevance to the build

- Inference: the 113-114°C bridge-rectifier hotspot at 650 W in 25.5°C ambient is the main concern for a 40°C room; at the 300-450 W this build draws (140-310 W GPU plus ~90 W Ryzen 5 7600-class CPU) it should run much cooler, but no hot-box test was run.
- Inference: Bronze efficiency (about 82% at full load) means more heat and power cost than the Silver-level Rise Mode Zeus 650 (video 106) or Cooler Master MWE 650 White (video 104).
- Inference: the missing (or contradictory) varistor matters more where mains surges are common; pair it with a proper surge protector.
- Not ATX 3.0 and no 12V-2x6 connector: an RTX 40/50 card would need the adapter.
- Warranty and price unknown in the video; check Pichau before buying.
- Related: video 119 covers the Nidus 550L.
