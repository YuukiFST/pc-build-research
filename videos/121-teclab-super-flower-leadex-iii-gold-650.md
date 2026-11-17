# 121 · Super Flower Leadex III Gold ARGB 650W (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench and Felipe)
- **Title:** Teste da fonte superflower leadex 650w Gold
- **URL:** https://www.youtube.com/watch?v=WSLXEeqFnYM
- **Date:** 2021-01-14
- **Duration:** 3:29:57
- **Format:** live stream
- **Test starts at:** about 00:55:43 (unit on the bench, 15-minute warm-up starts, ambient read at 25.6°C); first full readings at 01:20:20. Found in transcript (approximate). Unboxing from about 00:40:52.
- **Transcript:** `sources/transcripts/20210114_teste-da-fonte-superflower-leadex-650w-gold_WSLXEeqFnYM/`
- **Caption note:** auto-generated Portuguese captions of poor quality (2021 ASR: many brand names, numbers and whole sentences are mangled). Many bench readings were shown on screen and only partly spoken; readings not spoken aloud (most 5 V / 3.3 V values, fan speed, noise) are missing from the transcript.

## Unit under test

The brand was picked by a YouTube community poll (43% of 346 votes for Super Flower); a second live poll picked the 650 W over the 550 W and 750 W units TecLab had bought.

| Item | Value |
|---|---|
| Model | Super Flower Leadex III Gold ARGB 650 W (captions: "lidex três", "index 3"), black version |
| Wattage | 650 W |
| Rating | 80 Plus Gold (box); no Cybenetics rating mentioned |
| Box claims | Tested at 50°C; switched on and off more than 2,000 times; SLI/CrossFire ready; patented connectors; "Super Connector" patents (Taiwan, China, US, Germany) |
| ATX 3.x / 12VHPWR | No (2021 unit) |
| Modularity | Fully modular; universal modular sockets (any CPU or PCIe cable fits any socket); Super Flower's own patented connector |
| Topology | Active PFC, LLC resonant primary, synchronous rectification, DC-DC for the minor rails |
| Protections listed | OVP, OCP, dual OPP, SCP, UVP, OTP, no-load operation, inrush current protection |
| Protections observed | OPP trip at 850-852 W (31% over rating), clean shutdown and restart; also tripped under 90 V overload |
| Fan | 130 mm, FDB (fluid dynamic bearing); brand not readable in the captions |
| Switches | ECO (fan mode) button and RGB LED button; LED switch with 16 lighting modes; ARGB sync cable to the motherboard (5 V, 3-pin) |
| Primary capacitor | 105°C Japanese brand (captions garbled between Nippon Chemi-Con and Nichicon) |
| Secondary capacitors | Likely Nippon Chemi-Con (brand not readable on camera), plus solid polymers |
| Connectors | 24-pin; 2 CPU cables (one 8-pin, one 4+4); 2 PCIe cables, each with two 6+2 connectors; 2 SATA cables with 4 connectors each; 1 Molex cable with 4 connectors |
| Cables | Long, sleeved; cable bag included |
| Weight / size | Captions read "2.7 kg" next to "ATX dimensions"; the auto-captions make this uncertain |
| Warranty | 5 years in Brazil (Terabyte listing); the creator found a 7-year figure for a Super Flower Gold model elsewhere, not confirmed for this unit |
| Price | R$ 721 cash (black) and R$ 747 (white, more ARGB connectors) at Terabyte, 2021-01-14 |
| Sample origin | Bought sealed at Terabyte by TecLab (invoice shown, store data hidden); Super Flower gave TecLab a cost price |

### Price comparison read live (2021-01-14)

| PSU | Store | Price (R$) |
|---|---|---|
| Super Flower Leadex III Gold ARGB 650 (black) | Terabyte | 721 |
| Super Flower Leadex III Gold ARGB 650 (white) | Terabyte | 747 |
| Corsair TX650 80 Plus Gold (no RGB) | KaBuM | 949 |
| Corsair RM650x (no RGB) | Terabyte, unavailable | 983 last price; 999 also mentioned |
| Corsair RM650x "nova" | KaBuM | about 1,199 (the captions cut the number to "199") |

## Test setup

- TecLab bench: electronic loads with two 12 V channels, oscilloscope, power analyzer, thermal camera; equipment recalibrated at the end of 2020.
- Cybenetics PowerNet software for load profiles; TecLab says it is one of the few sites accredited to use it.
- Ambient: 25.6°C at the start, 25.7-25.8°C later; TecLab works at 25 ± 1°C (24-26°C). The creator notes 80 Plus allows 18-28°C.
- Input: 115.17 V for the main test (the 80 Plus condition and the harder one because current is higher); 90 V for the low-line overload test.
- Profile: 15-minute warm-up near full load, 100% (650 W) for more than 20 minutes, a short drop to 50%, then 110% (715 W, 26 A on each 12 V channel, the Cybenetics overload), then a step-up to the protection trip, then 110% at 90 V.
- TecLab criteria spoken: 12 V ripple cut-off 60 mV (ATX 120 mV); 5 V, 3.3 V and 5 VSB cut-off 35 mV (ATX 50 mV); voltage regulation must not fall below 11.7 V.

## Results

### 100% load (650 W, 115.17 V)

| Measurement | Value |
|---|---|
| Efficiency | 88.5%, then 88.6-88.7% (Gold needs 87%; Platinum would be 89%) |
| Power factor | 99.9% (0.999) |
| 12 V | 12.23 V (highest), 12.18 V (lowest): above 12 V instead of sagging, credited to DC-DC and compensation |
| 5 V, 3.3 V | "very close" to nominal (captions unreadable) |
| Ripple 12 V | 23-24.4 mV |
| Ripple 5 V | 18.3 mV |
| Ripple 3.3 V | below 35 mV, less than half the ATX limit (value not spoken clearly) |
| Ripple 5 VSB | below 35 mV (value not spoken) |
| Hotspot (rectifier bridge) | 109-111°C after about 25 minutes |

### 110% overload (715 W, 115 V)

| Measurement | Value |
|---|---|
| 12 V | 12.24 V, practically unchanged |
| Efficiency | about 1% above Gold, "between Gold and Platinum" |
| Power factor | 99.9% |
| Ripple 12 V | 25.1-25.3 mV |
| Ripple 5 V | practically unchanged |
| Ripple 3.3 V | about half of the 35 mV cut-off or less |
| Ripple 5 VSB | "slightly worse", still below the cut-off |
| Hotspot | 118-119°C (from 111°C) |

### Power reserve / supervision (step-up at 115 V)

| Load | Observation |
|---|---|
| 750 W | efficiency 87.7%, voltages holding |
| 808 W | running |
| 826 W | running |
| 841 W | running |
| 850-852 W | **shuts down (protection trips)**; restarts normally; ripple did not change before the trip |
| Reserve | 852 / 650 = 31% |

### Low-line 90 V at 110% (715 W)

| Measurement | Value |
|---|---|
| Duration | about 5 minutes (TecLab's rule is 3 minutes; Jackson kept it longer) |
| Input | 90-90.4 V |
| Ripple 12 V | about 24 mV, unchanged |
| Efficiency | fell only about 0.1% versus 115 V |
| Voltages | stable |
| Hotspot | 141-143°C (vs 115-119°C at 115 V) |
| Push beyond 110% at 90 V | the unit shut down (protection) at about 750 W, then ran again at 726 W; captions here are unclear |

## Teardown and build quality

- Input: power switch soldered straight to the PCB, fuse, varistor(s), X and Y capacitors (the creator first counts three Y and three X, then finds two more; the exact count is unclear) and filter coils.
- NTC thermistor with a bypass relay.
- Rectifier bridge on the same heatsink as the PFC parts.
- Active PFC, LLC resonant primary with its switchers, main transformer, separate small 5 VSB transformer.
- Dedicated controller daughterboard protected with heat-shrink.
- Synchronous rectification on 12 V and a DC-DC board for the minor rails.
- Heatsinks are compact, because the design does not generate much heat.
- Secondary capacitors likely Nippon Chemi-Con (brand not legible), plus solid polymers; 105°C Japanese capacitors.
- Modular panel: universal sockets, silkscreen labels for each pin (12 V, ground, 5 VSB and so on), extra wires soldered on top where high current flows.
- Soldering well done, with some flux residue left.
- 130 mm FDB fan, called high quality: long life and low noise.

## Other topics covered

- 00:04:01 Disclosure: XPG sold the creator a laptop at a 50% discount (RTX 2060-class GPU, 32 GB RAM, Core i7).
- 00:06:02 Fundraising campaign to rebuild the PC of group member Daniel Lopes Pedrosa (stores donated an RTX 2060, cases, an AIO, a PSU and peripherals).
- 00:13:01 TecLab's record live (Redragon PSU) peaked at 2,806 concurrent viewers.
- 00:15:02 The creator rejects claims that brands pay for results; the tests are live and on calibrated equipment.
- 00:17:53 Super Flower background: in 2017 the creator met Super Flower's owner and the importer Info CWB at a dinner with Aris (Cybenetics) to bring the brand to Brazil; they gave him a Leadex 1600 W Titanium. TecLab uses a Leadex 2000 W Platinum (230 V only) for overclocking.
- 00:21:00 Brands vs manufacturers: Corsair and XFX are brands; Super Flower, Seasonic and CWT are OEMs, and Seasonic and Super Flower also sell under their own names.
- 00:23:04 Cheap PSUs can pass the tests (about 11.7 V, about 60 mV ripple) but use cheaper capacitors and fans, so results degrade over two or three years; long warranties shift that risk to the maker.
- 00:26:45 Seasonic: the creator perceives a quality decline as it chases profit; a 1,000 W Seasonic sent by its Brazilian importer exploded on the TecLab loader as soon as it was switched on.
- 00:29:15 Corsair replaced the entry VS and CX lines with an intermediate model.
- 00:31:03 XPG Core Reactor 650, 750 and 850 were "impeccable"; at 90 V TecLab could not make one blow up.
- 01:06:56 Cooler Master MWE 450 / 550 (Bronze and White) donated by a store: the Bronze has 5 years of warranty, the White 3.
- 01:41:12 Supervision philosophy: shutting down at about 30% overload is the behaviour TecLab wants. A cheap PSU tested earlier lost control and burned past its rating; TecLab reports where each unit stops rather than failing it for that.
- 01:55:30 Overclocking can more than double consumption: a 9900K at 1.35-1.38 V plus an RTX 2080 Ti went from about 450 W to about 900 W in an earlier TecLab test.
- 02:26:41 80 Plus criticism; the creator expects Silverstone to certify only with Cybenetics from now on (his hunch, unconfirmed). He recalls a Silverstone certified as a non-modular unit whose part number pointed to a modular one; modular cables and panels cost 0.1-0.2% efficiency.
- 03:05:44 Pichau Nidus (Bronze) was developed with Cybenetics' Aris over 5-6 months and approved at about R$ 229; TecLab recommended a heatsink on its rectifier bridge.
- 03:04:22 Cougar BX700: entry-level, "did not do badly, did not do great" in past TecLab tests.
- 02:52:00 Brazilian warranty law: the longest of the box, the invoice and the legal warranty applies.
- 02:40:22 KaBuM does not open or test GPUs before shipping; Galax boards for Brazil pass a TecLab review.
- 03:18:24 Preview of TecLab's new GPU review method (RTX 3060 Ti) with PCAT power-per-frame measurement.
- About 01:10-01:19 the creator goes on a long off-topic rant about politics and COVID; it has no bench data.

## Creator's conclusions

- **Approved** in the external and instrumentation tests, "comportamento exemplar".
- Highlights: efficiency 88.5-88.7% at full load, "closer to Platinum than Gold"; 12 V held at 12.18-12.24 V from 100% to 110%; ripple 23-25 mV on 12 V and 18 mV on 5 V; 99.9% power factor.
- Real supervision: it shuts down at 850-852 W (31% overload) instead of losing control, and it handled 110% at 90 V for about 5 minutes (141-143°C hotspot).
- Hard to choose between it and the XPG Core Reactor: both Gold, neither could be blown up, both have strict protection.
- Quality parts (Japanese 105°C capacitors, FDB fan) mean the results should last; 5-year warranty in Brazil.
- R$ 721 is called an "aggressive" price compared with Corsair's R$ 949-999 non-RGB 650 W units, though everything in Brazil is expensive.

## Relevance to the build

- Inference: 650 W Gold with two separate PCIe cables and DC-DC fits a Ryzen 5 7600 (~90 W) with a 140-310 W GPU with room to spare.
- The 90 V and OTP/OPP results matter for a 40°C room and an unstable grid. Even at 90 V and 110% load the hotspot stayed at 141-143°C and the unit shut down cleanly instead of failing (video 121).
- Inference: this test is from January 2021 (Leadex III, pre-ATX 3.0). An RTX 40/50-class GPU with 12VHPWR would need an adapter, and current Brazilian prices and stock must be checked again.
- Inference: at a lab ambient of about 25.6°C the full-load hotspot was 109-111°C; a 40°C room adds roughly the same delta, still inside what the unit survived at 90 V overload.
