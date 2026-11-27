# 291 · eTeknix: XFX RX 9060 XT Swift OC White review

- **Channel:** eTeknix
- **Title:** XFX RX 9060 XT SWFT Review [Benchmarks | Overclocking | Power | Thermals]
- **URL:** https://www.youtube.com/watch?v=p0zQE5cMaMU
- **Date:** 2025-08-02 (15 min)
- **Transcript:** `sources/transcripts/20250802_xfx-rx-9060-xt-swft-review-benchmarks-overclocking_p0zQE5cMaMU/`
- **Captions:** track `en` (the header does not say manual or auto; "1960 XT" for 9060 XT and a cut fan speed point to auto-generated text, inference).
- **Sponsor:** CyberPower PC "Ultra 5090" system (Ryzen 7 9800X3D, MSI X870 Carbon, RTX 5090); this is the sponsor's PC, not the test bench.
- Related: video 292 (same reviewer, Sapphire Nitro+ 9060 XT, the comparison card here), video 290 (GN, Sapphire Pulse 9060 XT), video 75 (the XFX Swift RX 9070 XT, coolest memory in that roundup), video 62 (Asus Prime 9060 XT).

## Card

| Item | Value |
|---|---|
| Model | XFX RX 9060 XT Swift OC White, 16GB |
| Size | about 290 x 135 x 55 mm, 2.7 slots; 1,165 g; no anti-sag bracket |
| Fans | three, all spinning the same direction; not removable |
| Power connector | one 8-pin, recessed |
| Outputs | two DisplayPort 2.1a, one HDMI |
| PCB | 165 mm; 7-phase GPU VRM, 1+1 memory; MPS MP87993 DrMOS, 50 A each; two MPS MP2868A controllers |
| Memory | eight Samsung GDDR6 ICs, four per side; back plate thermal pads for the rear ICs |
| GPU TIM | Honeywell PTM7950 |
| Game clock | 2780 MHz (+10% over the 2530 MHz reference) |
| Boost clock | 3320 MHz (+6% over the 3130 MHz reference); same as the Sapphire Nitro+ |

## Manual tuning

- Power limit +10% (the maximum), core +70 MHz, memory +100 MHz, undervolt -70 mV.
- The reviewer notes RDNA 4 memory overclocking gives little real-world gain.

## Thermals and power (F1, 4K max settings, one-hour run)

The game is "F1" (the Nitro+ review names it F1 24). Ambient temperature and case are not stated.

| Metric | Stock | Overclock + undervolt |
|---|---|---|
| GPU temperature | about 58°C average | "around the same"; one of GPU or memory fell, the other rose, by a small amount |
| Memory temperature | 70°C peak | about 2°C higher than stock |
| Fan speed | captions cut the number ("just over ,00 RPM"); the conclusion says "rarely exceeding 1100 RPM" | a small bump; still "barely audible" |
| Board power | about 180 W | about 20 W more (about 200 W) |
| GPU clock | peak just over 2900 MHz | about 3250 MHz |
| Memory clock | 2500 MHz | 100 MHz faster |

- Reviewer: "one of the quietest cards that we've ever tested".

## Against the Sapphire Nitro+ (1440p, same reviewer; FPS on screen only)

| Game | Spoken result |
|---|---|
| A Plague Tale | XFX just under 6% behind the Nitro+ at stock; the overclock adds about 1 FPS (margin of error) |
| Black Myth: Wukong | Nitro+ 1 FPS ahead in average; XFX ahead in 1% lows; overclocked, XFX takes a lead "by no significant margin" |
| Cyberpunk 2077 | Nitro+ 1 FPS ahead in average and 1% lows; the XFX overclock changes only the 1% lows |

| Temperature comparison | Spoken result |
|---|---|
| GPU core | Nitro+ 4°C cooler; overclocked, the two are nearly identical |
| Memory | XFX "significantly cooler" at stock and overclocked: 10°C cooler overall |

- The reviewer reads the matched clocks and the 6% gap as the Nitro+ sustaining its boost for longer; a more aggressive fan curve might have recovered some of it.

## Prices

- No price is spoken; the card is said to cost "a little more" than the base MSRP.

## Creator's conclusions

- Best for an all-white or monochrome build; clean design, solid build.
- Cooling is the strong point: low GPU and very low memory temperatures while "whisper quiet".
- A whisker behind the Nitro+ in some games, within margin of error; little overclocking headroom.

## Relevance to the build

- **Answers in part the open item "RX 9070 and RX 9060 XT partner cards: temperatures under load"**: the XFX Swift 9060 XT keeps memory at a 70°C peak and the GPU at a 58°C average in a one-hour 4K load at about 180 W, at about 1,100 RPM. The ambient is not stated, so the 40°C-room margin cannot be computed exactly; on the 21-22°C lab norm (`AGENTS.md`) the memory would reach roughly 88-89°C in a 40°C room (inference).
- Against the Sapphire Pulse in video 290 (85°C memory at 21°C), the Swift's memory runs about 15°C cooler, though the workloads differ (inference from two labs). Bears on `gpu.md`, Models table ("RX 9060 XT 16GB, RX 9070: Any at the listed price").
- The same XFX Swift pattern as the RX 9070 XT Swift in video 75 (coolest memory, slightly lower sustained clocks); the 9060 XT Swift is about 2-6% slower than the Nitro+ here.
- No Brazilian price is recorded for this model; whether it sells in Brazil is not checked.
