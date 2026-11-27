# 312 · Duex Pulse 850W Gold (TecLab live test)

- **Channel:** TecLab (Ronaldo hosting, Jackson on the bench and teardown, Burt on camera)
- **Title:** REVIEW DA FONTE DUEX PULSE 850W GOLD
- **URL:** https://www.youtube.com/watch?v=EJW40X1pAig
- **Date:** 2024-07-18
- **Duration:** 95 min
- **Format:** live stream
- **Test starts at:** about 0:24:11, when Jackson starts the clock at 18:54-18:55 (found in transcript); 100% readings from about 0:27:30 to 0:40:15, 110% from about 0:41:16, the power-reserve ramp from about 0:53, ATX 3.1 power excursion from about 1:08:58, cables from 1:16:59, teardown from about 1:18.
- **Transcript:** `sources/transcripts/20240718_review-da-fonte-duex-pulse-850w-gold_EJW40X1pAig/`
- **Caption note:** auto-generated Portuguese captions.
  The brand comes out as "Dux" / "duex" / "expulse", ripple as "rle" / "riple" / "ripo", power excursion as "Power scur", "TK tochin cogil" is Toshin Kogyo.
  Most bench readings were on screen; only the spoken ones are recorded here.
  Several spoken numbers are garbled and left out: the first 12 V reading ("11.44"), the 12 V reading at 110% ("11.9") and at 1090 W ("de 2930 27").
- **Disclosure:** the unit carries the TecLab approval seal; Duex approached TecLab, which pointed it to OEMs and to Cybenetics.
  Ronaldo says "Jackson and I are from Galax" (1:03:17), and a Galax TecLab-branded PSU line, a competitor, was due in the first week of August (0:48:41).
  Clamper sent surge protectors and a gift cup for testing (0:02:46).
- **Context:** the stream opens with the team mourning a colleague from TecLab and Galax who had died the week before; it also has a long sarcastic tangent on Brazilian taxes during the excursion test.

## Unit under test

| Item | Value |
|---|---|
| Model | Duex Pulse 850W |
| Wattage | 850 W |
| Rating | Cybenetics Gold |
| ATX version | ATX 3.1 (said at 0:21 and in the excursion test; the closing line says "ATX 3.0", a slip) |
| 12VHPWR | Native 600 W cable, 60 cm, 16 AWG |
| Modularity | Modular |
| OEM | Not named in this video |
| TecLab seal | Yes; the maker committed to not downgrading the sealed model |
| Topology | Active PFC (boost), half-bridge LLC resonant (two switches), synchronous rectification for 12 V, DC-DC |
| Primary capacitor | **Nichicon 105°C** |
| Secondary capacitors | Toshin Kogyo (TK) electrolytics on 5VSB; solid aluminium-polymer on 12 V, the other rails, the DC-DC modules and the modular panel |
| EMI and protection parts | Fuse, 2 X capacitors, 2 + 2 Y capacitors, varistor, NTC thermistor, relay to de-energise the primary |
| Bridge rectifier | Dual, on a heatsink with grey thermal paste |
| Heatsinks | Blue aluminium |
| Fan | EFS-12E12H, **rifle bearing**; brand on the label garbled by the captions ("HX RR", "Ruan rashin Hong"); TecLab had asked for a hydrodynamic fan |
| Warranty | Not stated |
| Price | Not stated ("I hope it arrives at a good price") |
| Sample origin | Final-version sample from Duex without the retail box; TecLab promised to buy a retail unit when stock arrives and show the invoice and serial |

### Cables

| Cable | Count | Connectors | Length | Gauge |
|---|---|---|---|---|
| ATX 24-pin (20+4) | 1 | 1 | 60 cm | not stated |
| Molex | 1 | 3 | 45 cm to the first, +15 cm | not stated |
| SATA | 3 | 3 each | 45 cm to the first, +15 cm | not stated |
| CPU EPS 4+4 | 2 | 1 each | 70 cm | the auto-captions cut it |
| PCIe 6+2 split | 2 | 2 each | 60 cm to the first, +15 cm | 18 AWG |
| 12VHPWR 600 W | 1 | 1 | 60 cm | 16 AWG |

## Test setup

- TecLab bench, programmable load ("test loader", about 10 fans of its own, the noise heard on air), oscilloscope, thermal camera.
- Ambient 25°C at start, 25.3°C at the 110% step, 25.5°C during the ramp; TecLab holds 25 ±1°C.
- Input 115 V, the "most aggressive" 80 Plus voltage; Ronaldo showed efficiency moving as the input drifted between 113 and 116 V.
- Procedure: 10 minutes at 100% load, 110% load, a ramp until shutdown, then the ATX 3.x power excursion at 160%, 180% and 200%.
- TecLab ripple lines: 60 mV on 12 V (ATX allows 120 mV), 30 mV or less is good; 35 mV on the minor rails (ATX 50 mV).
- Hold-up time is not tested here: Ronaldo says a sub-17 ms hold-up does not fail a unit for TecLab, citing a Super Flower 2000 W that misses ATX hold-up and is still excellent.

## Results

### 100% load (850 W), 115 V, about 25°C

| Reading | Early (0:24-0:27) | After 10-20 minutes (0:34-0:40) |
|---|---|---|
| Load | 850-851 W | 850 W |
| Power factor | 0.996 ("99.6") | — |
| Efficiency | 88.8% | 88.8-88.9% |
| 12 V | "above 12 V" | above 12 V, number not spoken |
| 5 V, 3.3 V, 5VSB | — | "very stable", numbers not spoken |
| 12 V ripple | 22.1 mV | 21.9-22 mV |
| 5 V ripple | — | 12 mV |
| 3.3 V ripple | — | 11.5-11.8 mV |
| 5VSB ripple | — | about 19 mV |
| Bridge rectifier / hotspot | 71-72°C | 73°C (after almost 20 minutes) |
| Cables | 32-34°C | 34°C |

- Efficiency is 1.8 points above the 87% Gold line and 0.2 below Platinum (89%); Ronaldo says it might pass Platinum within tolerance.

### 110% load (935 W)

| Reading | Value |
|---|---|
| Efficiency | 87.8-87.9% |
| Power factor | 0.996, unchanged |
| 12 V | "practically unchanged", number garbled |
| 12 V ripple | 22.4 mV |
| 5 V ripple | "12 point something" mV |
| 3.3 V ripple | practically unchanged |
| 5VSB ripple | 21 mV (from 19) |
| Cables | 32-33°C |
| Hotspot | 74-75°C |

### Power reserve ramp (0:53-0:59)

| Load | Over rating | Efficiency | 12 V ripple | Note |
|---|---|---|---|---|
| about 1000 W | 18% | 87% | 22-23 mV | |
| 1035 W | 22% | — | 23.18-23.2 mV | |
| 1050 W | 23% | — | "23 and a bit" mV | ambient 25.5°C |
| 1090 W | 28.2% | 85.8% (Silver level) | 24.3 mV | 12 V held, numbers garbled |
| about 1100 W | — | — | 29.4 mV, then 25 mV | |
| 1150 W | 35% | — | — | **first shutdown** |
| 1145 W (after restart) | 35% | — | 26.2 mV | ran |
| 1146-1150 W | 35% | — | — | **second shutdown** |
| 1122 W (after restart) | 32% | 85.6% | — | ran |

- Clean shutdowns, no damage; the unit restarted each time.

### ATX 3.1 power excursion (1:08:58-1:13:55)

| Test | Pulse | Settings | Applied peaks | 12 V minimum | Result |
|---|---|---|---|---|---|
| 160% | 10 ms peaks | 70 A base for 70 ms, 113 A peaks, target 1360 W | 1367 W minimum, 1412 W maximum, 1375 W average (Jackson set it above target) | 12 V held above 12 V, numbers not spoken | passed |
| 180% | 1 ms peaks | target 1530 W, set to 1550 W average | — | 12.16 V, from 12.30 V | passed |
| 200% | 0.1 ms peaks | 1830 W first asked, set to 1750-1760 W | 1.76-1.77 kW, 145 A | 12.13-12.11 V | passed |

## Teardown and build quality

- Input: fuse, 2 X capacitors, 2 + 2 Y capacitors, varistor, NTC thermistor, relay.
- Dual bridge rectifier on a heatsink with grey paste; blue aluminium heatsinks; shielded PFC coil, PFC switches and boost diode.
- Nichicon 105°C primary, "top of the line".
- TK capacitors on 5VSB, solid polymer on the other rails, the DC-DC modules and the modular panel; the hosts credit them for the ripple.
- Half-bridge LLC with its coil and two primary switches; 12 V synchronous rectification MOSFETs with a thermal pad.
- Plastic insulator, solder "well done", reinforcement on the modular panel.
- The only negative: the rifle-bearing fan, better than sleeve bearing, not hydrodynamic, likely a cost choice.

## Other topics covered

- 0:02-0:05: Clamper surge protectors (varistors plus a gas discharge tube); TecLab says line filters and relay stabilisers are false marketing, since line filtering happens in the PSU's EMI stage.
- 0:12-0:16: older Duex units were sold in popular segments; TecLab judges models, not brands; Rise Mode Zeus tested well; Mymax and Aerocool units failed in the past.
- 0:20-0:23: ATX 3.1 adds the 12VHPWR / 12V-2x6 connector, 160/180/200% excursion, more than 170,000 on/off cycles (from memory) and efficiency from 2% load (13 W on this unit).
- 0:45-0:48: TecLab once doubled an RTX 2080 Ti plus Core i9 9900K system from 450 W to 900 W on air; the ramp test exists for users who undersize a PSU or upgrade the GPU.
- 0:58-1:01: ATX 3.x excursion makes over-current and over-power trips hard to tune, so makers shut down by temperature or by supervising the PFC, as TecLab asked for its own model.
- 0:59-1:00: TecLab buys retail units (Pichau, KaBuM, Pato Loco and others) and shows invoices and serial numbers; a sealed maker that swaps a 105°C capacitor for an 85°C one loses the seal.

## Creator's conclusions

- "Impeccable result": nothing disqualifies the unit; the only detail is the rifle-bearing fan, "no problem at all".
- Efficiency close to Platinum at 100%, still Gold at 110%.
- 12 V ripple 22-24 mV up to 128%, under 30 mV until the trip; minor rails 12-21 mV.
- Hotspot 71-75°C at 100-110%: "a good cooling system".
- 35% power reserve with clean shutdowns; passed 160%, 180% and 200% excursion with 12 V never below 12.11 V.
- Hopes Duex keeps this level across its lines.

## Relevance to the build

- Same Pulse line as the Duex Pulse 800W of video 137, a month earlier, with matching results: 88.6-88.7% and 20-22 mV there, 88.8-88.9% and 22 mV here; 69-74°C hotspot there, 71-75°C here.
  This one adds ATX 3.1 and a native 12VHPWR, which the 800 W lacks.
- Thermally it matches the Pichau Cluster 750W pick (69-75°C, 21-23 mV, video 97), and its 35% reserve beats the Cluster's 23%.
  Sized at 850 W, it would run at 35-55% load in the build (inference).
- Leaves open: price and warranty (not stated), the OEM (not named here; video 137 names King Power), whether retail units match this sample, hold-up, 90 V, 220 V, noise and any test above 25.5°C ambient.
- The open item on "Duex Pulse Pro 800W" (video 140) is not answered: this video names no "Pro" model (inference that it is a separate line).
