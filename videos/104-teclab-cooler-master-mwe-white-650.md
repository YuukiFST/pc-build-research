# 104 · Cooler Master MWE 650 White (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench and Burti answering chat)
- **Title:** REVIEW COOLER MASTER MWE 650W WHITE! A ÚLTIMA SURPRESA DE 2023.
- **URL:** https://www.youtube.com/watch?v=tOX7AXrydBc
- **Date:** 2023-12-20
- **Duration:** 1:40:02
- **Format:** live stream (last TecLab live of 2023)
- **Test starts at:** about 0:33:00 (found in transcript, approximate).
  At 0:28:41 Jackson measures the cables, at 0:33:00 the 650 W profile is set, and at 0:35:50 the first reading (86.4%) comes about 3 minutes into the run.
  The 100% readings come at about 0:41:20-0:46:00, 110% at about 0:47:00-0:49:30, the low-load and 50% demos at about 0:58:30-1:09:40, the overload run at about 1:10:00-1:15:00 and the teardown at about 1:20:00-1:32:00.
- **Transcript:** `sources/transcripts/20231220_review-cooler-master-mwe-650w-white-a-ultima-surpr_tOX7AXrydBc/`
- **Caption note:** auto-generated Portuguese captions.
  Most bench readings were shown on screen (oscilloscope, test loader, thermal camera) and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.
  The description says a box with **two** PSUs arrived; only the MWE 650 White is tested in this live, the second unit is never named.

## Unit under test

| Item | Value |
|---|---|
| Model | Cooler Master MWE 650 White (box: "MWE 650 W Standard", "DC-DC", "LLC") |
| Wattage | 650 W |
| Efficiency rating | 80 Plus White (Standard): 80% at 115 V promised. Not on Cybenetics ("cannot even certify on Cybenetics", creator's words); a viewer says MWE units are Cybenetics-certified, unconfirmed |
| Box efficiency chart | 85% at 100% load, 60 Hz |
| Standard | ATX (not ATX 3.0; the 2% low-load demo shows it would fail ATX 3.0) |
| Box promises | 12 V between 11.4 and 12.6 V, ripple up to 120 mV (ATX limits) |
| Topology | Active PFC, LLC resonant primary, DC-DC for 5 V and 3.3 V, single 12 V rail |
| Modularity | Non-modular, flat cables |
| Primary capacitor | Capxon, **85°C** |
| Secondary capacitors | Capxon (electrolytic and solid) |
| Fan | HDB (hydrodynamic bearing) per the box; brand unclear in the captions, called "a good brand" |
| Temperature sensor | Screwed to the 12 V rectifier heatsink, drives the fan |
| PCB | Single-layer |
| Warranty | 3 years |
| MTBF | 100,000 hours (viewer, not confirmed on air) |
| Price | Not given |
| Sample origin | Sent by the Gig Games channel, bought at Terabyte; sealed with tape, serial ending "37" on both box and unit |

### Cables

| Cable | Connectors | Length |
|---|---|---|
| ATX 24-pin | 1 | 50 cm |
| CPU EPS | 1 cable split into 8-pin + 4+4-pin | 55 cm + 12 cm |
| PCIe | 2 cables, each split into two 6+2 connectors (4 connectors) | 55 cm + 10 cm |
| Molex | 3 connectors | 40 cm to the first, 15 cm between |
| SATA | Same length as Molex, 3 connectors per cable | 40 cm + 15 cm |

- The creator says the cables are about 10 cm shorter than usual (65 cm is normal for PCIe); shorter cables add well under 1% efficiency.

## Test setup

| Item | Value |
|---|---|
| Load | Test loader (electronic load) |
| Input voltage | About 115 V (variac; also 230 V and 90 V at 50% load) |
| Ambient | 24-26°C (about 25 ± 1°C) |
| Warm-up | About 10 minutes at 100% |
| Measurements | Efficiency and power factor, ripple per rail, cable and internal temperatures (thermal camera) |
| Procedure | 100%, 110% (mandatory 10% margin), extra low-load and 50% demos, then overload until shutdown |
| Ripple limits | ATX: 120 mV on 12 V, 50 mV on small rails. TecLab cut-off: 60 mV on 12 V, 35 mV on small rails |

## Results

### 100% load (650 W, 115 V)

| Measurement | Value |
|---|---|
| Efficiency at about 3 minutes | 86.4% |
| Efficiency after warm-up | About 86% ("above Silver") |
| 12 V ripple at about 3 minutes | 52-53 mV |
| 12 V ripple after warm-up | 56 mV (54 mV also read) |
| 5 V ripple | 14-15 mV |
| 3.3 V ripple | 11.x mV |
| 5 VSB ripple | Below 35 mV; the worst small rail (a "33.3" is spoken, the captions leave it unclear whether that is the value) |
| Voltages | All very close to 12 V, 5 V and 3.3 V |
| Cable temperature | 30°C |
| Internal temperatures | 80-85°C on most parts; hottest a secondary-side coil at 89-90°C |

### 110% load (715 W, 115 V)

| Measurement | Value |
|---|---|
| 12 V | 11.97 V |
| 12 V ripple | 59 mV (still under 60 mV) |
| 3.3 V ripple | About 12 mV |
| 5 V and 5 VSB ripple | Below the 35 mV cut-off; values not spoken |
| Power factor | 99.9% |
| Cable temperature | 32°C |
| Internal temperatures | The 85°C point read 87°C; the 90°C coil read 96°C, then **103°C** |

### Low load and 50% load (extra demos)

| Load | Input | Efficiency | Power factor | Notes |
|---|---|---|---|---|
| 44.6 W (6.8-7%) | 115 V | 64.8% | 0.97 | Ripple waveform "smooth" |
| 13 W (2%) | 115 V | 45% | not spoken | Below the ATX 3.0 minimum of 60% (70% recommended), so it would fail ATX 3.0 |
| 325 W (50%) | 115 V | 89.6-89.7% | not spoken | 12 V ripple about 40 mV |
| 325 W (50%) | 230 V | 91.3-91.6% | not spoken | |
| 325 W (50%) | 90 V | 88.8% | not spoken | The captions also read "88 2.8" |

### Overload until shutdown

| Load | Overload | 12 V ripple | Other readings |
|---|---|---|---|
| About 870 W | 33-34% | not spoken | **Shut down** (first trip) |
| 801 W | 23% | 65 mV | Running again after restart |
| 850 W | 31% | 68-70 mV | Efficiency 83.6% |
| 853, 857, 860, 863, 865 W | 31-33% | 69 mV at 863 W | Stepping up |
| 870 W | 34% | not spoken | **Shut down** again; no damage, no ripple runaway |
| 800 W | 23% | not spoken | Efficiency 84.4% after restart; hotspot about 101°C after a long cool-down |

- No hold-up, inrush, transient, crossload or 50°C hot-box test was run.

## Teardown and build quality

- Complete EMI stage: four Y capacitors, two X capacitors, two coils, varistor; metal EMI shield around the inlet.
- Bridge rectifier on its own small heatsink; NTC thermistor next to it; relay for inrush bypass.
- PFC coil, primary capacitor (Capxon 85°C), switches, main 12 V transformer plus a separate small transformer for 5 VSB; silicone damping compound on the transformer (anti-coil-whine).
- 12 V rectification on heatsinks with a temperature sensor; DC-DC board with solid Capxon capacitors and two coils.
- Many solid capacitors around the 12 V; two large capacitors (about 3,300 µF, creator's guess) near the output cables.
- The 12 V rectifiers sit on a thermal pad pressed against a cut-out in the insulation sheet so the **case acts as a heatsink**; neither host had seen this before.
- Solder neat, bar soldered over traces to cut resistance; IC for X-capacitor discharge.
- Single-layer PCB.

## Other topics covered

- The GXIII 850 that failed Gold efficiency (see video 103) was one of TecLab's "three controversies in 40 days", with XPG and MSI.
- 80 Plus: "does not guarantee anything"; the MyMax 1000 W promises 88% and cannot pass 600 W; the Aerocool KCAS 700 and 600 promise 82% and gave about 77% while certified Bronze.
- 12VHPWR melting: the creator (Galax) says Galax cables and adapters do not melt; the issue is a partly seated connector (smaller contact area raises resistance and heat) plus the lack of a positive latch; ATX 3.1 mentioned.
- Viral claim of 19 RTX 4090 cards with broken PCIe slot traces: the creator calls it sensationalism; heavy GPUs need a support bracket (gravity and lever arm explained); remove the GPU before transporting a PC.
- Igor's Lab / der8auer fan-review controversy (Alphacool Apex) mentioned; the creator had not read it yet.
- Why switch-mode supplies re-chop DC at high frequency: smaller transformers and higher efficiency (Burti).
- DC-DC explained as a small VRM converting 12 V to 5 V and 3.3 V; group regulation without it.
- The -12 V rail is kept only for legacy.
- ATX 3.0 adds low-load efficiency rules and power-excursion tolerance (200%, 180% or 160% for very short times); TecLab bought new equipment for ATX 3.0 tests and is developing "TecLab Edition" PSUs with temperature-based protection on the PFC.
- Swapping primary capacitors for 105°C Nichicon or Rubycon parts in hot cities: technically sensible, but voids the warranty and few people would do it.
- Capxon is tier 3 but "much better than tier 4"; Aishi "does not even appear on the list"; the creator prefers Capxon to ChengX here.
- Channel news: live cuts go to X/Twitter and a "TecLab Vídeos" channel.

## Creator's conclusions

- **Approved without doubt** and "one of the biggest surprises of the year": a White unit that delivered Silver-level efficiency at 100% load (about 86%), stable DC-DC voltages, ripple under the 60 mV cut-off even at 110%, a stable hotspot under overload and a clean shutdown at about 870 W (33% overload).
- Ripple at 800 W (about 70 mV) beat the Corsair CV650, which gave 93-95 mV, and the MWE is cheaper.
- Only criticisms: cables about 10 cm short and an 85°C primary capacitor; with a 3-year warranty he "stays quiet".
- Results apply only to this unit; future or past lots are not certified.

## Relevance to the build

- Inference: 650 W fits a 140-310 W GPU plus a ~90 W Ryzen 5 7600-class CPU (about 300-450 W), putting it near the 50% point where it measured 89.6% at 115 V and 91.3% at 230 V.
- Inference: the 85°C primary capacitor is the weak point for a 40°C room; by the Arrhenius rule the creator cites elsewhere, life halves for each 10°C hotter, so a 105°C part would last much longer.
- Inference: the hottest coil reached 103°C at 110% in 25°C ambient; at 40°C ambient and 50-70% load it should hold, but no hot-box test was run.
- 88.8% at 90 V input (50% load) is a useful sign for regions with low mains voltage.
- Not ATX 3.0 and no 12V-2x6 connector: an RTX 40/50 card would need the adapter.
- No R$ price in the video; the 3-year warranty is the Cooler Master standard for this line.
