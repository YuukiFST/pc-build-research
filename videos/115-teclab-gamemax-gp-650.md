# 115 · Gamemax GP 650 650 W (TecLab live test)

- **Channel:** TecLab (Ronaldo, with Jackson on the bench)
- **Title:** Teste da fonte Gamemax GP 650, a mais pedido de 2023
- **URL:** https://www.youtube.com/watch?v=hiYpoBzKc0E
- **Date:** 2023-02-08
- **Duration:** 2:04:46
- **Format:** live stream (first TecLab live of 2023)
- **Test starts at:** about 00:23:34 ("Vamos agora pros testes de fontes"); load applied at about 00:45:33 (651 W on the bench); 10-minute readings at about 00:55; overload runs 01:05-01:19; teardown from about 01:21:55. Found in transcript (approximate).
- **Transcript:** `sources/transcripts/20230208_teste-da-fonte-gamemax-gp-650-a-mais-pedido-de-202_hiYpoBzKc0E/`
- **Caption note:** auto-generated Portuguese captions. Brand names and some numbers come out mangled ("Teap"/"Teapo", "Sheng X"). Much of the bench data was shown on screen and only partly spoken; readings not spoken aloud are missing from this note.

## Unit under test

| Item | Value |
|---|---|
| Model | Gamemax GP 650 (GP series, not GM) |
| Wattage | 650 W |
| 12 V rail (label) | 540 W / 45 A (read from the label at the end, answering a viewer) |
| Efficiency rating | 80 Plus Bronze: the creator applies the Bronze 82% at 100% load, 115 V threshold but does not say "Bronze" aloud; the word comes from video 117, where the GP 650 is introduced as "80 plus bronze 650 w" |
| Cybenetics | Gamemax told TecLab it had sent the model to Cybenetics and certified it (no level given) |
| ATX 3.x / 12VHPWR | Not mentioned for this unit |
| Modularity | Native (non-modular) cables |
| Topology | Group regulation, not DC-DC; active PFC (power factor 0.999) |
| Primary capacitor | Teapo, 105°C ("tier 2", a good capacitor per the creator) |
| Secondary capacitors | Shengxin ("Sheng X", low-cost) electrolytics, one large 3300 (µF, unit not spoken), plus some solid (polymer) capacitors |
| Fan | Gamemax-branded, sealed; almost certainly sleeve bearing (not opened to confirm) |
| Protections seen | Varistor (MOV), full EMI filter (X and Y capacitors), relay, fan thermal sensor. No protection list read from the box. |
| Cables | One PCIe cable with split connectors (no second independent PCIe cable); PCIe and CPU 18 AWG; peripheral (SATA/Molex) 20 AWG |
| Power cord | Brazilian-standard cord included, plus cable ties |
| Warranty | 3 years (a viewer first suggested 1 year at KaBuM; corrected to 3 years in chat, then stated by the creator) |
| Price | Not given (the creator said he did not know the price) |
| Sample origin | Bought retail at KaBuM by Alexandre "Scândar" Souza (YouTuber), with invoice; sealed box with tamper seal; serial number with "BR" shown on camera |
| Batch note | Gamemax told TecLab two different batches (possibly 2022 and 2023, different boxes) may be on sale in Brazil. TecLab says the result applies only to this unit and batch. |

## Test setup

- Load tester (electronic load), oscilloscope for ripple, power analyzer for efficiency and power factor, thermal camera for the hottest component.
- Input: 115 V (TecLab's standard, harsher than 230 V because current is higher).
- Ambient: temperature-controlled chamber held at 24-26°C (25 ± 1°C); 24-24.8°C during this test.
- Procedure: 100% load held about 10 minutes to stabilize (TecLab found 10 vs 15 minutes makes no difference), then 110% load (the overload Cybenetics treats as mandatory), then a beyond-spec overload run to see whether the unit shuts down or fails.
- Not done in this short test: load regulation across 10-100% (needs about 8 hours), inrush current, hold-up time, crossload 1/2, transient response. TecLab calls its 100% result "stability", not "regulation".
- TecLab cutoffs: 12 V ripple 60 mV (ATX allows 120 mV); minor rails 35 mV (ATX allows 50 mV); 12 V voltage condemned below 11.7 V. Ripple under 30 mV is what they like.

## Results

### 100% load (650 W, 115 V, ambient 24.8°C)

| Measurement | Value |
|---|---|
| Output power | 650-651 W |
| Efficiency | 82.2% (82.1-82.2%; Bronze needs 82%, "passed just barely") |
| Power factor | 0.999 (99.9%) |
| 12 V voltage | Close to 12 V (exact value not spoken) |
| 5 V / 3.3 V voltages | Close to 5 V / 3.3 V (not spoken) |
| 12 V ripple | 39-41 mV early, 45.6 mV at the 10-minute reading (under the 60 mV cutoff) |
| 5 V ripple | 13.x mV (decimal not spoken) |
| 3.3 V ripple | 11.2 mV |
| 5 VSB ripple | About 35 mV (at TecLab's cutoff; worst rail) |
| Hottest component | 103-104°C, stable |

### 110% overload (715 W)

| Measurement | Value |
|---|---|
| Output power | 715 W |
| Efficiency | 81.4% |
| Power factor | 0.999 (unchanged) |
| Voltages | All still close to nominal |
| 12 V ripple | Below 60 mV (exact value not spoken) |
| 5 V ripple | Below 35 mV |
| 3.3 V ripple | 24-25 mV |
| 5 VSB ripple | 45 mV (over TecLab's 35 mV, under ATX 50 mV) |
| Hottest component | 112-113°C |
| Input voltage reading | 115.9 V |

### Beyond-spec overload (power reserve)

| Step | Load | Overload vs 650 W | Result |
|---|---|---|---|
| 1 | 790-792 W | about 21-22% | Efficiency 79.2%, voltages still good, then the unit shut down (protection tripped, no damage) |
| 2 | Restarted at 796 W | about 22% | Turned back on at the same load without problems |
| 3 | 780 W | about 20% | Ripple under 120 mV, voltages good, efficiency about 79% (captions read "79 797"), hottest component 121°C |
| 4 | 813 W | about 25% | Ripple 74 mV, voltages still holding |
| 5 | 825 W | about 27% | Ripple "went out of control" (value not spoken) |
| 6 | about 830 W | about 28% | Temperature 153, 159, 163°C, then shutdown with a noise and a burning smell: the unit died |

- The creator suspects the protection that tripped at about 790 W may have been damaged by that first trip, so it did not save the unit at 830 W. Not verified.
- TecLab does not fail a PSU for dying above 110%; it prefers a unit that shuts down before losing control.

## Teardown and build quality

- Primary: Teapo 105°C bulk capacitor, rated tier 2 by the creator (checked against a tier list on screen).
- Secondary: Shengxin electrolytics (low cost, "not a brand we find good"), one large 3300 capacitor, plus solid capacitors that the creator thinks help the ripple.
- Large heatsinks, including on the bridge rectifier.
- Full EMI filter (two X capacitors, Y capacitors), MOV, relay, fan thermal sensor.
- Group-regulated, traditional design (not DC-DC); 3.3 V and 5 V coils not shielded, with some glue against coil whine.
- Insulation sheet on the back of the PCB; solder joints well done.
- Fan: Gamemax-branded sealed fan, very likely sleeve bearing; the creator warns sleeve fans mounted horizontally lose lubrication over time and are usually the first part to fail. Suggested upgrade: rifle bearing.
- Suggested improvements: better secondary capacitors, rifle-bearing fan, two independent PCIe cables instead of one split cable, 16 AWG for CPU and GPU cables.

## Other topics covered

- Intro (00:00-00:23): mined GPUs with repainted memory chips, TecLab's 2021 Fox counterfeit-GPU case sent to the Brazilian Federal Police, NVIDIA partner-guide requirements, Galaxy PSUs and coolers in development with TecLab.
- 80 Plus criticism: tests at 23 ± 5°C (18-28°C), no cable length control, components can be swapped after certification; Cybenetics documents components and is the recommended reference.
- Arrhenius rule: every 10°C cooler roughly doubles electrolytic capacitor life.
- Why TecLab tests at 25°C, not 35°C: no comparable reference from other labs.
- Hold-up time should be at least 16.6-17 ms, but TecLab does not fail a unit on it.
- 12VHPWR melting (01:28 onward): TecLab argues poor contact (bad insertion, case door bending the cable) raises resistance (R = ρL/A) and heat; claims it said so before Gamers Nexus; says no melted adapter case in Brazil it knows of; tested 1500 W through one adapter.
- Split PCIe cables: always worse than two individual cables; fine for an RTX 3070 (one 8-pin), not ideal for an RTX 3080 (two).
- Viewer budget question (up to R$ 350): the creator said he is out of touch with prices; mentioned this GP 650, the MSI MAG (similar cost-benefit behavior), XPG Pylon and Super Flower as options.
- An "Igo" PSU from AliExpress tested long ago did not pass, as far as the creator remembers.
- Super Flower units with the new connector, brought by Terabyte, are queued for testing; an NZXT unit and two Cooler Master units also wait.

## Creator's conclusions

- Verdict: this unit **passed** the instrument tests at 100% and 110% load ("cumpriu o que promete"), with a "positive, not negative" view.
- Efficiency passed just barely (82.2%), ripple decent, voltage stability good, temperature regular.
- Worst point: 5 VSB ripple, 35 mV at 100% and 45 mV at 110%.
- It shut down at about 790 W (sign of some supervision), then burned at about 830 W; not held against it.
- Build is cost-benefit: good primary capacitor, cheap secondary capacitors, likely sleeve fan, thin cables, one split PCIe cable.
- Passing is "an obligation, not quality": this is not a recommendation to buy. Worth it depending on price; if a unit with a rifle fan, better secondary capacitors and better cables costs only R$ 150-200 more, it depends on the buyer's budget.
- The result covers only this unit and batch.

## Relevance to the build

- Inference: 82% at full load and 104°C on the hottest part at 25°C ambient leave little margin for a 40°C room; at the 300-400 W this build draws, the load is about 50-60%, which helps.
- Inference: one split PCIe cable is fine for a single 8-pin GPU (RTX 4060 Ti / RX 7600 class) but not ideal for a 2x8-pin 250-310 W card.
- Inference: cheap secondary capacitors and a sleeve fan suggest shorter life in hot weather; a unit with Japanese or tier-2 secondary capacitors and an FDB or rifle fan is the safer pick for this build.
