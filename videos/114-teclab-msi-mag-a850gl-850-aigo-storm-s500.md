# 114 · MSI MAG A850GL 850 W Gold and Aigo Storm S500 500 W (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench, Burti; guests from the viewers' "vaquinha" group: João Cavalete, Natasha, Gregor, Guto)
- **Title:** REVIEW DAS FONTES MSI MAG A850GL E AIGO STORM S500
- **URL:** https://www.youtube.com/watch?v=pm8YBgevEnk
- **Date:** 2024-03-01
- **Duration:** 3:13:00
- **Format:** live stream, two units
- **Test starts at (found in transcript, approximate):**
  - MSI MAG A850GL: load running by about 0:41:29 (ambient read at 24.9°C, 850 W); 100% readings at about 0:56:14; 110% at about 0:59:33; ATX 3.0 power-excursion tests from about 1:06:27 to 1:23:00; teardown from about 1:28:09; cable measurements about 1:42:38.
  - Aigo Storm S500: introduced at about 1:44:10; load applied at about 2:14:14 ("ligou com 326 W", then 500 W; wall clock 23:33); 100% readings after 24 minutes; verdict at about 2:49:44; teardown to about 2:56:00.
- **Transcript:** `sources/transcripts/20240301_review-das-fontes-msi-mag-a850gl-e-aigo-storm-s500_pm8YBgevEnk/`
- **Caption note:** auto-generated Portuguese captions.
  Bench readings (loader, oscilloscope, thermal camera) were shown on screen and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.
  The description says the MSI is ATX 3.0 and the Aigo is ATX 2.31.

## Common test setup

| Item | Value |
|---|---|
| Load | TecLab test loader; new power-excursion equipment (received for this and the previous live) with oscilloscope capture |
| Input | 115 V via variac (MSI started at 117 V and was lowered) |
| Ambient | 24.9°C (MSI), 24.5°C (Aigo) |
| Warm-up | 10 minutes at 100% load |
| Procedure (ATX 2.x) | 100%, then 110% (mandatory), then optional overload ramp |
| Procedure (ATX 3.0, new) | 100% and 110%, then power excursions at 160%, 180% and 200% instead of the old overload-to-shutdown ramp |
| Criteria | 12 V ripple cut-off 60 mV; minor rails 35 mV; ATX limits 120 mV (12 V) and 50 mV (minor rails) |
| Detailed tests | Hold-up time, inrush current and crossload only for units that will carry the TecLab seal; neither unit got them |
| Not run | 50°C chamber, 90 V, 2% low-load efficiency (mentioned as possible at 17 W, not done) |

---

## Unit 1: MSI MAG A850GL

### Unit under test

| Item | Value |
|---|---|
| Wattage | 850 W |
| Efficiency rating | 80 Plus Gold (87%) |
| ATX / PCIe | Box says "ATX 3.0 compatible" (not clear whether certified); PCIe 5.0 with 12VHPWR cable |
| Box claims | 2x total power excursion, 3x GPU power excursion |
| Modularity | Full modular, flat cables, yellow "fully seated" indicator on connectors |
| Topology | Active PFC, full-bridge LLC (four switches), synchronous rectification with a small heatsink, DC-DC for 5 V and 3.3 V |
| EMI filter | Complete: two Y, X, X, two coils, two more Y; fuse; MOV; NTC thermistor next to a relay |
| Bridge rectifier | On a solid (non-perforated) heatsink; the creator suspects it contributes to the heat |
| PFC coil | Shielded |
| Primary capacitor | Capxon, 105°C (called third tier) |
| Secondary capacitors | Solid capacitors (gold), Elite, two Teapo (second tier), more Capxon (third tier); solid capacitors and one electrolytic on the modular panel |
| PCB | Dual layer, SMD parts on the bottom; solder good; insulation sheet present |
| Fan | 120 mm (compact), Martec, fluid dynamic bearing (per MSI) |
| Cables | Two PCIe split cables, 60 cm + 15 cm; two CPU 4+4 cables, 75 cm, 18 AWG; 24-pin 58-59 cm; 12VHPWR 60 cm; Molex cable 50 cm + 15 cm; a floppy connector; two cables ending in SATA |
| Accessories | Pouch, ATX screws, Brazilian-plug power cord; European regulation leaflet |
| Manual / warranty terms | None in the box; manual only by QR code. The creator says Brazilian consumer law (CDC article 50) requires printed contractual warranty terms |
| Warranty | 120 months on the box and invoice; the KaBuM listing said 12 months; not stated whether serviced in Brazil |
| Price | R$ 589.91 paid at KaBuM in January 2024 (invoice shown); R$ 709 at KaBuM on 2024-03-01. Gamemax GX850 Pro was R$ 655 at KaBuM the same day |
| Sample origin | Bought sealed at retail by João Cavalete (viewers' crowdfunded group); most requested after the MSI capacitor-downgrade controversy; serial matched the box; not sent by MSI |

### Results

#### 100% load (850 W, 115 V, 24.9°C)

| Metric | Value |
|---|---|
| Voltages | "Very good", close to nominal; exact figures not spoken |
| Efficiency | 88.2-88.3% |
| Power factor | "99-98%", OK but "could be a bit better" |
| Ripple 12 V | 30-35 mV during warm-up; 32-33 mV after 10 minutes |
| Ripple 5 V | 16-17 mV |
| Ripple 3.3 V | 17-17.5 mV |
| Ripple 5VSB | 23 mV during warm-up; final figure not spoken |
| Hotspot | 117-121°C ("a bit high, not collapsing") |

A "21.58" reading was spoken next to 850 W at the start; its unit is not stated.

#### 110% load (935 W)

| Metric | Value |
|---|---|
| Voltages | Stable, no problem |
| Efficiency | Above Gold (the creator also says it met Bronze at 110%; the exact figure is not spoken) |
| Ripple 12 V | 35 mV |
| Ripple 5 V | 17 mV |
| Ripple 3.3 V | 18 mV |
| Hotspot | 120-121°C (one glimpse of 128°C); unchanged because the fan sped up, clearly louder |
| Cables | "Cold", figure not spoken |

#### ATX 3.0 power-excursion tests

| Step | Load | Spoken details | Minimum 12 V |
|---|---|---|---|
| 160% | 1360 W | Timings spoken as "70 ms for 70 A and 10 ms for 103 A" (auto-captions, uncertain) | 11.95 V; small dip at start and end |
| 180% | 1530 W | Peak current 127 A | 11.91-11.93 V; loader reads 12.2 V nominal |
| 200% | 1700 W | Peak read 1796 W; duty spoken as "1.9 and 0.1" | about 11.90 V |

Result: passed all three, within the ATX 11.4 V floor.
No overload-to-shutdown ramp was run: TecLab now treats ATX 3.0 units by the power-excursion standard.

### Teardown and build quality

- Good overall project: full-bridge LLC, DC-DC, complete EMI, relay, MOV, Teapo/Elite and solid capacitors in the secondary.
- Weak points: Capxon 105°C primary and some Capxon secondaries (third tier, higher ESR, faster ageing) on a Gold unit; non-perforated bridge-rectifier heatsink; high hotspot with an aggressive fan curve; Martec fan (low-cost brand, though FDB, and MSI must honour 10 years).
- Missing printed warranty terms and manual.

### Creator's conclusions (MSI)

- Approved with good results in all instrumented tests, including the ATX 3.0 excursions.
- "Not a high-quality build, but decent", at an aggressive price.
- Suggestions: better primary capacitor than Capxon, better rectifier heatsink, printed warranty terms stating Brazil service.
- Long warranty does not mean long-term clean power; new units test well.
- Personal preference: he would buy the Gamemax GX850 Pro (Nichicon, cleaner build) even at R$ 600-655 vs the MSI.

---

## Unit 2: Aigo Storm S500

### Unit under test

| Item | Value |
|---|---|
| Wattage | 500 W |
| Efficiency rating | Box shows "80 Plus" (White, 80%); sold as White. TecLab found no Aigo or Storm S500 entry in the 80 Plus (CLEAResult) database; the seal's validity is in doubt |
| ATX version | ATX 2.31 |
| Input | 115/220 V, the first Aigo TecLab has seen that is not 220 V only |
| Modularity | Non-modular; very short cables (about 30 cm on the bench, "about 42 cm" later) |
| Topology | Group regulation; soft-start transistor; 5VSB with half-wave rectification |
| EMI filter | Incomplete: two Y, one X and one coil (missing X/Y capacitors) |
| Surge protection | No MOV |
| Bridge rectifier | No heatsink |
| Primary capacitor | ChengX |
| Secondary capacitors | One solid capacitor on 12 V; the rest "Hang Kong" (auto-captions; green) |
| Fan | Rifle bearing (better than sleeve); brand not clear in the captions |
| Cables | Includes a PCIe split cable |
| Manual / warranty | Manual in English only; no warranty terms |
| Price | Not stated (an R$ 150 figure is spoken only as a hypothetical) |
| Sample origin | Bought at Pichau by the viewers' group |

### Results

#### 100% load (500 W, 115 V, 24.5°C)

| Metric | Value |
|---|---|
| 12 V | 11.87 V |
| 5 V | 5.04 V |
| 3.3 V | 3.31 V |
| 5VSB | 5.04 V (2 A load on 5VSB) |
| Efficiency | about 80-81% (meets 80 Plus White) |
| Power factor | 99.6% |
| Ripple 12 V | 60-67 mV (65.7 mV at 24 minutes): above TecLab 60 mV, within ATX 120 mV |
| Ripple 5 V | 45 mV: fails TecLab 35 mV, within ATX 50 mV |
| Ripple 3.3 V | Above the ATX 50 mV limit ("estourou"), figure not spoken at 100% |
| Ripple 5VSB | 90-100 mV (ATX limit 50 mV) |
| Cable temperature | 36°C |
| Hotspot | 121°C |

#### 110% load (550 W)

| Metric | Value |
|---|---|
| Efficiency | 79-80% |
| Voltages | Still good |
| Ripple 12 V | 70 mV |
| Ripple 3.3 V | 61 mV (fails ATX) |
| Ripple 5VSB | over 100 mV |
| Hotspot | 126-127.3°C |

No overload ramp: the unit was already rejected.

### Teardown and build quality

- Cheapest design class: group regulation, incomplete EMI filter, no MOV, no bridge heatsink, ChengX primary, mostly unknown-brand secondaries.
- The 5VSB circuit (half-wave rectifier, one capacitor) explains the 5VSB ripple.
- Solder mostly OK with a few thin joints.

### Creator's conclusions (Aigo)

- **Rejected ("reprovada")**: fails the ATX standard itself on 3.3 V and 5VSB ripple, plus incomplete EMI filtering, no surge protection, very short cables and a doubtful 80 Plus seal.
- Positive: meets its 80% efficiency, good power factor, stable voltages at 100% and 110%, the 12 V rail is its best rail.
- For a ~200 W office PC it "works" and is far better than a no-name unit, but TecLab cannot recommend a PSU that does not meet the ATX standard it sells.
- Pichau is not blamed: retailers buy trusting the box.

---

## Other topics covered

- Previous live: new power-excursion equipment; a Duex 1000 W ran over 2000 W; Rise Mode Zeus, new Duex, Gamemax, Like Tech, Pichau and PCYes cited as Brazilian brands improving; TecLab helped develop Galax, Rise Mode Zeus, Pichau and Duex PSUs and is developing its own.
- Old Duex FSE 500/600 do not pass TecLab; the new Duex line is different.
- MSI capacitor controversy: a viewer found an MSI unit with the primary changed from 105°C to 85°C after TecLab's test and it went viral via PC Build Wizard; TecLab bought a BK Precision tester to measure capacitor ESR.
- Warranty law (CDC): legal warranty is 90 days; anything longer is contractual and must have written terms (place, deadlines, shipping costs); QR-code-only terms do not satisfy article 50 in his view; Galax Omega PSUs ship with printed Portuguese terms he wrote.
  Always keep the invoice; an invoice issued after the claim is irregular.
- Galax RMA process: everything filmed from unboxing; a model with over 2% returns triggers a quality review.
- Corsair HX1500i is excellent if 1500 W is needed; otherwise the Gamemax GX1250 Pro (Platinum, LLC, DC-DC) at less than half the price.
- XPG Pylon 550 enough for an i3-10100 + GTX 1660 by power; quality unknown after recent "stumbles".
- SFX units: Cooler Master SFX had excellent efficiency but high ripple, as small PCBs limit filtering.
- PCYes is back with Spark, Electro V2 and a new Shocker 400/500/600 line; they own a smaller loader of the same brand.
- RTX 4090 HOF / ROG Matrix are not worth the premium over a standard model (silicon lottery; VRM far beyond air-cooling needs).

## Relevance to the build

- **MSI MAG A850GL**: ATX 3.0 with native 12VHPWR, 32-35 mV ripple and clean 160-200% excursions make it suitable for any 140-310 W GPU plus a ~90 W Ryzen 5 7600 (inference: about 40-50% load at peak).
  Its 117-121°C hotspot at 24.9°C ambient and a loud fan at 110% are concerns in a 40°C room, as is the Capxon primary for long-term ageing (inference).
  At R$ 589-709 it competes with the Gamemax GX850 Pro (R$ 655), which TecLab prefers for build quality (this video).
  Confirm whether the 10-year warranty is serviced in Brazil before relying on it.
- **Aigo Storm S500**: avoid for a gaming build; fails ATX ripple limits, lacks surge protection and full EMI filtering.
