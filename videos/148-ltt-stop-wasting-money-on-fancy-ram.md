# 148 · Linus Tech Tips: stop wasting money on fancy RAM (2026 memory crisis)

- **Channel:** Linus Tech Tips
- **Title:** Stop WASTING Money on Fancy RAM
- **URL:** https://www.youtube.com/watch?v=05HRLuU--jI
- **Date:** 2026-02-26 (9 min)
- **Transcript:** `sources/transcripts/20260226_stop-wasting-money-on-fancy-ram_05HRLuU--jI/`
- **Captions:** the default run reported `no-captions`; the `--lang en` rerun fetched an `en` track that reads like a machine translation ("JDEX"/"JDK" for JEDEC, "3dB cache" for 3D V-Cache, "GDAU" for a compile test).

## Test setup

- Four CPUs: Core i9-14900K (Raptor Lake), Core Ultra 9 285K, Ryzen 7 9800X3D, Ryzen 9 9950X.
- Eight DDR5 speeds, from 4800 MT/s (JEDEC) up to an 8400 MT/s CL40 kit; the same kit was moved between platforms.
- Games at 1080p plus higher resolutions and ray tracing; productivity tests including Blender and a code-compile test.
- **No FPS or percentage is spoken.** Every result is on screen only; this note records the spoken conclusions.

## Results as spoken

| Platform | Games | Productivity |
|---|---|---|
| Core i9-14900K | "Loves fast DDR5" on the 1080p geomean; the 8400 CL40 kit helps most in Ashes of the Singularity, Cyberpunk and Red Dead Redemption 2; does not suffer much unless paired with the slowest kit | Compile test gains "decently"; a "significant number" of tests benefit |
| Core Ultra 9 285K | Could not run the fastest kit; anything faster than JEDEC is fine; 1% lows differ by "at most a handful of FPS" per game | Similar to games |
| Ryzen 7 9800X3D | Results nearly aligned; DDR5-4800 last, **DDR5-6000 CL30 "remains the best choice"**; with RT or higher resolution the gap shrinks further; Cyberpunk and Ashes show the largest 1080p gap, much smaller than on Intel | JEDEC kit slowest |
| Ryzen 9 9950X | Stumbled "a bit" with the slowest JEDEC kit; with any EXPO kit "you probably won't notice a difference" | Occasional measurable gains from low-latency memory synced with Infinity Fabric |

- Choosing 16GB vs 24GB modules can matter as much or more than speed on the 9800X3D.
- AMD's statement that its X3D CPUs perform well even with the slowest memory "seems fairly accurate".

## Prices spoken (US, February 2026)

| Item | Price |
|---|---|
| Faster kit premium before the crisis | US$20-30 |
| Faster kit premium in February 2026 | US$200-300 |
| Gaming PC the premium is compared against | US$1,500-2,000 |

## Creator's conclusions

- At typical resolutions and settings there was "almost no difference" between JEDEC-speed kits and overclocked gaming RAM.
- High-speed memory is a smart buy only at a slight price difference, mainly on older Intel platforms; at 2026 prices LTT "simply can't recommend it", especially to X3D buyers.
- Professionals who earn money from compile-type workloads should still consider fast, low-latency kits.

## Relevance to the build

- Supports buying the cheaper DDR5-5200 kit while the memory crisis lasts (sheet 02: R$ 1,310 less than 6000 CL30).
- Its strongest evidence is for X3D CPUs and the Ryzen 9 9950X; it does not test a non-X3D Ryzen 5 like the 7600, which video 145 shows is more memory-sensitive.
- No numbers are spoken, so it weighs less than videos 145-147.
