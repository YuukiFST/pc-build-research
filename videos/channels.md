# Trusted channels

Channels whose videos the user has sent. A video from one of them can be searched for and recorded without asking (user's decision, 2026-11-27); a channel outside this table is named to the user first.
PC Builder is excluded: recommendations without benchmarks (AGENTS.md, Evidence rules).

Search inside a channel, then read a candidate's date and description before transcribing:

```bash
uvx yt-dlp --flat-playlist --no-warnings --playlist-end 15 --print "%(id)s | %(title)s | %(duration_string)s" "https://www.youtube.com/@<handle>/search?query=<words>"
uvx yt-dlp --skip-download --no-warnings --print "%(channel)s | %(upload_date)s | %(title)s" --print "%(description)s" "https://www.youtube.com/watch?v=<id>"
```

| Channel | Handle | Covers |
|---|---|---|
| Hardware Unboxed | `@Hardwareunboxed` | CPU, GPU, memory and motherboard benchmarks |
| Monitors Unboxed | `@monitorsunboxed` | Monitor reviews |
| Gamers Nexus | `@GamersNexus` | CPU, GPU, cooler, case and PSU tests |
| Daniel Owen | `@danielowentech` | Game performance on mid-range GPUs |
| Ancient Gameplays | `@AncientGameplays` | Radeon and Ryzen benchmarks, memory tuning |
| Hardware Accent | `@HardwareAccent` | Frame pacing, VRR, limiters |
| optimum | `@optimumtech` | Latency, esports hardware |
| Battle(non)sense | `@BattleNonSense` | Input latency: Reflex, Anti-Lag, VRR, FPS limiters |
| Hardware Canucks | `@HardwareCanucks` | Coolers, cases, boards |
| JayzTwoCents | `@Jayztwocents` | CPU and GPU launches |
| ScatterVolt | `@ScatterVolt` | Tier lists with benchmarks |
| Vex | `@vextakes` | GPU and CPU value |
| Linus Tech Tips | `@LinusTechTips` | Launch reviews |
| eTeknix | `@eTeknix` | Hardware reviews |
| TecLab | `@TecLabbyRbuass` | Power supply bench tests, in Portuguese |
| Lock Gamer Hardware | `@LockGamer_` | Brazilian CPU and memory tests, in Portuguese |
| InforGamer | `@infor-gamer` | Brazilian hardware tests, in Portuguese |
| Wendell Temas Diversos | `@temasdiversos695` | Brazilian hardware tests, in Portuguese |
| XPG & ADATA Brasil, Rise Mode Brasil, 1STPLAYER Brasil | `@XPG_ADATABrasil`, `@RiseModeBrasil`, not resolved | Vendor channels: only for TecLab tests they host |
