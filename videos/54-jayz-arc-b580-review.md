# 54 · JayzTwoCents: Intel Arc B580 review vs RTX 4060, RX 7600 and Arc A770/A750

- **Channel:** JayzTwoCents
- **Title:** FINALLY! A consumer-friendly GPU for the masses! Intel Arc B580
- **URL:** https://www.youtube.com/watch?v=dWQSZGzPud0
- **Date:** 2024-12-12
- **Transcript:** `sources/transcripts/20241212_finally-a-consumer-friendly-gpu-for-the-masses-int_dWQSZGzPud0/` (caption track `en`, not `en-orig`; fetched with `--lang en`)

## Context and caption notes

- Launch-day review of the Intel Limited Edition B580 at MSRP; partner-card reviews were due the next day.
- Sponsor segment (Jawa) at the start; no data in it.
- The `en` track reads like auto-captions: "battl Mage" for Battlemage, "460" for RTX 4060, "370" for RTX 3070, "XC2" for Xe2.
  Model names are fixed from context; numbers with an unclear owner are flagged per row.
- Small sample: five games plus two 3DMark tests. Jay says the suite is the last one under his old methodology.
- All cards retested on current drivers except the **RTX 3070 FE**, whose numbers are "a couple drivers old".
- No upscaling anywhere (no XeSS, FSR or DLSS).
- The video has **no temperature, noise or VRAM data**, and no 1% lows.
  It shows only one power test.

## Specs and prices (US$, December 2024)

| Item | Arc B580 | Arc B570 | Arc A770 | Arc A750 | Other |
|---|---|---|---|---|---|
| Xe cores | 20 | 18 (not yet released) | 32 | 28 | |
| Total board power (TDP) | 190 W | 150 W | 220 W | 220 W | RTX 4060 115 W |
| Base clock | 2670 MHz (captions print "a 206 2670") | | | | |
| Clock seen in testing | 2850 MHz, flat line, out of the box, never hit max TDP | | Alchemist cards around 2400-2500 MHz | Same | |
| Price | 249 MSRP (Intel Limited Edition) | | Over 400 for most of its life; ASRock Phantom now 279 (30 more than the B580) | | RTX 4060 about 50 more than the B580: one at about 290, mostly 300 and up. RTX 3070 used 250-300. |
| Weight | 780 g | | Captions print "1,84 G" (illegible; Jay says the B580 is "like 30% lighter") | | |
| Availability | 13 December 2024; the Limited Edition is sold only around launch | | | | |

Intel's own claim, quoted by Jay from his announcement video: up to 10% faster than the RTX 4060 at US$50 less.
Intel's target price bracket for Arc: US$200-250.

## Synthetic benchmarks (3DMark, no scores read out)

| Test | Order stated |
|---|---|
| Ray tracing test (name not stated) | RTX 3070 first "not by a lot"; B580 next, far ahead of the RTX 4060; A770 and A750 beat the 4060; RX 7600 last |
| Time Spy Extreme (raster) | B580 first "by a fair margin"; RX 7600 next to last; RTX 4060 last, just under the 7600 |

## Game benchmarks (average FPS)

| Game | Res | Arc B580 | RTX 4060 | RX 7600 | RTX 3070 | A770 / A750 |
|---|---|---|---|---|---|---|
| Borderlands 3 | 1080p | 111 | See note 1 | 116 | 120 | See note 1 |
| Borderlands 3 | 1440p | 81 | See note 1 | not stated | not stated | See note 1 |
| Cyberpunk 2077, RT off | 1080p | 96 | 81 (see note 2) | Between 3070/B580 and 4060 | First, B580 "right on its heels" | Last two |
| Cyberpunk 2077, RT off | 1440p | 63 | not stated | not stated | not stated | not stated |
| Cyberpunk 2077, RT Ultra | 1080p | Second, no FPS stated | not stated | not stated | First, "barely" 46 | Behind the B580 |
| Shadow of the Tomb Raider, no RT | 1080p | 153 | 152 | not stated | not stated | Last two |
| Shadow of the Tomb Raider, no RT | 1440p | 107 | 97 | not stated | not stated | not stated |
| Shadow of the Tomb Raider, RT shadows High | 1080p | 1 FPS above the 4060, second place | not stated | not stated | not stated | Last two |
| Shadow of the Tomb Raider, RT shadows High | 1440p | 76 | 66 | not stated | not stated | not stated |
| Forza Horizon 5 | 1080p | 108 | 110 (second place) | not stated | not stated | Last two |
| Forza Horizon 5 | 1440p | 91, see note 3 | 91, see note 3 | not stated | not stated | Last two |

1. Borderlands 3: the B580 beats "the A770 and the 4060 and the 750 by a fair margin, 93, 95 and 97" at 1080p and "81 versus 71, 67 and 68" at 1440p.
   The captions do not say which card owns which of those numbers.
2. Cyberpunk RT off: the captions read "7600 right behind that, 4060 Dual 81"; 81 is most likely the RTX 4060 (an ASUS Dual model), but the sentence is ambiguous.
3. Forza Horizon 5 1440p: the captions read "they are exactly the same FPS on 1080p use me 1440 at 91"; the 91 most likely belongs to both cards, tied, but the text is garbled.

Summary claims: the B580 beat the RTX 4060 "in just about every test" except Forza Horizon 5 1080p (2 FPS behind, run variance) and Borderlands 3 behind the RX 7600.
The B580 beat the A770 in every game despite 12 fewer Xe cores.
The RX 7600 only does well in Borderlands 3, a title that has always favoured AMD.

## Architecture slide (Intel data)

| Item | Value |
|---|---|
| Fortnite frame, 1440p, A750 vs B580 | Over 7,000 API calls to draw one frame; Xe2 executes them faster |

## Power draw (Cyberpunk 2077, 1440p, RT on; PCIe cable plus slot, measured with a "PMD 2")

| Card | Power | Notes |
|---|---|---|
| RTX 4060 | About 110-125 W, bouncing off the limit | 115 W TDP; overshoots to about 125 W, drops to about 110 W. Only card pulling slot power; the slot overshoots its 75 W ceiling. Unexplained dips in the trace. |
| Arc B580 | About 135 W steady; "under 140 W" | Second most efficient on the chart, despite the 190 W rating |
| RX 7600 | Just over 160 W | All power from the PCIe cables |
| Arc A770 and A750 | Over 180 W | The two most power-hungry cards were also the two slowest |

## Creator's conclusions

- Intel "under-promised and over-delivered": the B580 beats its own US$400+ A770 with 20 Xe cores against 32.
- At US$249 it is US$50 cheaper than most RTX 4060s and was faster in nearly every test, including RT.
  Jay recommends the B580 over the 4060, "even if you're playing games that use RT".
- The RX 7600 is "completely irrelevant" here except in Borderlands 3.
- Do not buy the A770 at US$279: it costs US$30 more for less performance.
- The card is small (PCB barely longer than the slot), has almost no RGB, and Jay guesses that skipping such features kept the price down (his guess, not data).
- Buy the Limited Edition early if you want it at MSRP, since Intel only sells it during launch; partner cards tend to cost more.
- Value hinges on the cards staying available at MSRP; Jay hopes for a bigger Arc card to compete with Nvidia's 70 class.

## Relevance to the build

- Best-value 1080p/1440p entry option as of December 2024: faster than the RTX 4060 at 1440p in SotTR (+10 FPS raster, +10 FPS RT shadows) for US$50 less, and about tied at 1080p.
- Sample is small (five games) and the video does not test CPU overhead.
  Arc's known dependence on a fast CPU and ReBAR is general knowledge, not shown here; check a dedicated CPU-scaling video before pairing it with a budget CPU.
- **Power and heat:** about 135 W in Cyberpunk 1440p RT against 160 W+ for the RX 7600 and 110-125 W for the RTX 4060. Low draw helps in a 40°C room (inference), but the video gives no GPU temperatures, so the thermal margin cannot be judged from it.
- VRAM is not discussed in the video (the B580's 12 GB is general knowledge).
- Prices are US MSRP at launch (December 2024); check current Brazilian prices and partner-card premiums before deciding.
- Newer cards (RTX 5060, RX 9060 XT; videos 01 and 29) postdate this review; this note is the 2024 baseline for the entry class.
