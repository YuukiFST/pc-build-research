# 101 · Pichau Nidus 850W Gold (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench)
- **Title:** Fonte Pichau NIDUS 850W GOLD na linha de fogo! ... o que será que vai acontecer? Testes ao vivo!
- **URL:** https://www.youtube.com/watch?v=rPOgbaN_bdE
- **Date:** 2023-05-19
- **Duration:** 1:17:55
- **Format:** live stream
- **Test starts at:** about 0:24:00 (found in transcript, approximate).
  At 0:23:15-0:24:02 they enable the extra load channels and read the ambient temperature; at about 0:27:01 the creator says the run "started at 18:01" (wall clock) and reads the first efficiency.
  Unboxing runs from about 0:06:00 to 0:13:30, the teardown from about 0:59:00 to 1:12:00.
- **Transcript:** `sources/transcripts/20230519_fonte-pichau-nidus-850w-gold-na-linha-de-fogo-o-qu_rPOgbaN_bdE/`
- **Caption note:** auto-generated Portuguese captions.
  Most bench readings were shown on screen (oscilloscope, test loader, thermal camera) and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.
  The description has only a social-media link, no specs or conclusions.

## Unit under test

| Item | Value |
|---|---|
| Wattage | 850 W |
| Efficiency rating | Cybenetics Gold (label on the box, "developed with Cybenetics") and 80 Plus Gold |
| Cybenetics database | Not listed at test time; only the Nidus 500 W appeared. The creator says Ares (Cybenetics) told him he certified it and he will report the gap |
| Standard | PCIe 5.0 on the box; native 12VHPWR cable rated 600 W |
| Modularity | Full modular, flat cables |
| OEM | CWT |
| Topology | Active PFC; synchronous rectification with SMD MOSFETs (no secondary heatsink); DC-DC for 5 V and 3.3 V from the 12 V rail |
| 12 V rail | 70 A (spoken during teardown) |
| Primary capacitor | 680 µF; brand heard as "Po Shing" (the auto-captions mangle the name), while elsewhere the creator calls primary and secondary Nippon Chemi-Con |
| Secondary capacitors | Nippon Chemi-Con and Nichicon (both called tier 1), a 3,300 µF capacitor, many solid capacitors on the DC-DC and on the modular panel |
| Fan | Fluid dynamic bearing (creator "almost sure", then confirms by feel); brand not spoken |
| Fan control | Zero-fan (semi-passive) button on the back; separate small fan-control board |
| Input | Full-range (no 115/230 V switch mentioned for this unit) |
| Cables | 12VHPWR 16 AWG; all others 18 AWG |
| Protections | Not listed in the video; OPP observed working (see Results) |
| Chassis | Six screws on the sides instead of four on top; warranty-seal screw |
| Manual | Portuguese user manual included (creator: required by Brazilian consumer law) |
| Accessories | Cable pouch, silica gel |
| Warranty | Asked live, never answered |
| Price | R$ 849 (looked up live on 2023-05-19, store not named; he also says the Pichau 850 "already sold out") |
| Sample origin | Sent sealed by Pichau, with no request for a TecLab seal |

## Test setup

| Item | Value |
|---|---|
| Load | Test loader (electronic load), extra channels enabled to spread the current |
| Input voltage | 115 V via variac (read 115.17-115.32 V; started at 113 V before adjustment) |
| Ambient | 24.5°C at start; "always 24 to 26°C" |
| Warm-up | 10 minutes at 100% load before readings |
| Measurements | Efficiency and power factor (power analyzer), ripple per rail (oscilloscope), hottest internal point and cable temperature (thermal camera) |
| Procedure | 100% load, 110% load (ABNT 10% safety factor), then overload until shutdown; inrush current, crossload and hold-up tests are skipped to keep the live short |
| Reference | Gold at 115 V and 100% load requires 87% |

## Results

### 100% load (850 W, 115 V)

| Measurement | Value |
|---|---|
| Efficiency at start | 88.1% |
| Efficiency after warm-up | 87.7% (87.75%) |
| Power factor | 99.9% |
| 12 V | Slightly above 12 V (compensation); exact value not spoken |
| 12 V ripple | Under 20 mV ("impeccable") |
| 5 V ripple | Under 36.3 mV (the spoken phrase is garbled: "abaixo dos 50, abaixo dos 36.3 mV") |
| 3.3 V ripple | "Very low", value not spoken |
| 5 VSB ripple | "Very low", value not spoken |
| Cable temperature | 30-31°C |
| Hottest internal point | 95-96°C |

### 110% load (935 W, 115 V)

| Measurement | Value |
|---|---|
| 12 V ripple | Practically unchanged from 100% |
| 5 V ripple | 5-6 mV |
| 3.3 V ripple | 3-4 mV |
| 5 VSB ripple | Low, value not spoken |
| Voltages | Dropped very slightly; very close to 12 V, 5 V, 3.3 V |
| Efficiency | 0.4 points below the Gold threshold (about 86.6% if the 87% reference applies; inference), still above Silver |
| Power factor | Unchanged |
| Hottest internal point | 105-106°C (read after a few seconds at reduced load, so possibly underestimated); about 10°C above 100% |

### Overload to shutdown (115 V)

| Load | Reserve over 850 W | 12 V ripple | Other readings |
|---|---|---|---|
| 1000 W | 17.6% | 19.8 mV | 12.08-12.09 V; efficiency above Silver |
| 1025 W | about 21% | not spoken | — |
| about 1060 W (the captions cut the value; "almost 25%") | about 25% | 21 mV | 12 V very stable; efficiency above Silver (85%) |
| 1087-1090 W | 28% | 21 mV | 5 V about 8 mV (under 10 mV); 3.3 V under 10 mV; 5 VSB under 20 mV |
| 1092-1099 W | — | 22 mV at about 30% reserve | Efficiency "practically Silver" |
| about 1100 W | about 30% | — | **OPP shutdown**, no damage; turns back on at 1,098 W, shuts off at about 1,100 W |

| After shutdown | Value |
|---|---|
| Hottest point right after turning off | 43°C |

No failure, smell, smoke or uncontrolled behaviour.
Low-line (90 V), 50°C hot-box, hold-up, transient and crossload tests were not run.

## Teardown and build quality

- Input: connector, coil, two Y capacitors, one X capacitor, switch cutting both input lines, another coil, then fuse, varistor, two coils, X capacitor, two more Y capacitors: a complete EMI stage.
- Dual bridge rectifiers on a finned black heatsink with plenty of mass (contrasted with the bent-aluminium bridge heatsink of the unit tested the day before).
- PFC switches and a shielded PFC coil; relay to engage the supply; NTC thermistor for soft start.
- 680 µF primary capacitor; the creator expects good hold-up from its size (not measured).
- Main transformer switches, a smaller standby transformer, separate 5 VSB module.
- Secondary: synchronous rectification with SMD MOSFETs on the PCB, DC-DC daughterboard, many solid capacitors.
- Modular panel: solid capacitors and bus bars to carry current; reinforced soldering; few components on the back; SMT parts on top.
- Creator and Jackson think the PCB is likely shared with a 1000 W model, from component sizing.
- Verdict on build: "very professional", "beautiful project", tier-1 capacitors.

## Other topics covered

- 0:00:00 Gamer Ninja 650 W tested the day before: no 80 Plus, yet beat White efficiency, acceptable ripple, OPP worked.
- 0:01:33 A SuperFrame (Terabyte) unit, sent through the Giga Games channel: no voltage switch, cheap 85°C ChengX capacitors, passed all tests, shut down repeatedly in overload without burning.
- 0:03:01 SuperFrame 850 W and 1000 W with 12VHPWR shipped with Cybenetics certification and "approved by TecLab" text without TecLab's knowledge.
- 0:03:01 TecLab claims it was first to show 12VHPWR connectors hold 1500 W; later cited by WCCF, JonnyGuru and Gamers Nexus.
- 0:07:35 Creator dislikes zero-fan modes (start/stop wear on bearings); prefers a low constant speed.
- 0:11:16 Full modular is harder to certify because each connector loses a little efficiency.
- 0:12:01 80 Plus criticism: 18-28°C test range, a Silverstone certified as non-modular then sold modular, cable length not measured.
- 0:13:31 Chat: a 300 W GPU fed only from the 75 W slot will not burn, it will not start; 8-pin = 3 x 8.5 A (25.5 A) plus 2 sense pins.
- 0:16:34 No certification covers protections; Cybenetics only reports which protection parts exist.
- 0:19:34 TecLab tests only original cables; extensions and sleeved cables at the user's own risk; does not believe cable management changes temperatures by 1°C.
- 0:29:27 80 Plus thresholds at 100% load: White 80%, Bronze 82% at 115 V vs 85% at 230 V; Gold to Platinum about 2 points, Platinum to Titanium about 1 point at 115 V.
- 0:32:17 For 850 W and up, Gold is the value pick; Platinum and Titanium cost much more for 2-3 points.
- 0:48:45 Units that passed 100%/110% then burned in overload: an NZXT and a Cooler Master MWE.
- 0:51:03 Units that shut down cleanly in overload: Super Flower, Corsair RM650, XPG Core Reactor.
- 1:09:46 Prices: Pichau Nidus 850 R$ 849, SuperFrame 850 R$ 799 (about R$ 50 cheaper, and seems to have a longer warranty).
- 1:12:00 Most PSU brands (Corsair, EVGA, XFX, Seasonic retail lines, Thermaltake, Super Flower) use OEMs: High Power, Seasonic, FSP, CWT, Flextronics, Andyson, HEC.
- 1:15:45 The creator works for Galax and expects the upcoming Galax PSUs to have a hard time matching this unit.
- 1:16:31 Pichau mentioned a 1200 W or 1250 W Nidus is coming.
- At 0:56:16 the creator says "Nidus 550" once; context shows he means the 850 W unit under test.

## Creator's conclusions

- Passed every test "with honours": efficiency above Gold at 100%, near Gold at 110%, ripple around 20 mV on 12 V even at 30% overload, very stable voltages, OPP set precisely at about 1100 W.
- Tier-1 Japanese capacitors (Nippon Chemi-Con, Nichicon), CWT platform, strong heatsinking: "a monster project".
- No TecLab seal on the product, but the creator says it would have honoured the seal (approved).
- Tough choice against the SuperFrame 850: SuperFrame about R$ 50 cheaper with more warranty; Nidus with better components and, in his view, a superior result.
- Expects both to last 10 years.

## Relevance to the build

- Inference: an 850 W unit with OPP at about 1100 W is far above a 140-310 W GPU plus a ~90 W Ryzen 5 7600-class build (roughly 300-450 W), so it would run near 35-55% load, its most efficient range.
- Inference: the hottest point was 95-96°C at 850 W in 24.5°C ambient; at 40°C ambient and half the load the margin should still be comfortable, but no hot-box or 90 V test was run.
- Inference: 105°C-class Japanese capacitors (rating not spoken) and a fluid dynamic bearing fan favour longevity in a hot room; the zero-fan button can be turned off for a constant airflow.
- At R$ 849 (May 2023) it competes with the SuperFrame 850 at R$ 799; check current prices and the warranty term before buying, since the video never states it.
- Inference: for this build, a good 650-750 W unit would suffice; the Nidus 850 makes sense if the price gap is small or a higher-power GPU is planned.
