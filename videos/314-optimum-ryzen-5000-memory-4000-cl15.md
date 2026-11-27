# 314 · optimum: which memory kit for Ryzen 5000, DDR4-4000 CL15 tested

- **Channel:** optimum
- **Title:** Which Memory Kit for AMD Ryzen 5000? 4000MHz C15 Tested
- **URL:** https://www.youtube.com/watch?v=LPTbx4fk3rw
- **Date:** 2020-11-08 (5 min)
- **Transcript:** `sources/transcripts/20201108_which-memory-kit-for-amd-ryzen-5000-4000mhz-c15-te_LPTbx4fk3rw/`
- **Captions:** `en`, fetched with `--lang en`; the charts are on screen only, and the auto-captions cut several memory speeds

## Test setup

- Ryzen 5000 on an MSI X570 Creation board.
  The CPU model used for the memory test is not spoken; the creator mentions the 5900X only as a CPU he had reviewed.
- Three DDR4 kits: 2133 MHz ("extremely slow"), the creator's usual 32GB review kit, and a G.Skill 4000 MHz CL15 kit.
  The review kit's speed is cut by the auto-captions in two places ("200 megahertz", "the megahertz cl-14 kit"); the conclusion and the Infinity Fabric example (1,600 MHz FCLK) point to 3200 MHz CL14.
- The 4000 MHz kit needs the Infinity Fabric clock (FCLK) raised to 2,000 MHz, which Ryzen 5000 allows; by default FCLK follows the memory speed, and kits above 3600 MHz need it overclocked.
- Games, resolution and GPU are not spoken.

## Numbers spoken

| Test | Result |
|---|---|
| Cinebench R20, 2133 vs 4000 MHz | about 15 points apart, "barely a difference" |
| V-Ray, 2133 to 3200 MHz | a little under +4% |
| V-Ray, 3200 to 4000 MHz | +0.5% |
| Games, 2133 to 3200 MHz | "noticeable" improvement, no figure spoken |
| Games, 3200 CL14 to 4000 CL15 | at most +1% in frame rate |
| tRFC lowered from 700 to 260 on the 4000 kit | more gain than the frequency step, still "barely one percent" |
| tRAS 36 to 34 and tRC 90 to 50 | "potentially another one percent", depending on the game |
| G.Skill 4000 MHz CL15 kit | US$220 (November 2020) |
| 3600 MHz CL16 kit | less than half of that, "99% of the way there" |
| 2133 MHz kit against a 3600 MHz kit | about US$40 apart |

## Creator's conclusions

- Ryzen 5000 is no more sensitive to memory speed than earlier Ryzen generations.
- "Stick to a decent value 3200 to 3600 megahertz kit with decent timings."
- FCLK at 2,000 MHz is useful for benchmarking and gives no meaningful gain in games or mainstream applications.
- Manual timing work helps slower kits most and risks instability: "it's just not worth your games crashing for that extra 1 fps".

## Relevance to the build

- **Build A's DDR4-3200 kit is in the range the creator recommends.**
  Going from 3200 to 4000 MHz is worth at most 1% in games on Ryzen 5000, in line with the 2% that video 168 measures from 3200 to 3800 on a 5800X3D.
- **Not a test of build A's parts:** the video is from 2020, before any AM4 X3D chip, and its 3200 kit is CL14 where build A uses CL16.
  That the result carries to the Ryzen 5 5500X3D is inference, supported by video 168.
- It leaves open 16GB against 32GB of DDR4 on an AM4 X3D (see `analysis/open-items.md`).
- Related notes: video 168 (DDR4 speed on a 5800X3D), video 270 (the 5500X3D's weak 1% lows put down to DDR4 bandwidth).
