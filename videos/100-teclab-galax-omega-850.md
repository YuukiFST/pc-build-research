# 100 · Galax Omega GLX 850W (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson and Burt on the bench)
- **Title:** REVIEW DA FONTE GALAX OMEGA 850W 💀... MASSACROU OU NÃO?
- **URL:** https://www.youtube.com/watch?v=Iuw-RswK_v8
- **Date:** 2024-03-11
- **Duration:** 1:30:53
- **Format:** live stream
- **Test starts at:** about 30:43 (given by the user); the transcript matches: the ambient reading (24.5°C) and the start of the 100% load run are spoken at about 30:45-30:50, and the efficiency reading starts at about 32:20.
- **Transcript:** `sources/transcripts/20240311_review-da-fonte-galax-omega-850w-massacrou-ou-nao_Iuw-RswK_v8/`
- **Caption note:** auto-generated Portuguese captions; numbers and brand names are often mangled.
  Much of the bench data is shown on screen and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.
- **Conflict of interest:** Ronaldo says on the stream that he is Galax's director for Latin America, that TecLab worked on the Omega line's design and name, and that "only Galax pays us" (5:20, 21:45, 17:18).
  Treat the verdict as coming from an affiliated party; the measured numbers are still live on camera.

## Unit under test

| Item | Value |
|---|---|
| Model | Galax Omega GLX 850 (850 W) |
| Efficiency certification | Cybenetics Gold; no 80 Plus (TecLab told Galax not to pay for 80 Plus) |
| Standard | ATX 3.0 |
| Modularity | Fully modular |
| OEM / platform | Not named in the video |
| Topology | Active PFC (single PFC coil), half-bridge LLC resonant primary, synchronous rectification on the secondary, DC-DC for 5 V and 3.3 V |
| Primary capacitors | Two Nippon Chemi-Con, 105°C |
| Secondary capacitors | Polymer (solid) and electrolytic, called "good"; modular panel carries more solid caps and two Teapo electrolytics |
| Fan | Hydrodynamic (fluid dynamic) bearing; size not spoken |
| Protections / inrush parts seen | Fuse, NTC thermistor with bypass relay, varistor (MOV); OPP shut the unit off at 1306 W (see Results) |
| 12VHPWR cable | 1x, rated 450 W (per ATX 3.0 labelling rule), 60 cm, 16 AWG |
| PCIe cables | 2 cables, each with a split (4x PCIe 8-pin total), 18 AWG, 60 cm to the first connector |
| CPU (EPS) cables | 2x 4+4 pin, 18 AWG, 70 cm |
| Bundle | Power cord, 4 screws, cable ties, Portuguese manual and warranty card; plain box, no cable pouch, foam only |
| Warranty | 5 years in Brazil, handled directly by Galax |
| Price | Not given in the video |
| Availability | Pichau exclusive (Pichau bought the whole production); expected around mid-April 2024 |
| Sample origin | One of 10 units pulled from the shipment going to Pichau, sent by courier to several private addresses; opened sealed on camera |

## Test setup

| Item | Value |
|---|---|
| Ambient | 24.5°C at start (TecLab works at 24-26°C, i.e. 25 ± 1°C; 80 Plus allows 18-28°C) |
| Input voltage | 115 V (raised from 110 V on the source); readings 115.7-115.8 V spoken during the run |
| Equipment | Electronic load bench, oscilloscope (voltage and current, computes power), thermal camera, power meter (cannot read the short ATX 3.0 peaks) |
| Load profile | 100% (850 W) for about 10-15 min, then 110% (935 W), then ATX 3.0 power excursions at 160%, 180% and 200%, then a manual overload ramp until shutdown |
| Test start | 18:44 local time on the bench clock |
| TecLab ripple cut-offs | 12 V: 60 mV (ATX allows 120 mV); 5 V and 3.3 V: 35 mV (ATX allows 50 mV) |
| Efficiency reference | 80 Plus thresholds at 100% load as TecLab quotes them: White 80%, Bronze 82%, Silver 85%, Gold 87%, Platinum 89% (also said "90"), Titanium 90% |

## Results

No 50°C hot-box run, no 90 V low-line run, no hold-up time, no crossload and no OCP/SCP/OVP/UVP checks were done in this stream.

### 100% load (850 W, 115 V, 24.5°C ambient)

| Reading | Value |
|---|---|
| Efficiency at start | 90.1% |
| Efficiency after about 10 min | 89.7-89.9% (89.8 and 89.7 spoken one minute before the 10-min mark) |
| 12 V | 12.10-12.15 V (readings 12.15, 12.11, 12.14, 12.1, 12.14) |
| 5 V | 5.04 V |
| 3.3 V | 3.33 V |
| 5 VSB | 4.96 V |
| Ripple 12 V | 29.5-30 mV at start, 28.5 mV average once stable |
| Ripple 5 V | 9.5-9.6 mV |
| Ripple 3.3 V | 8.7 mV |
| Ripple 5 VSB | 9 mV |
| Cable temperature | 30-32°C (30, 30.4, 32 spoken) |
| Internal hot spot (thermal camera) | 82°C; a second figure "63" is spoken right after, and the captions do not make clear which part it belongs to |

### 110% overload (935 W, 115 V)

| Reading | Value |
|---|---|
| Voltages | "Practically the same" as at 100% (no new figures spoken) |
| Efficiency | The captions cut the live reading ("8 e ainha"); in the summary Ronaldo says 89.1% in overload and 89.7% minimum at 100% |
| Ripple 12 V | 30.8-30.9 mV |
| Ripple 5 V | 9.7 mV |
| Ripple 3.3 V | 9.12 mV |
| Ripple 5 VSB | 9.4-9.5 mV |
| Cable temperature | 30-32°C, unchanged |
| Hot spot | 83-84°C ("not even 100°C in overload" after about 15-20 min) |

### ATX 3.0 power excursions (oscilloscope)

| Step | Pulse as described | Spoken readings | Outcome |
|---|---|---|---|
| 160% | Square-wave cycles 100% to 160% and back, longer pulse (duration cut by the captions) | Current wave around 13.25 (unit not spoken); power figures 1.249 kW and 1.449 kW read off the screen | Held, no shutdown |
| 180% | 1 ms peaks, period about 11.5 ms | Peaks about 1600-1610 W; current about 127 A (scale up to 150 A) | Held, no shutdown |
| 200% | About 100 µs peaks | Peaks up to 1770 W (Jackson set slightly above the 1700 W nominal 200%) | Held, voltages visibly stable |

Ronaldo says 160% is the hardest step because its pulse lasts longest.

### Overload ramp to shutdown (115 V)

| Load | Over 850 W | Efficiency | 12 V ripple | Other |
|---|---|---|---|---|
| 999.9 W | about 17-18% | 88.8-88.9% | - | |
| 1020 W / 1050 W / 1060 W | 20-25% | - | - | Fan noise "getting bad" at 1060 W |
| 1100 W | about 30% | - | 35 mV | |
| 1200 W | about 41% | - | 38 mV | |
| 1236 W | about 45% | 86.4% | - | Hot spot about 110°C |
| 1283 W | about 51% | - | - | |
| 1300-1305 W | about 53% | - | 40 mV | |
| **1306 W** | **53.6%** | - | 40 mV | **Shut down (protection trip), no damage; turned back on normally afterwards** |

After the restart a figure "1269" is spoken; the captions do not make clear what it refers to.

## Teardown and build quality

- Input: two Y capacitors at the AC inlet, a yellow X capacitor, two common-mode coils, another X capacitor, two more Y capacitors.
- Relay to bypass/de-energize the primary inrush path, varistor, NTC thermistor and fuse in front of them.
- Dual bridge rectifier mounted on the primary switches' heatsink.
- Single PFC coil, "simple, but did its job".
- Two Nippon Chemi-Con 105°C bulk capacitors ("top of the line").
- Half-bridge LLC resonant converter, DC-DC for 5 V and 3.3 V with two DC-DC chokes.
- Synchronous rectification MOSFETs with no small heatsinks on top, unlike the bigger Omega models; the PCB is reinforced for dissipation instead.
- Many solid polymer caps in the secondary; the modular panel adds more solid caps and two Teapo electrolytics.
- Modular panel has a copper ground reinforcement layer from the transformer to the panel; soldering "well done"; rubber support and plastic insulator in place.
- Criticisms: the output inductor is not shielded (no measurable EMI or ripple effect seen), and the internal paint is poor (sprayed unevenly, same complaint on all Omega units); external paint is fine.

## Other topics covered

- The Omega line tested so far on TecLab: 1200 W, then 650 W, 1000 W, 500 W, and this 850 W last; Ronaldo says all of them passed (description lists GL500S, GL650S, GLX850, GLX1000, GLX1200 in the 1200 W video's description; this video's description only mentions the 850 W).
- After critics said TecLab was going soft on its own brand, the 1200 W and 650 W units were also pushed to try to make them fail; Ronaldo says MSI 850 W, Asus and Duex ATX 3.0 units were tested on the same power-excursion rig, but never pushed to destruction (1:12:45-1:14:20).
- The MSI 850 W unit that could have been compared was taken home by a viewer (João Cavalete), so no side-by-side overload test was done (1:29:20).
- Galax TecLab Edition PSUs: Brazil-only, first order placed the day of the stream; an 850-class model at 900 W and a top model the captions render as "13300 w" (likely 1300 W, not confirmed) (17:18-18:04).
- The Omega line will sell worldwide, though it was designed with TecLab in Brazil (17:18).
- 850 W is called the most popular wattage among ATX 3.0 performance PSUs, for cards like RTX 4070 Ti/4070 Super/4080 or RX 7900 XTX; 750 W is popular too but mostly Bronze and fewer ATX 3.0 units (14:16-15:45).
- Cybenetics vs 80 Plus: TecLab only values Cybenetics, but quotes efficiency against 80 Plus percentages because most buyers know them; 80 Plus "is useless" in Brazil (21:45-25:31).
- Cybenetics reports sometimes omit the component list due to staff overload; Ronaldo receives full reports internally and says asking Cybenetics usually gets it added (38:18-39:47).
- Maximum practical PSU efficiency with today's parts: Ronaldo guesses about 93% at 100% load would already be "absurdly high" (34:35-35:16).
- Warranty length is not quality: a PSU with poor capacitors can live 10 years while its ripple and efficiency degrade as ESR rises (1:18:46-1:20:15).
- Many brands now ask TecLab to test products: Pichau sent five models, Rise Mode sent two 450 W engineering samples (results "good"), Kabum's KBM brand has Cybenetics certification, Duex, Segotep and others (5:20-6:05, 12:49-13:33).
- Xigmatek history: years ago a fixed Xigmatek unit passed, the brand advertised "TecLab approves Xigmatek", and a later Xigmatek Caliber unit failed with "400 and something" ripple (unit cut by the captions) and about "70 and something" % efficiency; a Xigmatek director brought a non-Brazilian-market unit for a future test (6:49-11:18).
- A NAP PSU box claiming no heavy metals is mocked as marketing (3:51-4:31).
- Snow Dog thermal paste sponsor coupon (20%) mentioned (1:02:17-1:03:47).

## Creator's conclusions

- "Impeccable": efficiency nearly Titanium-level on a Gold-rated unit (89.7% minimum at 100%, about 3 points above the 87% Gold mark), ripple under 30 mV at 100%, stable voltages, low temperatures.
- Passed the ATX 3.0 160/180/200% excursions with no shutdown.
- Approved even before the overload ramp; then carried up to 1306 W (53.6% over rating) before shutting down cleanly, with 12 V ripple still only 40 mV.
- Only criticisms: unshielded inductor and poor internal paint, neither affecting performance.
- Calls the Galax Omega series "possibly the best series on the market", on the condition that the price stays reasonable.
- Explicit TecLab seal: the Omega units do not carry the TecLab sticker, but Ronaldo says they "would certainly have it" and may ask Galax to add it.

## Relevance to the build

- Electrically this is a very strong 850 W unit: 12 V ripple under 31 mV up to 110% and about 40 mV at 153%, and nearly 90% efficiency at full load (video 100).
- For a 1080p/1440p build (Ryzen 5 7600-class at about 90 W plus a 140-310 W GPU), system draw stays roughly 300-450 W, so 850 W runs at about 35-55% load, where it is quiet and efficient (inference).
- The 40°C room is not covered: the test ran at 24.5°C with no hot-box run, so derating at high ambient is untested; the 82-84°C hot spot at 100-110% load in a 24.5°C room leaves less margin at 40°C, though the build would not load it that hard (inference).
- Weigh the verdict against the conflict of interest (Ronaldo is Galax's Latin America director); the numbers came live on camera, but the reviewer has a stake in the brand (video 100).
- No price was given; it is a Pichau exclusive with a 5-year Brazilian warranty, so compare its Pichau price against other 750-850 W Gold ATX 3.0 units before buying.
  For this build an 850 W unit is more than needed unless a 300 W+ GPU upgrade is planned (inference).
