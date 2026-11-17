# 112 · Gamemax GX700 700 W Gold (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench and Burti)
- **Title:** REVIEW DA FONTE GAMEMAX GX700 - SERÁ QUE SOBREVIVEU AOS TESTES ? 😈
- **URL:** https://www.youtube.com/watch?v=E2WpKYP0Ox4
- **Date:** 2024-01-11
- **Duration:** 1:30:30
- **Format:** live stream
- **Test starts at:** about 0:33:09 (found in transcript, approximate): "Jackson tá colocando lá o test Loader, já começou a marcar o tempo".
  Unboxing at about 0:07:04; 100% readings at about 0:45:30; 110% at about 0:50:00; overload shutdown at about 0:59:23 and restart at about 1:00:08; teardown and verdict from about 1:05:00 to 1:18:43.
- **Transcript:** `sources/transcripts/20240111_review-da-fonte-gamemax-gx700-sera-que-sobreviveu_E2WpKYP0Ox4/`
- **Caption note:** auto-generated Portuguese captions.
  Bench readings were shown on screen and only partly spoken; on-screen readings not spoken aloud are missing from the transcript.
  The description has no specs, only "the last untested Gamemax unit".

## Unit under test

| Item | Value |
|---|---|
| Model | Gamemax GX700 (serial ending 070 shown on the box) |
| Wattage | 700 W |
| Efficiency rating | 80 Plus Gold (87% at 100% load) |
| Cybenetics | Not certified; Gamemax told TecLab it will certify its units at Cybenetics |
| ATX version | "Old" ATX standard (ATX 2.x, not ATX 3.0) |
| Modularity | Non-modular (native cables), aimed at the value buyer |
| Topology | Active PFC, LLC resonant, synchronous rectification on a vertical SMD board (almost no heatsink), DC-DC module for 5 V and 3.3 V |
| EMI filter | Complete: input-socket PCB with two Y; main PCB coil, two Y, one X, fuse, second coil plus X and two Y; NTC thermistor, relay, MOV (surge) |
| Bridge rectifier | Fixed to the main heatsink |
| PFC coil | Shielded |
| Primary capacitor | Nichicon, 105°C ("top") |
| Secondary capacitors | ChengX (green), 3300 µF each, 105°C, in large quantity; some solid aluminium capacitors (brand not readable) |
| PCB | Dual layer; solder well done and reinforced |
| Fan | Bearing type unconfirmed: the creator believes rifle bearing, possibly sleeve; would need breaking the fan to check |
| Cables | Sleeved 24-pin; two PCIe split cables 6+2, flat, 18 AWG; one CPU split cable; two SATA cables; one Molex cable with three connectors |
| AC cord | 1 mm² conductors (normally 0.75 mm²) |
| Accessories | No glove/pouch (cabled GX models do not get them) |
| Protections | Not listed; the unit shut down under overload (see Results) |
| Warranty | Not stated for this model |
| Price | Not stated |
| Sample origin | Sealed in plastic (outer and inner), from the Gamemax representative ("Caramujo"); serial shown and matched after the test |

## Test setup

| Item | Value |
|---|---|
| Load | TecLab test loader (the ~1800 W unit); an older dual loader of about 2400 W is also on site |
| Input | 115 V (not restated; standard TecLab input) |
| Ambient | 25.4°C |
| Warm-up | 10 minutes at 100% load |
| Procedure | 100%, then 110% (mandatory, like Cybenetics), then overload ramp to observe reserve and shutdown; the ramp does not disqualify |
| Criteria | 12 V ripple cut-off 60 mV ("like" below 30 mV); minor rails 35 mV |
| Not run | 50°C chamber, 90 V, hold-up, transient, crossload |

## Results

### 100% load (700 W)

| Metric | Value |
|---|---|
| Voltages | Close to nominal (12 V, 5 V, 3.3 V, 5VSB); exact figures not spoken |
| Efficiency | 88.3-88.4% (needs 87%) |
| Power factor | 99.9% |
| Ripple 12 V | 37-37.6 mV |
| Ripple 5 V | 10 mV |
| Ripple 3.3 V | 11 mV |
| Ripple 5VSB | 10.4 mV |
| Cable temperature | 37-38°C |
| Hotspot (bridge rectifier) | 94-97°C |

At 730 W a value of "47" on the bridge was spoken; the auto-captions cut the number (likely a hotspot reading in the 90s).

### 110% load (770 W)

| Metric | Value |
|---|---|
| Worst 12 V | 11.92 V |
| 5 V / 3.3 V | "very good", not spoken |
| Power factor | 99.9% |
| Efficiency | Still above 80 Plus Gold, figure not spoken |
| Ripple 12 V | 40 mV |
| Ripple 5 V | 10 mV |
| Ripple 3.3 V | 11.3 mV |
| Ripple 5VSB | 12.9 mV |
| Cable temperature | 39°C |
| Hotspot | 102-104°C |

### Overload ramp

| Output | % over rating | Ripple 12 V |
|---|---|---|
| 840 W | 20% | — |
| 866 / 885 / 900 W | about 26-29% | — |
| 923 W | 32% | 44 mV |
| 965 W | about 38% | 56 mV |
| 1052 W | 50% | — |
| 1064 W | 52% | — |
| 1080 W | 54% | 70 mV |
| **Shutdown** | about 55% | — |

| After shutdown | Value |
|---|---|
| Restart | Came back on after the load was lowered, then ran above 1000 W again |
| 12 V after restart | Spoken as "1184 / 1183"; likely 11.84 / 11.83 V (auto-captions) |
| Efficiency near 1000 W | 83% |

## Teardown and build quality

- "Impeccable", modern design: LLC resonant, DC-DC, synchronous rectification on vertical SMD boards, complete EMI, relay, MOV, thermistor, Nichicon 105°C primary.
- Main criticism: ChengX secondary capacitors (cheap, high ESR, tend to lose performance over time), compensated by a large quantity and good ripple suppression.
  He would accept Capxon (tier 3, still better than ChengX), and prefer Elite or Teapo.
- Fan: if it is sleeve bearing, he recommends rifle bearing; if already rifle bearing, keep it.
- Creator thinks the unit is "over-dimensioned", like an 800 W platform certified at 700 W, given Gold efficiency at 770 W and over 50% reserve.
- He believes the GX700 is the only GX with ChengX; Jackson corrects that the GX750 also has ChengX, the Pro models do not.

## Other topics covered

- Old TecLab reviews should be ignored: units change over time; only recent tests count (unit, batch and model specific).
- Efficiency savings worked example: a 5-point gain (87% vs 82%) at R$ 5 per month is R$ 60 a year and R$ 180 over a 3-year warranty; a viewer reported R$ 3 per month less moving from a White unit to a Gold.
- ATX 3.0 transient rules again: 160% for 10 ms ("one hundredth of a second") and 200% for 100 µs; a 1000 W unit must ride 2000 W, so OPP cannot trip early; TecLab suggests an over-temperature sensor on the active PFC (primary) for its own design, while most PSUs monitor the secondary.
- New equipment: a loader for 3,800 W (78 kg) arriving; the environment chamber reaches 60°C (manufacturers test at 40-50°C); a Gamemax unit exploded inside that chamber in December 2023.
- Aris (Hardware Busters / Cybenetics) watched the live; Ronaldo calls Cybenetics the only PSU certification worth anything.
- Import tax on PSUs (and GPU category) rose in 2024, per a viewer reporting a distributor notice.
- Chat: Corsair HX1500i vs Super Flower Leadex, buy an ATX 3.x unit today and check Hardware Busters lists; Seasonic Prime is hard to beat. For an RTX 4090 with a Ryzen 7 5700X he recommends the Gamemax GX1250 Pro (good capacitors in primary and secondary).
- GPU discussion (not PSU): VRAM vs resolution; RTX 40 efficiency vs RTX 30 (about 40% more performance with 77% more efficiency in a PCAT test of 4090 vs 3090 Ti); MPS vs UPI vs OnSemi PWM controllers and PMBus.
- Two separate PCIe cables matter: he would not buy a 650-750 W unit with a single split PCIe cable for a 3080-class card.

## Creator's conclusions

- Approved ("super aprovada"): the worst result was 37 mV of 12 V ripple, well under the 60 mV cut-off, and ripple barely moved even near 1000 W.
- Over 50% power reserve and a shutdown (not a failure) at about 55% overload.
- Every Gamemax GX tested has been approved; Gamemax was "the brand that surprised the most" in 2023.
- Suggested fixes: better secondary capacitors; confirm or switch to a rifle-bearing fan.

## Relevance to the build

- 700 W Gold with 37-40 mV ripple and two separate PCIe split cables is enough for a 140-310 W GPU plus a ~90 W Ryzen 5 7600 (inference: about 450 W peak, roughly 65% load).
- Non-modular and ATX 2.x, so no native 12V-2x6; fine for 8-pin GPUs, cable management is harder (inference).
- No hot-box or 90 V test; hotspot reached 94-97°C at 25.4°C ambient, so in a 40°C room expect higher internal temperatures and faster ageing of the ChengX secondaries (inference).
- Price was not given; compare with the GX750 (R$ 489.99, video 113), which tested similarly and is full modular.
