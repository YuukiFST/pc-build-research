# 132 · Cooler Master MasterWatt 550 W 80 Plus Bronze (TecLab live test)

- **Channel:** TecLab (Ronaldo Buassali, with Jackson on the bench)
- **Title:** REVIEW DA FONTE Cooler Master Masterwatt 550W Bronze. Será que sobrevive?
- **URL:** https://www.youtube.com/watch?v=eBwl0yCMgcM
- **Date:** 2023-09-22
- **Duration:** 1:10:17
- **Format:** live stream
- **Test starts at:** about 00:07:13, when the input is set to 115 V and the 10-minute stabilisation begins (found in transcript).
- **Transcript:** `sources/transcripts/20230922_review-da-fonte-cooler-master-masterwatt-550w-bron_eBwl0yCMgcM/`
- **Caption note:** auto-generated Portuguese. Much of the bench data is shown on screen and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.

## Unit under test

| Item | Value |
|---|---|
| Wattage | 550 W |
| Efficiency rating | 80 Plus Bronze (82% at 115 V) |
| ATX | ATX (ATX 3.x not claimed) |
| Modularity | Semi-modular (fixed mandatory cables plus modular sockets); modular board fed by wires for 3.3 V and 5 V and two PCB terminals for 12 V |
| Topology | DC-DC (two DC-DC boards for 3.3 V and 5 V) |
| Primary capacitor | Elite, 85°C |
| Secondary capacitors | 7 Ltec plus 3 Elite (Ltec is Tier 4) |
| Fan | Box: "dynamic", sealed, lubricated, dust-proof (loop-dynamic type, per the box) |
| EMI / input | One MOV, two X capacitors, 2+2 Y capacitors, full EMI stage; dual rectifier bridge with heatsink |
| PCB | Single-sided (cost saving) |
| Cables | PCIe cable uses a thicker gauge to support the split (box: 16 AWG and 18 AWG; the auto-captions garble the exact text) |
| Warranty | 5 years |
| Sample origin | Sealed unit sent by Guiga Games |

## Test setup

- TecLab load bench, oscilloscope, thermal camera.
- Input 115 V; 10 minutes per step.
- Steps: 100% (550 W), 110% (605 W), then a climb to see whether the unit shuts down.
- TecLab cut lines: 11.7 V and 60 mV on 12 V (a little tolerance to 62-63 mV), 35 mV on minor rails; ATX allows 11.4 V and 120 mV.
- Ambient not spoken in this live (TecLab standard is 25°C ± 1).

## Results

| Load | Efficiency | Voltages | 12 V ripple | 5 V ripple | 3.3 V ripple | 5VSB ripple | Hot spot |
|---|---|---|---|---|---|---|---|
| 550 W at power-on | — | — | 60 mV | 26 mV | 20 mV | 30 mV | — |
| 550 W (100%) after warm-up | 83.1% | all slightly above nominal (12 V above 12 V) | 68-72 mV (76 mV at one reading) | 32 mV | OK (value not spoken) | 38 mV (above the 35 mV cut) | 111-113°C |
| 605 W (110%) | 82.1% | stable | 72 mV | 32 mV | 30 mV | 34-35 mV | 114°C |

### Overload / OPP

| Load | Overload | Observation |
|---|---|---|
| 700 W | 27% | 12 V ripple reaches 120 mV (ATX limit) |
| About 700-720 W | 27-31% | Power stops rising; 12 V falls to 11.2, 11.1, 10.9 V; ripple runs away |
| — | — | No shutdown: unit loses control instead of tripping |

- Ronaldo: only a 3-4°C rise from 100% to 110% shows 111°C was not dangerous; TecLab has seen units survive 160-170°C under heavy overload.

## Teardown and build quality

- Elite primary capacitor, but rated 85°C: Ronaldo asks Cooler Master to use 105°C parts for hot Brazil (Arrhenius rule: each 10°C cooler doubles electrolytic life). He notes 40°C winter days in Brazil that year.
- Secondary mostly Ltec (Tier 4) with a few Elite; he expected better than Ltec from Cooler Master.
- Single-sided PCB: "totally unnecessary" saving for the price; soldering is good.
- Cables fine; no cable heating issue.

## Other topics covered

- An unnamed 550 W prototype seen at TecLab: DC-DC, good capacitors on both sides, a promising Bronze design (cannot be named yet).
- Modular cable pinouts are not standardised: ATX defines gauge, current, ripple, tolerances and dimensions, not the PSU-side connector; each maker negotiates with its suppliers (Super Flower uses 9-pin).
- ATX 3.0 and 3.1 tighten power excursion and change the 12VHPWR cable; old XPG units dropped in price because new-standard units arrived.
- Explainer: "Bronze" means at least 82% efficiency at 115 V, not quality; going from 82% to 90% gets harder at every step.
- The Corsair CV line gave 80-90 mV ripple on two units tested the same day: inside ATX, outside TecLab's criteria.
- TecLab's earlier i9-9900K plus RTX 2080 Ti overclock live: 420-430 W became 850-900 W, which is why TecLab tests past 110%.
- Nexus NX650: not tested. Super Flower Kyber: not tested. Super Flower 1000 W, 850 W and the cheaper 500/650 W models tested earlier were good.
- A viewer's RX 7900 XTX sent to TecLab was lost by the courier.

## Creator's conclusions

- Meets every ATX specification and its Bronze claim with a good margin, with 5 years of warranty, so "nobody can say Cooler Master does not deliver".
- By TecLab's own criterion it does **not** pass on ripple (about 72 mV versus the 60 mV cut); 5VSB also over 35 mV.
- Wants 105°C capacitors, better than Ltec, and a double-sided PCB; the 5-year warranty partly compensates.
- Did not shut down in overload, which TecLab would like but does not require.

## Relevance to the build

- Inference: 550 W suits a Ryzen 5 7600 with a 140-200 W GPU, and is tight for a 250-310 W GPU.
- Inference: the 5-year warranty is a real plus in Brazil, but 85°C primary capacitors in a 40°C room cut into that lifetime. A unit with 105°C capacitors is preferred.
