# 252 · Hardware Accent: the weirdest reasons a game stutters

- **Channel:** Hardware Accent
- **Title:** The Weirdest Reasons Your Game is Stuttering
- **URL:** https://www.youtube.com/watch?v=1saQyoQAo08
- **Date:** 2026-06-14 (14 min)
- **Transcript:** `sources/transcripts/20260614_the-weirdest-reasons-your-game-is-stuttering_1saQyoQAo08/`
- **Captions:** `en` per the transcript header. "Jay Two Cents" is JayzTwoCents, "Hardware Info 64" is HWiNFO64, "0 1% low" is 0.1% low.
- **Sponsor:** none spoken.
- A checklist built from forum posts, other creators' videos and his own PCs; no benchmark, and most fixes are anecdotes from one user each.
- Related: videos 245 and 255 (same channel, VRR and capping), 250 (CPU-bound stutter); VRR notes 243, 244 and 251.

## Stutter causes and fixes

| Cause | Fix or check | Source |
|---|---|---|
| Background apps (OBS, browser, even a paused YouTube guide) | close them | his experience |
| GPU in a lower slot | top PCIe slot; check the link runs at x16, not x8 (monitoring app on screen) | his experience |
| RAM in the wrong slots | 2 sticks in slots 2 and 4 of 4 | his experience |
| Overheating / throttling | watch GPU hotspot and memory temperature, not only GPU temperature: 60°C GPU can be 100°C hotspot; also CPU, VRM, RAM, NVMe, motherboard | his experience |
| Cheap PSU made an NVMe slow: stutters and crashes, worst in DirectStorage games | replace the PSU (the same PSU worked in another PC) | Ancient Gameplays |
| NVMe in a slot that shares lanes | some boards cut the GPU to half its PCIe lanes | JayzTwoCents |
| Wi-Fi | disable Wi-Fi in the BIOS | JayzTwoCents |
| Dirty power, bad extension lead, magnetic interference | hard to diagnose at home | Reddit (one post 12 years old) |
| VRR (G-Sync/FreeSync) | some users stutter with VRR on, especially with two VRR monitors connected; one monitor was fine | forum threads |
| Front-panel USB | disconnecting the case front panel from the motherboard fixed one user | forum |
| Wireless mouse plus USB stick connected together | stutters, even in mouse and keyboard input, on two of his PCs | his experience |
| Gamepad connected | huge dips to almost 0 FPS (Elden Ring forum video) | forum |
| High-polling-rate mouse, some keyboards | flicking the mouse causes stutter | forum |
| Too many USB devices, fast ports | use USB 2.0 instead of 3.1 for mouse and keyboard, even on boards with about 20 ports | his own surprise finding |
| Slow drive in data-streaming games | faster drive | general |
| Too many items in the MSI Afterburner/RTSS overlay (per-core data, power, temperatures) | fewer overlay items; the overlay can cause the stutter you watch | community |
| HWiNFO64 sensors polling while gaming | use it to diagnose, not while gaming: hurts 1% and 0.1% lows | his experience |
| V-Sync on a 300 Hz monitor locked FPS to 150 | no fix given | Discord user |
| Windows update broke recording performance with AMD drivers | AMD Cleanup Utility or DDU, reinstall | his experience |
| Bluetooth missing on Windows and Linux (not a stutter) | power drain: unplug everything, hold power for about 30 seconds | his experience |

## Creator's conclusions

- Fixing stutter is "like fixing a slow car": the causes are unlimited and some are bizarre.
- Start with the basics (background apps, slots, temperatures), then suspect peripherals, USB, PSU and power.

## Relevance to the build

- In a 40°C room, monitor GPU hotspot and memory temperature, not only the edge temperature.
- Motherboard: check the manual for M.2 slots that share lanes with the GPU slot before filling them (B650 boards differ; general knowledge).
- Creators' overlays and sensor polling may lower their 1% lows slightly; keep HWiNFO closed and the overlay short when comparing your own numbers to the other notes.
- VRR stutter is a known failure mode on some setups (also video 245): if FreeSync stutters, test with only one monitor connected.
