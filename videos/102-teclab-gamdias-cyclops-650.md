# 102 · Gamdias Cyclops 650W (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench)
- **Title:** REVIEW DA FONTE GAMDIAS CYCLOPS 650W COM SELO TECLAB... PASSOU BEM!
- **URL:** https://www.youtube.com/watch?v=JZjKQ94uj5E
- **Date:** 2024-04-05
- **Duration:** 1:35:29
- **Format:** live stream
- **Test starts at:** 37:09 (given by the user as 37:10; matches the SRT cue "Vamos lá Jackson, posso ir falando aqui?" at 00:37:06-00:37:09, where the 100% load readings are walked through).
  The box is opened at about 20:29 and the unit is already running at full load at 33:32, with first readings spoken at 33:45.
- **Transcript:** `sources/transcripts/20240405_review-da-fonte-gamdias-cyclops-650w-com-selo-tecl_JZjKQ94uj5E/`
- **Captions:** auto-generated Portuguese; brand names come out as "Gandias", "Galaxy" (Galax), "Pato Louco" (Patoloco), "Sheng X" (ChengX).
- **Disclosure stated in the video:** Ronaldo and Jackson work for Galax. The TecLab approval seal on the Gamdias Cyclops line is paid by the manufacturer (Ronaldo puts it at about R$2,000-3,000 per model) in exchange for a published component description the maker may not downgrade. The description's store links carry discounts instead of commission.

## Unit under test

| Item | Value |
|---|---|
| Model | Gamdias Cyclops 650W (an RGB-fan variant exists; the maker says it is the same unit except for the fan) |
| Wattage | 650 W |
| Efficiency promise | 82% (80 Plus Bronze level, "what it is certified"); Cybenetics-certified under the OEM (MaxPower) part number, Cybenetics badge not printed on the unit; Cybenetics level not spoken |
| OEM | MaxPower (design revised several times to TecLab's requests, so Ronaldo calls it OEM, not white label) |
| ATX 3.x / 12VHPWR | Not stated; no 12VHPWR connector listed |
| Modularity | Non-modular (native flat cables) |
| PFC / input | Active PFC, full range 110-220 V, no voltage selector switch |
| Topology | "Double forward" primary, DC-DC for 5 V and 3.3 V; 12 V rectified by four dual diodes (no synchronous rectification mentioned) |
| EMI filter | Complete: 4 Y capacitors, 2 X capacitors, 2 EMI coils, MOV (varistor); fuse at the input |
| Bridge rectifier | Dual, on a heatsink with thermal paste |
| PFC coil | Simple (not shielded) |
| Primary capacitor | Teapo, 105°C (capacitance not spoken) |
| Secondary capacitors | Mostly solid; 12 V: two 2,200 µF solid plus one Teapo electrolytic; one ChengX; 5 V / 3.3 V DC-DC all solid |
| PCB | Dual layer |
| Fan | Brushless, hydrodynamic bearing (datasheet shown in the 750 W video); size not spoken |
| PCIe | 2 separate cables, 6+2 pin each, no split, 55 cm |
| CPU (EPS) | 1 cable, 4+4 split, 65 cm, split section 15 cm |
| 24-pin ATX | 55 cm |
| SATA / Molex | 1 Molex cable with 2 connectors; 2 SATA cables with 2 connectors each; 48.5 cm to the first connector |
| Wire gauge | 18 AWG |
| Protections | None listed on screen in the transcript; shutdown on overload observed (see overload table) |
| Warranty | 3 years |
| Packaging | Simple box, plastic wrap and foam; Ronaldo supposes no power cord is included, as with the siblings |
| Sample | Sealed retail unit from the production shipment, serial number ending in 340; "J" in the serial denotes 650 W |
| Price | 650 W price not spoken. The 750 W sibling: R$299 at Patoloco "yesterday" (about 31:30); at 1:30:48 the captions read "800 e 99 reais" for the 750 W, which is probably a caption error for R$299 (the auto-captions mangle the number) |

## Test setup

| Item | Value |
|---|---|
| Input voltage | 115 V (TecLab's standard, higher current and heat than 220 V); input sagged to 113-113.8 V twice and was reset to 115 V |
| Ambient | 24.7°C measured (TecLab standard 25 ± 1°C) |
| Equipment | Electronic loads ("test loaders"), oscilloscope for ripple, power analyzer for efficiency and PF; Cybenetics software, licensed to TecLab; dedicated overload rig bought for ATX 3.0 power-excursion testing |
| Load profile | Load on the main 12 V rail, minor rails held; 100% (650 W) for at least 10 min before readings (about 20 min by the temperature check), then 110% (715 W), then a manual ramp until shutdown |
| Temperature method | Hotspot (hottest point, the secondary rectifier coil area) with a thermal camera, unlike Cybenetics' inlet/outlet delta |

TecLab criteria as explained in this video:

| Criterion | TecLab | ATX spec |
|---|---|---|
| 12 V ripple cut-off | 60 mV (about 10% tolerance, so 61-62 mV still passes); 30 mV is "good" | 120 mV |
| 5 V / 3.3 V / 5VSB ripple cut-off | 35 mV | 50 mV |
| Mandatory load | 100% and 110% at 115 V | - |
| "Out of control" in the overload test | ripple above 120 mV or 12 V below 11.4 V | - |
| Overload shutdown | Desired, not a pass criterion; reported in the report | - |
| Selector-switch PSUs | Not accepted for approval | - |

The seal is a "laudo" (a written report with measured efficiency at 100% load and 115 V and the component list), not a band certification like 80 Plus.
Ronaldo lists the 80 Plus thresholds as White 80%, Bronze 82%, Silver 85%, Gold 87%, Platinum 89%, Titanium 90% (as spoken, a simplification).

## Results

Most bench readings were shown on screen; the figures below are the ones spoken aloud.
On-screen values not read out (for example per-rail amperage and the exact minor-rail voltages at 110%) are missing from the transcript.

### 100% and 110% load (115 V, 24.7°C ambient)

| Measure | 100% (650 W) | 110% (715 W) |
|---|---|---|
| 12 V (several 12 V outputs) | 12.18 / 12.19 / 12.19 / 12.17 V | 12.15 / 12.17 / 12.16 V |
| 5 V | 5.09 V | "perfect", value not spoken |
| 3.3 V | 3.38 V | "perfect", value not spoken |
| 5VSB | 5.04 V | not spoken |
| Efficiency | 84.2% | 83.2% (after resetting input from 113.8 V to 115 V) |
| Power factor | 0.996 | 0.999 (analyzer rounds to 1.000) |
| Ripple 12 V | 33 mV (33.5 mV) | 37.5 mV |
| Ripple 5 V | 22 mV | 25 mV |
| Ripple 3.3 V | 31 mV | 34 mV |
| Ripple 5VSB | 20 mV | 21 mV |
| Hotspot temperature | 85.8°C max (85-86°C) after about 20 min | 91.3°C (rise under 10°C) |

The 84.2% at full load is closer to Silver than to the promised Bronze 82%, in Ronaldo's words.

### Overload ramp (115 V)

| Load | Overload vs 650 W | 12 V | Ripple 12 V | Efficiency | Outcome |
|---|---|---|---|---|---|
| 747-752 W | about 15-16% | - | - | - | Running |
| 772 W | 18% | 12.16 / 12.15 V | 45 mV | 82.8% | Running |
| 790 W | 21.5% | - | 51-52 mV | - | Running |
| 800 W | 23% | 12.15 V | 55 mV | 81.9% at 113 V input, 82.2% at 115 V | Running, still meets Bronze 82% |
| 802 W | 23.4% | - | - | - | Running |
| 804 W | 23.6% | - | below 60 mV | - | **Shut down** (clean, no smoke) |
| 806 W (after restart) | 24% | - | - | - | Ran briefly, then **shut down** |
| 807 W | 24% | - | - | - | **Shut down** again |
| 775 W (after lowering) | 19% | - | 50 mV | - | Running normally, unit survived |

- Shutdown point: about 804-806 W, 23.6% above rating.
- 12 V moved only from 12.19 V to 12.15 V while load rose by about 150 W.
- Ripple stayed under TecLab's 60 mV cut-off through the whole ramp, far from the 120 mV "out of control" line.

Not tested in this video: 50°C hot box, 90 V low-line, hold-up time, transient response, crossload, OCP/SCP/OVP/UVP per rail.

## Teardown and build quality

- Opened after the test, unit still warm, seal intact before opening.
- EMI filter complete on this 650 W (4 Y capacitors); the 550 W also had them; the 750 W tested first lacked 2 Y capacitors.
- Dual bridge rectifier on a heatsink with thermal paste, credited for the low temperature in that area.
- Active PFC with a simple coil; a shielded coil "is not justified at this price".
- Primary: Teapo 105°C, "a good capacitor, not the best like Chemi-Con".
- Secondary: many solid capacitors, explaining the low ripple; one ChengX electrolytic "lost" on the board, which Ronaldo attributes to availability.
- 12 V rectification with four dual diodes; DC-DC for 5 V and 3.3 V taken from 12 V, so the minor rails regulate independently.
- Dual-layer PCB, solder joints judged well done, plastic insulating sheet under the board and a rubber spacer.
- Recommendation to the manufacturer: change nothing in the tuning.

## Other topics covered

- **TecLab seal (00:00-07:35):** Gamdias is the first brand with the paid TecLab seal; earlier approvals on Pichau, Nidus and Super Flower products were informal. The seal freezes the component list; changes may only be upgrades. Ronaldo cites MSI swapping components and the XPG Kyber case (internals different from what was shown) as the reason.
- **Sibling Cyclops units:** 750 W (first live, sorted by draw) was impeccable but lacked 2 Y capacitors, which Gamdias promised to add in later batches; 550 W ("yesterday") shut down at about 115% load, only 5% beyond the mandatory 110%, and Ronaldo told Gamdias not to change it.
- **Galax Omega:** 500, 650, 850, 1000 and 1200 W all tested and "sensational"; they carry no TecLab seal because the seal came later. Galax PSUs are made by HKC. The overload-until-shutdown test started with the Galax 1200 W after viewers accused TecLab of favouring Galax; none of the Omegas exploded, all shut down.
- **PCIe cable advice:** up to 500-550 W one PCIe cable with a split is fine; from about 600 W two separate cables are recommended; splits are a last resort. Ronaldo recalls the Corsair CV 650 having one split PCIe cable and over 90 mV ripple ("I may be wrong").
- **Non-modular vs modular:** native cables are cheaper and slightly easier to make efficient.
- **ChengX capacitors:** TecLab tests capacitors on an ESR meter; ChengX makes capacitors for Rubycon, Panasonic and Toshin Kogyo and has a short lead time; good in secondaries, primaries less convincing in their tests. Ares (Cybenetics owner) is building a new capacitor tier list because the existing one is old and brand-based.
- **OEMs:** most brands do not make PSUs (Corsair, XFX, EVGA, Thermaltake). Named OEMs: MaxPower, Super Flower, High Power, Seasonic, King Power, FSP, HEC (owner of Cougar, also builds for Corsair). Pichau uses an OEM; Duex uses Gamemax's OEM; Rise Mode uses King Power. A white label becomes an OEM design once the brand requests changes. Some units arrived tuned for 50 Hz and had to be retuned for Brazil's 60 Hz.
- **Duex:** a Duex 1050 W on the Gamemax design going into production "is excellent"; old Duex FS/FSE 500-600 W units "will not pass".
- **Gamemax:** biggest generational jump, GX and GX Pro with good Cybenetics results.
- **Xigmatek:** wants to re-enter Brazil; samples will be tested and labelled as non-retail; the seal requires the same process as any brand.
- **Market:** Ronaldo thinks Brazilian PSU quality and competition have risen a lot.
- Upcoming: Galax RTX 4070 Ti Super EX review and a modding video. RGB on PSUs and RAM is "too much", in Ronaldo's opinion.

## Creator's conclusions

- **Approved with the TecLab seal.** Impeccable in every electrical test at 100% and 110%, like its 550 W and 750 W siblings.
- Beats its 82% promise: 84.2% at 100% and 83.2% at 110%, still 82.2% at 800 W.
- Ripple at 100% (33 mV) sits near TecLab's "good" 30 mV line; never reached 60 mV even at 23% overload.
- Shut down cleanly at about 804-806 W (23.6% overload) instead of losing control, which is the behaviour TecLab wants.
- Complete EMI filter, two separate PCIe cables, 3-year warranty; "a product that respects the consumer" at a low price.

## Relevance to the build

- A 1080p/1440p build with a 140-310 W GPU and a Ryzen 5 7600-class CPU (about 90 W) draws roughly 300-450 W at the wall side of the PSU, so 650 W leaves wide margin (inference).
- The two separate 6+2 PCIe cables cover GPUs up to two 8-pin inputs without splits; a 12VHPWR card would need an adapter (inference: no 12VHPWR connector is listed).
- The hotspot reached 85.8°C at full load in a 24.7°C room; in a 40°C room expect it roughly 15°C higher at the same load, but a gaming load near 50-70% of rating should sit well below that (inference; no 50°C hot-box test was run).
- Non-synchronous diode rectification and Bronze-level efficiency mean more heat than a Gold unit at the same load, which matters in a hot room (inference).
- Low-line 90 V behaviour, hold-up time and transients were not tested, so the evidence is limited to 115 V steady load.
- Strong value candidate in Brazil if priced near the 750 W sibling's R$299 (2024-04); check the current price, since the 650 W price was not spoken.
- Weigh the disclosure: the seal is paid by Gamdias and the presenters work for Galax, though all numbers were measured live.
