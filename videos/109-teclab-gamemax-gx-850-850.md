# 109 · Gamemax GX 850 850W, plus XPG Kyber 850W (TecLab extreme test: 50°C, 90 V)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench and Burt; guest Rodrigo Zardo, Gamemax Brasil commercial, nicknamed "caramujo")
- **Title:** REVIEW DA FONTE GAMEMAX GX 850 - TESTES EXTREMOS ✞ 50ºC, 90V, 1080W ✞
- **URL:** https://www.youtube.com/watch?v=docPdAajzHE
- **Date:** 2023-12-01
- **Duration:** 2:06:51
- **Format:** live stream
- **Test starts at:** GX 850 test starts at about 00:35:39 (wall clock "17:13" read aloud); the unit was placed in the 50°C chamber at about 00:27-00:29. The second unit (XPG Kyber 850) starts at about 01:19 (wall clock "18 horas e pouco"). Found in transcript (approximate).
- **Transcript:** `sources/transcripts/20231201_review-da-fonte-gamemax-gx-850-testes-extremos-50o_docPdAajzHE/`
- **Caption note:** auto-generated Portuguese captions. Many bench readings were shown on screen and only partly spoken; readings not spoken aloud are missing from the transcript. The live mixes heavy sarcasm with real verdicts (the hosts say so on air, "sarcasmo ativado"); this note records the serious verdict given at 01:10-01:15 and 01:31-01:36.
- **Related:** the GX850 Pro was tested at standard conditions in video 110.

This is **not** a standard TecLab test.
It is a deliberate "super stress" torture test: full and over-rated load at 50°C ambient and 90 V input, run until the unit dies.

## Test conditions and rationale

| Item | Value |
|---|---|
| Chamber (environment chamber) ambient | 50°C target; readings 49.9°C and 51.7°C (the door was opened while loading the unit) |
| Input voltage | 100 V, then 90 V (90.2-90.5 V), back to 115-116 V for overload |
| Reference test from Aris (Cybenetics) | "super stress": 100 V, full load, 47°C, 4 minutes |
| Earlier TecLab extreme test | 90 V, full load, 3 minutes, at 40°C |
| Why 90 V | Units are rated 100-240 V; with a 10% engineering margin, 100 V / 1.1 = 90.9 V |
| Why 50°C | Brazilian rooms hit 37-38°C (Rio de Janeiro, São Paulo), and inside a case 42-45°C or more is normal; 80 Plus tests at 18-28°C |
| Wall draw at 850 W, 87% | 850 / 0.87 = 977 W (calculated on the whiteboard) |
| Previous day's demo | the same kind of unit went from 87-89°C hotspot at 115 V to 138-139°C at 90 V (about +45-50°C), at about 25°C ambient |

## Unit 1: Gamemax GX 850 (non-Pro)

### Unit under test

| Item | Value |
|---|---|
| Wattage | 850 W |
| Rating | 80 Plus Gold (87% at 115 V); joke "Gamer" seal; no Cybenetics yet (Gamemax says every GX is being certified at Cybenetics) |
| Standard | ATX 2.x; **not** ATX 3.0, no 12VHPWR / PCIe 5.0 cable (that is the Pro) |
| Modularity | Modular (blue-sleeved cable), modular panel soldered to the main PCB |
| Cables | CPU cable with a split; two PCIe cables, each with a split; all 18 AWG |
| Connectors on panel | Compared with the Pro: the Pro has 4 PCIe/CPU sockets and the 12VHPWR; the GX 850 has 3 (1 CPU, marked blue, and 2 PCIe); further counts of 24-pin/Molex sockets were garbled by the auto-captions |
| Accessories | Pouch, screwdriver (no cable bag) |
| Topology | Active PFC, LLC resonant primary, synchronous rectification, DC-DC for 3.3 V and 5 V |
| Primary capacitor | Nichicon, 105°C |
| Secondary capacitors | ChengX ("Sheng X") electrolytics plus some solid capacitors (brand read as "B cap", unclear); solid caps only on the modular panel and DC-DC, none in the main secondary |
| Inductors | Shielded inductor (a plus, costs efficiency) |
| Input | Complete EMI filter, fuse, MOV, relay, thermistor, dual bridge rectifier clamped to a heatsink |
| Fan | Brushless, "simple, standard in Brazilian PSUs"; bearing type spoken as "leberry" (the auto-captions garbled it; likely a sleeve or rifle bearing) |
| Protections | No shutdown before death in this test |
| Price (Kabum, read live 2023-12-01) | R$ 559 |
| Sample origin | Supplied by Gamemax Brasil (Rodrigo present) |

### Results at 50°C

Readings were spoken while the camera was on the chamber; many values were only on screen.

| Phase | Input | Load | Reading spoken |
|---|---|---|---|
| Start (17:13 wall clock) | 100 V | 850 W | ripple 12 V 40 mV; efficiency "85" (spoken by the guest, unclear whether that is the reading) |
| Lowering voltage | about 92 V | 850 W | hotspot (thermal camera through the chamber) 132, 145, 150, 154, 155, 156°C (156°C the maximum) |
| 90 V | 90 V | 850 W | ripple went out of control ("despirocou") |
| Back to 115 V | 115-116 V | 850 W | hotspot dropped to 120°C, then 116°C; the creator says the secondary is suffering from the heat |
| Recovery | 115 V | 850 W | efficiency 87-88%; stabilised at 50°C after about 10 minutes total |
| Overload | 115 V | 1,000 W | ripple high (value garbled; "72" read aloud; the guest jokes that the input is 230-250 V) |
| Overload | 115 V | 1,000 W + 30 W steps | ripple about 100 mV |
| Overload | 115 V | 1,050 / 1,060 W | 24% over rating (as spoken) |
| Overload | 115 V | 1,080 W | 27% over rating; 12 V ripple about 130 mV ("regulando em 130 mV") |
| **Failure** | 115 V | about 1,040-1,080 W | **died** after about 17-18 minutes at 50°C (18 minutes in the final summary); it regulated, lost control, recovered once, then shut off and never turned on again; strong burnt-electrolyte smell, no flames |

The load at death is spoken two ways: the on-air summary says "1,040 W, 50°C, 90 V", while chat and the hosts later say it reached 1,080 W.
Both overloads (Gamemax and XPG) were done at about 115 V, not at 90 V (stated at 01:28).

A reading of "123" is spoken while the dead unit sits in the chamber; the captions do not say what it refers to.
The case was too hot to hold after removal (the guest estimates "about 100°C").

### Teardown

- No visible black mark on the PCB at first; then the 12 V synchronous rectification area on the secondary showed cooking/discolouration ("the secondary was already collapsing").
- Clean design on one PCB, LLC resonant, DC-DC, shielded inductor, Nichicon primary.
- Compared with the GX850 Pro (opened side by side): the Pro has Teapo secondary capacitors plus solid capacitors, more SMD parts, a bigger modular PCB, the primary capacitor in the middle of the unit, smaller rectifier heatsinks and runs cooler; the GX 850 has fewer and lower-tier secondary capacitors and its primary switchers sit on the shared heatsink. "They are different designs, not the same unit with a different cable."

## Unit 2: XPG Kyber 850 (comparison, same chamber)

The captions call it "kibe"/"kyber"; the creator later calls it "this XPG unit".

| Item | Value |
|---|---|
| Wattage / rating | 850 W, 80 Plus Gold |
| Connector | Has the 12VHPWR cable, but the creator says it is not ATX 3.0 |
| Modularity | Non-modular |
| Price | About the same as the GX 850 (value not spoken) |

| Phase | Input | Load | Reading spoken |
|---|---|---|---|
| Start, 50°C | 116-118 V | 850 W | ripple already 60-70 mV at the start |
| 90 V | 90.2-90.5 V | 850 W (100%) | ripple jumped to about 200 mV, possibly 300 mV, then fell back to 40 mV; this repeated two or three times; an efficiency reading "94 9" is garbled |
| 90 V | 90 V | 850 W | hotspot 134, 135, 137, 140, 144°C (about 5 minutes in) |
| Overload | about 115 V | 890, 935, 974 W | ripple rising past 300, 400, 500 mV on screen; "138" read aloud |
| **Shutdown** | about 115 V | read as "140" (likely 1,040 W, the captions cut the number) | **shut down at about 9 minutes and turned back on**; the hosts believe it was over-temperature protection; it then ran at 1,040 W for a confirmation |

## Other topics covered

- **80 Plus vs Cybenetics:** 80 Plus tests at 18-28°C, charges per unit, publishes a three-chart sheet and does not measure cables; Cybenetics uses a hot box and environment chamber with hundreds of measurements but has a smaller database. The efficiency promise is at 115 V or 230 V (European standards), not at 100 V.
- **What a PSU legally promises:** only ATX (120 mV ripple on 12 V, 50 mV on small rails, 12 V not below 11.4 V) and 80 Plus efficiency (82% at 115 V for Bronze); under 80 Plus a maker can swap components freely as long as efficiency holds (example: EVGA removing a varistor). Cybenetics lists components, so a swap is reportable. Swapping a part can also change efficiency (bigger caps help hold-up but cost efficiency).
- **Gamemax statements (Rodrigo):** GX line has a component contract; any substitution must be same tier and is published on the site; every GX is going to Cybenetics; earlier Cybenetics units were GM-series (maybe GM600, maybe GP400; discontinued); 500 W models were dropped because their cost is close to 600 W; GS/GP batches varied in the past, which pushed Gamemax to the GX contract. GS600 is a simpler ATX 2.0 design (cheaper capacitors, simpler rectification).
- **Brazil prices read live (Kabum/Pichau/Google Shopping, 2023-12-01):**

| PSU | Price | Notes |
|---|---|---|
| Gamemax GX 850 (Gold, modular, ATX 2.x) | R$ 559 | Kabum |
| Gamemax GX850 Pro | about R$ 130 more than the GX 850 | Rodrigo, Kabum |
| Cooler Master MWE Gold 850 | R$ 859 | Kabum |
| Gigabyte Gold modular 850 (ATX 2.31) | R$ 859 | Pichau; 53% more than the GX 850 |
| MSI MAG 850 (ATX 3.0, Gold) | R$ 629 | Kabum; "if it passes, animal value", not tested |
| Corsair RM 850 Gold | over R$ 1,000 | Mercado Livre |
| XPG Core Reactor 850 | about R$ 1,700 | Magazine Luiza |
| Terabyte SuperFrame (Cybenetics Gold, with 12VHPWR) | R$ 759 | Terabyte; 36% more than the GX 850 |
| Asus (model not clear) | "R$ 339" read aloud | garbled; the creator says Asus is much more expensive |

- **Chat answers:** a Corsair (model read as "x1500") blinking a red LED is entering protection, contact Corsair; Corsair CX 550 rated "5 to 6 out of 10", usable, better than the CV; Galax GPUs "should" use Super Flower or "CIC" (captions, probably Seasonic), Platinum or better (joke tone); ripple explained as AC residue from the secondary switching.
- **IEC certification:** the creator says Gamemax should pursue IEC certification: electrical safety (captions read "6.950", likely IEC 60950) and electromagnetic compatibility ("61.000", likely IEC 61000) and quote MTBF (he shows a 100,000-hour, 11.4-year rating on another unit).
- **LLC resonant explained:** a capacitor-plus-two-inductor resonant circuit that switches near zero crossing, raising efficiency and needing smaller heatsinks; versus older group-regulated designs.
- **"Fonte caramujo":** the hosts joke about a crowdfunded TecLab-designed PSU for hot Brazilian conditions.

## Creator's conclusions

- **Serious verdict (01:10-01:15, 01:31-01:36):** the GX 850 behaved "super well". The test (90 V, 50°C, about 18-20 minutes, then over 1,000 W) is far harsher than Aris's 100 V / 47°C / 4-minute super stress test, and no PSU is designed to survive it. TecLab killed it on purpose.
- Modern, well-built design (LLC resonant, DC-DC, single clean PCB). Two criticisms: ChengX secondary capacitors (ripple was still decent, about 40 mV, even in the heat) and a basic fan; a Gold unit should have a better fan.
- Value: at R$ 559 it is much cheaper than R$ 759-859 rivals; adding better caps and fan would raise the price. "If you need ATX 3.0 or plan a GPU upgrade, the Pro (about R$ 130 more) is worth it."
- The on-air "reprovada"/"defeito de fabricação" lines were sarcasm, as the hosts state later.
- XPG Kyber 850: lost ripple control two or three times at 90 V / 50°C (very high ripple) before shutting down on over-temperature during overload; it survived, but behaved worse than the Gamemax before the Gamemax died.
- No TecLab seal applies; this is an "experience", not the standard test.

## Relevance to the build

- This is the most relevant heat test so far for a 40°C room: at 50°C ambient and 850 W, the GX 850 hotspot reached about 156°C at about 92 V and 116-120°C at 115 V, and it held full rated load for many minutes before it was pushed over 1,000 W.
- Inference: a Ryzen 5 7600 plus a 140-310 W GPU draws about 250-450 W, about 30-55% of this unit's rating, so even a 40-45°C case interior should leave a wide margin.
- Inference: Brazilian 127 V mains that sag towards 100 V raise PSU temperature sharply (+45-50°C hotspot from 115 V to 90 V in the previous day's demo); a 220 V outlet or a UPS/stabiliser helps in a hot room.
- At R$ 559 (December 2023) the GX 850 is one of the cheapest 850 W Gold options with a modern DC-DC/LLC platform; the Pro (about R$ 690, inference from the R$ 130 gap) adds ATX 3.0 and 12VHPWR.
- The XPG Kyber 850's ripple instability at 50°C / 90 V is a caution for hot rooms with weak mains (single extreme test, inference).
