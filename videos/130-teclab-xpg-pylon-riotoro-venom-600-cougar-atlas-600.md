# 130 · XPG Pylon 650 follow-up, "RB" 650 W, Riotoro Venom 600 W and Cougar Atlas 600 W (TecLab live test)

- **Channel:** TecLab (Ronaldo Buassali, with Jackson on the bench)
- **Title:** Testes de fontes - O que aconteceu com a marca queridinha dos usuários.
- **URL:** https://www.youtube.com/watch?v=CL8_j_0R9YA
- **Date:** 2023-08-03
- **Duration:** 2:18:25
- **Format:** live stream
- **Test starts at:** found in transcript, per unit: "RB" unit powered on at about 00:26:01; Riotoro Venom intro at about 00:41:07 and bench start at about 00:52:20; Cougar Atlas unboxing at about 01:04:36 and 600 W load from about 01:20:41 (Ronaldo says it started at 21:01 clock time).
- **Transcript:** `sources/transcripts/20230803_testes-de-fontes-o-que-aconteceu-com-a-marca-queri_CL8_j_0R9YA/`
- **Caption note:** auto-generated Portuguese. Much of the bench data is shown on screen and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.

The title's "favourite brand" is, by inference, XPG: the live opens with what changed inside the XPG Pylon 650 that TecLab tested in the previous live (secondary capacitor count cut).
The title does not name it, and the stream also tests three other units.
About 00:58-01:46 and 01:46-02:10 contain long off-topic political commentary by the presenter, interleaved with the Cougar test; it is not recorded here beyond this line.

## XPG Pylon 650: what changed (no bench test in this live)

| Source | Date | Secondary-side capacitors |
|---|---|---|
| Cybenetics report | 2020 | Cheap Jun Fu (Tier 4) and Capxon (Tier 3) capacitors, plus two polymer capacitors |
| Tom's Hardware review (Aris) | February 2021 | 19 Elite (Tier 2) electrolytic capacitors plus 2 Elite polymer capacitors (21 total) |
| TecLab unit (previous live) | 2023 | 12-13 capacitors: 12 V rail two Elite plus one more Elite; 5 V rail two Elite, two Capxon, two "Tapo" (as heard); -12 V one Elite; 3.3 V one Elite and one Capxon; two Capxon polymer capacitors |

- TecLab's previous live measured 12 V ripple around 75-80 mV at 100% load: above TecLab's 60 mV cut, inside ATX's 120 mV.
- The unit passed; TecLab did not reject it, only said ripple suppression should improve.
- Single-sided PCB with wire jumpers, a cost-saving choice.
- In XPG's favour: the Cybenetics Silver certification was earned with the worse 2020 capacitor set, and the design was improved before being cut again. Capacitance values were not published, so only the part count can be compared.

## Unit 1: "RB" Rainbow RGB 650 W (no brand)

### Unit under test

| Item | Value |
|---|---|
| Wattage | 650 W (sticker on a generic box shared across wattages) |
| Brand | None found; box says "RB" / "Power Supply X RGB", which Ronaldo jokes stands for his initials |
| Efficiency rating | Claims "80 Plus" (the captions are unclear) |
| Cables | Colourful (red/blue) connectors; 24-pin 45 cm, PCIe 47 cm, CPU 60 cm (as read by Ronaldo, sarcastically noting short cables) |
| Power cord | Not included (about R$ 10-15 to buy one) |
| Lighting | RGB fan |
| Sample origin | Sent by Guiga Games (bought at Terabyte) |

### Results (115 V)

| Load | Observation |
|---|---|
| 421 W | Powered on |
| 440 W | 12 V falling: 11.30 V, then 11.20 V; power starts dropping |
| Same step | 100-105°C over the fan; burning smell in the lab; the unit shut off and later restarted ("Lazarus") |
| About 400 W | 12 V at about 9 V; shut down when voltage fell |
| Efficiency | "73" read, joked as "almost titanium, 70 Plus"; exact figure not clear in the captions |
| Later | A wisp of smoke visible |

- It never delivered 650 W. Ronaldo's verdict, delivered as sarcastic praise: the only test it passed was RGB. It will be the example PSU in a remake of the "learn to recognise a gaming PC" video.

## Unit 2: Riotoro Venom 600 W ("Rio touro" in the captions)

### Unit under test

| Item | Value |
|---|---|
| Wattage | 600 W |
| Efficiency rating | None (not certified); box shows an efficiency graph only at 230 V |
| PFC | No active PFC; has a 115/230 V selector switch |
| Build | Heavier, more robust-looking chassis |
| Power cord | Brazilian cord included |
| Warranty | 2 years |
| Sample origin | Not stated |

### Results (115 V)

| Metric | Value |
|---|---|
| Starting load | 470 W, ripple already high |
| 12 V ripple at 600 W | **143 mV** (above ATX's 120 mV) |
| Efficiency at 600 W | 79.4% |
| Power factor | 0.807 (about 0.81) |
| 5 V ripple | 30 mV |
| 5VSB ripple | 24 mV |
| Voltages | OK |

- Rejected at 100% load on ripple; no overload test ("waste of time").
- Ronaldo: not a lying product, since it promises no efficiency, but TecLab cannot recommend it.

## Unit 3: Cougar Atlas 600 W 80 Plus Bronze ("cuca/Guga" in the captions)

### Unit under test

| Item | Value |
|---|---|
| Wattage | 600 W |
| Efficiency rating | 80 Plus Bronze (82% at 115 V required); silver-coloured 80 Plus sticker |
| OEM | HEC, which owns Cougar and also builds PSUs for other brands, Corsair included |
| Modularity | Non-modular; flat cables made by HEC |
| Topology | DC-DC for the 5 V rail (and minor rails) |
| Primary capacitors | Two 220 µF "Ltec" capacitors; the captions read "65 graus" for the rating, likely a mis-hearing of 85°C (unconfirmed) |
| Secondary capacitors | 12 V filter capacitors (brand not spoken), two Elite for 3.3 V and 5 V, some polymer capacitors; Ronaldo calls them Tier 4 overall |
| Fan | Box says "ultra silent" with temperature-controlled speed; bearing unknown (Ronaldo guesses sleeve at one point, "almost sure hydro/fluid dynamic" at another) |
| EMI / rectifier | Full EMI filter (two coils, X capacitors, 2+2 Y capacitors); rectifier bridge on a finned heatsink; PFC coil not shielded |
| Cables | 24-pin 55 cm; CPU 8-pin (4+4) 56 cm with about 10 cm to the second connector; PCIe 6+2 flat with split |
| Power cord | Brazilian cord included |
| Box / manual | Cube-shaped box; warranty leaflet in Spanish, no Portuguese manual |
| Warranty | 12 months (as found during the live) |
| Serial | Ends 7285 |
| Sample origin | Sent by Guiga Games (likely bought at Terabyte); TecLab had a second unit received long ago |

### Results (115 V, ambient 25°C ± 1)

| Load | Efficiency | 12 V | 12 V ripple | Minor rails ripple | Other |
|---|---|---|---|---|---|
| 600 W (100%) | 83% (as close to Silver as to Bronze) | 12.07 / 12.13 V (as read) | 59-61 mV (at TecLab's cut) | 3.3 V 22 mV; 5VSB 30-32 mV; all minor rails below 35 mV | — |
| 660 W (110%) | 82.5% | stable | 80 mV | 3.3 V and 5VSB rose slightly | Power factor unchanged |
| 730 W (22%) | 80.9% | holding | below 120 mV | — | — |
| 773 W (29%) | — | — | 120 mV | — | — |
| 852 W (42%) | — | — | 165 mV | — | — |
| Beyond | — | below 11 V | 520 mV | — | No shutdown; uncontrolled |

- Hot-spot temperatures were not spoken as numbers.
- Not run: cross-load, inrush, hold-up time (must exceed 16 ms) and voltage regulation (3% criterion), which would take 5-8 hours.

### Teardown and build quality

- Cost-optimised build: Tier 4 capacitors, likely sleeve fan, thermal pads on the back of the PCB.
- Full filtering and all necessary components present; DC-DC helped voltage stability.

## Other topics covered

- Corsair: Ronaldo worked there more than six years; the CV line disappointed him on ripple, and the CX was better. Corsair no longer has "absolute sovereignty" in Brazil.
- Pichau Nidus 850 W (captions "Unidos/amigos"), built by CWT: ATX 3.0, Japanese capacitors, impressive. Super Flower is a good local alternative; Super Flower 700 W ("b700fl" as heard) fine for an RTX 4060.
- For an RTX 4070 Ti, buy an ATX 3.0 PSU (power excursion, low-load efficiency, on/off cycles); an XPG Core Reactor 850 on sale is still an excellent alternative.
- XPG 850 with overclocking: works, but a 1000 W ATX 3.0 unit is recommended for that combo.
- A Gamemax 500 burned along with an H61 board (viewer report); TecLab has seen different results within the same Gamemax part number.
- A 10-year-old Corsair HX1050: ripple and capacitors degrade; not recommended.
- An RX 6700 XT on a Corsair CX550 (338 W at the wall) moving to a 6800 XT: it will hold without overclocking, but a better PSU is preferred.
- Using a 550 W PSU's power cord on an 850 W PSU: possible short term; check that the cord does not heat.
- Grounding: always ground; an ungrounded mains affects noise and ripple. An isolation transformer is an alternative.
- A sine-wave UPS is fine with a Corsair HX1200i; Brazilian "stabilizers" are useless micro-cut generators.
- Cheap PSUs degrade faster; sleeve fans are the first part to get noisy.
- GPU undervolting is safe within the vendor's tools and lowers temperature.
- Brazilian consumer law: the maker has 30 days to fix a defect; after that the buyer picks refund, replacement or discount. Grandz PSUs are imported by Solid Power.
- Cougar 750 Plus Gold not tested; an 850 W Cougar unit may be tested that week.

## Creator's conclusions

- XPG Pylon 650: not rejected; ripple suppression should be better, and the capacitor count fell from 21 to 12-13 between batches.
- "RB" 650 W: total failure, could not reach 650 W, smoke and burning smell.
- Riotoro Venom 600 W: rejected (143 mV ripple, 79.4% efficiency, 0.81 PF, no active PFC); not dishonest, as it promises nothing.
- Cougar Atlas 600 W: **approved** within its limits. Efficiency good for Bronze, voltages stable, ripple right at the 60 mV cut. It lost control instead of shutting down past 110%, which does not reject it. A low-cost unit with Tier 4 capacitors; the 12-month warranty weighs against it.

## Relevance to the build

- Inference: none of these four is a good pick for a 40°C room. The Cougar Atlas passes, but with Tier 4 capacitors, ripple at the limit and only 12 months of warranty, a unit with 105°C Japanese or Tier 2 capacitors and a longer warranty is the safer buy.
- The XPG Pylon segment is direct evidence that a Cybenetics or press review of one batch does not guarantee the components of a later batch bought in Brazil (video 130).
