# 140 · Husky 650W Bronze (InforGamer review)

- **Channel:** InforGamer
- **Title:** FONTE HUSKY 650W da Kabum é BOA Teste + Review Completo
- **URL:** https://www.youtube.com/watch?v=pDmhjLsKzyo
- **Date:** 2025-04-26
- **Duration:** 5:03
- **Format:** edited video (unboxing and teardown, no load test)
- **Test starts at:** no electrical test in the video; the teardown runs through most of it (found in transcript).
- **Transcript:** `sources/transcripts/20250426_fonte-husky-650w-da-kabum-e-boa-teste-review-compl_pDmhjLsKzyo/`
- **Caption note:** Portuguese captions (`pt`). Brand names come out mangled ("Husk" = Husky, "Mcer"/"Moncer" = Mancer, "rifle berryan" = rifle bearing).

Despite "Teste" in the title, there are no measurements: the creator says a real test needs TecLab-class load equipment.

## Unit under test

| Spec | Value |
|---|---|
| Brand / model | Husky 650W (KaBuM's own brand) |
| Wattage | 650 W |
| 80 Plus | Bronze |
| Cybenetics | Certified (level not spoken) |
| PFC | Active PFC (no voltage selector switch) |
| Topology | DC-DC |
| Primary capacitor | TK, 420 V, 105°C |
| Bridge rectifier | One GBU bridge on the main heatsink with thermal paste (space for a second, left empty) |
| Input filter | Fuse, X capacitors, inductor, Y capacitors; no filtering capacitor at the AC input |
| PFC coil | Not shielded |
| Thermistor | Present |
| Fan | Model not identified; creator wants to check whether it is rifle bearing |
| 24-pin cable | Not sleeved/flat in the usual style; the creator found it stiff and awkward |
| Bundle | Power cord ("good quality"), cable ties, case screws |
| Warranty seal | Not broken by opening, per the creator |
| Price | Not stated |

## Test setup

No load test was run.

## Results

None: no electrical measurements were taken.

## Teardown and build quality

- Input stage: fuse, X capacitors, inductor, a second X capacitor, Y capacitors; no filtering capacitor at the input.
- One GBU bridge rectifier on the main heatsink with thermal paste; room for a second one.
- Active PFC coil not shielded, sitting against the bulk capacitor.
- Bulk capacitor TK 420 V 105°C, which the creator rates above the MSI MAG's.
- DC-DC on the secondary, praised for stability.
- Silver detail visible through a cut PSU shroud.
- Fan: if it is not rifle bearing it may get noisy over time in the fan-down position.

## Other topics covered

- Brand ownership as the creator understands it: Husky is KaBuM's brand, Super Frame is Terabyte's, and he guesses Mancer is Pichau's.
- A PSU with a voltage selector switch can never have active PFC and is never a good unit, in his view.
- Active PFC matters for stability, temperature and efficiency; he disputes people who say it only provides auto-voltage.
- He explains that a real test (full load, 12 V / 5 V / 3.3 V droop, overload and protection checks) needs TecLab's equipment, which he says costs more than R$120,000; a home-made resistor bank is possible.
- He criticizes old silver units rebadged in black cases and sold as "gamer".
- The description lists other PSUs he recommends: Duex Pulse Pro 800W (Cybenetics Gold, TecLab), Rise Mode Elektra 650W (white and black, the black listed with "selo TecLab"), MSI MAG A650BN 650W Bronze, Gamemax GS600 600W White and Gamemax GX700 700W Gold.

## Creator's conclusions

From the presentation and teardown, a "good" PSU ("bem bacana"): active PFC, DC-DC, a 105°C TK bulk capacitor and Cybenetics certification.
He did not measure ripple or voltage regulation and says so.

## Relevance to the build

Teardown-only evidence: the parts list is sound for a 650 W Bronze, but there are no ripple, regulation, 50°C or overload numbers (inference).
For load data on Husky units, see notes 141 and 142 (TecLab shorts on the 850 W and 950 W models), which do not cover this 650 W.

## Pending

- Price in R$.
- Cybenetics level and fan model were not spoken.
