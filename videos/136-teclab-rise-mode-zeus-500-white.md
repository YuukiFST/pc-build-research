# 136 · Rise Mode Zeus 500W White (TecLab live test)

- **Channel:** TecLab (Ronaldo Buassali hosting, Jackson running the bench and teardown, Burti in the room)
- **Title:** Teste da Fonte RISE MODE ZEUS 500 White!
- **URL:** https://www.youtube.com/watch?v=1C1F50F7agI
- **Date:** 2024-10-03
- **Duration:** 1:36:48
- **Format:** live stream
- **Test starts at:** about 0:26:54 (found in transcript: load profile being set, "ajustar aqui a carga para ligar ela 468 w"); the unit is reported running at 500 W at 0:30:43, 100% results at 0:39-0:44, overload at 0:46, power-reserve run from 0:56, teardown from 1:03.
- **Transcript:** `sources/transcripts/20241003_teste-da-fonte-rise-mode-zeus-500-white_1C1F50F7agI/`
- **Caption note:** auto-generated Portuguese captions; brand names and some numbers are mangled ("rle"/"ripo" = ripple, "xeng x" = ChengX, "TK" = Toshin Kogyo, "ry"/"Rise m" = Rise Mode).
  Much of the bench data was shown on screen; only what was spoken aloud is recorded here.

## Unit under test

| Spec | Value | Source in video |
|---|---|---|
| Brand / model | Rise Mode Zeus 500 White | title, 0:14 |
| Wattage | 500 W | 0:14, 0:40 |
| Efficiency rating | **None.** "White" is only in the name as a reference; no 80 Plus seal; box promises 80% efficiency. Cybenetics does not accept White units (Bronze and up only). | 0:13-0:15, 0:18 |
| Standard promised | ATX (so 120 mV 12 V ripple limit applies) | 0:15 |
| ATX 3.x / 12VHPWR | Not mentioned; one PCIe cable with 2× 6+2 | 1:16 |
| Modularity | Non-modular, native cables | 0:18, 0:37 |
| OEM | King Power (same OEM as the other Zeus models) | 0:13, 1:05 |
| TecLab involvement | TecLab advised Rise Mode (Eduardo) on the cheapest design that could pass | 0:12-0:14 |
| Topology | Double forward with group regulation; active PFC implied (PF 0.996); no DC-DC, no LLC | 1:09, 0:51 |
| Primary capacitor | Toshin Kogyo (TK), 105°C, "Tier 2 but a good capacitor" | 1:08 |
| Secondary capacitors | ChengX | 1:09-1:14 |
| Fan | "EFS-12E12H-L" (as read by captions), rifle bearing (box promises rifle bearing) | 1:04 |
| Input stage | Full EMI filter (2 X caps, 2 + 2 Y caps under glue, 2 coils), surge protector (MOV), box-type fuse, bridge rectifier screwed to a heatsink with thermal paste | 1:09 |
| Protections | Not listed in the video; the unit shut down at about 605 W (21% over) | 1:00-1:01 |
| PCB | Dual-layer, SMD parts on the top side, main parts below | 1:18 |
| Serial number | **None**; only a tamper seal ("lacre") on a screw. Ronaldo asked Rise Mode to add serial numbers for warranty control. | 0:19-0:21, 0:43 |
| Box | Cables labelled in Portuguese, cable ties, ATX screws, "chora na linguiça" sticker (a TecLab in-joke) | 0:18-0:19 |
| Warranty | Not stated ("I don't know how long the warranty is") | 0:20 |
| Price | Not stated; Ronaldo believes it sells at KaBuM. A chat remark at 1:02:59 mentions "uma fonte de R 2114"; the auto-captions mangle the value, so no price is recorded. | 0:16, 1:02 |
| Sample origin | A viewer objected that the brand owner sent it; the hosts showed a KaBuM consumer invoice label on the unit (personal data covered) | 0:27-0:29 |

### Cables

| Cable | Count | Connectors | Length | Gauge / type |
|---|---|---|---|---|
| ATX 24-pin (20+4) | 1 | 1 | 50 cm | sleeved |
| CPU EPS 4+4 | 1 | 1 | 58 cm | 18 AWG flat |
| PCIe 6+2 | 1 | 2 (split) | about 54 cm to first (captions break the number around "[Música]"), +15 cm to second | 18 AWG flat |
| Molex + SATA (hybrid) | 2 | 1 Molex + 2 SATA each | first connector "9 cm" as captioned (likely cut), +15 cm, +15 cm | 18 AWG flat |

## Test setup

- TecLab standard live procedure: 100% load (500 W) for about 10-15 minutes, then 110% (550 W), then a power-reserve run on the 12 V rail until shutdown, explosion or loss of control.
- Input about 115 V (fluctuating 114-116 V, which moves the efficiency reading slightly).
- Ambient 25.1°C; the lab chamber is held at 24-26°C.
- Efficiency target: 80% at full load, the promise on the box.
- TecLab ripple cut-offs: 60 mV on 12 V (below 30 mV counted among the best), 35 mV on 5 V / 3.3 V / 5VSB; ATX limits are 120 mV and 50 mV.
- 10% overload follows Cybenetics practice (TecLab is accredited to use their software).
- Temperature method: hotspot by thermal camera, comparing 100% vs 110% load; a large jump means the unit was already stressed.
- Not done on stream: crossload, hold-up, inrush current (0:07); no 90 V, hold-up, crossload or transient data in this video.

## Results

### 100% load (500 W, ~115 V)

| Parameter | Early (~4 min, 0:33-0:35) | After 10-15 min (0:39-0:44) |
|---|---|---|
| Efficiency | 80.6% (a "63-64%" reading at 0:31-0:32 was a misread, corrected on air) | 80.6% → 80.5% → 80.45% |
| Power factor | — | 0.996 |
| +12 V | set above 12 V on purpose (compensates droop under load) | above 12 V; 12.2 V cited in the teardown |
| +5 V / +3.3 V | "well adjusted" / "perfect" | — |
| Ripple 12 V | 17.9-18 mV | 18.3-18.5 mV |
| Ripple 5 V | 13.5 mV | about 14 mV |
| Ripple 3.3 V | 12.6 mV | about 13 mV |
| Ripple 5VSB | 20 mV | about 22 mV |
| Hotspot | — | 85-86°C (85.3°C) at about 15 min |
| Ambient | — | 25.1°C |

### 110% overload (550 W)

| Parameter | Value |
|---|---|
| Efficiency | dropped about 1.1 points from 80.5% (so roughly 79.4%; the exact reading was not spoken) |
| Voltages | dropped a little, still stable |
| Ripple 12 V | 20.5-20.6 mV |
| Ripple 3.3 V | 13.9-14 mV |
| Ripple 5VSB (worst line) | 23.5-24 mV |
| Hotspot | 105°C (+20°C from 85°C) |

### Power reserve / OPP

| Load | % of 500 W | Efficiency | Voltages | Ripple 12 V | Notes |
|---|---|---|---|---|---|
| 560.5-565 W | 12-13% | — | — | — | — |
| 592 W | 18% | — | — | — | — |
| 600 W | 20% | 78.3% | 12.13 V / 5.12 V / 3.3 V "correct" / 5VSB 5.01 V | "very good" | temperature trace on screen rising |
| ~600-613 W | 20-23% | — | — | 25-26 mV | **shut down**; restarted, power-on time 122 ms |
| 599-605 W | 20-21% | — | — | — | **shut down again at 605 W** (21% reserve) |

- Outcome: clean shutdown, no explosion and no loss of control.

## Teardown and build quality

- Simple, low-cost design: double forward, group regulation, no DC-DC, native cables.
- Bridge rectifier screwed to a "good heatsink" with paste, which the hosts credit for the controlled temperatures.
- Capacitors: Toshin Kogyo 105°C primary (Tier 2), ChengX secondary.
- Full EMI filter and surge protection present.
- Dual-layer PCB; solder judged good ("solda bom"); plastic chassis insulator present.
- 18 AWG on all cables.

## Other topics covered

- Certification talk (0:04-0:11): TecLab does not certify efficiency; 80 Plus lets labs test at 18-28°C ambient, while TecLab holds a tighter band; the new PPLP certification (seen on some MSI and Lian Li units) "seems nice" but is too new to judge.
  Ronaldo listed the 80 Plus bands at 115 V as he remembers them (80% base, 82% Bronze, 85% Silver, 87% Gold, 89% Platinum, 90% Titanium; the captions garble part of this list).
- Ripple matters for the PC's longevity and overclocking, not for what the gamer notices; a PSU can run 10 years while delivering bad power (0:07-0:08).
- Seal and lot policy (0:11-0:12, 0:29-0:31): TecLab tests one unit, not a lot; manufacturers sometimes cut costs later.
  Cases cited: MSI swapped 105°C for 85°C capacitors on a model TecLab had tested, and XPG shipped a unit different from what it advertised; both went viral.
- New official TecLab seal reading "testado e aprovado" (tested and approved), only for units committed to not change (1:29).
- Super Flame 500 W (Terabyte) printed a TecLab logo without being tested; Terabyte apologized; it had happened with an 850 W model too (1:28-1:29).
- ChengX capacitors (1:09-1:15): TecLab tested them on its own capacitor tester; ChengX is described as the largest capacitor maker in the world and makes parts for TK, Panasonic, Delta and HP.
  Aris (Cybenetics founder) planned to visit ChengX and TK to update his capacitor tier list; most "Japanese" capacitors are made in Singapore or Malaysia.
- King Power history (1:24-1:26): it used to make only bad units; after Aris sent it to TecLab, it now makes good units (Rise Mode Zeus, Duex).
  OEMs that TecLab recommends include King Power, "Soru" (maker of the TecLab PSU), CWT; Seasonic and Super Flower OEM deals are too expensive for Brazilian brands.
- Brazil affordability (1:06-1:08): a US$400 card is about one-fifth of a US minimum monthly wage but two to three Brazilian minimum wages.
- Overload anecdote (0:53-0:55): an RTX 2080 Ti plus Core i9-9900K went from about 450 W to about 900 W with overclocking, which is why power reserve is tested; a past unit put out about 1.5 V of ripple under overload.
- A 500 W unit with one split PCIe cable is fine; a split cable is not acceptable on a 650 W unit (0:52-0:53).
- Chat: Super Flower is "a real manufacturer" with generally good products (1:22); TecLab does not test fans (no anechoic chamber or wind tunnel) or noise (1:30-1:31); Asus and KaBuM promised an Asus ROG Loki 850 W SFX sample that never came (1:31); the unknown "Tomahawk TGT 3500" will be tested if one arrives (1:26).
- The YouTube channel earns about R$1,000-2,000 per month (captions partly cut the figure) (0:17).

## Creator's conclusions

- **Approved without reservations** ("aprovada sem ressalvas") in TecLab's instrumented tests.
- Meets its promised 80% efficiency with a relatively good margin (80.5% at 500 W, 115 V).
- Ripple suppression "impressive" for a cheap non-DC-DC unit (about 18 mV on 12 V at full load).
- Good voltage stability at 100% and 110%, good power factor, acceptable temperature (85°C to 105°C hotspot).
- Shuts down cleanly at about 605 W (21% reserve).
- "Far better than the old Rise Mode Atomic" units.
- Recommended "easily" for a buyer on a tight budget with a simple CPU and a low-power GPU such as an RTX 3050 or RTX 4060.
- Not for an RTX 4070 or heavier upgrade on the same unit: running near its limit raises ripple and risks instability (0:52-0:54).
- Request to Rise Mode: add a serial number.

## Relevance to the build

- This build targets a GPU at 140-310 W plus a ~90 W CPU, which can reach about 300-450 W of DC load; a 500 W group-regulated White unit would run near its rated load at the top of that range (inference).
- The 105°C hotspot at only 550 W and 25°C ambient leaves little thermal margin for a 40°C room (inference; the video did not test hot-box or 50°C conditions).
- The creator himself limits it to RTX 3050 / RTX 4060-class systems, which fits only the lowest GPU budget of this build.
- For the planned GPUs, a higher-wattage Bronze-or-better unit (for example the Zeus 650, which TecLab recommends over the MSI MAG 650 in video 137, or the Duex Pulse 800 tested in video 137) is the safer choice (inference).
