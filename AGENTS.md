# AGENTS.md

Knowledge base for picking the best-value gaming PC, fed by hardware reviewers' videos.
The user sends YouTube links (sometimes a pasted transcript), and each video becomes evidence recorded here.

**Any question about a build or a part starts at `analysis/README.md`**: it maps the layers (sources, notes, one analysis file per part, prices, builds) and says how a build is derived.
`guides/` holds step-by-step pages for the user derived from the analysis (e.g. `guides/frame-limiter-and-latency.md` from `analysis/display-and-settings.md`); a note that changes a rule behind a guide updates the guide in the same commit.

## User profile

- Plays at 1080p, 1440p at most.
- Lives in a city where ambient temperature often reaches 40°C. Lab tests run at about 21-22°C, so weigh CPU, VRM and GPU temperatures with that margin.
- Lives in Brazil. Video prices are in US$ (US market) and must be checked against the Brazilian market.
- Judges GPUs on native rendering (decided 2026-11-27). GPU picks and comparisons in the analysis use native FPS only, never DLSS/FSR/XeSS upscaling or frame generation.
  Notes still record every upscaled number the creator presents, labelled as upscaled.
- Rejects the Ryzen 5 5600 class for a new build (decided 2026-11-27): from experience it is too weak for current CPU-bound games. The CPU floor and its evidence are in `analysis/cpu.md`.
- Takes no part with a problem on record (decided 2026-11-27): a part with failure reports, a failed or marginal test, or a reviewer's warning enters no build and no list of alternatives, whatever it saves.
  It goes on the part file's rejected list, citing the note that reports the problem.
- Takes 32GB of RAM as the floor in every build (decided 2026-11-27): 16GB is not enough for 2026 games, even as a stopgap.
- Sizes the cooler above the CPU's need (decided 2026-11-27): the builds recommend the cooler, so CPU temperature decides picks, and a hot CPU never gets a weak cooler; between two coolers, take the stronger.
  GPU temperature is recorded but is less critical, and does not decide a pick on its own.
- Accepts a build a little over its budget column (decided 2026-11-27): passing the column beats a part that breaks the two rules above, or an empty cell when something close exists.
  The margin is `over_budget_pct` in `data/builds.json`.
- Every file in this repo is written in English. Reply to the user in Portuguese.

## Workflow for each video

0. **Check for duplicates** before anything else, with the 11-character video ID (the `v=` value):
   `grep -rl -- "<id>" videos/; ls sources/transcripts | grep -- "<id>"`.
   Any hit means the video is already recorded: skip it and tell the user which note has it.
   Also scan the titles in `videos/README.md` for the same channel and topic, since a re-upload carries a new ID; a related earlier video (e.g. an older roundup the new one updates) is not a duplicate, but its note gets cross-linked.
   Done when every link is either new or reported as already recorded.
1. **Transcribe.** Run the `youtube-transcript` skill with `--out sources/transcripts`.
   - `no-captions`: rerun with `--lang en` first, since videos that declare no language report `no-captions` even when auto-captions exist (video 18).
   - **A link the agent cannot transcribe is fetched with agent-browser, never handed back to the user** (the user's rule, 2026-11-27): do not ask the user to open, copy or paste a transcript until the panel script below has failed on that video, and report its exact error when asking.
   - HTTP 429, or still `no-captions`: run `python scripts/yt_panel_transcript.py <url>`, which reads the watch page's transcript panel in agent-browser's own Chrome and writes the same `transcript.md` and `transcript.srt`.
     The caption download and the panel use different YouTube endpoints, so the panel still works while the download is rate-limited (video 308, 2026-11-27).
     A transcript the user pastes from the panel goes through the same script with `--from-file <saved text>`.
     Still none: use the user's pasted text if any, and note in the video note that the official transcript is pending.
   - **Any video left without a transcript after the panel script** (no transcript button, the panel does not load, any other failure) is saved in `videos/pending-transcripts.md` in the same session: reserve the next note number, fill the row (ID, channel, date, title, status with the exact error), add the number to the transcripts line in `analysis/open-items.md`, and commit.
     Get channel, title and date with `uvx yt-dlp --skip-download --print "%(channel)s | %(title)s | %(upload_date)s"`; this works even when captions fail.
     Never drop a link the user sent: once its transcript downloads, write the note under the reserved number and remove the row.
   - Pasted transcript without a link: find the URL with `yt-dlp --flat-playlist --print "%(id)s | %(channel)s | %(title)s" "ytsearch5:<channel> <topic>"`, fetch it, and confirm the text matches before using it.
   - Done when the video's folder exists in `sources/transcripts/`, or the video has its row in `videos/pending-transcripts.md`.
2. **Read the whole transcript**, past the intro and the conclusion. Long transcripts need several `Read` calls with `offset`.
3. **Write the note** `videos/NN-slug.md`, NN sequential. Follow the existing notes' format (e.g. `videos/14-b850-roundup-sub-200.md`): metadata, test setup, benchmark tables, creator's conclusions, relevance to the build.
   - Done when **every number the creator presents** sits in a table: FPS, 1% low, %, °C, W, dB, MHz, score, price with currency and date.
4. **Update the analysis.** Add the video's row to the index table in `videos/README.md` (the root `README.md` lists no individual videos).
   Cite the note as `(video NN)` in the `analysis/` file of every part it bears on: under the evidence, and in the **Decision** section when it confirms, changes or contradicts the pick. A note that bears on no part goes in `analysis/README.md` under "Sources that feed no decision".
   A changed pick or build is edited in `data/builds.json`, a changed price in `data/prices.tsv` (with its date and sheet), and the reason in `analysis/builds.md`; totals and build tables are never typed.
   Remove what the note answers from `analysis/open-items.md` and add what it leaves unmeasured.
   Run `python scripts/kb.py render`, then `python scripts/kb.py check`.
   - Done when `check` prints `ok`: every note cited by an analysis file, every citation resolving, every build part priced, every generated table current.
5. **Commit** with Conventional Commits (e.g. `docs: add video 18 on PSU tier list`).
6. **Reply to the user** with the video's new findings and their impact on the build.

## Workflow for a spreadsheet or other non-video source

1. **Capture** the data into `sources/sheets/YYYYMMDD_slug/` as TSV, one file per tab. A sheet behind a Google login opens in the user's Chrome through the `browser-use` skill; read `htmlview/sheet?gid=<gid>` from the page, since `export?format=csv` fails on CORS. Decode meaning carried by cell colour into a column.
   Written reviews and store prices follow the same path; pick and read them as in **Written sources** below.
   Save the read values as TSV, never guessed ones.
2. **Write the note** `sheets/NN-slug.md`, NN sequential: source, update date, author and affiliate disclosure, legend, every row in tables, relevance to the build.
3. **Update** `sheets/README.md` and the analysis as in step 4 for a video, citing `(sheet NN)`; a price sheet also updates `data/prices.tsv`. Then commit.

## Written sources

Search these when no video note answers a decision, before naming the topic to the user (Evidence rules).
Record what you find as a sheet, as in the workflow above.

| Source | Covers | Access |
|---|---|---|
| TechPowerUp (`techpowerup.com/review/`) | GPU reviews: FPS per game, temperatures, noise, power (sheet 03) | `curl`; chart PNGs under `tpucdn.com/review/<slug>/images/`, read as images |
| Tom's Hardware (`tomshardware.com/pc-components/power-supplies/reviews`) | PSU reviews with a ~45°C hot-box test, the closest lab match to the user's room (sheet 07) | `curl`; chart PNGs under `cdn.mos.cms.futurecdn.net/<id>.png` |
| Hardware Busters (`hwbusters.com`, by the Cybenetics author) | PSU and cooler reviews; "Best Cooler Picks" holds the Cooler Bench, every air cooler on one Ryzen 9 7900X, plus a tier list (sheet 08); "Best PSU Picks" not read yet | Chrome only (`curl` fails the TLS handshake); fetch chart images from the page |
| Cybenetics PSU database (`cybenetics.com/index.php?option=psu-performance-database`) | Efficiency, noise, ripple, hold-up, OPP hot and cold, parts list per PSU (sheet 06) | Chrome only (HTTP 403); type into "Brand or model" (`.ppt-search input`); each report `/evaluations/psus/<id>/` has a 115V/230V toggle, record both |
| Gamers Nexus articles (`gamersnexus.net`) | Written versions of GN's CPU, GPU, cooler and case tests | not tried yet |
| MaxMyBuild (`maxmybuild.com/benchmarks/`) | GPU performance per dollar (1080p/1440p/4K) and per watt, CPU performance per dollar at 1080p; scores taken from Tom's Hardware's hierarchies, US/DE/UK prices; cross-check only, its 1080p GPU scores and Ryzen 5 7600/7500F scores do not match Tom's (sheet 09) | `curl` gets the text only; the tables load in the browser, so read them in Chrome (`?resolution=1080p\|1440p\|4k`). Tom's Hardware's own hierarchies (`/reviews/gpu-hierarchy,4388.html`, `/reviews/cpu-hierarchy,4312.html`) open with `curl` |
| PC Build Wizard (`x.com/pcbuildwizard`) | Brazilian deals with 90-day low and median prices (sheet 13); price evidence only | `curl` gets the five latest posts; the rest needs a logged-in browser |
| KaBuM! search (`kabum.com.br/busca/<query>`) | Prices and sellers (sheet 13) | plain HTTP; JSON in `__NEXT_DATA__` |
| meupc.net product pages (`/peca/<id>/<slug>`, listed in `sitemap.xml`) | Brazilian PIX price per store (sheet 15) | `curl`; slow down between pages. Do not probe the API or listing endpoints |
| Stores: TerabyteShop, Pichau, KaBuM! | Brazilian PIX prices and stock (sheets 02, 04, 05) | Chrome only (HTTP 403 or a browser-only API) |

## Evidence rules

- Skip every video from the **PC Builder** channel: it publishes recommendations without benchmarks. Check the channel (`yt-dlp --skip-download --print "%(channel)s"`) before transcribing, and tell the user which links were skipped. Its former notes (17, 20, 21) were removed.

- **Missing evidence: written sources first, then the user.** When a decision has no video behind it (an untested part, a comparison no video measures, a claim marked "inference" or "general knowledge"), search the **Written sources** for it and record what you find.
  Still nothing: search the trusted channels in `videos/channels.md` and run the video workflow on each video that measures the topic (allowed by the user on 2026-11-27).
  A video from a channel outside that list is named to the user first, in one line with the parts and what to measure (e.g. "DDR5-5200 CL40 vs DDR5-6000 CL30 on a Ryzen 5 7600, FPS and 1% lows").
  List each requested topic in `analysis/open-items.md` until a video or sheet answers it.
- Every claim in the analysis points to the video or sheet that supports it.
  Anything from the agent's own knowledge, not a video or sheet, is marked "inference" or "general knowledge".
- When two sources disagree, record both sides in the analysis, then compare their test methods (sample size, hardware and settings, ambient, instrument, who paid or advised) and state which one the decision follows and why (the user's rule, 2026-11-27).
- Captions are auto-generated (`en-orig`). An illegible number or name becomes an explicit note ("the auto-captions cut the number"), never a guessed value.
- Old data stays, with the video date visible, because prices and BIOS change over time.
