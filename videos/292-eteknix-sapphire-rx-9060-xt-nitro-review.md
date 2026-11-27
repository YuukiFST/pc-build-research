# 292 · eTeknix: Sapphire RX 9060 XT Nitro+ review

- **Channel:** eTeknix
- **Title:** Sapphire RX 9060 XT Nitro+ Review [Benchmarks | Overclocking | Power | Thermals]
- **URL:** https://www.youtube.com/watch?v=Sf89Snv-Vbc
- **Date:** 2025-08-19 (17 min)
- **Transcript:** `sources/transcripts/20250819_sapphire-rx-9060-xt-nitro-review-benchmarks-overcl_Sf89Snv-Vbc/`
- **Captions:** track `en` (the header does not say manual or auto; "1960 XT" and "minus 100 molts" point to auto-generated text, inference).
- **Sponsor:** Thermal Grizzly WireView Pro (skipped).
- Related: video 291 (same reviewer, XFX Swift 9060 XT, the comparison card here), video 290 (GN, Sapphire Pulse 9060 XT), video 75 (the Sapphire Nitro+ RX 9070 XT), video 191 (GN on the Nitro+ 9070 XT's 12V-2x6 connector; this 9060 XT uses an 8-pin).

## Card

| Item | Value |
|---|---|
| Model | Sapphire RX 9060 XT Nitro+, 16GB |
| Size | 300 x 131 x 55 mm, 2.7 slots; 1,130 g; a support bracket that screws into the expansion slots is included |
| Fans | three, the middle one counter-rotating; removable with one screw each (quick connect) |
| Heatsink | two sections, four heat pipes into the cold plate; the cold plate also touches the memory; a separate VRM plate |
| Power connector | one 8-pin, recessed |
| Outputs | two HDMI, one DisplayPort 2.1a; up to 7680 x 4320 |
| PCB | 172 mm; 7-phase GPU VRM (Navi 44), 1+1 memory; MPS MP87993 DrMOS, 50 A each; two MPS MP2868A controllers |
| Memory | eight 2 GB GDDR6 ICs (vendor captioned "SKH"), four per side; back plate thermal pads |
| GPU TIM | Honeywell PTM7950 |
| Game clock | 2780 MHz (+10% over the 2530 MHz reference) |
| Boost clock | 3320 MHz (+6% over the 3130 MHz reference) |

- All tests ran before the teardown.

## Manual tuning

- Power limit +10%, core +100 MHz, memory +100 MHz, undervolt -100 mV.

## Thermals and power (F1 24, 4K max settings, one-hour run, enclosed case)

Ambient temperature is not stated.

| Metric | Stock | Overclock + undervolt |
|---|---|---|
| GPU temperature | about 53°C peak | 50°C (2-3°C lower) |
| Memory temperature | 82°C | 80°C |
| Fan speed | 1,500 RPM average, peaks near 1,740 RPM | peaks about 1,615 RPM |
| Board power | peak a little over 180 W | about 200 W |
| GPU clock | about 2960 MHz, at times a little over 3000 MHz | just under 3250 MHz |

- The lower temperatures when overclocked come from the fans working harder.

## Against the XFX Swift (1440p; FPS on screen only)

| Game | Stock Nitro+ vs stock XFX | Nitro+ overclock vs its own stock |
|---|---|---|
| A Plague Tale | +6% | +3% (9% over the stock XFX) |
| Black Myth: Wukong | +3% (margin of error) | +6% |
| Cyberpunk 2077 | just under +2% | a little under +8% (the XFX gained nothing) |

| Peak temperatures vs the XFX Swift | Spoken result |
|---|---|
| GPU | 1°C lower at stock; another 2°C lower when overclocked |
| Memory | 12°C hotter at stock and overclocked |

- The reviewer says the Nitro+ was ahead "by a small margin of 1 FPS in most cases" at stock.
- **Disagreement inside one reviewer:** the XFX review (video 291) gives the Nitro+ a 4°C cooler GPU and a 10°C hotter memory; this review gives 1°C and 12°C. The XFX review compares a GPU average, this one peaks.

## Prices

- No price is spoken; the reviewer says the value depends on the premium over an MSRP card.

## Creator's conclusions

- "The best 9060 XT on the market" on what he has tested, pending the Asus TUF and Gigabyte Gaming OC.
- The cooler lets it sustain higher boost clocks, so it gains more from tuning than the XFX.
- The one weak point is memory temperature in the low 80s, "not high at all" but behind the competition.

## Relevance to the build

- **Answers in part the open item "RX 9070 and RX 9060 XT partner cards: temperatures under load"**: the Nitro+ 9060 XT runs the coolest GPU (53°C peak) but 82°C memory in a one-hour 4K load at about 180 W in a closed case. Ambient is not stated; at the 21-22°C lab norm the memory would reach roughly 100°C in a 40°C room (inference).
- With video 291, the two eTeknix cards split the choice: the XFX Swift keeps memory about 10-12°C cooler, the Nitro+ keeps the GPU 1-4°C cooler and is 2-6% faster at stock. For the 40°C room memory is the tighter limit, so the Swift pattern is the safer one (inference). Bears on `gpu.md`, Models table.
- Power about 180 W stock, about 200 W tuned, the same as the XFX (video 291) and close to GN's 169-178 W (video 290).
- No Brazilian price is recorded for this model.
