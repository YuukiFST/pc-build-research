# 113 · Gamemax GX750 750 W Gold (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench; a Gamemax representative nicknamed "Caramujo" (Rodrigo) is present)
- **Title:** REVIEW DA FONTE GAMEMAX GX750 COM AULA DE FÍSICA. SERÁ QUE PASSOU?
- **URL:** https://www.youtube.com/watch?v=MIrC8e_L6dg
- **Date:** 2023-12-07
- **Duration:** 1:59:23
- **Format:** live stream (second test of the night; the Gamemax GX1250 Pro was tested about 2 hours earlier in a separate live)
- **Test starts at:** about 0:44:36 (found in transcript, approximate): "Vamos ajustar aqui para 750", 750 W applied.
  Whiteboard physics lesson (efficiency, ATX tolerances, ripple criteria) runs from the start to about 0:27:00; unboxing about 0:27:40-0:34:00; first 100% readings at about 0:47:43; overload ramp ends with a shutdown at about 1:20:10; teardown from about 1:32:36.
- **Transcript:** `sources/transcripts/20231207_review-da-fonte-gamemax-gx750-com-aula-de-fisica-s_MIrC8e_L6dg/`
- **Caption note:** auto-generated Portuguese captions.
  Bench readings were shown on screen (test loader, oscilloscope, thermal camera) and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.
  The description only says a Montech and a Gamemax were up for a viewer poll.

## Unit under test

| Item | Value |
|---|---|
| Model | Gamemax GX750 (not the Pro version; "Pro" is only in the part number, not on the box) |
| Wattage | 750 W |
| Efficiency rating | 80 Plus Gold (87% required at 100% load, 115 V) |
| ATX version | Not stated for this unit. The creator says all GX **Pro** units are ATX 3.0 and PCIe 5.0, and the non-Pro GX850 is "ATX 2.0" without PCIe 5.0; inference: the GX750 non-Pro is ATX 2.x |
| Modularity | Full modular ("100% modular"), soldered modular panel |
| OEM / platform | Not named in this video |
| Topology | Active PFC, LLC resonant, synchronous rectification (with a small heatsink), DC-DC for 5 V and 3.3 V |
| EMI filter | Complete: coil, two Y plus two Y capacitors, two X capacitors; MOV (surge), NTC thermistor (inrush), relay |
| Bridge rectifier | Screwed to the main (LLC) heatsink |
| PFC coil | Shielded |
| Primary capacitor | Nichicon, 105°C |
| Secondary capacitors | ChengX electrolytics (105°C, called low-cost); solid capacitors on the DC-DC board and on the modular panel |
| PCB | Dual layer; one jumper wire (the Pro line has none) |
| Fan | Sleeve bearing, brushless, not fluid dynamic (brand not spoken) |
| Cables (as connected on the bench) | CPU split 4+4 (one cable, two ends), two PCIe split cables, three SATA cables, one Molex cable with three connectors |
| Cable gauge | 18 AWG |
| AC cord | 1 mm² conductors (not 0.75), Brazilian-standard plug |
| Accessories | Pouch with glove and screwdriver (all modular GX: 650, 750, 850, 1050, 1250); the cabled GX600/700/800 do not get them |
| Protections | Not listed on air; the unit shut down under overload (see Results) |
| Warranty | Not stated |
| Price | R$ 489.99 at KaBuM (looked up live, 2023-12-07); the GX650 was R$ 439.99 |
| Sample origin | Sealed retail box, serial checked against the box; the creator thanks "Giga Games" for sending several PSUs. Chosen by a channel poll: Gamemax 52% vs Montech (650 W) 48%, 269 votes |

## Test setup

| Item | Value |
|---|---|
| Load | TecLab test loader (electronic load) |
| Input | 115 V via variac (read 115-116 V, 115.6 V during overload) |
| Ambient | 24.6°C |
| Warm-up | 10-15 minutes at 100% load before readings (read at 14 minutes) |
| Procedure | 100% load, then 110% (mandatory "engineering safety factor", same 10% as Cybenetics), then an overload ramp to find the power reserve and whether the unit shuts down, loses control or fails. The ramp is not a pass/fail criterion |
| TecLab criteria | 12 V cut-off 11.7 V (ATX allows 11.4 V); 12 V ripple cut-off 60 mV, "good" below 30 mV (ATX allows 120 mV); minor rails cut-off 35 mV, ATX allows 50 mV |
| Temperature method | Thermal-camera hotspot, not Cybenetics-style air in/out delta |
| Not run | 50°C hot box, 90 V low-line, hold-up, transient, crossload, ATX 3.0 power-excursion (equipment for it "already bought, arriving") |

## Results

### 100% load (750 W, 115 V, 24.6°C ambient)

| Metric | Value |
|---|---|
| 12 V | 11.90-11.93 V |
| 5 V | 4.88-4.90 V (worst) |
| 3.3 V | 3.21 V |
| Efficiency | 87.1-87.2% (needs 87%; first reading "87 and something") |
| Power factor | 99.9% |
| Ripple 12 V | 30-31 mV (30.4-30.8 mV) |
| Ripple 5 V | 7.2-8 mV |
| Ripple 3.3 V | "excellent", number not spoken |
| Ripple 5VSB | 10-11 mV |
| Hotspot | 103-105°C |

### 110% load (825 W)

| Metric | Value |
|---|---|
| 12 V | 11.87 V |
| Efficiency | about 86% (above Silver 85%, below Gold) |
| Ripple 12 V | about 30 mV (unchanged) |
| Ripple 5 V | about 8 mV |
| Ripple 3.3 V / 5VSB | unchanged, below 30 mV |
| Hotspot | 107-108°C (up about 4-5°C) |
| Cable temperature | 37°C |
| Wall draw (worked example) | 825 / 0.86 = 958.6 W |

### Overload ramp (115 V)

| Output | % over rating | Ripple 12 V | Other |
|---|---|---|---|
| 860 / 888 / 900 W | 20% at 900 W | — | — |
| 915 W | 22% | — | — |
| 950 W | 26.6% | 43-44 mV | — |
| 975-979 W | 30% | — | — |
| 990 W | 32% | 58 mV | — |
| 1005 W | 34% | 60-62 mV | Efficiency 82.8%; "rain" on the scope trace attributed to temperature |
| 1016 W | 35% | — | — |
| 1040 W | 38% | 62 mV | — |
| 1054 W | 40% | — | — |
| 1065 W | 42% | — | 12 V 11.6 V; **shut down** |
| Restart | — | — | Turned back on at 1050 W |
| 1070 / 1090 W | — | — | Ramped again after the restart; no further outcome spoken |

## Teardown and build quality

- Modern design for its class: LLC resonant, synchronous rectification, DC-DC, complete EMI stage, relay, MOV and thermistor.
- Primary Nichicon 105°C; secondary ChengX 105°C plus solid capacitors on the DC-DC board and modular panel.
- All capacitors are 105°C rated.
- Solder well reinforced; modular panel soldered; electrical insulation sheet present.
- Criticisms: sleeve-bearing fan (would prefer fluid dynamic or rifle bearing, mainly for horizontal mounting; durability unknown) and low-cost ChengX secondary capacitors (higher ESR, quality drops over time; would prefer tier-2 such as Capxon or better).

## Other topics covered

- Whiteboard lesson: 80 Plus only measures efficiency, not quality; no cable length or temperature standard (tested at 18-28°C).
  An 80% efficient 1000 W PSU pulls 1250 W from the wall, not 1200 W.
- ATX 3.0 (and 3.1, backward compatible): must hold 160% load for 10 ms and 200% for 100 µs; a 1250 W unit must survive 2000 W and 2500 W transients; low-load efficiency rule at 2% load: 60% minimum, 70% recommended; over 100,000 on/off cycles.
  Because of that, ATX 3.0 units cannot shut down by OPP/OCP below those transients, so TecLab expects over-temperature (OTP) supervision instead.
- Gold vs Platinum differs by only about 2 points and Platinum vs Titanium by about 1 point at the relevant loads; only Titanium is certified at 10% load.
- The GX1250 Pro tested earlier the same day did not shut down in overload (it failed); the GX750 did shut down. The Pichau Nidus 850 also shut down.
- Gamemax GX line overall: all GX units tested so far passed with modern designs (LLC, DC-DC, good primary capacitors); the GX1250 Pro had a large Nichicon and 16 AWG cables everywhere, even SATA.
- Box confusion: GX850 Pro (white, ATX 3.0/PCIe 5.0) vs GX850 non-Pro (ATX 2.x); a viewer who received the wrong one should claim it with the store. The white GX850 only exists as Pro.
- Gamemax units are sold at Amazon, Mercado Livre, Terabyte, KaBuM and Gigantec; TecLab tests, it does not "homologate" any PSU.
- A Kyber 850 Gold has only one PCIe split cable, which TecLab dislikes for a 3080-class card.
- MSI used an 85°C ChengX primary in one unit; 85°C capacitors are "not adequate at all for a hot country like Brazil".
- Chat answers: an old EVGA 1000 G (Super Flower OEM) can probably run a 4090, but a new ATX 3.x unit is suggested; a used XFX 550 Pro (Seasonic OEM) is fine; a Corsair VS500 should not be used with an overclocked Ryzen 5 1600; used PSUs cannot be judged without opening or test equipment.
- TecLab plans its own PSU line, to be Cybenetics-certified, not 80 Plus.

## Creator's conclusions

- Approved "without any doubt", "pode comprar": excellent electrical behaviour (voltages, 30 mV ripple, power factor, efficiency with a small margin) and a shutdown in overload at about 42%, better supervision behaviour than the GX1250 Pro.
- The 103-105°C hotspot is high but not near collapse, since 110% load raised it only a few degrees.
- Two suggestions: a fluid dynamic or rifle bearing fan and better secondary capacitors than ChengX.

## Relevance to the build

- At R$ 489.99, a 750 W Gold full-modular unit with 30 mV ripple and two separate PCIe split cables covers a 140-310 W GPU plus a ~90 W Ryzen 5 7600 with wide margin (inference: peak system draw around 450 W, about 60% load).
- It held Gold efficiency at 100% only by a small margin at 24.6°C and was not tested at 50°C or 90 V, so behaviour in a 40°C room is unknown; the hotspot already reached 103-108°C at 25°C ambient (inference: expect higher internal temperatures and faster ChengX ageing at 40°C).
- The sleeve-bearing fan is the weakest part for long life in heat (inference).
- Probably ATX 2.x (inference), so it lacks a native 12V-2x6 cable; fine for 8-pin GPUs.
