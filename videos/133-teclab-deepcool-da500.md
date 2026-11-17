# 133 · Deepcool DA500 500 W 80 Plus Bronze (TecLab edited test)

- **Channel:** TecLab
- **Title:** Teste da fonte Deepcool DA500 - será que passa? ou explode!
- **URL:** https://www.youtube.com/watch?v=04Evd91-mhE
- **Date:** 2019-05-22
- **Duration:** 9:19
- **Format:** edited video
- **Test starts at:** 00:00:00, the video opens on the bench (found in transcript).
- **Transcript:** `sources/transcripts/20190522_teste-da-fonte-deepcool-da500-sera-que-passa-ou-ex_04Evd91-mhE/`
- **Caption note:** auto-generated Portuguese. Much of the bench data is shown on screen and only partly spoken; on-screen readings not spoken aloud are missing from the transcript. The description says the conclusion audio is low because the microphone was covered.

## Unit under test

| Item | Value |
|---|---|
| Wattage | 500 W |
| Efficiency rating | 80 Plus Bronze |
| Cybenetics | The model is Cybenetics-certified, but the tested unit differs from the certified sample (see teardown); the box does not claim Cybenetics |
| Primary capacitor | Unknown brand, 85°C |
| EMI | Two Y capacitors and one X capacitor at the input connector, plus the main filter (two coils, X and Y capacitors) |
| Rectifier bridge | No heatsink |
| Fan | Well-known brand (name unclear in the captions) |
| Build | Modern design with SMD parts; transformers glued; glue on large components against vibration |
| Cables | 18 AWG; sleeve only on the 24-pin |
| Warranty | 3 years |
| Sample origin | Not clearly stated (the auto-captions garble the sentence) |

## Test setup

- TecLab load bench, AC source (variac-controlled), thermal camera.
- Ambient about 25°C ("always about 25°C").
- Each load held more than 15 minutes (TecLab procedure at the time).
- Input 230 V, then 115 V; then 10% overload at 115 V. A synthesised version of the tests is shown; other attempts to blow the unit were made off camera.

## Results

| Condition | Efficiency | Power factor | 12 V | 12 V ripple | Hot spot |
|---|---|---|---|---|---|
| 100%, 230 V | 85.3-85.4% (Bronze at 230 V needs over 85%) | 99.1% | 11.87 / 11.81 / 11.83 V | about 45-47 mV | 83°C (side view) |
| 100%, 115 V | slightly above the 82% Bronze minimum (exact value not spoken) | 99.37% | stable | — | — |
| 110%, 115 V | 80.7% (no longer Bronze, as expected in overload) | — | stable | above 70 mV, up to about 78 mV | 103-105°C |

- Cables did not heat.
- Ronaldo notes that in the hot chamber at 40°C the unit would be in a much harsher condition.

## Teardown and build quality

- Soldering very good, no reworked joints.
- Rectifier bridge lacks a heatsink; better capacitors could be used. Nothing condemns the unit.
- The primary and secondary capacitors in this unit differ from those listed in the Cybenetics report for the model. Deepcool was not dishonest: the Cybenetics mark is not on the box.

## Other topics covered

- Cybenetics (Aris) is a more complex certification than 80 Plus and publishes a checklist of the main components, which allows comparison with the unit bought.

## Creator's conclusions

- **Approved.** Passed the tests, including 10% overload, with regular performance.
- A cost-benefit option on the market, with a 3-year warranty that buyers should hold Deepcool to.
- Possible improvements: heatsink on the rectifier bridge, better capacitors.

## Relevance to the build

- Inference: a 2019 test of a 500 W unit, too small for a 250-310 W GPU and likely revised since. The 85°C primary capacitor is a concern for a 40°C room.
- The certified sample differing from the retail unit repeats the batch-change pattern seen with the XPG Pylon (video 130).
