# 135 · Redragon RGPS 500W (TecLab live test)

- **Channel:** TecLab (Ronaldo Buassali hosting, Jackson running the bench and teardown; Burti, "Papagaio" and "Barba" in the room)
- **Title:** O teste mais pedido do Brasil (Redragon x Esquadrão Anti-Bombas)
- **URL:** https://www.youtube.com/watch?v=id0j0ZJPJ2E
- **Date:** 2020-10-20
- **Duration:** 3:38:44
- **Format:** live stream
- **Test starts at:** about 0:36:30 (found in transcript: the 15-minute full-load timer starts at "21h19" Brasília time, and at 0:38:19 "Jackson já tá com os 500 Wats aplicados"); 100% results at 0:52-0:57, 110% at 0:58-1:03, power-reserve run 1:07-1:18, teardown 1:22-1:40, verdict 1:41-1:58.
- **Units covered:** one, the Redragon RGPS 500 W ("rgps 500" read off the box at 0:29:46).
  An Aigo PSU bought on AliExpress (sent by viewer Douglas Luz) was shown but left for a later live (0:43).
- **Transcript:** `sources/transcripts/20201020_o-teste-mais-pedido-do-brasil-redragon-x-esquadrao_id0j0ZJPJ2E/`
- **Caption note:** auto-generated Portuguese captions of poor quality; brand names and many numbers are mangled ("re Drago"/"red rabbu"/"rede bravo" = Redragon, "rico"/"ritual"/"rifle" = ripple, "Whats"/"lotes"/"votos" = watts, "ponte" often = "fonte").
  Much of the bench data was shown on screen; only what was spoken aloud is recorded here.

## Unit under test

| Spec | Value | Source in video |
|---|---|---|
| Brand / model | Redragon RGPS 500 W | 0:29:46 |
| Wattage | 500 W | 0:27, 0:33 |
| Efficiency rating | 80 Plus Bronze ("a fonte ela é bronze"; must reach 82% at 100% load, 115 V) | 0:37, 0:59 |
| ATX 3.x / 12VHPWR | Not applicable (2020 unit) | — |
| Modularity | Non-modular | 0:29 |
| OEM | Not identified on stream | — |
| Topology | Not stated; active PFC (box); teardown found a ferrite choke on the 12 V output after the rectifiers | 0:22, 1:36 |
| Box claims | Active PFC, over-voltage and short-circuit protection ("the basic protections"; the rest of the list is garbled in the captions), "hydro-liquid dynamic bearing" fan | 0:22 |
| Primary capacitor | 220 µF 450 V, 105°C, marked "LFW"; the hosts' quick search suggests Toshin Kogyo but they explicitly do not confirm it | 1:27-1:31 |
| Secondary capacitors | Low-cost Asian brand (captions read "Asia X" / "CX"; brand not confirmed) | 1:32-1:33 |
| Fan | Model read as "W14125..." (partly cut by captions), marked 0.2 A, maker read as "Xiangliu Electron"; fan label says hydraulic bearing | 1:24-1:25, 1:33 |
| Input stage | X cap + 2 Y caps at the AC inlet, another X + 2 Y on the board, 2 filter coils (full EMI filter), another X cap near the bridge, NTC thermistor, MOV (varistor), ceramic fuse | 1:26-1:31, 1:58 |
| Bridge rectifier | **No heatsink** | 1:26, 1:39 |
| PCB date code | 2020-02-28, revision 3.1 | 1:37 |
| Warranty | 1 year (from viewers in chat; the host could not find it on the box) | 0:42 |
| Price | R$329 (viewer-reported on stream, 2020-10-20); a live store check at 1:56 mentions R$429 and "went up" or out of stock (captions unclear) | 0:30, 1:53, 1:56 |
| Sample origin | Retail unit from MX Informática (Rua Vitória 247, Galeria São Paulo, store 17, Santa Ifigênia, São Paulo), picked at Redragon's request and authorization; sealed | 0:20-0:22, 0:27 |

## Test setup

- TecLab standard procedure: 100% load for 15 minutes, then 110% (the mandatory overload, following the Cybenetics program TecLab is licensed to use), then a power-reserve run on the 12 V rail until shutdown, explosion or loss of control.
- Loads follow the rail table on the unit's label.
- Input 115 V ("more aggressive than 230 V").
- Ambient 24.5°C; TecLab requires 24-26°C (25 ± 1°C), versus 80 Plus allowing 23 ± 5°C (Ronaldo cites page 22 of the 80 Plus protocol).
- Efficiency tolerance: TecLab accepts down to 81.8% for an 82% target (±0.2 points per unit).
- Ripple cut-offs: 60 mV on 12 V, 35 mV on 5 V / 3.3 V / 5VSB; ATX limits 120 mV and 50 mV.
- Hotspot by thermal camera.
- Detailed manufacturer tests (2%, 10%, 20%, 50%, 100%, 110%) are not run on stream.
  So there are no 90 V, hold-up, crossload or transient results in this video.

## Results

### 100% load (500 W, 115 V, 15 min)

| Parameter | Value |
|---|---|
| Efficiency | 82.1% early; 81.95% at 15 min, counted as 82% (pass, no margin) |
| Power factor | 0.999 |
| +12 V (worst reading) | 11.91-11.92 V |
| +5 V / 5VSB | "very close to 5 V" |
| +3.3 V | "good" |
| Ripple 12 V | 36 mV early; 35.1 mV at 15 min |
| Ripple 5 V | 14.61 mV |
| Ripple 3.3 V | 13.9-14 mV |
| Ripple 5VSB | 28.2 mV |
| Hotspot (bridge rectifier) | 119-120°C (one flashing point read 128°C) |
| Ambient | 24.5°C |

### 110% overload (550 W)

| Parameter | Value |
|---|---|
| Efficiency | about 81% (lost about 1 point) |
| +12 V (worst reading) | 11.85-11.90 V |
| 5 V, 5VSB, 3.3 V | "in great condition" |
| Ripple 12 V | 42.1-42.5 mV |
| Ripple 5 V | 17.2 mV |
| Ripple 3.3 V | 15.5-15.6 mV |
| Ripple 5VSB | 31.9-32 mV |
| Hotspot | 108 → 124 → 129 → 132°C (summarized later as 131°C) |

### Power reserve / OPP and failure

| Load | % of 500 W | Efficiency | +12 V | Ripple 12 V | Notes |
|---|---|---|---|---|---|
| 600-608 W | 20-22% | 80.5-80.6% | 11.81-11.83 V | 47.9 mV | 5 V 17.3-17.4 mV, 3.3 V 15.81 mV, 5VSB about 30.65 mV (captions garbled); PF 0.99x; hotspot 136-147°C |
| 626-641 W | 25-28% | — | — | approaching 60 mV | — |
| 650-656 W | 30-31% | 78.8% | down to 11.7 V | 69-70 mV | — |
| 668-692 W | 34-38% | — | — | 82-88 mV | — |
| 700 W | 40% | — | — | 82-83.5 mV | — |
| 722-725 W | 44-45% | — | 11.65 V | more than double the 60 mV cut-off | audible electrical noise; raising current started to lower power |
| about 730-735 W | about 46% | — | — | below 120 mV (exact value cut by captions) | **died**: no restart, 5VSB gone |
| after failure | — | — | — | — | hotspot 115°C right after shutdown |

- No protection tripped before the failure: the unit kept delivering power until it burned out.
- Post-mortem (1:23, 2:29): the bridge rectifier had shorted; the fuse case is ceramic, so it could not be checked by eye.
- The hosts joked the store unit might be "tuned", then dismissed it: a doctored unit would not have been allowed to burn.

## Teardown and build quality

- Air guide plastic directs flow to the rear grille.
- Full EMI filter and surge protection (MOV) present.
- No heatsink on the bridge rectifier, which was the hottest point (120°C at 100%, 131°C at 110%) and the part that failed.
- Small 220 µF primary capacitor; low-cost primary and secondary capacitors, normal for the price.
- A ferrite choke on the 12 V rail after the secondary filter coil, which the hosts credit for the low ripple.
- Solder shiny and level, no excess, no cold joints, no flux residue; a few SMD parts on the solder side; the cable solder pads are bulkier.
- Fan is labelled hydraulic bearing, which the hosts count as a positive.

## Other topics covered

- TecLab judges models, not brands: one brand can have models from a cheap OEM and from Super Flower (EVGA cited), and a model can change components under the same part number while keeping its 80 Plus certification (0:03-0:08).
  Cybenetics publishes internal components, so changes can be caught.
- Most "Japanese" capacitors are made in Malaysia or Singapore (Jonny Guru told Ronaldo this at Corsair) (0:10-0:11).
- Brazilian prices (0:12-0:15): a Titanium unit (Corsair AX1600i) at R$4,050 on KaBuM; Pichau Nidus (which TecLab helped design) was R$229 a year earlier; PSU prices have risen and stock is thin.
- Arrhenius rule: each 10°C cooler roughly doubles electrolytic capacitor life; cheap hot units last less (0:17).
- Warranty as the manufacturer's commitment: the XPG tested the week before carries a 10-12 year warranty (captions unclear); a 450 W Bronze with 5 years was cited (0:17-0:19).
- The XPG 850 tested the previous week shut down cleanly at 119-120% (0:25).
- Viewer budgets for a PSU are about R$280-400 (0:27).
- XFX XTR2 850 W Gold bought by a viewer for R$615; XFX is made by Seasonic (0:51-0:53).
- Redragon 600 W likely shares the platform with a bigger primary capacitor and possibly a bridge heatsink; to be tested later (1:21, 2:05).
- AliExpress is "a double-edged sword": no import tax, but counterfeit and warranty risks (1:22).
- Redragon's director Roni Uemura joined the chat; record audience of 2,820 simultaneous viewers (2:40).
- Chat answers:
  - Asatec 650 W Bronze: unknown; most Asatec units are Super Flower, one 500 W by Andyson (2:21-2:25); realhardtechx.com recommended for OEM lookup.
  - PSUs rated only 200-240 V input are not bad, just regional; 115 V is harder on a PSU; most São Paulo homes are 110 V (2:30-2:35).
  - Overclocking heats a CPU because higher frequency needs higher voltage and does more work (2:26-2:28).
  - Corsair CX450 bought instead: fine, intermediate model, longer warranty (2:15-2:17).
  - Corsair RM850 with a Ryzen 9 3900X: fine for normal use, not for heavy overclocking with a high-end GPU (2:36-2:38).
  - EVGA 750 BQ: HEC-made per Jonny Guru's 2016 review (performance 8, functionality 9, value low); an EVGA 650 tested by TecLab had its surge protector removed, which became a scandal (2:51-3:03).
  - Corsair HX850i: use single-rail mode (3:03-3:05).
  - Gamemax GM 500/600: similar cost-benefit class to this Redragon; Gamemax units that passed Cybenetics should meet spec; 3-year warranty (3:05-3:12).
  - RTX 2060 + Ryzen 5 3600 choice: Gamemax 650 (about R$350; R$301-353 on Mercado Livre), Corsair CV650 (about R$500, 43% more than the Gamemax), Redragon 700 W (R$629, untested): cheapest pick is the Gamemax, mid-price the Corsair (3:16-3:24).
  - Corsair VS500 was tested by TecLab: honest, low-cost parts, 3-year warranty (3:24-3:26).
  - Molex-to-PCIe adapters: avoid; temporary use on the 6-pin only (6-pin 75 W, 8-pin 150 W); native cables are always better (3:27-3:33).
  - Corsair CX550 vs CX650: same design, decent parts; one bad lot exploded but is believed gone from the market; buy the 650 if possible (3:33-3:35).
  - PC shutting down under CPU load likely points to an insufficient PSU (3:13-3:15).
  - TecLab's "Consciência elétrica para PCs" series (2016) explains grounding, line filters and stabilizers; an isolation transformer of about 1,000 VA covers a PC and monitor without ground (2:47-2:51).

## Creator's conclusions

- **Passed TecLab's standard tests (100% and 110%)**, but the ending was a failure: it burned at about 730 W instead of shutting down.
- Efficiency met 82% exactly at 500 W with no margin; voltage regulation "very good" (11.91 V worst at 100%); ripple well below the cut-offs (35 mV at 100%, about 42 mV at 110%); hotspot high but tolerated.
- Power reserve of about 46% is "very high" and "not needed": the unit should shut down at around 15-20% over.
- Surprised positively: "I liked the PSU", "an honest PSU", "valiant", "one of the cheapest on the market doing beautiful work".
- Not "a good PSU" in TecLab's sense (good = quality capacitors, fluid-dynamic fan, DC-DC, LLC); it is a cost-benefit unit.
- Requests to Redragon: add a supervisor/OPP that trips at 15-20% overload, add a heatsink to the bridge rectifier, offer a longer warranty (viewers suggested 1 + 1 year).
- For buyers: use it within 500 W (fine up to about 600 W); going past 700 W can damage the PC; not for overclocking.

## Relevance to the build

- A 2020 Bronze 500 W unit with a 120°C bridge rectifier at 24.5°C ambient and no working OPP is a poor fit for a 40°C room and a 140-310 W GPU plus a ~90 W CPU (inference).
- The failure mode (no shutdown until the bridge shorted) is the opposite of what the build needs from protections; prefer units that TecLab saw shut down cleanly, such as the Duex Pulse 800 (video 137) or the Rise Mode Zeus 500 (video 136) (inference).
- The R$329 price is from October 2020 and only for reference; Redragon may have revised the platform since (inference).
