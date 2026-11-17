# 124 · Rise Mode Zeus 550W (TecLab live test)

- **Channel:** TecLab (Ronaldo Buassali, Jackson on the bench, Burti; Eduardo of Rise Mode present in the studio)
- **Title:** FONTE RISE MODE NA RETA ... AGORA EXPLODE!
- **URL:** https://www.youtube.com/watch?v=s4aPZxFFG0Q
- **Date:** 2024-08-09
- **Duration:** 1:20:01
- **Format:** live stream
- **Test starts at:** about 00:21:03 (found in transcript: "vamos pro teste Jackson, bota fogo"); first 100% readings at 00:27:02, 110% at 00:34:34, overload at 00:43:40
- **Transcript:** `sources/transcripts/20240809_fonte-rise-mode-na-reta-agora-explode_s4aPZxFFG0Q/`
- **Caption note:** auto-generated Portuguese; the model name "Zeus 550 W" is spoken at 00:03:02 and matches the KaBuM link in the description. Some on-screen readings were not spoken.

## Unit under test

| Spec | Value | Source / note |
|---|---|---|
| Model | Rise Mode Zeus 550 W | 00:03:02 |
| Range | four Zeus models; the 650 W was tested earlier with good results; the larger models are ATX 3.0 and will be tested later on the power-excursion rig | 00:02:26 |
| Efficiency | "Bronze" printed as a marketing claim, with no 80 Plus or Cybenetics certification; it means 82% efficiency at 100% | 00:36:22, 00:39:43 |
| TecLab seal | carries the TecLab approval seal, nicknamed "chora na linguiça" | 00:03:43 |
| OEM | King Power | 00:49:41, 01:06:50 |
| Modularity | fully modular | 00:16:24 |
| Topology | active PFC, double forward primary, DC-DC on the secondary | 01:04:06 |
| Primary capacitor | Teapo, 105°C, 450 V | 01:03:51 |
| Secondary capacitors | "Sheng X" (captioned; likely ChengX, inference), 105°C, plus solid capacitors on the DC-DC modules and the modular panel | 01:04:13, 01:07:16 |
| Fan | 120 mm King Power EFS-12E12H, rifle bearing (confirmed from a Cybenetics report) | 01:06:06 |
| Protections | MOV, fuse, NTC thermistor; OPP trip at 712 W | 01:03:15 |
| Cables | 24-pin (20+4) 50 cm; 1x CPU 4+4 55 cm; PCIe 2 cables, 3 connectors total: one single 60 cm and one split 50 cm; 2 SATA cables x 3 connectors (45 cm + 15 cm); 1 Molex cable x 3 connectors (45 cm + 15 cm) | 00:57:00-00:59:14 |
| Serial number | none on the unit; Ronaldo says that invalidates the seal and demands serials on future lots | 00:11:10 |
| Manual | English and Spanish only, no Portuguese | 00:13:01 |
| Warranty | 3 years (850 W and 1000 W models: 5 years) | 00:56:37 |
| Price in R$ | not given; sold only at KaBuM; Ronaldo thinks the price is fair but does not know it | 00:18:44 |
| Sample origin | sealed unit brought by Eduardo (Rise Mode); same lot as KaBuM stock, which had not yet sold any unit; TecLab got no commission | 00:01:31, 00:49:33 |

## Test setup

| Item | Value |
|---|---|
| Ambient | 24.8°C (TecLab holds 25 ± 1°C) |
| Input | 115 V (adjusted back from 113 V at the 110% step) |
| Profile | 100% (550 W) with about 10 minutes of warm-up, 110% (605 W), then stepped overload until shutdown |
| Hotspot | thermal camera, hottest point (TecLab), versus Cybenetics' inlet/outlet air method |
| Cut-offs (TecLab) | 12 V not below 11.7 V; 12 V ripple 60 mV (ATX 120 mV), under 30 mV is "best models"; minor rails 35 mV (ATX 50 mV) |

## Results

### 100% load (550 W, 115 V, 24.8°C)

| Reading | Value |
|---|---|
| 12 V | 11.93 / 11.96 / 11.94 V (three readings) |
| 5 V | 4.91 V and 5.02 V (two readings) |
| 3.3 V | 3.23 V |
| Efficiency | 83.1% (needs 82%) |
| Power factor | 99.6% |
| 12 V ripple | 19.6-20 mV |
| 5 V ripple | 19 mV |
| 3.3 V ripple | 27-28 mV |
| 5VSB ripple | 23-24 mV |
| Hotspot | about 85°C |

### 110% load (605 W, 115 V)

| Reading | Value |
|---|---|
| Worst 12 V | 11.89 V |
| Efficiency | about 82% (still at the Bronze line) |
| Power factor | unchanged |
| 12 V ripple | about 20 mV |
| 5 V ripple | about 20 mV |
| 3.3 V ripple | unchanged |
| 5VSB ripple | 25 mV |
| Hotspot | 96.5°C (bridge rectifier coil area) |

### Overload ramp (115 V)

| Load | % over rating | Reading |
|---|---|---|
| 636 W | 15-16% | stable |
| 668 W | 21% | stable |
| 682 W | 24% | 12 V ripple 21-22 mV |
| 692 W | 26% | stable |
| 706 W | 28% | efficiency 79.6% |
| 712 W | 30% | shut down (OPP); at first did not restart, then came back on with 706 W and tripped again |
| Failure | none; the shutdown was clean, no damage |

No 90 V, hold-up, transient or crossload test was run.

## Teardown and build quality

- Input: two X2 capacitors, four Y capacitors, MOV, fuse, two EMI coils plus a ferrite on the wire: complete EMI filter.
- Bridge rectifier screwed to a heatsink with grey thermal paste; PFC coil; Teapo 105°C 450 V bulk capacitor; NTC for inrush.
- Double forward with DC-DC modules carrying solid capacitors; secondary electrolytics "Sheng X" 105°C.
- Double-layer PCB (SMD on top, through-hole solder on the bottom), good soldering, insulating plastic sheet; modular panel well soldered with extra solid capacitors.
- Verdict on the build: "decent components, a nice little design".

## Other topics covered

- 00:04:43 Corsair dropped 80 Plus that week (reported by TechPowerUp); Aris of Cybenetics thanked TecLab. Ronaldo repeats his 80 Plus criticism: 18-28°C test range, no component listing, no recertification, no cable-length check; 80 Plus costs about three times a Cybenetics certification.
- 00:24:05 Dual ball bearing fans are louder but durable; TechPowerUp's fixed 35 dB noise normalization penalizes them (Galax RTX 4070 Ti Super chat question).
- 00:49:21 Every unit at KaBuM must match the tested one; if not, "set Rise on fire". A component can be replaced only by an equal or better part (Teapo to Nichicon or Elite is fine, Jun Fu or Aishi is not).
- 00:51:22 Serial numbers matter for warranty traceability; an invoice without a serial can cover any unit of that model. Intel 13th/14th-gen instability and the share drop are cited as a traceability example.
- 00:53:11 A Rise Mode AIO lost to Corsair and NZXT units at a quarter of the price, but beat the Corsair after swapping in NZXT fans.
- 01:08:23 ChengX ("Sheng X") makes about 6 billion capacitors a year for Rubycon, Toshin Kogyo, Teapo, Panasonic, Great Wall and Delta; its secondary-side parts perform well. An MSI unit was found shipping an 85°C primary capacitor instead of the tested Teapo 105°C; 85°C parts do not suit Brazil's heat (Arrhenius rule).
- TecLab bought a BK Precision capacitor tester.

## Creator's conclusions

- Approved: "it delivers what it promises" and more.
- Reasons: efficiency 1 point above the 82% line at 100% and still about 82% at 110%; ripple far below ATX and TecLab limits (about 20 mV on 12 V); stable 12 V near 11.9 V; reasonable 85-96.5°C hotspot; clean shutdown at 30% overload; well-built DC-DC design.
- Criticisms: no serial number on the unit, a manual without Portuguese, an unnecessary split PCIe cable on a 550 W unit.
- What decides the purchase now is price, warranty (3 years) and support.

## Relevance to the build

- Inference: a 550 W unit with about 20 mV 12 V ripple and a 30% OPP margin fits a Ryzen 5 7600 plus a GPU up to about 220 W; for a 280-310 W GPU the 650 W Zeus (tested earlier, per this video) or larger is the safer size.
- Inference: the 96.5°C hotspot at 110% and 25°C means a 40°C room pushes it well above 100°C only near full load; at gaming load (around 60-70%) it stays in a safer range.
- The missing serial number weakens warranty claims in Brazil; keep the invoice and photograph the unit label (inference).
