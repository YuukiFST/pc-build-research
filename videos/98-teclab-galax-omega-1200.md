# 98 · Galax Omega GLX1200 1200W (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson operating the bench)
- **Title:** REVIEW GALAX OMEGA 1200W - A PRIMEIRA FONTE GALAX NO MUNDO ☠
- **URL:** https://www.youtube.com/watch?v=a7x4Uo61Tdk
- **Date:** 2024-03-04
- **Duration:** 1:52:33
- **Format:** live stream
- **Test starts at:** about 48:04 (profile set to 1175 W, then 1200 W at about 48:46); the user gave about 48:30, which matches the transcript.
- **Transcript:** `sources/transcripts/20240304_review-galax-omega-1200w-a-primeira-fonte-galax-no_a7x4Uo61Tdk/`
- **Caption note:** auto-generated Portuguese captions; numbers and names are partly mangled.
- **Conflict of interest:** Ronaldo says on stream that he is the Galax brand representative in Brazil ("Eu sou representante da marca"), that TecLab co-designed this PSU line with Galax and chose the "Omega" name, the wattages and the model numbers.
  The warranty he describes is "our" (Galax Brazil) warranty.
  Weigh the verdict with that in mind.
- Much of the bench data was shown on screen and only partly spoken; on-screen readings not spoken aloud are missing from this note.

## Unit under test

| Item | Value |
|---|---|
| Model | Galax Omega GLX1200 (box: "Galax Omega GX", 1200 W) |
| Line-up for Brazil | GL500S, GL650S (non-ATX 3.0 "GL"), GLX850, GLX1000, GLX1200 ("GLX" = ATX 3.0) |
| Wattage | 1200 W |
| Efficiency certification | Cybenetics Platinum (at 115 V); no 80 Plus (Galax/TecLab refuse to pay for 80 Plus in Brazil) |
| Standard | ATX 3.0 |
| GPU connector | 1x 12VHPWR, 600 W, 16 AWG, 60 cm |
| Modularity | Fully modular; flat cables |
| OEM | HKC (Ronaldo: a real OEM, not a white label; also builds for Thermaltake) |
| PCB | A viewer read "up to 1250" on the PCB; Ronaldo says the same PCB may serve 1000/1250 W versions |
| Topology | Active PFC, dual bridge rectifiers, half-bridge LLC resonant, synchronous rectification, DC-DC for 5 V / 3.3 V |
| Primary capacitors | 2x Nippon Chemi-Con, 105°C |
| Secondary capacitors | Teapo electrolytic (105°C) plus many solid aluminium polymer capacitors |
| Fan | 140 mm, label read as "BDM 140 25S"; promised fluid/hydrodynamic bearing (TecLab requirement), not printed on the box |
| RGB | None |
| Cables (from galax.com spec read on stream) | 1x 20+4 pin (60 cm), 2x CPU 4+4 (70 cm each), 1x 12VHPWR (60 cm), 5x PCIe 6+2 (split cables, about 15 cm between plugs), 8x SATA (cables of 3 connectors), 3x Molex; other cables 60 cm |
| Weight | About 3 kg (scale read 3008 g with some packaging) |
| Box contents | Foam protection, cloth bag "Galax Omega", manual; no cable pouch, no gloves or screwdriver |
| Box claims | Fully modular, 105°C quality capacitors, low ripple, DC-DC, efficient conversion |
| Warranty | 5 years, serviced in Brazil by Galax |
| Price | Not given. Sold exclusively by Pichau (Pichau bought the whole stock); expected in stores about 45 days after the stream (±10 days, ships by sea) |
| Sample origin | Sealed retail unit pulled from the production batch for Brazil, shipped by courier to a person; import tax paid R$ 2247 (the auto-captions may have cut the figure) |
| TecLab seal | Not printed on the box (box die-cut made before the seal program); Ronaldo calls that a failure |

## Test setup

| Item | Value |
|---|---|
| Ambient | 25.2°C at start, 25.3°C at 10 min, 25.5°C at overload, 24.9°C before the power-excursion test |
| Input voltage | 115 V (operator adjusted the source back to 115 V during the overload step) |
| Electronic load | Programmable load, profile 1175 W then 1200 W |
| Stabilisation | 10 minutes at 100% load (19:27 to 19:37 on the lab clock) before reading |
| Temperature method | Hottest component (not Cybenetics air-in/air-out), plus cables/connectors |
| Ripple cut-off | TecLab 12 V: "our 60 mV cut line" and also "our 30 mV cut line" (both said); ATX 120 mV. 5 V / 3.3 V / 5VSB: TecLab 35 mV, ATX 50 mV |
| Power excursion | New ATX 3.0 procedure on new equipment: 160% (1920 W) at 10 ms pulses, 180% (2160 W) at 1 ms, 200% (2400 W) at 100 µs, cycled continuously, watched on an oscilloscope |
| Excursion pass line | 12 V must stay above 11.7 V; the PSU must not shut down |
| Not run | Classic OPP trip-point ramp (ATX 3.0 forbids early shutdown, so TecLab dropped it), 90 V low-line ("we will do it for fun" later, not in this stream), hold-up, transient, crossload |

## Results

### 100% load (1200 W, 115 V)

| Reading | Start | After 10 min |
|---|---|---|
| Efficiency | 89.8% | 89.5% |
| Power factor | 99.6% | 99.6% |
| 12 V | "perfect, a bit above 12 V" | 12.03 V (below 12.1 V) |
| 5 V / 3.3 V / 5VSB | close to nominal | close to nominal (values not spoken) |
| 12 V ripple | about 26 mV | 26 mV (25-26 mV) |
| 5 V ripple | 9.5-10 mV | under 10 mV |
| 3.3 V ripple | 11.3 mV | 10.5 mV (under 11 mV) |
| 5VSB ripple | 9.4-9.5 mV | under 35 mV (value not spoken) |
| Hottest component | — | 92.7-92.8°C |
| Cables / connectors hottest | — | 32-33°C (32.6°C) |

Ronaldo: 89.5% at full load sits halfway between 80 Plus Platinum and Titanium.

### 110% overload (1320 W, 115 V)

| Reading | Value |
|---|---|
| Efficiency | "very close to Platinum", about 0% drop vs 100% load; "89" read after re-adjusting input to 115 V (the auto-captions cut the decimals) |
| Power factor | 99.7% |
| Worst 12 V | 12.06 V (all rails under 12.1 V) |
| 12 V ripple | 27-27.5 mV (never reached 28 mV) |
| 5 V ripple | under 10 mV |
| 3.3 V ripple | 10-11 mV |
| 5VSB ripple | "very low" (value not spoken) |
| Hottest component after about 20 min | 106°C, then 107-108°C (a "111" is also heard; unclear) |

### ATX 3.0 power excursion (oscilloscope)

| Step | Pulse | Peak power | 12 V current | Lowest 12 V | Result |
|---|---|---|---|---|---|
| 160% | 10 ms | about 1.9-2 kW | 168 A average | 11.76 V | Pass (above 11.7 V) |
| 180% | 1 ms | 2160 W | 187.9 A | about 11.9 V | Pass |
| 200% | 100 µs | 2.4 kW peaks | 204 A (operator pushed a bit above 200%) | about 11.9 V | Pass, no shutdown |

Ronaldo considers the 160% step the harshest, because the load is held much longer per pulse.
No failure, shutdown, smell or smoke at any point.

## Teardown and build quality

- Sealed with a warranty seal on the last screw.
- Input filter: 2 Y capacitors at the AC connector plus 2 Y on the PCB, 2 X capacitors, 2 coils, fuse, MOV (blue, behind the cables), NTC thermistor for soft start, and a relay that disconnects the primary after start.
- Dual bridge rectifiers on the same heatsink as the PFC switches.
- Half-bridge LLC resonant converter; two Nippon Chemi-Con 105°C bulk capacitors, split for physical fit.
- Secondary heatsink with synchronous rectification; DC-DC for 5 V / 3.3 V mounted on the main PCB, with SMD parts on the top side.
- Secondary: Teapo electrolytics and many solid polymer capacitors; Ronaldo credits them for ripple under 30 mV even in overload.
- Modular panel soldered directly to the main PCB, with many extra filtering capacitors and metal bus plates; three fixing points, plastic insulator and rubber standoffs keep it off the case.
- Solder joints reinforced; clean underside.
- Fan nearly fills the whole intake grille.

## Other topics covered

- The design went back and forth with HKC for more than six months; TecLab demanded a fluid-dynamic fan, no cheap capacitors and good efficiency, aiming at "best buy", not "best PSU" (02:21-07:32).
- No Titanium or Cybenetics Diamond models planned: about 1% more efficiency is not worth the cost (13:33, 1:47:19).
- Capacitor swap controversy: MSI and Kyber units found with 85°C capacitors instead of the advertised 105°C ones; Ronaldo promises the Galax retail units match the tested one (09:45).
- Shengxin ("Sheng X") secondary capacitors can be good; the company makes capacitors for Rubycon, Panasonic and others (47:16).
- Older-standard PSUs: a Super Flower Leadex is very good, but he would now buy only ATX 3.x for the new connectors and stricter rules (29:16).
- Super Flower 1000 W ("super frame" in the captions, maker CWT per Ronaldo): the unit TecLab tested was good; later revisions untested (1:46:31).
- Gamemax GX series and the Duex/Rise Mode (Zeus) designs built on the Gamemax platform praised as good-value PSUs (1:26:21, 1:48:02).
- Xigmatek's Brazil country manager asked to visit TecLab on 8 March 2024; Ronaldo says there will be no partnership (30:45).
- Long digression on GPUs: Duex GTX 1060 3 GB with a reworked chip; GT 210/710/730 and GTX 1050 Ti chips stayed in production (1050 Ti re-run around mid-2022), unlike the RX 580 (34:34-45:46).
- Why ATX 3.0 testing changed: the PSU must not trip at 1380-1450 W like an old design, or it could not sustain the 160-200% excursions (1:28:35).
- 2000 W PSUs have no more than 2 EPS cables because desktop boards do not need more; Threadripper is a niche (51:47).

## Creator's conclusions

- "Impeccable" results: 12 V ripple under 30 mV even at 1320 W, efficiency between Platinum and Titanium at full load, voltages close to nominal, and the full ATX 3.0 160/180/200% excursion passed.
- Good components (Nippon Chemi-Con primary, Teapo plus polymer secondary, all 105°C), modern LLC + DC-DC design, 5-year Brazilian warranty.
- Packaging is plain, with no extras.
- The only open point is price, set by Pichau's import; he calls it "one of the best choices" in its category.
- Approved (TecLab's own co-designed line); see the conflict-of-interest note above.

## Relevance to the build

- Inference: 1200 W is far beyond what a 1080p/1440p build with a 140-310 W GPU and a Ryzen 5 7600-class CPU (about 400-450 W total) needs; the GLX850 (video 100) or the 650 W models are the relevant sizes.
- Inference: the platform data still matters for the smaller Omega models if they share HKC's LLC + DC-DC design and capacitor choice, but each wattage needs its own test.
- Hottest component reached 92.8°C at 100% and about 106-108°C at 110% load with 25°C ambient; at 40°C ambient and a realistic 35-40% load the margin should be wide (inference).
- No R$ price in the video; check Pichau before comparing it with other 850-1000 W units.
- Inference: treat TecLab's verdict on Galax PSUs as coming from an involved party, and prefer data that other reviewers confirm.
