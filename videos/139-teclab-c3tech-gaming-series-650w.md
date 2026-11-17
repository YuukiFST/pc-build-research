# 139 · C3Tech Gaming Series 650W (TecLab short)

- **Channel:** TecLab
- **Title:** Se falar que é ruim vai passar vergonha
- **URL:** https://www.youtube.com/watch?v=VmB8_PD02W8
- **Date:** 2025-11-25
- **Duration:** 2:58
- **Format:** short
- **Test starts at:** the whole video is the test (found in transcript).
- **Transcript:** `sources/transcripts/20251125_se-falar-que-e-ruim-vai-passar-vergonha_VmB8_PD02W8/`
- **Caption note:** auto-generated Portuguese. The brand comes out as "C3te Gaming Series" and the fan brand as "C3C"; reading it as C3Tech is inference from the captions. The description is empty.

## Unit under test

| Spec | Value |
|---|---|
| Brand / line | C3Tech Gaming Series, new logo (captions: "C3te") |
| Line wattages | 650 W, 750 W and 1200 W |
| Unit tested | 650 W |
| 80 Plus | Bronze ("isso aqui é modelo bronze") |
| Topology | DC-DC ("fonte DCDC") |
| Capacitors | TK in the primary and TK in the secondary |
| Other | Relay for de-energizing |
| Modularity | Full modular |
| Fan | C3Tech-branded (captions: "C3C") |
| Warranty | 5 years |
| Price | Not stated; the creator hopes it has "a good price" |

## Test setup

Load bench at 115 V input.
Ambient temperature not stated.

## Results

| Load | Power | Input | Efficiency | Power factor | 12 V ripple | Temperature |
|---|---|---|---|---|---|---|
| 100% | 650 W | 115 V | 84.4% | 0.992 ("99.2") | 22 mV | 75.6°C |
| 110% overload | 715 W | 115 V | 83.5% (captions also say 83.4) | "held" (value not spoken clearly) | "held" (not spoken) | not spoken |

At 715 W the creator says the rail voltages stayed practically the same, all close to 12 V.
The rail voltages at both loads are on screen only and missing here.
The captions for the 715 W step are garbled: "83,5%, 83,4 de potência se manteve" may be efficiency 83.5% plus power factor or a second efficiency reading.

## Teardown and build quality

- DC-DC design, TK capacitors on both sides, relay for de-energizing.
- Full modular, which the creator calls well above what this tier needs.
- The creator notes they could have used group regulation for a simpler, cheaper unit, and did not.

## Other topics covered

- The creator criticizes the "white label" talk: traditional brands now make bad products, and once poorly regarded brands now make very good ones.
- Many brands have approached TecLab; he says it is good to see Brazilian brands improving like this.

## Creator's conclusions

"Doing exemplary work": the 650 W Bronze stays above Bronze efficiency even at 110% overload, with low ripple, a DC-DC platform, full modular cables and a 5-year warranty.
No formal seal is named in the short.

## Relevance to the build

A 650 W Bronze unit that passes 715 W at 115 V with 22 mV ripple covers a GPU up to about 310 W plus a ~90 W CPU (inference).
The 75.6°C reading came at 100% load in TecLab's room; in a 40°C room the unit would run hotter, and no 50°C test is shown (inference).
Check the Brazilian price before treating it as a pick: none was given.

## Pending

- Price in R$.
- On-screen rail voltages and the 715 W ripple and power factor values.
