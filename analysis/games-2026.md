# What 2026 releases demand

What 2026 game releases ask of the GPU, the VRAM and the CPU.
This file holds no pick of its own: it feeds the GPU picks ([gpu.md](gpu.md)), the 12GB VRAM floor and the CPU floor ([cpu.md](cpu.md)).

## Decision

- **1440p at native max settings needs a 16GB RDNA 4 card.** In the heaviest releases the RX 9070 XT gets 60-81 FPS, the RX 9070 56-75 and the RX 9070 GRE 46-65 (video 225). Build B takes the XT.
- **12GB falls short at 1440p max settings with RT** (Resident Evil Requiem, Forza Horizon 6, Black Ops 7); the GRE needs the high preset or lower textures there. In Requiem a 12GB RTX 5070 holds max settings with RT Normal at 10.5GB and about 80 FPS native, and only RT High triggers the VRAM warning (video 298). Sources disagree on Forza: a 12GB RTX 5070 shows no limit in Hardware Unboxed's short built-in run (video 294), while the GRE falls behind in videos 220, 225 and 288. **Which method to follow:** the longer play sessions, since a VRAM limit shows as the game streams more of its world and a short built-in run can end before it (inference); three notes agree on the shortfall.
- **1080p: the GRE is enough.** Gears of War: E-Day runs at 76 FPS at native 1080p ultra and 106 at medium on it (video 293), and in Forza Horizon 6 at 1080p Extreme the cards on each side of it get 95 and 132 (video 294). For the other releases it is still inference: the RX 9060 XT 16GB reaches about 60 FPS at native 1080p ultra (videos 205, 235) and the GRE is 28% above it.
- **The Ryzen 5 5600 class caps these games at about 60-80 FPS**, so it is below the CPU floor. A Ryzen 5 7600 matches a 9800X3D in the one release that tests it (Gears of War: E-Day on an RTX 5070, video 01).

The user asked that the builds follow what current GPU-bound games demand.
Notes 199 to 239 (Daniel Owen, April-September 2026) test 2026 releases on this build's GPU classes; videos 197, 198 and 202 are Hardware Unboxed Q&As on GPU and PC aging.
All FPS are on a Ryzen 7 9800X3D unless stated; most game tests read the on-screen counter, so treat single figures as about ±5 FPS (inference).
Video 196 (Hardware Unboxed, Top 5 GPUs, November 2026) is a US price guide with no game tests; its picks are in [gpu.md](gpu.md).

**Official requirements (the "high 1440p" tier is where this build sits):**

| Game (engine) | Recommended | High / 1440p 60 | Top tier | Source |
|---|---|---|---|---|
| Control Resonant | 1440p Balanced upscaling, 60 FPS medium: RTX 3060 Ti / RX 6700 XT, 8GB | RT medium 1440p Balanced: RTX 4070 Ti / RX 9070, 10GB | Path tracing 4K: RTX 5080, 12GB | videos 201, 227 |
| Gears of War: E-Day (UE5, hardware RT required) | 1080p 60 medium with upscaling: RX 9060 / RTX 5050, 6GB | 1440p 60 high: RX 9060 XT / RTX 5060, 8GB, Ryzen 5 5600 | 4K 60 ultra: RTX 5070 Ti / RX 7900 XT, 12GB, 7800X3D | video 203 |
| Fable | 1200p 60 or 1440p 30 medium: RX 9060 XT / RTX 5060, 8GB, Ryzen 5 5600 | 1440p 60 high: RX 9070 / RTX 5070, 12GB | 4K 60 ultra: RTX 5080, 16GB | video 206 |
| Halo: Campaign Evolved (UE5) | 1440p 60 medium: RX 7600 XT / RTX 3070, 8GB | 4K 60 high: RX 9070 / RTX 3080 Ti, 12GB, 32GB RAM | 4K 60 ultra: RTX 4080 | video 226 |
| Subnautica 2 (UE5) | 1440p 60 medium: RX 6700 XT / RTX 3070 | 1440p 60 high: RX 6900 XT / RTX 4070, 12GB, 32GB RAM | 4K 60 high: RTX 5070 Ti, 16GB | video 237 |
| The Blood of Dawnwalker (UE5; August chart assumes Balanced upscaling) | — | 1440p 60 high: RX 7600 XT / RTX 4060, 8GB, Ryzen 7 5700X (April: RTX 4070 Ti / RX 7800 XT, native) | 4K 60 ultra: RX 9070 / RTX 4070 Ti, 12GB, 7800X3D | videos 209, 238 |
| AC Black Flag Resynced (Anvil, all tiers upscaled) | 1080p 60 medium Balanced, hardware RT: RX 6600 XT / RTX 3060 12GB | 1440p 60 high Quality: RX 6800 XT / RTX 3080, Ryzen 5 5600X | 4K 60 ultra, extended RT: RX 7900 XTX / RTX 4090 | video 239 |
| Phantom Blade Zero (UE5) | 1440p 60 with upscaling: RX 6700 XT / RTX 3060 Ti, 8GB, Ryzen 5 5600X | RT 1080p 60: RTX 5060 | Path tracing 4K 60: RTX 5080 | video 210 |
| Silent Hill Townfall (UE5) | 4K 30 high, Balanced: RX 7800 XT / RTX 3080, 32GB RAM | — | — | video 215 |
| Beast of Reincarnation (UE5) | 1080p 60 medium, Performance upscaling: RX 6700 XT / RTX 3060 12GB | — | — | video 214 |

- Most targets now assume upscaling (videos 201, 203, 209, 210, 214, 239); Gears probably means dynamic resolution (video 203). Daniel Owen calls the CPU and RAM columns overstated in several (videos 203, 226, 237, 238).
- The RX 9060 XT 16GB meets every recommended tier. The RX 9070 (and so the 9070 XT) is named for the 12GB tier of Fable at 1440p high and of Halo and Dawnwalker at 4K (videos 206, 209, 226). The 9070 GRE has the 12GB but about 17% less speed than the 9070 (video 225), so it sits at the edge of Fable's tier (inference).
- Measured against a spec: the 9070 XT gets 89 FPS native at 1440p high in AC Black Flag, well above the RTX 3080 tier (videos 221, 239); the RTX 3060 beats Beast of Reincarnation's 1080p spec without Performance upscaling (video 213). The specs look conservative where tested.

**Measured at 1440p, native rendering (user's rule: no upscaling or frame generation):**

| Game, preset | RX 9060 XT 16GB | RX 9070 GRE | RX 9070 | RX 9070 XT | Source |
|---|---|---|---|---|---|
| Resident Evil Requiem, max + RT | 39 | 50 | 65 | 71 | videos 220, 225 |
| Resident Evil Requiem, Normal, RT off | 81 | 107 | 129 | 138 | videos 220, 225 |
| Forza Horizon 6, Extreme + RT | 39 | 48 | 60 | 69 (60 at launch) | videos 220, 225, 235 |
| Forza Horizon 6, Extreme, RT off | 80 (71 at launch) | 93 | 119 | 127 | videos 220, 225, 235 |
| Pragmata, Quality preset (max, RT on) | 74 | 100 | 120 | 130 | videos 220, 225 |
| Pragmata, Balanced preset, RT off | 86 | 114 | 138 | 148 | videos 220, 225 |
| Crimson Desert, ultra | 50 | 65 | 75 | 81 | videos 220, 225 |
| Battlefield 6, Overkill | 61 | 84 | 100 | 106 | videos 220, 225 |
| Battlefield 6, Medium | 106 | 140 | 166 | 175 | videos 220, 225 |
| Black Ops 7, Balanced preset | 163 | 198 | 233 | 243 | videos 220, 225 |
| Marvel Rivals, Ultra | 53 | 68 | 80 | 85 | videos 220, 225 |
| Clair Obscur, Epic | 36 | 46 | 56 | 60 | videos 220, 225 |
| Clair Obscur, Medium | 61 | 77 | 96 | 101 | videos 220, 225 |
| Subnautica 2, Medium | — | 93 | 107 | 114 | video 225 |
| Subnautica 2, high / Epic | — (RTX 5060 Ti 16GB: 40s-50 / about 30) | — | — | upper 80s-90s / mid-40s in live play, 63 in a fixed run | videos 224, 233 |
| Control Resonant, ultra, RT off | mid-40s (low preset over 60) | — | — | 84 | videos 199, 205 |
| Gears of War: E-Day beta, ultra / high / medium | — | — | — | 60 / 83 / 93 | video 211 |
| Gears of War: E-Day release, ultra | — | — | over 60 | 69 | video 293 |
| Halo: Campaign Evolved, ultra / high | upper 30s / 50-60 | — | — | 58 / 74 | videos 217, 218 |
| AC Black Flag Resynced, ultra high + RT extended / ultra high + RT standard / high + RT standard | — | — | — | 64 / 72 / 89 | video 221 |
| Mortal Shell 2, high | about 60 | — | — | — | video 208 |
| 007 First Light, ultra / low | about 50 / about 70 | — | — | — | video 230 |

**Measured at 1080p, native:** only the 9060 XT class is tested. RX 9060 XT 16GB: Control Resonant ultra mostly over 60 (video 205); Forza Horizon 6 max + RT 56, Extreme 93 (video 235). RTX 5060 Ti 16GB: Subnautica 2 high in the 70s, Epic about 40 (video 233).

- Averages at 1440p over 29 tests: the GRE is +28% over the 9060 XT 16GB (video 220), the RX 9070 +20% over the GRE and the 9070 XT +28% (video 225), matching TechPowerUp's +18.8% / +28.9% (sheet 03).
- **Reading:** at native 1440p max settings in the heaviest 2026 games (Resident Evil Requiem and Forza Horizon 6 with RT, Crimson Desert, Clair Obscur) the 9060 XT 16GB gets 36-50 FPS, the GRE 46-65, the RX 9070 56-75 and the 9070 XT 60-81; lighter games run far higher. The RX 9070 and the 9070 XT both hold about 60 at max settings; the GRE needs the high preset. Native high gains 24-38% over ultra on the XT (Gears 60 to 83, Halo 58 to 74, AC Black Flag 72 to 89 at the same RT setting; videos 211, 217, 221) at little visual cost, and is Daniel Owen's sweet spot (videos 211, 217, 233).
- At 1080p the GRE is about 28% above the 9060 XT (video 220, measured at 1440p), so 1080p native ultra at 60+ is likely on the GRE (inference).
- Specs that assume upscaling understate native needs: native 1440p 60 needs roughly a tier above the listed card (inference).

**12GB on the GRE: now a limit at 1440p max + RT.** This revises "12GB hits no VRAM limit at 1440p" (sheet 03, TechPowerUp's 25-game suite, which has none of these games).
- Resident Evil Requiem max + RT native: GRE 50, RX 9070 65, XT 71 (video 225); the RTX 5070 (12GB) 49 vs the 9070's 65, with 13GB allocated on the 9070 (video 232).
- Forza Horizon 6 Extreme + RT, native: GRE 48, RX 9070 60, XT 69; with RT off 93, 119 and 127 (video 225). The GRE shows frame-time spikes and its lead over the 9060 XT falls to 13-23% from the usual 26-39% (video 220). VRAM stays above 12GB even with FSR 4 Balanced, where the 9070 leads the GRE by 38% (102 vs 74), and the strain shows with RT off too (videos 219, 220, 225). The 12GB RTX 4070 and 5070 also spike there (videos 219, 223).
- Black Ops 7 max + ray reconstruction, upscaled: RX 9070 84 vs RTX 5070 46, almost 14GB allocated on the 9070 (video 232).
- Fix: DLSS Balanced or textures one notch lower cleared every case in video 229, and DLSS Balanced cleared Resident Evil Requiem in video 219. Under the native rule that leaves the texture or RT setting (inference). Crimson Desert, Clair Obscur and Battlefield 6 show no limit on the GRE (video 225).
- 8GB fails in 3 of 5 2026 games at 1440p, measured with DLSS Balanced (Resident Evil Requiem 47 vs 75, Forza Horizon 6 38 vs 70, Pragmata broken lighting), agreeing with video 57 (video 231).

**Radeon-specific risks in 2026 releases:**
- No FSR 4 in Beast of Reincarnation (FSR 3 only, video 213), 007 First Light (old FSR, video 230) and Subnautica 2 (no FSR, video 233). Under the native rule this only removes a fallback.
- Heavy RT and path tracing: Control Resonant RT high, RTX 5070 Ti +55% native (48 vs 31 FPS) and +39% with Balanced upscaling (video 199); Cyberpunk path tracing +46% (video 224); path tracing locked to Nvidia in Resident Evil Requiem, Pragmata and Control's top tier (videos 199, 224, 232).
  With RT off or medium the 9070 XT ties or beats the 5070 Ti: 1440p overall 5070 Ti +1% (video 224), Gears +3-12% to the XT (video 211), Halo a tie with upscaling and the 5070 Ti 5% ahead at native ultra (video 217), AC Black Flag XT ahead (video 221).
  **Disagreement:** Forza Horizon 6 at launch has the two tied native at 1440p (60 vs 60) and the 5070 Ti +4% at 4K without RT (79 vs 82) (video 235), while video 224 a month later has the XT ahead (69 vs 68 native); a patch or driver change is the likely cause (inference).
  The RTX 5070 Ti costs 48% more in Brazil (sheet 15); every creator here still calls the 9070 XT the better value (videos 198, 222, 224, 234).

**CPU: the Ryzen 5 5600 class caps 2026 releases at about 60-80 FPS.**

| Game | Ryzen 5 5600X limit | Source |
|---|---|---|
| Gears of War: E-Day beta | about 60 FPS, CPU near 100% (60-70 in video 211) | videos 211, 212 |
| Control Resonant | 60-70 FPS, GPU use 60-78% | video 204 |
| Halo: Campaign Evolved | 60s to 80 FPS on an RTX 4070 Super | video 218 |
| Mortal Shell 2 | about 80 FPS in NPC-heavy scenes | video 208 |
| 007 First Light | 75-80 FPS at low settings | video 230 |
| WARDOGS | 70s while flying; mostly over 60, with dips, in a crowded base | video 200 |
| Beast of Reincarnation | into the 40s while loading assets | video 213 |
| Corsair Cove | 60-70 with DLSS, fine for a city builder | video 216 |
| Subnautica 2 | not the limit with an RTX 3060 at 1080p | video 233 |

- A Ryzen 5 5600 with a GRE: at native 1440p ultra the GRE is the limit first; the CPU cap bites at 1080p or the high preset, where the GRE passes 60-80 FPS (inference).
- Even a 9800X3D caps Gears at about 100-120 FPS, a CPU limit measured with upscaling on (video 212). The one faster mid-range CPU tested in a 2026 release is the Ryzen 5 7600 in Gears of War: E-Day: on an RTX 5070 it gets 96 FPS against 97 for the 9800X3D and 79 for the 5600 (video 01). No note tests a 7600 in the other games.
- Launch state is not hardware: Star Wars Zero Company stutters on an RTX 5080 and 5090 too (video 207). Every major release still runs on an RTX 3060 with a Ryzen 5 5600X; the extra money buys resolution, frame rate and path tracing (video 236).

**Value against these demands (US prices from the videos, Brazil from sheet 15):**
- Daniel Owen's US verdicts: the GRE should cost US$500 or less, against US$550; at US$430 he prefers the 9060 XT 16GB, and the RX 9070 at US$580-600 is "strictly better value" (videos 220, 225); he would take the RTX 5070 over the GRE in the US (video 228). His July guide names the RX 9070 the best 1440p value and skips the 9070 XT at US$690 (video 222); in May he rated the 9070, 9070 XT and 5070 all defensible (video 234).
- Brazil (2026-11-23, own calculation): GRE R$ 4,799.99 vs 9060 XT 16GB R$ 3,999.99 is +20% money for +28% FPS; RX 9070 R$ 5,799.99 is +20.8% for +20%, a tie per frame with 16GB; 9070 XT R$ 6,299.99 is +31.3% for +28%, about 2.5% worse per frame; RTX 5070 R$ 6,099.99 (sheet 13) is +27% for +5% (videos 220, 225, 228).
- How long the build lasts: a part falls out once it drops below the PS6 cross-generation level; Hardware Unboxed sees no 9070 XT at US$500 by the end of 2027 and next-generation GPUs 12-18 months away, so buying now is reasonable (videos 198, 202).

**Disagreements between notes:** Marvel Rivals at native ultra reads 101 FPS on the RX 9070 in video 232 and 80 in video 225, and 89 on the RTX 5070 in video 232 against 71 in videos 219 and 228; Subnautica 2 Epic on the XT reads mid-40s in live play (video 233) and 63 in a fixed run (video 224); Forza Horizon 6 moved between launch and a month later (videos 220, 224, 235). Patches, scenes and drivers differ, so single figures carry about ±5 FPS at best (inference).
**Native 1080p, the first direct figures (9800X3D):**

| Game, preset | RX 9060 XT 16GB | RX 9070 GRE | RX 9070 | RX 9070 XT | Source |
|---|---|---|---|---|---|
| Gears of War: E-Day, ultra | 58 | 76 | 88 | 98 | video 293 |
| Gears of War: E-Day, medium | 84 | 106 | 126 | 134 | video 293 |
| Forza Horizon 6, Extreme + RT | 57 | — | — | 91 | video 294 |
| Forza Horizon 6, Extreme | 95 | — | 132 | 136 | video 294 |
| Forza Horizon 6, High + RT | 105 | — | 141 | 147 | video 294 |

- Gears shows no VRAM limit at 1080p or 1440p, even on 8GB cards (video 293).
- Forza at native 1440p Extreme reads 77 / 112 / 117 FPS (RX 9060 XT 16GB, RX 9070, XT) in video 294 against 80 / 119 / 127 in video 225; the scenes differ.
- Resident Evil Requiem on an RX 9070 at native 1440p: about 90 FPS at max with RT Normal and over 60 with RT High (video 298), in line with video 225.
