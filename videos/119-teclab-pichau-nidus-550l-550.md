# 119 · Pichau Nidus 550L 550W (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench and Burt on the calculator)
- **Title:** REVIEW DA FONTE NIDUS 550L E MINI AULA SOBRE "FANS & CAPS"
- **URL:** https://www.youtube.com/watch?v=aeLDr15CLgM
- **Date:** 2023-12-07
- **Duration:** 1:35:17
- **Format:** live stream
- **Test starts at:** about 00:52:24 ("vamos pro teste Jackson"), first bench readings at 00:53:22; found in transcript (approximate). The unit is unboxed at about 00:44:53.
- **Transcript:** `sources/transcripts/20231207_review-da-fonte-nidus-550l-e-mini-aula-sobre-fans_aeLDr15CLgM/`
- **Caption note:** auto-generated Portuguese captions. Many bench readings were shown on screen and only partly spoken; readings not spoken aloud are missing from the transcript.

## Unit under test

The unit was chosen by a chat poll among four sealed PSUs (see Other topics).
Pichau ended the poll 35 votes to 32 over the GameMax option.

| Item | Value |
|---|---|
| Wattage | 550 W |
| Rating | 80 Plus Bronze (by elimination: the poll had one White, one Bronze, one Gold and one Platinum unit, the other three are White and GameMax Gold/Platinum; the creator also says in overload "it is no longer Bronze"). No Cybenetics rating. |
| Modularity | Non-modular ("cabos nativos") |
| Connectors | 1 CPU (EPS) cable; 1 PCIe cable with a single split (two connectors on one cable) |
| Cables | Flat cables; creator believes 18 AWG ("muito provavelmente AWG 18", not confirmed) |
| Regulation | Group regulation (no DC-DC) |
| OEM | Unknown. Creator notes Pichau has used CWT before but does not know this unit's OEM. |
| Primary capacitor | Nichicon, 105°C |
| Secondary capacitors | Low-cost ChengX ("Sheng X") and Hanscom |
| Fan | Low-cost unit, assumed sleeve bearing |
| Protections observed | No over-temperature shutdown in the overload test (it burned instead of shutting down). Creator says it has a temperature sensor on the secondary side, not the primary. |
| Input filter | Complete EMI filter (2 X capacitors, 2 coils, 4 Y capacitors); fuse; thermistor; **no varistor (MOV)** |
| Rectifier bridge | Screwed to a heatsink |
| Warranty | Warranty certificate in the box (term not spoken) |
| Serial | Ends in 0509; checked inside and outside the box (TecLab now checks this after a mismatch found on another brand) |
| Sample origin | Sealed retail unit from the TecLab stock, chosen by poll |
| Price | R$ 339 at Pichau (read live on 2023-12-07) |

## Test setup

- Load bench: Sunmoon ("Samon" in the captions) electronic loads (the creator shows the 2014 packing list of the first unit, commissioned through Corsair and Jonnyguru; one older 5500 unit still calibrated by Jackson, plus a newer one), oscilloscope for ripple, power analyzer, multimeters and a thermal camera.
- Input voltage: adjusted live to about 115 V (it read 113-114 V, Jackson raised it to 115 V).
- Ambient/room reading on screen: 24.9°C, said to be the TecLab standard; the transcript also mentions "começou 18,9", meaning unclear (the auto-captions do not make clear what 18.9 refers to).
- Load profile: 100% (550 W), then 110% (605 W, the mandatory engineering overload), then step-up to failure for the power reserve / supervision test.
- TecLab criteria spoken: ripple cut-off 60 mV on 12 V (30 mV is "really good"), 35 mV on the 5 V and 3.3 V rails; ATX limits 120 mV (12 V) and 50 mV (5 V / 3.3 V); 12 V cut-off 11.7 V in the power reserve test, ATX minimum 11.4 V.
- Temperature method: hotspot on the thermal camera at 100% load, then the rise at 110% decides whether the design is near collapse.
- The power reserve test is run after the verdict and cannot fail the unit.

## Results

### 100% load (550 W, about 115 V)

| Measurement | Value |
|---|---|
| 12 V (worst reading) | 11.96 V (top), 11.97 V (bottom) |
| 5 V | 4.76 V ("not wonderful but above 4.7 V") |
| 3.3 V | within spec (value not spoken) |
| Efficiency | 82.2%, settled at 82.1% (passes its 80 Plus claim "just barely") |
| Power factor | 99.6 (0.996) |
| Ripple 12 V | 38.8 mV (readings of 38-39 mV) |
| Ripple 5 V | 14 mV |
| Ripple 3.3 V | 7 mV |
| Ripple 5 VSB | 13-14 mV |
| Hotspot temperature | 102-106°C (rectifier/coil area); final reading 106°C |
| Early reading at test start | "ripple 40 mV" (before settling) |

### 110% overload (605 W)

| Measurement | Value |
|---|---|
| 12 V | about 11.9 V, "excellent" |
| 5 V | held at about 4.75 V |
| Efficiency | about 80% (below Bronze, expected in overload) |
| Power factor | 99.6-99.7 |
| Ripple 12 V | 42-43 mV (from 38 mV) |
| Ripple 5 V | 16 mV |
| Ripple 3.3 V | low (value not spoken) |
| Ripple 5 VSB | 18 mV |
| Hotspot temperature | 122-128°C, final 128°C (+22°C over 100% load) |
| Hottest cable | 33°C |

### Power reserve / supervision (step-up to failure)

| Load | Reserve over 550 W | 12 V | 12 V ripple | Outcome |
|---|---|---|---|---|
| 670 W | 21% | above 11.8 V | under 50 mV | running |
| 708 W | 28% | 11.7 V | 56 mV | last reading while running |
| above 708 W (about 710 W) | about 30% | — | — | **Died**: audible failure, would not restart after five tries, lost 5 VSB. No OTP/OPP shutdown. Creator suspects it failed from temperature. |

## Teardown and build quality

- Sleeve-bearing fan (assumed), low cost.
- Complete EMI filter; fuse and thermistor present; varistor missing.
- Primary: Nichicon 105°C bulk capacitor ("very good").
- Secondary: ChengX and Hanscom low-cost capacitors; group-regulated design with two main coils and one small one; shielded inductor.
- Rectifier bridge screwed to the heatsink; creator suggests better thermal interface material to lower the temperature.
- Temperature sensor sits on the secondary; the creator says it should be on the primary, which runs hottest, so it could shut down (suggests around 140-145°C).
- Double-layer PCB with SMD parts on top; solder quality fine, nothing compromising.
- Creator would rather drop the shielded inductor and add a varistor.

## Other topics covered

- 00:11:26 Poll candidates: Montech White 650 (80 Plus White), Pichau Nidus 550L, GameMax 700 GX (Gold, the transcript is unclear on the model) and a GameMax Platinum (the number is garbled, "100 50"). TecLab had tested GameMax 1250 W and 750 W the day before; the creator praises the new GameMax GX series as a big step up ("climbed 10 steps").
- Montech White 650 (earlier test): passed "with dignity", honest cost-benefit work, but the serial number inside differed from the one on the box.
- 00:15:32 Capacitor mini-lesson: capacitance (µF), voltage rating (example Nichicon 560 µF / 400 V / 105°C), temperature rating 85°C vs 105°C (105°C better for hot countries such as Brazil), Arrhenius rule (each 10°C cooler doubles electrolytic life), ESR as the main quality factor (lower ESR, better performance, less heat), tolerance, dielectric and leakage current.
- 00:16:04 MSI PSU controversy: a buyer found Chengx 85°C capacitors where TecLab's tested unit had Teapo 105°C. The creator says the brand did not cheat because 80 Plus specifies nothing about components; MSI kept the warranty. He calls 80 Plus "a shame" (brands pay about 6,000 for it) and says it allows 120 mV ripple and 11.4 V on 12 V.
- 00:25:06 Fan mini-lesson: conduction, radiation, convection; axial vs centrifugal; total vs static pressure; bearing types: sleeve (cheap, quiet, bad horizontally because the lubricant migrates, often the first PSU part to fail), rifle (grooves, fine horizontally, cheap), FDB (Matsushita patent; worse with frequent stop/start, so fan-stop modes hurt it), Noctua's self-stabilising hydrodynamic bearing, other HDB copies, ball bearing (durable, louder, can stay noisy after wear around 150,000 h).
- Fan brands: no-name cheap fans are junk; popular brands are reasonable; Fantec, Delta and Panaflo are named as good (Delta makes server-grade "turbines").
- MTBF/MTTF claims (for example 50,000 h) cannot be compared across brands because each uses its own method (temperature, rpm). Fan CFM and dB claims are often lies; real testing needs a wind tunnel. Jackson suggests a "fan tier list".
- CFM is volume per time (about 28.32 L/min per CFM, the creator hedges "if I'm not mistaken"); dimensional-analysis tip: 100 km/h ÷ 3.6 to get m/s.
- Galax cases now ship without fans, on the creator's suggestion.
- 00:48:04 Chat: a Galax GPU fan vibrating at one speed is likely imbalance (resonance at one rpm); report to Galax support even out of warranty.
- 00:50:11 XPG replaced a viewer's Kyber 750 that TecLab destroyed live with a Core Reactor 850. Three controversies in 10 days: MSI, XPG Kyber (capacitors announced wrong) and Cooler Master.
- 01:18:11 Chat: a GameMax GX750 causing restarts is probably a defective unit or home power issue; use the warranty.
- 01:24:21 A Gigabyte PSU tested earlier ran at about 148-149°C while performing well (comparison point for heat).
- 01:30:35 Chat: Corsair CV750 vs GameMax GX750 Gold: the creator prefers the GameMax GX750 (good components, modern design); the Corsair CX/CV line has high ripple and cost cuts such as a single split PCIe cable.
- GameMax sent panettones; the creator says this does not buy his opinion.
- Live audience fell from more than 10,000 viewers ten days earlier to about a fifth; TecLab may cut back to one live per week.

## Creator's conclusions

- **Approved.** "A fonte está aprovada", can be recommended "tranquilamente" as a cost-benefit 550 W unit.
- Good: efficiency met its claim, low ripple on all rails, stable voltages at 100% and 110%, Nichicon primary capacitor, flat cables, about 28-30% power reserve before failing.
- Weakest point: temperature (106°C hotspot at 100%, 128°C at 110%, a 22°C jump showing it is sized close to 100%).
- Wish list (not grounds for failing): OTP sensor on the primary so it shuts down instead of dying, better thermal interface, a varistor, better secondary capacitors, a rifle-bearing fan.
- Simple group-regulated, non-modular design, so it must stay cheap; R$ 339 is called a good price.
- Praises Pichau as a responsible Brazilian company.

## Relevance to the build

- Inference: 550 W group-regulated with one EPS and one split PCIe cable fits a Ryzen 5 7600 (~90 W) with a GPU up to about 200 W; a 250-310 W GPU wants a larger unit with two separate PCIe cables.
- Inference: the 106°C hotspot was measured at about 25°C ambient; in a 40°C room the margin shrinks, and the unit has no working OTP, so it should run well below 100% load.
- Inference: the missing varistor matters more where the grid is unstable; pair it with a surge protector.
- At R$ 339 (2023-12-07) it is an approved budget option, but a DC-DC unit with 105°C secondary capacitors is the safer pick for a hot room.
