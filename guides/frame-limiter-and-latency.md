# Frame limiter, VRR and input latency: how to set up a PC

A practical guide drawn from the video notes.
The evidence, the disagreements and the method comparison live in [`analysis/display-and-settings.md`](../analysis/display-and-settings.md); this page turns them into steps.
Most tests are from 2017-2023 on Nvidia drivers of that time, and none tests a 165 Hz screen in particular.

## Quick answer

| Your setup | Do this |
|---|---|
| Any VRR monitor (G-Sync, G-Sync Compatible, FreeSync) | VRR on, V-Sync on, one FPS limiter at least 4 FPS under the maximum refresh |
| Game has Reflex (Nvidia) | Reflex On; with G-Sync and V-Sync on it already keeps FPS under the refresh, so the limiter becomes optional |
| Game has Anti-Lag 2 (Radeon) | Turn it on, and keep the FPS limiter, since AMD's mode is not shown to hold FPS inside the FreeSync range |
| Competitive game where the PC far exceeds the refresh rate | Either uncapped with V-Sync off and Reflex on (lowest latency, some tearing), or the VRR setup above (smoother, a little more latency) |
| Any competitive game | Frame generation off |

## Where to set the cap

Cap at least 4 FPS under the maximum refresh ([video 327](../videos/327-bns-g-sync-and-reflex-setup.md), [video 328](../videos/328-bns-gsync-monitor-setup-guide.md)).
Other sources use a smaller gap: at least 2 frames ([video 329](../videos/329-bns-fps-limiter-lag-gsync-vsync.md)), 1-2 FPS ([video 332](../videos/332-optimum-input-lag-fps-settings.md)).
No video measures the gap itself, so the larger one is the safe choice (inference).
On high-refresh screens Battle(non)sense leaves more room: 232 FPS on his 240 Hz screen ([video 327](../videos/327-bns-g-sync-and-reflex-setup.md)).

| Monitor | Cap |
|---|---|
| 120 Hz | 116 ([video 255](../videos/255-ha-120-fps-on-144hz-vrr.md)) |
| 144 Hz | 140 ([videos 327](../videos/327-bns-g-sync-and-reflex-setup.md), [328](../videos/328-bns-gsync-monitor-setup-guide.md)) |
| 165 Hz | 160-161 (the 4 FPS rule applied; not tested) |
| 240 Hz | 232-236 ([videos 327](../videos/327-bns-g-sync-and-reflex-setup.md), [328](../videos/328-bns-gsync-monitor-setup-guide.md)) |

Keep the frame rate well above the bottom of the VRR range too: near the floor, LFC can double the refresh ([videos 244](../videos/244-ha-gsync-freesync-lfc-problems.md), [251](../videos/251-ha-vrr-flicker-lfc.md)).
Without VRR, cap at an integer fraction of the refresh instead: 120, 60, 40 or 30 on 120 Hz; 72 or 36 on 144 Hz ([video 249](../videos/249-ha-framepacer-one-click.md)).

## Which limiter

Use one limiter only: stacking them gives clean numbers and "crazy latency" ([video 254](../videos/254-ha-why-apps-show-different-1-lows.md)).

| Limiter | Latency | Frame pacing | Use it for |
|---|---|---|---|
| The game's own | Lowest: 35.4 ms in Overwatch and 36.11 ms in CS:GO at 142 FPS on 144 Hz ([video 329](../videos/329-bns-fps-limiter-lag-gsync-vsync.md)); 17.12 ms click to photon in CS2 ([video 246](../videos/246-ha-limiter-latency-click-to-photon.md)) | Least even: ±10 Hz swings at a 120 cap ([video 253](../videos/253-ha-afterburner-vs-frameview-1-lows.md)) | Competitive games |
| Nvidia driver Max Frame Rate | Matches RTSS ([video 334](../videos/334-bns-nvidia-limiter-vs-rtss-in-engine.md)) | Very even | Games without their own limiter |
| RTSS (Async) | Between in-game and the old driver limiters ([video 329](../videos/329-bns-fps-limiter-lag-gsync-vsync.md)); 25 ms against 20 ms for VRR alone on a Radeon ([video 256](../videos/256-ha-frame-limiter-latency-rtss-specialk-chill.md)) | Most even 120 FPS in single-player ([video 260](../videos/260-ha-perfect-120-fps-windows-linux.md)) | Single-player games |
| RTSS Front Edge Sync | About +3-4 ms over Async ([videos 246](../videos/246-ha-limiter-latency-click-to-photon.md), [258](../videos/258-ha-120-fps-with-120-1-lows.md)) | Steadiest refresh ([video 258](../videos/258-ha-120-fps-with-120-1-lows.md)) | Single-player, slow games |
| Radeon Chill (both values equal) | Matches the in-game limiter's click to photon ([video 246](../videos/246-ha-limiter-latency-click-to-photon.md)) | Like RTSS Async ([video 247](../videos/247-ha-fps-limiters-same-fps-smoothness.md)) | Radeon, any game; driver-level, so safe with anti-cheat |
| AMD FRTC | 44 ms against 20 ms in-game at 100 FPS ([video 248](../videos/248-ha-framepacer-vs-rtss-vs-amd.md)) | Within 1 Hz | Only as a fallback for broken VRR |
| Nvidia Inspector | Nearly 20 ms more, about V-Sync ([video 329](../videos/329-bns-fps-limiter-lag-gsync-vsync.md)) | — | Avoid |

## Nvidia step by step

1. Control Panel: G-Sync on; Preferred refresh rate "Highest available" ([video 327](../videos/327-bns-g-sync-and-reflex-setup.md)).
2. In the game: exclusive fullscreen, highest refresh, V-Sync on. Below the maximum refresh V-Sync only removes tearing and adds no delay ([video 328](../videos/328-bns-gsync-monitor-setup-guide.md)).
3. Limiter: the game's own if it has one, else the driver's Max Frame Rate or RTSS, at the cap from the table above.
4. Reflex On where the game has it. It halves latency when the GPU is at full load (Fortnite with ray tracing on an RTX 3080: 103.7 to 52.7 ms, [video 320](../videos/320-gn-nvidia-reflex-benchmarks-2020.md)) and changes nothing when the CPU is the limit (Valorant at 600+ FPS, [video 321](../videos/321-hub-nvidia-reflex-tested-2020.md)).
5. No Reflex in the game and the GPU at full load: Low Latency Mode Ultra. In a CPU-bound competitive game leave it off, since Ultra raises latency outside the G-Sync range ([video 327](../videos/327-bns-g-sync-and-reflex-setup.md)).

## Radeon step by step

1. FreeSync on in the monitor menu and in Adrenalin; HAGS on in Windows ([video 261](../videos/261-ag-hags-on-vs-off.md)).
2. One limiter a few FPS under the maximum refresh: the game's own for competitive games, Radeon Chill with both values equal, or RTSS for single-player ([videos 246](../videos/246-ha-limiter-latency-click-to-photon.md), [247](../videos/247-ha-fps-limiters-same-fps-smoothness.md), [256](../videos/256-ha-frame-limiter-latency-rtss-specialk-chill.md)).
3. Anti-Lag 2 where the game integrates it. Its latency on RX 9000 is barely measured: Marvel Rivals 15.7 to 14.9 ms, within error ([video 330](../videos/330-gn-fsr-redstone-frame-gen-latency.md)).
   The older driver-level Anti-Lag+ was disabled by AMD after Counter-Strike 2 bans ([video 325](../videos/325-bns-anti-lag-plus-we-need-to-talk.md)).
4. GPU at full load in a competitive game with no Anti-Lag 2: cap a few FPS under what the GPU sustains. On an RX 7600 that cut latency by a third in Apex and by half in Overwatch 2 ([video 325](../videos/325-bns-anti-lag-plus-we-need-to-talk.md)).

## Competitive games

- **GPU at full load (GPU usage near 100%):** cap under what the GPU sustains, or use Reflex / Anti-Lag 2. A full render queue is what makes latency jump ([videos 325](../videos/325-bns-anti-lag-plus-we-need-to-talk.md), [332](../videos/332-optimum-input-lag-fps-settings.md)).
- **CPU is the limit (GPU usage well under 90%):** leave it uncapped; a cap only costs FPS, and latency modes change nothing ([videos 320](../videos/320-gn-nvidia-reflex-benchmarks-2020.md), [321](../videos/321-hub-nvidia-reflex-tested-2020.md)).
- More FPS lowers latency and its spread even above the refresh rate, and a higher refresh lowers both at the same FPS: 144 FPS at 144 Hz beat 360 FPS at 60 Hz ([video 333](../videos/333-bns-fps-refresh-rate-latency-consistency.md)).
- Upscaling barely helps latency when the CPU is the limit: DLSS and FSR differ by 1-3 ms, and either can be slower than native ([video 324](../videos/324-hub-dlss-vs-fsr-input-latency.md)).
- Frame generation adds latency: about 4-6 ms with FSR Redstone ([video 330](../videos/330-gn-fsr-redstone-frame-gen-latency.md)); never in competitive games ([video 49](../videos/49-optimum-rtx-5080-review.md)).

## Checking that it works

- Watch the monitor's own refresh readout: a flat frame-time graph can hide VRR swings ([video 245](../videos/245-ha-vrr-ruins-performance-tests.md)).
- In RTSS set the calculation point to frame presentation, or its own cap looks perfect ([video 258](../videos/258-ha-120-fps-with-120-1-lows.md)).
- Compare 1% lows only inside one tool; tools disagree by up to almost double ([video 254](../videos/254-ha-why-apps-show-different-1-lows.md)).
