# 134 · Silverstone Viva 650 W and ET500 500 W, plus melting 12VHPWR connectors (TecLab live test)

- **Channel:** TecLab (Ronaldo Buassali, with Jackson on the bench)
- **Title:** Conector 12VHPWR derretendo, testes das fontes Silverstone VIVA 650 e ET500
- **URL:** https://www.youtube.com/watch?v=hQWCyC5v4aw
- **Date:** 2023-07-07
- **Duration:** 2:31:45
- **Format:** live stream
- **Test starts at:** found in transcript. 12VHPWR discussion from the start to about 00:46:51; ET500 unboxing at about 00:46:51, load running with the start given as 21:33 clock time at about 01:00:06, first 100% readings at about 01:09:00. Viva 650 under load from about 01:33:18. Teardown of both from about 02:14:14.
- **Transcript:** `sources/transcripts/20230707_conector-12vhpwr-derretendo-testes-das-fontes-silv_hQWCyC5v4aw/`
- **Caption note:** auto-generated Portuguese. Much of the bench data is shown on screen and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.

## Test setup (both units)

- TecLab load bench, oscilloscope, thermal camera; ambient 24.8°C (air-conditioned room of over 60 m²; two thermometers agree within a small margin).
- Input 115 V only (both are Bronze; Silverstone claims higher efficiency at 230 V, but TecLab tests the harsher 115 V).
- 100% load held 10 minutes (one mention of 5 more minutes to stabilise), then 110%, then a climb to see whether the unit shuts down.
- Cut lines: TecLab 60 mV on 12 V, 35 mV on minor rails; ATX 120 mV and 50 mV, 11.4-12.6 V on 12 V.
- Voltage regulation (3% across loads) not measured, only stability at 100% and 110%.
- TecLab says its overload ramp must be redesigned for ATX 3.0, which asks for short 200/180/160% excursions instead of a slow ramp; it is discussing a new method with Aris (Cybenetics).

## Unit 1: Silverstone ET500 (500 W, 80 Plus Bronze)

### Unit under test

| Item | Value |
|---|---|
| Wattage | 500 W |
| Efficiency rating | 80 Plus Bronze (82% at 115 V required) |
| Standard | Older ATX (not ATX 3.0) |
| Topology | DC-DC for 5 V and 3.3 V (inferred by Ronaldo from voltages and the box) |
| Capacitors | Asian low-cost brand, 105°C (brand not legible on camera) |
| EMI | Full: X capacitors and 2+2 Y capacitors |
| Rectifier bridge | No heatsink |
| Cables | Colourful unsleeved wires (red, yellow, orange); CPU 4+4; PCIe 6+2 with split; 18 AWG (printed on the cable) |
| Power cord | Brazilian-standard cord included |
| Box | Simple, no seal; unit new but not sealed |
| Warranty | 36 months (store listing) |
| Sample origin | Sent by Guiga Games |

### Results

| Load | Efficiency | Power factor | Voltages | 12 V ripple | 5 V ripple | 3.3 V ripple | 5VSB ripple | Hot spot |
|---|---|---|---|---|---|---|---|---|
| 500 W (100%) | 82.8% | — | all slightly above nominal | 25 mV | 9 mV | — | below 35 mV | 113°C |
| 550 W (110%) | 81.8% at 114 V (input then corrected to 115 V) | 99% | practically no change | 27.9-29 mV | 10.8 mV | 7.8 mV | 17.8 mV | 113-114°C |

### Overload / OPP

| Load | Overload | Observation |
|---|---|---|
| 595 W | about 20% | Still at 80 Plus efficiency |
| 624-634 W | about 25-27% | Behaving OK |
| 650 W | 30% | Still 80 Plus level; TecLab would like it to shut down here |
| About 690 W | about 38-40% | 12 V ripple about 220 mV; voltages then fall; uncontrolled, no shutdown |

- Ronaldo calls the reserve very high, "about 38% more, almost 40%"; the captions also say "around 400 W / 380-390 W", which conflicts with a 500 W unit and is likely a mis-speak for the total load.

## Unit 2: Silverstone Viva 650 (650 W, 80 Plus Bronze)

### Unit under test

| Item | Value |
|---|---|
| Wattage | 650 W |
| Efficiency rating | 80 Plus Bronze |
| Standard | Older ATX (not ATX 3.0) |
| Topology | DC-DC; same platform as the ET500, scaled up (larger coil) |
| Capacitors | Asian low-cost brand on primary and secondary, Tier 4 or below; bulk capacitor 180 µF versus 150 µF on the ET500 (values as read) |
| Rectifier bridge | Has a heatsink, but short; Ronaldo thinks it should extend over the hot component |
| Cables | Flat slim cables (better than the ET500's) |
| Sample origin | Sent by Guiga Games |

### Results

| Load | Efficiency | Power factor | Voltages | 12 V ripple | Minor rails ripple | Hot spot |
|---|---|---|---|---|---|---|
| 550 W (warm-up) | 86% | — | 12.20 V | 38 mV (ET500 was under 30 mV at this load) | — | — |
| 650 W (100%) after 10 min | between Bronze and Silver, closer to Silver | 99.9% | slightly above 12 V (DC-DC margin) | 57-58 mV, then 60-62 mV as it heats | 3.3 V and 5 V below 35 mV; 5VSB a little above 35 mV, below 50 mV | 123°C |
| 715 W (110%) | 82.7% / 82.6% | — | dropped slightly | 64 mV (above TecLab's 60 mV) | 3.3 V and 5 V below 35 mV; 5VSB above TecLab's line | 128-133°C |

### Overload / OPP

| Load | Overload | Observation |
|---|---|---|
| 800 W | 23% | Ripple and voltages still in spec; still 80 Plus |
| Next steps | — | 12 V ripple passes 200 mV; no shutdown |
| 825 W | 27% | Voltage descending |
| About 850-900 W | 31-38% | Peak around 850 W seen; uncontrolled, then shut off |
| Restart | — | Came back on at 700 W with the voltage already collapsed |

## Teardown and build quality (both units)

- Same design in both, re-dimensioned for power: the 650 W has a larger coil and a heatsink on the rectifier; the 500 W has no rectifier heatsink.
- Capacitors are low-cost Asian parts in both; Ronaldo references TecLab's tier list (Tier 1: Rubycon, Panasonic, Hitachi, Nippon Chemi-Con; Tier 2: Teapo, Elite; Tier 3: Capxon; Tier 4: Jun Fu and similar).
- Full EMI filtering on both.
- Ronaldo dislikes the stacked savings: no rectifier heatsink on the ET500, no sleeving, cheap fan, cheap capacitors.
- He thinks the ET500 is better dimensioned, since it beat the Viva 650 on ripple and temperature despite the weaker heatsinking.
- Solder side not inspected ("only the soldering was left to check").

## The 12VHPWR melting discussion

- Aris (Hardware Busters / Cybenetics) messaged Ronaldo at 3:33 a.m. about a new revision of the connector, also covered by Igor's Lab; Ronaldo calls it a rumour at that point.
- Ronaldo's position: the connector and adapter are good; melting comes from a poor contact. Less contact area means higher resistance (R = ρ·L/A), and more heat (P = R·I²).
- The new revision enlarges the contact area.
- Old PCIe 8-pin maths as stated: three 12 V pins at 8.5 A each gives 25.5 A, about 306 W. The 12VHPWR is rated 600 W.
- TecLab pushed 1,400-1,540 W through a single 12VHPWR connector taken from an RTX 3090 Ti / RTX 4090 setup; Igor's Lab cited that work. TecLab's conclusion was translated onto the NVIDIA subreddit and picked up by WCCFtech; Jonny Guru republished it. Ronaldo says it was largely ignored until Gamers Nexus reached the same conclusion two weeks later.
- His criticisms: the connector exits toward the side panel, so closing the case door can push it loose; it lacks a positive latch tooth like Mini-Fit Jr (as stated in the live). He wants a latch and a rear-facing position.
- Advice: bend the cable outside the case and warm it with a hair dryer first; check that it is fully seated.
- The 12VHPWR standard comes from PCI-SIG and the company that makes Mini-Fit Jr, not from NVIDIA.

## ATX 3.0 requirements explained (power excursion)

| Requirement (as stated, from the Intel ATX 3.0 document, 1000 W example) | Value |
|---|---|
| 200% load | 2,000 W for microseconds |
| 180% load | 1,800 W for 1 ms |
| 160% load | 10 ms (hard to meet, per Cybenetics) |
| 120% load | 100 ms |
| On/off cycles | over 150,000 (170,000 mentioned) |
| Low-load efficiency | minimum 60%, 70% recommended |
| Scope | new models from 450 W must comply |
| 12VHPWR sideband | two of the four sense pins are mandatory |

- ATX 3.0 keeps the 120 mV / 50 mV ripple limits; the voltage tolerances changed somewhat.
- ATX 3.0 units cost more to build. Old-standard units are cheap because makers fund discounts to clear inventory before the new models arrive; old units with an adapter still work.
- TecLab had tested three or four ATX 3.0 units (Super Flower, Pichau Nidus among them); all passed.

## Other topics covered

- RTX 4060: about 10% faster than an RTX 3060 at US$ 299; Ronaldo explains Brazilian price perception against the minimum wage. The 4060 Ti is about 1% faster than an RX 6750 XT, which costs about R$ 500 less; the gap pays for DLSS 3, frame generation, AV1 and NVIDIA's platform.
- 220 V input is better than 115 V: lower current, cooler, more efficient.
- Replacing a Corsair X750 with a newer 650 W saves almost nothing on the power bill; the gain is in power quality and durability.
- Coastal corrosion: CorrosionX is the best product TecLab knows, but opening a PSU voids the warranty; check the warranty terms.
- Thermal pads: keep the specified thickness; cutting to size is fine.
- A viewer's TFX 400 W that cannot run an A320 with a Ryzen 5 5600G is likely a "small bomb".
- Pichau Mancer 500 W Bronze ("Mansa" in the captions) tested a year earlier; current batches unknown.
- Powenetics v2 received as a gift from Aris; TecLab credited in the Powenetics article.
- Old SFX unit (1200 W class) that lost control at 1,500 W, and a Cooler Master that died: good components but no clean shutdown, not condemned.
- An NZXT 750 W also cited: it lost control at 30-40% overload; a 750 W unit is for 750 W or less.

## Creator's conclusions

- **Both approved**: each met its Bronze efficiency and ATX specs with good voltage stability (DC-DC).
- ET500 had the better results: about 25-29 mV ripple versus 57-64 mV on the Viva 650, and 113-114°C versus 123-133°C.
- Viva 650's ripple slipped past TecLab's 60 mV at the mandatory 110% step, but stays within ATX.
- Neither shut down before losing control; TecLab would like that, but does not reject a unit for it.
- Not quality units: cheap capacitors, a missing heatsink on the ET500, unsleeved cables. Durability after two or three years in a hot city is unknown.

## Relevance to the build

- Inference: the Viva 650 can power a Ryzen 5 7600 with a 200-250 W GPU. Its 123-133°C hot spot at 24.8°C and low-cost capacitors leave little margin in a 40°C room.
- Inference: for a 250-310 W GPU with a 12VHPWR or 12V-2x6 input, an ATX 3.x unit with a native cable avoids the seating and bending issues discussed in this video.
