# 120 · Gigabyte P650B 650W (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench and Burt)
- **Title:** REVIEW DA FONTE GIGABYTE P650B - SERÁ QUE PRESTA?
- **URL:** https://www.youtube.com/watch?v=QEqkJcZPZc4
- **Date:** 2023-11-23
- **Duration:** 2:10:12
- **Format:** live stream
- **Test starts at:** about 00:27:51 (load set to 650 W, "os padrões iniciais da fonte"), first readings at 00:28:51; found in transcript (approximate). Unboxing from about 00:16:31.
- **Transcript:** `sources/transcripts/20231123_review-da-fonte-gigabyte-p650b-sera-que-presta_QEqkJcZPZc4/`
- **Caption note:** auto-generated Portuguese captions. Many bench readings were shown on screen and only partly spoken; readings not spoken aloud (most efficiency figures, the 3.3 V and 5 V voltages) are missing from the transcript.

## Unit under test

| Item | Value |
|---|---|
| Wattage | 650 W |
| Rating | 80 Plus Bronze (the creator cites the 82% requirement at full load and says it performs "closer to a Silver than to a Bronze"). No Cybenetics rating mentioned. |
| Revision | 2.0 (read from the label at 01:11:50) |
| ATX 3.x / 12VHPWR | Not mentioned (older-standard unit) |
| Modularity | Non-modular |
| Box claims | Silent fan, single rail, Japanese capacitors, "silent hydraulic bearing" fan |
| Protections listed | OPP, OVP, UVP, OCP, SCP. **No OTP listed on the box**, and none observed in the test. |
| Connectors | 1 CPU 4+4; 2 PCIe cables, each split into two 6+2 connectors (the creator praises having two PCIe cables) |
| Cables | Sleeved, translucent colourful sleeve (creator prefers opaque black, "not a criticism of performance") |
| Accessories | Brazilian-standard power cord and screws only |
| Topology | Active PFC; caption reads "Dual forward"; DC-DC daughter boards for 3.3 V and 5 V. Jackson's description of the rectification is garbled ("retificação assíncrona, não é assíncrona"), so synchronous vs passive rectification is unclear from the transcript. |
| Primary capacitor | Nichicon, 105°C |
| Secondary capacitors | Rubycon, 105°C (all Japanese brands, possibly made in Malaysia), plus one solid aluminium polymer capacitor |
| Fan | Hydraulic bearing as advertised; brand name garbled in captions ("Atel"), described as a simple but widely used brand |
| Input protection | Varistor (MOV) present; complete EMI filter |
| Rectifier bridge | **Not touching its heatsink**: no screw hole, no thermal pad, about half a centimetre gap |
| Warranty | Not spoken |
| Price | Not spoken (gap) |
| Sample origin | Bought by the viewers' "vaquinha" (crowdfunding) group, shipped from the Terabyte store by viewer Miguel; sealed retail unit |

## Test setup

- TecLab bench: electronic loads, oscilloscope, power analyzer, thermal camera (hotspot method; the creator refers viewers to the "Operação Lava Jato de fontes" video for the full method).
- Input voltage: 115 V.
- Load profile: 650 W (100%) after a few minutes to stabilise, 715 W (110%, the mandatory overload), then step-up for the power reserve / supervision test.
- TecLab criteria spoken: efficiency must reach 82% at full load for Bronze; ripple target below 35 mV on the minor rails; ATX limit 50 mV on 5 V.
- The creator explains the stream format omits the long tests (regulation at many loads, low load, inrush current, hold-up time, crossload) that TecLab used to run in 5-hour lives.

## Results

### Initial readings (load near 650 W, first minutes)

| Measurement | Value |
|---|---|
| Ripple 12 V | 32 mV |
| Ripple 5 V | 25 mV (the creator first said 35, then corrected to 25) |
| Ripple 3.3 V | 24 mV |
| Ripple 5 VSB | 27 mV |
| Efficiency | about 84% at 650 W (requirement 82%) |

### 100% load (650 W, 115 V)

| Measurement | Value |
|---|---|
| 12 V (worst) | 11.93 V |
| 5 V, 5 VSB, 3.3 V | "very good" (values not spoken) |
| Efficiency | about 84%, "closer to Silver (85%) than Bronze" |
| Ripple 12 V | 32 mV |
| Ripple 5 V | 24 mV |
| Ripple 3.3 V | 23-24 mV |
| Ripple 5 VSB | 25 mV |
| Hotspot temperature | **162-165°C** (rectifier bridge not touching its heatsink). Later in the stream the creator recalls "almost 150°C" at 100%; the on-camera reading was 165°C. |

### 110% overload (715 W)

| Measurement | Value |
|---|---|
| Voltages | all balanced (values not spoken) |
| Efficiency | still above the requirement "with room to spare" |
| Power factor | 99.9% (0.999) |
| Ripple 12 V | 34 mV |
| Ripple 5 V | 26 mV |
| Ripple 3.3 V, 5 VSB | below 35 mV (values not spoken) |
| Hotspot temperature | 180-182°C, later recalled as about 190°C |
| OTP | none: it did not shut down |

### Power reserve / supervision (step-up)

| Load | Reserve over 650 W | Observation |
|---|---|---|
| 800 W | 23% | ripple starting to grow, peaks visible |
| 817-820 W | 26% | temperature driving it out of control; ripple rising on its own over minutes |
| about 820 W | — | **12 V ripple off the scale, 212-214 mV**: Jackson shut the load off by hand ("desliga, que vai dar merda"). No OTP/OPP trip; the creator calls it "descontrolou". The unit survived. |
| Earlier caption "20000 Wats" | — | garbled by the auto-captions; not a real reading |

### After a thermal-pad fix (live mod)

Jackson cut a thermal pad and wedged it between the rectifier bridge and the heatsink (not the ideal fix: paste plus a screw would have a far lower bond-line thickness).

| Condition | Hotspot |
|---|---|
| 110% overload before the fix | about 160-190°C (both figures spoken) |
| 110% overload after the fix | 104°C, then 115-116°C and stabilising |
| Drop | more than 60-70°C ("caiu mais de 70°C"; the creator also says "about 80°C") |

## Teardown and build quality

- Complete EMI filter: 4 Y capacitors, 2 X capacitors, 2 coils; varistor present.
- Nichicon 105°C primary capacitor; "organised" layout; conventional air-core (unshielded) coil; single-layer PCB.
- DC-DC daughter boards for 3.3 V and 5 V; Rubycon 105°C secondary capacitors plus a solid polymer.
- The rectifier bridge sits next to a large heatsink without touching it and the heatsink has no screw hole for it. The creator cannot tell if this is a quality-control defect of this batch or the actual design; either way TecLab considers it wrong.
- Viewer João Cavalete says the first batch had the bridge correctly attached and used Chemi-Con capacitors; viewer Felipe Gomes, who bought one early in the year (likely a different batch), reports the same gap on his unit.
- Soldering: generally fine, with a visible rework/repair near the transformer; "not the best solder in the world, but OK".
- Viewer Alexandre's (unnamed) PSU also has no heatsink on the rectifier bridge; the creator calls this "the end of the line" as a cost cut, since a heatsink there is the most necessary one.

## Other topics covered

- 00:01:10 Poll: PSU test beat a corrosion/electrolysis lesson 71% of 317 votes. The creator briefly demonstrates electrolysis to remove rust (toxic gas, do not do it indoors); a small bench PSU died when Jackson let the electrodes touch.
- 00:17:01 About two years earlier Gigabyte PSUs of a related line were reported exploding by international sites; TecLab's Brazilian unit behaved well then (test with Bruno from Tecnoarte). The creator says "analyse the product, not the brand".
- 00:20:03 Criticism of brands cutting to a single split PCIe cable on 650 W units (bad for an RTX 3080); this unit does not have the problem. Corsair units with a single PCIe cable are criticised at 00:43:30.
- 00:31:25 Jackson explains LLC resonant converters on a GameMax 850 W: zero-voltage switching, smaller transformer thanks to high frequency, synchronous rectification with MOSFETs, fewer large filter parts and less heat.
- 00:37:42 Viewer: GameMax GP 750 has all-ChengX capacitors, unlike the 600/650 W units TecLab tested. GameMax told TecLab components are now under contract. The creator repeats that TecLab cannot vouch for later batches and calls 80 Plus "garbage" for describing nothing; Cybenetics describes the product.
- 00:51:32 Overclocking raises consumption sharply: with a 13900K and an RTX 4070 Ti/4080 a mild overclock adds 200-300 W; use a PSU calculator.
- 01:07:11 Thermal interface lesson: paste beats pads because of bond-line thickness; a heat source pressed bare against metal still traps air in micro-roughness.
- 01:20:00 A large brand is developing a TecLab-endorsed PSU line: two models between 500 W and 650 W aimed at buyers short on money.
- 01:28:00 TecLab is building a standardised thermal paste test rig (controlled power over a fixed area, constant spring pressure); expensive imported equipment arriving for 2024; an extreme RTX 4090 overclock project is teased.
- 01:34:42 Fan-stop (Corsair AX1200i question): reliable, but the creator dislikes it; he prefers a slow constant 30% fan because the savings are tiny and stop/start cycling adds wear.
- 01:38:10 Deepcool LE520 AIO and a Deepcool air cooler both hold a Ryzen 5 3600 at 64°C at 100%: not a defect; AIOs are not magic.
- 01:42:00 Heavy air coolers apply uneven socket pressure (SolidWorks study from 2020-08-04, "dentist bite" paste test); advice: tighten the lower screws less, or use a support or tie rod. A viewer reports lost dual-channel from cooler pressure.
- 01:57:04 RTX 3070 Ti ROG Strix with three power connectors: any connector is fine with a split cable.
- 02:05:32 PSU for a Ryzen 7 + RTX 4090: Cooler Master 1200 W, Corsair AX1200i or HX; cheaper picks TecLab saw do well: Pichau Nidus 850 (new connector) and GameMax GX850 Pro; check Hardware Busters' "best ATX 3.0" list; older XPG Core Reactor units were good if components were not changed. A 12VHPWR connector does not make a unit ATX 3.0.
- 02:08:33 What sets a PSU's real power: every component together (PFC, switchers, transformer, rectifiers, coil wire gauge, capacitors, cables).

## Creator's conclusions

- **Passed the electrical tests**: low ripple (all minor rails below 35 mV, 12 V at 32-34 mV), efficiency with spare margin (about 84%), 99.9% power factor, 12 V close to 12 V (11.93 V worst).
- **Failed on temperature**: 162-165°C hotspot at 100% and 180-190°C at 110% because the rectifier bridge does not touch its heatsink; no OTP, so it lost control at about 820 W instead of shutting down.
- A thermal pad alone cut the overload hotspot by more than 60-70°C, which shows the fault.
- The creator calls it "a PSU that has everything to be good" (Nichicon, Rubycon, DC-DC, varistor, two PCIe cables) and asks Gigabyte to fix the rectifier dissipation. If Gigabyte says the design is intended, TecLab considers the design wrong.
- "It will not blow up your house": it works, but it runs very hot and radiates heat; under normal gaming use it probably exceeds 100°C at the hotspot.
- No TecLab seal is stated outright; the verdict is "approved electrically, temperature unacceptable, pending Gigabyte's response".

## Relevance to the build

- Inference: for a 1080p/1440p build (Ryzen 5 7600 ~90 W plus a 140-310 W GPU), 650 W with two separate PCIe cables is the right size, and the electrical results are good.
- Inference: the loose rectifier bridge is the deciding issue for a 40°C room. A hotspot of 162-165°C at a lab ambient (about 25°C) leaves no margin, and the unit has no OTP. Avoid this batch (revision 2.0, late 2023) unless a unit is confirmed to have the bridge attached.
- No price was given, so value against Brazilian alternatives could not be judged from this video.
