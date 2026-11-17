# 99 · XPG Kyber 850 Gold (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson/Jadson on the bench; guest Anderson from Adata XPG Brazil)
- **Title:** REVIEW DA FONTE XPG KYBER 850 GOLD!  SERÁ QUE VAI DAR BOM?
- **URL:** https://www.youtube.com/watch?v=43PnZLvJ9Tc
- **Date:** 2023-11-21
- **Duration:** 1:19:05
- **Format:** live stream
- **Test starts at:** about 0:23:19, when the 10-minute warm-up at 850 W begins; readings after warm-up at about 0:33:45 (found in transcript, approximate).
- **Transcript:** `sources/transcripts/20231121_review-da-fonte-xpg-kyber-850-gold-sera-que-vai-da_43PnZLvJ9Tc/`
- **Caption note:** auto-generated Portuguese. The model name comes out as "Kaiber"; the sub-name comes out as "Superframe" / "Super Frame" and cannot be confirmed from the audio. Most bench readings are on screen; only the spoken ones are recorded here.

## Background

- The stream follows an earlier TecLab live where a **Kyber 750W** unit failed: at 100% load it shut down repeatedly, re-started, heated and shut down again, with the hotspot at about 149-150°C, which TecLab read as the over-temperature protection (OTP) tripping (0:09:01-0:10:31, 0:43:32, 0:54:47).
- That 750W unit was donated by a viewer (Rodrigo de Paula) through a crowdfunding by João Cavalete; XPG promised to send him a replacement (0:19:30).
- XPG's guest Anderson came to answer three points (0:04:30-0:16:32):
  - Primary capacitor rating: the Brazilian product listing said 105°C, but the design always used an **85°C** capacitor. XPG called it a typing error; the listing was then "corrected" to 58°C, a second typo for 85°C.
  - PCB: Cybenetics listed the Kyber as dual layer; it is **single layer**. Cybenetics' listing was corrected.
  - The 750W shutdowns: XPG's HQ concluded that unit had a defect in the thermal interface of the hot heatsink. TecLab's teardown photos showed white thermal paste in an amount Ronaldo did not find adequate. Unit or batch defect cannot be told from one unit.
- XPG said the 750W stock had sold out (one batch delivered so far), so the guest brought a sealed **850W** unit with a Terabyte Shop invoice, which XPG said is from the same production batch (0:15:02, 0:16:32).
- XPG: no recall planned for the 750W, 5-year warranty honoured (1:09:45).
- The 750W had been sold as 80 Plus Gold and ATX 3.0; the 850W box says ATX12V, not ATX 3.0 (0:57:00).

## Unit under test

| Item | Value |
|---|---|
| Model | XPG Kyber 850 Gold (captions: "Super Frame") |
| Wattage | 850 W |
| Rating | 80 Plus Gold (box); box table promises 87% at 100% load |
| ATX version | ATX12V printed on the unit, **not ATX 3.0** (no ATX 3.0 power-excursion, on/off and low-voltage requirements) |
| 12VHPWR | Yes, native 600 W 12VHPWR cable ("PCI Express gen 5 compatible") |
| Modularity | Non-modular (native cables) |
| PCIe 8-pin | **Only one cable, with a split (two connectors on one cable)** |
| CPU EPS | One cable with a split |
| PCB | Single layer |
| EMI filter | X capacitors, 2 + 2 Y capacitors, two coils, varistor (MOV), fuse; "complete EMI stage" |
| PFC | Active, shielded PFC coil; relay for inrush/switching |
| Primary capacitor | Brand cut by captions ("TA"), rated **85°C** |
| Secondary capacitors | Solid polymer caps from Capxon, plus low-cost ChengX electrolytics |
| Topology | DC-DC, synchronous rectification |
| Bridge rectifier heatsink | Aluminium, white thermal paste; hottest point of the unit |
| Fan | Martec, fluid dynamic bearing (FDB); size not stated |
| Protections | OTP observed working (shutdown in overload); other protections not listed in the transcript |
| Warranty | 5 years |
| Price | Not stated (TecLab says it does not evaluate price) |
| Sample origin | Sealed retail unit from Terabyte Shop with invoice (sold only there, per the host), brought by XPG; serial number shown on screen |

## Test setup

- TecLab bench with electronic load ("test loader"), oscilloscope, power analyser and thermal camera for the hotspot.
- Ambient about 25.3°C ("bunda mole" temperature, not a 40°C test, 0:38:17); input 115 V.
- Procedure: 10-minute warm-up at 100% load (80 Plus asks for 15 minutes; TecLab says readings stop changing after 10), then 110% load, then stepping up until the unit shuts down, explodes or loses control.
- TecLab does not test at 90 V, nor at 40-45°C, and states it is not a certification lab (it showed Lion Labs in Taiwan for contrast, 0:29:16-0:33:01).
- TecLab criteria: 12 V ripple under 60 mV is "good" (under 30 mV "monstrous"), ATX allows 120 mV; 5 V / 3.3 V / 5VSB under 35 mV, ATX allows 50 mV. ATX allows 12 V down to 11.4 V, which Ronaldo calls too lenient.

## Results

### 100% load (850 W), 115 V, 25.3°C

| Reading | Start of warm-up (0:23:19) | After 10 min (0:33:45-0:36:45) |
|---|---|---|
| Load | 850-851 W | 850 W |
| 12 V | close to 12 V (about 11.99 V) | practically unchanged |
| 5 V | 4.98 V | practically unchanged |
| 3.3 V | 3.28 V | practically unchanged |
| Power factor | 0.988 ("98.8") | about 0.99 |
| Efficiency | 88.6% | "half a percent from Platinum" (89% would be Platinum at 100% load) |
| 12 V ripple | 40 mV | 40.6 mV |
| 5 V ripple | 16 mV | 17.7 mV |
| 3.3 V ripple | not clear (captions say "1.03") | 17 mV |
| 5VSB ripple | 20 mV | 24.25 mV |
| Hotspot (bridge rectifier heatsink) | 125 ±1°C | 125°C |

### 110% load (935 W), 115 V, 25°C (0:38:17)

| Reading | Value |
|---|---|
| 12 V | 11.99 V to 11.92 V |
| 5 V, 3.3 V, 5VSB | OK, numbers not spoken |
| 12 V ripple | 43 mV |
| 5 V / 3.3 V ripple | under 35 mV, numbers not spoken |
| Power factor | same as at 100% |
| Efficiency | still Gold level, number not spoken |
| Hotspot | 125, 126, then 129°C (fan may have sped up; fan speed not measured) |

### Overload ramp (0:46:33-0:51:03)

| Load | Overload | 12 V ripple | Efficiency | Hotspot | Event |
|---|---|---|---|---|---|
| 1,000 W | 17-18% | 45 mV | - | - | - |
| 1,050 W | 23-24% | 45-46 mV | 86-86.4% | - | voltages holding |
| 1,080-1,095 W | - | - | - | - | - |
| 1,100 W | about 30% | 48 mV | - | 133, 142, 144°C | voltages OK, then **shutdown** |
| 935 W | - | ripple OK | - | - | restarted normally |
| 1,140-1,200 W | up to 41% | "rain" on the scope before tripping | - | likely about 149-150°C (host's guess, not read) | **shutdown, presumably OTP** |

- After the last shutdown the unit powered on normally (0:51:03).
- No smoke, no explosion, no loss of regulation; ripple never passed about 50 mV.

## Teardown and build quality

- Bridge rectifier on an aluminium heatsink with white thermal paste; this is the hottest component, 120-129°C at 100-110% load.
- Single-layer PCB, which TecLab calls a cost saving that does not lower the quality.
- Primary capacitor at 85°C confirms XPG's statement; TecLab recommends 105°C parts for a hot country like Brazil.
- Secondary: Capxon solid caps (better) and ChengX electrolytics (low cost, "ChengX dominates the world"), the same kind seen in a Gamemax tested the same day.
- Martec FDB fan, varistor present, full EMI filter, relay.
- The interior looked similar to the 750W unit tested before, with more cables bundled.

## Other topics covered

- Non-modular units reach efficiency more easily than modular ones (no connector loss); Ronaldo guesses the platform was designed to also take a modular panel (0:35:20, stated as a supposition).
- A PCIe Mini-Fit Jr 8-pin has three 12 V pins at 8.5 A each (25.5 A); it is rated 150 W but can carry more. Ronaldo prefers two separate PCIe cables over one split cable for a card like an RTX 3080 (0:58:30).
- A Gamemax 600 W tested earlier the same day had two PCIe cables, and a Gamemax unit exploded in a TecLab test (0:56:19, 0:44:16).
- Corsair CV (650) passed TecLab before but Ronaldo disliked its ripple and its single split PCIe cable (1:13:32).
- XPG's Core Reactor units passed TecLab's tests well; Ronaldo credits those tests for XPG's PSU reputation in Brazil (0:03:00).
- A viewer asked about a "downgrade" of XPG Pylon units; XPG had no information and promised to follow up (1:08:19).
- Viewers reported slow XPG support on Reclame Aqui, WhatsApp and Instagram; another praised XPG's SSD RMA (0:21:01, 1:07:30). RMA phone numbers are in the video description.
- Duex 27" IPS 240 Hz monitor seen at R$999 earlier (0:02:17, aside).
- The "Lava Jato de Fontes" TecLab live explains inrush, hold-up, crossload, load regulation and overload tests (0:27:47).

## Creator's conclusions

- **Approved by TecLab** ("a fonte tá aprovada"): all electrical tests passed.
- Strengths: efficiency close to Platinum, voltages stable even at 100% and 110%, ripple good (40-48 mV), high power reserve (over 40% overload), and it shut down cleanly without losing control.
- Three criticisms:
  1. Bridge rectifier hotspot at about 125°C at 100% load is high; better heatsinking or thermal interface recommended. It did not collapse, and the rise in overload was small at first.
  2. Low-cost ChengX secondary capacitors, likely to meet the price; XPG must honour the 5-year warranty.
  3. Biggest criticism: only one PCIe cable (split) on an 850 W unit, while the 12VHPWR got priority.
- The result applies to this unit and batch; TecLab could not retest a 750W.

## Relevance to the build

- At 25°C ambient the rectifier already sat at 125°C at 850 W, and the sister 750W unit tripped OTP at 100% load. In a 40°C room the margin is thinner (inference).
- A 1080p/1440p build at about 140-310 W GPU plus about 90 W CPU draws well under 50% of 850 W, so the hotspot issue matters less in practice (inference).
- A GPU with two 8-pin inputs would hang both off one split cable; a card with a single 8-pin or 12VHPWR is fine.
- Not ATX 3.0 despite the 12VHPWR cable; prefer a true ATX 3.x unit for transient-heavy GPUs (inference).
- No price given, so value against Brazilian alternatives cannot be judged from this video.
