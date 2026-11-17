# 111 · Gamemax GX800 800 W Gold (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench and Burti; Gamemax representative "Caramujo" (Rodrigo) present)
- **Title:** MARCA DE FONTES QUE SE DESTACOU EM 2023 NA RETA! SÓ QUE...
- **URL:** https://www.youtube.com/watch?v=VE3w_kUHjfo
- **Date:** 2024-08-29
- **Duration:** 1:49:25
- **Format:** live stream
- **Test starts at:** about 0:51:27 (found in transcript, approximate): "800 W, vai ter que esperar aí os 10 minutinhos".
  The brand and model (Gamemax GX800) are named in the first minutes; 100% readings at about 1:03:12-1:05:28; overload ramp from about 1:17:59; shutdown at about 1:21:48; cable measurements and teardown from about 1:30:00 to 1:39:15.
- **Transcript:** `sources/transcripts/20240829_marca-de-fontes-que-se-destacou-em-2023-na-reta-so_VE3w_kUHjfo/`
- **Caption note:** auto-generated Portuguese captions.
  Bench readings were shown on screen and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.
  The description only says the brand stood out in 2023 and this model was never tested before.

## Unit under test

| Item | Value |
|---|---|
| Model | Gamemax GX800 (the only GX model TecLab had not tested) |
| Wattage | 800 W |
| Efficiency rating | 80 Plus Gold (87% at 100% load) |
| ATX version | Not stated in this video |
| Modularity | Non-modular (fixed cables measured below; the cabled GX600/700/800 per video 113) |
| OEM | Parent company named on air; the auto-captions render it "Soru" (owner of the Gamemax brand); exact name unclear |
| Topology | Active PFC, half-bridge LLC resonant, synchronous rectification with a metal plate over the MOSFETs, DC-DC for 5 V and 3.3 V (not group regulation) |
| EMI filter | Input PCB: fuse, coil, two Y and one X (class 2) capacitor; main PCB: two more X, a coil, two Y; MOV, NTC thermistor, relay. Earth wire to the chassis |
| Bridge rectifier | Dual, on a heatsink with thermal pad, screwed |
| PFC coil | Shielded |
| Primary capacitor | Nichicon, 105°C |
| Secondary capacitors | ChengX electrolytics; solid capacitors on the DC-DC module and main PCB |
| PCB | Double-sided with many SMD parts; "clean" solder; DC-DC and rectification modules soldered directly |
| Fan | 120 mm, label "DF12025 12 S HN" (auto-captions), 0.42 A; rifle bearing per the Cybenetics database (a similar Cooler Master fan at 0.32 A is also rifle bearing) |
| Cables | 24-pin (20+4), 55 cm; two PCIe split cables 6+2, 18 AWG, 61 cm to the first connector + 14.5 cm; one CPU 4+4 split cable, 66 cm + 10 cm; two SATA cables and one Molex cable, 40 cm to the first connector + 14 cm |
| AC cord | 3 x 1 mm², Brazilian plug; no glove (the Pro line has it) |
| Protections | Not listed on air; the unit shut down under overload (see Results) |
| Warranty | 3 years, serviced in Brazil (Gamemax representative) |
| Price | Not given for the GX800 ("give it a Google"); GX1250 Pro quoted at R$ 950-1,050 |
| Sample origin | From Gamemax Brazil stock (asked on air: "vem do estoque"), sealed; serial shown |

## Test setup

| Item | Value |
|---|---|
| Load | TecLab test loader |
| Input | 115 V (read 114.1 V before adjustment); "115 V is the most aggressive, 230 V is easy" |
| Ambient | Not spoken |
| Warm-up | 10 minutes at 100% load (ran about 14 minutes) |
| Procedure | 100%, 110% (mandatory safety factor), then overload ramp for reserve and shutdown behaviour (not pass/fail) |
| Criteria | 12 V cut-off 11.7 V; 12 V ripple cut-off 60 mV (set in 2014), "like" below 30 mV; minor rails 35 mV |
| Not run | Hot box, 90 V, hold-up, crossload, transients (the creator mentions TecLab now has power-surge equipment, not used on this unit) |

## Results

### 100% load (800 W, 115 V)

| Metric | Value |
|---|---|
| Voltages | "Perfect" stability, all rails very close to nominal; exact figures not spoken |
| Efficiency | 87.8% (needs 87%) |
| Power factor | 99.9% (loader rounded to 1) |
| Ripple 12 V | 51.5 mV |
| Ripple 5 V | 14 mV |
| Ripple 3.3 V | 19 mV |
| Ripple 5VSB | 15 mV |
| Hotspot | 90-92°C, then 96-97°C at the hottest point |

### 110% load (880 W)

| Metric | Value |
|---|---|
| 12 V change | About 0.02 V |
| Efficiency | Still Gold (figure not spoken) |
| Ripple 12 V | about 53 mV (+1.5 mV) |
| Ripple 5 V | under 15 mV |
| Ripple 3.3 V | under 20 mV |
| Ripple 5VSB | 15-16 mV |
| Hotspot | 97.4-99°C ("almost 100") |

### Overload ramp

| Output | % over rating | 12 V | Efficiency | Ripple 12 V |
|---|---|---|---|---|
| 950 W | 18.7% | 11.92 V | 86.4% | 55 mV |
| 983 W | — | — | — | — |
| 1000 W | 25% | — | 85.6% | over 60 mV |
| about 1035 W | about 30% | — | 85.5% | 64 mV |
| 1047 W | — | — | 84.9% | — |
| 1050 W | 31-32% | — | 84.8% | — |
| **Shutdown** | about 31% (at about 1050 W) | — | — | — |
| Restart | Came back on at 1010 W | — | — | — |

| Other | Value |
|---|---|
| Cable temperature at 950 W | 36°C |

## Teardown and build quality

- Good, modern design: LLC resonant, DC-DC, synchronous rectification, full EMI stage, relay, MOV, Nichicon 105°C primary, rifle-bearing fan.
- Secondary uses ChengX; the creator no longer calls them bad: ChengX is the largest capacitor maker (over 6 billion a year), makes capacitors for Panasonic, Rubycon and TK (Toshin Kogyo, from 2023) and supplies Great Wall (Corsair/CWT), Delta, HKC (Galax PSUs) and others.
  Ares (Cybenetics) agreed the old capacitor tier list is outdated and started a new one; TecLab bought a BK Precision capacitor tester.

## Other topics covered

- Why Gamemax "stood out in 2023": the GX and GX Pro lines (LLC, DC-DC, good capacitors); Gamemax Brazil has a contract that components cannot be downgraded; Aris at Cybenetics was also surprised.
- Gamemax Brazil imports its own units for the Brazilian market (units sold abroad may differ); official stores on Mercado Livre, Amazon, AliExpress, Shopee; direct sales to KaBuM and Terabyte; Reclame Aqui score 8.6 (Galax 8.9).
- Warranty debate: 10-year warranties that require shipping abroad are worth little on a R$ 500 PSU; Brazil-serviced warranty matters more.
- "Judge PSUs by model, not brand": Corsair CV550 had high ripple while the AX1600i is excellent; a Corsair unit tested the day before failed TecLab ripple limits.
  An MSI MAG 650 was found with a changed capacitor (240,000 views on his tweet).
- Superframe 500 used the TecLab seal without ever being tested; it was removed after he complained.
  Rise Mode printed TecLab's "chora na linguiça" seal on its box with permission.
- Old pre-2018 test videos were made private (about 500 videos removed); One Power was already bad in 2017.
- Home testing: you cannot check ripple or efficiency without an oscilloscope; use stress tests (3DMark Time Spy Extreme GT2, Steel Nomad, Speed Way, Superposition 8K, Metro benchmark, OCCT artifact scanner); FurMark at most 15-30 minutes.
- PSU sizing: use an online PSU calculator in Expert mode at 100% load and add 15% headroom.
- A viewer bought a GX Pro for R$ 799 (auto-captions; model number cut).

## Creator's conclusions

- Approved "without reservations" in all instrumented items.
- Best items: efficiency (Gold with 0.8 point margin at 100%, still Gold at 110%) and voltage stability; worst item: 12 V ripple at 51.5 mV, under the 60 mV cut-off but above the 20-30 mV he expected.
- Ripple and temperature barely changed from 100% to 110%, a sign the unit was comfortable.
- Shut down at about 31% overload and restarted, which TecLab prefers to a failure.

## Relevance to the build

- 800 W Gold with two separate PCIe split cables and a 3-year Brazilian warranty is more than enough for a 140-310 W GPU plus a ~90 W Ryzen 5 7600 (inference: about 50-55% load at peak).
- The 51.5 mV 12 V ripple is the highest of the GX units tested (GX750 30 mV, video 113; GX700 37 mV, video 112), so the GX750 or GX700 look like better picks if prices are similar (inference).
- No hot-box test; 96-99°C hotspot at an unspoken ambient, so behaviour at 40°C is unknown (inference).
