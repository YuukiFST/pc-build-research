# 142 · Husky 950W Platinum and Husky Sledger 850W (TecLab short)

- **Channel:** TecLab
- **Title:** TESTE DE FONTES COM UMA DAS MARCAS MAIS PEDIDAS
- **URL:** https://www.youtube.com/watch?v=UCRSfTebBmo
- **Date:** 2025-09-12
- **Duration:** 1:51
- **Format:** short
- **Test starts at:** the whole video is the test (found in transcript).
- **Transcript:** `sources/transcripts/20250912_teste-de-fontes-com-uma-das-marcas-mais-pedidas_UCRSfTebBmo/`
- **Caption note:** Portuguese captions (`pt`). "Husk" = Husky, "CNET" = Cybenetics. The description is empty.

The "most requested brand" in the title is Husky, which had never been tested by TecLab before.

## Unit under test

| Spec | Husky 950W | Husky Sledger 850W |
|---|---|---|
| Wattage | 950 W | 850 W |
| Rating | Cybenetics Platinum | not spoken |
| Price | not stated | not stated |

## Test setup

Load bench at 115 V ("the most aggressive condition") for the 850 W.
Input voltage for the 950 W not spoken.
The 950 W had been on for 15 minutes when temperature was read.

## Results

| Unit | Load | Efficiency | Rail voltages | 12 V ripple | Temperature |
|---|---|---|---|---|---|
| Husky 950W | 950 W (100%) | 89.1% | "perfect", slightly above nominal | about 20-21 mV | 82-83°C after 15 min; cables "good" |
| Husky Sledger 850W | 100%, 115 V | more than 88% | all close to 12 V, slightly above | 18 mV | not spoken |

For the 850 W the creator notes the load ("Jackson") was drawing 1 W less than the target; exact readings are on screen only.

## Teardown and build quality

Not shown; full tests were promised for later.

## Other topics covered

- The creator explains why rails should sit slightly above nominal: they tend to drop under load.

## Creator's conclusions

Both units "impressed positively": the 950 W meets its efficiency at full load with about 20 mV ripple, and the 850 W exceeds 88% at 115 V with 18 mV ripple.
Full tests to follow.

## Relevance to the build

Both are oversized for a 1080p/1440p build with a 140-310 W GPU (inference).
They show the Husky line is built well, which raises confidence in its smaller units, though note 140's 650 W was never load-tested (inference).
82-83°C at 950 W in TecLab's room would be higher in a 40°C room, but this build would load the unit far below 100% (inference).

## Pending

- Prices in R$, the 850 W rating and the on-screen rail voltages.
