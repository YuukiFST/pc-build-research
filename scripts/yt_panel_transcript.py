"""Fetch a YouTube transcript from the watch page's transcript panel.

    python scripts/yt_panel_transcript.py <url-or-id> [--out sources/transcripts]

Fallback for the youtube-transcript skill when the caption download fails
(HTTP 429, no-captions): it drives agent-browser's own Chrome, opens the
transcript panel the way a person would, and writes transcript.md and
transcript.srt in the same folder layout. Metadata comes from yt-dlp, which
still works when the caption endpoint is rate-limited.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SESSION = "kb-yt-panel"

def find_agent_browser():
    # On Windows npm installs a .cmd shim; cmd.exe mangles JavaScript arguments
    # (newlines, &&, >), so call the native binary the shim wraps.
    shim = shutil.which("agent-browser")
    if shim and sys.platform == "win32":
        native = Path(shim).parent / "node_modules" / "agent-browser" / "bin" / "agent-browser-win32-x64.exe"
        if native.exists():
            return str(native)
    return shim or "agent-browser"


AGENT_BROWSER = find_agent_browser()
UVX = shutil.which("uvx") or "uvx"
TIMESTAMP = re.compile(r"^(?:\d+:)?\d{1,2}:\d{2}$")
# The panel repeats each timestamp in words ("5 segundos", "1 minute, 4 seconds").
SPOKEN_TIME = re.compile(r"^\d+ (?:hora|minuto|segundo|hour|minute|second)", re.IGNORECASE)
# The panel text glued into one line, as copied by hand ("0:055 secondsText").
GLUED = re.compile(r"^((?:\d+:)?\d{1,2}:\d{2})\d+ (?:hours?|minutes?|seconds?)(?:, \d+ (?:minutes?|seconds?))*(.*)$")
PANEL_JS = """
(() => {
  const panel = [...document.querySelectorAll('ytd-engagement-panel-section-list-renderer')]
    .find(e => e.getAttribute('visibility') === 'ENGAGEMENT_PANEL_VISIBILITY_EXPANDED'
               && /\\n\\d+:\\d\\d\\n/.test(e.innerText));
  return panel ? panel.innerText : '';
})()
"""
OPEN_JS = """
(() => {
  document.querySelector('ytd-text-inline-expander #expand')?.click();
  const button = document.querySelector('ytd-video-description-transcript-section-renderer button');
  if (!button) return 'no-transcript-button';
  button.click();
  return 'clicked';
})()
"""


def browser(*args):
    result = subprocess.run([AGENT_BROWSER, "--session", SESSION, *args],
                            capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        sys.exit(f"agent-browser {args[0]} failed: {result.stderr.strip() or result.stdout.strip()}")
    return result.stdout


def browser_eval(js):
    out = json.loads(browser("eval", js, "--json"))
    if not out.get("success"):
        sys.exit(f"agent-browser eval failed: {out.get('error')}")
    return out["data"]["result"]


def video_id(arg):
    match = re.search(r"(?:v=|youtu\.be/|shorts/)([\w-]{11})", arg)
    if match:
        return match.group(1)
    if re.fullmatch(r"[\w-]{11}", arg):
        return arg
    sys.exit(f"not a YouTube URL or 11-character video ID: {arg}")


def metadata(vid):
    fields = "%(channel)s\t%(title)s\t%(upload_date)s\t%(duration)s"
    result = subprocess.run([UVX, "yt-dlp", "--skip-download", "--print", fields,
                             f"https://www.youtube.com/watch?v={vid}"],
                            capture_output=True, text=True, encoding="utf-8")
    lines = [line for line in result.stdout.splitlines() if line.count("\t") == 3]
    if not lines:
        sys.exit(f"yt-dlp metadata failed: {result.stderr.strip()}")
    channel, title, date, duration = lines[-1].split("\t")
    return channel, title, date, int(duration)


def panel_text(vid):
    browser("open", f"https://www.youtube.com/watch?v={vid}")
    browser("wait", "--load", "load")
    for _ in range(10):
        state = browser_eval(OPEN_JS)
        if state == "clicked":
            break
        time.sleep(1.5)
    else:
        sys.exit("the page has no transcript button: the video has no captions")
    for _ in range(20):
        text = browser_eval(PANEL_JS)
        if text:
            return text
        time.sleep(1)
    sys.exit("the transcript panel did not load")


def seconds(stamp):
    total = 0
    for part in stamp.split(":"):
        total = total * 60 + int(part)
    return total


def parse(text):
    """Return (markdown lines, cues) from the panel text, browser or hand-copied."""
    lines = [line.strip() for line in text.splitlines()]
    md, cues = [], []
    started = False
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        glued = GLUED.match(line)
        if glued:
            started = True
            md.append(f"{glued.group(1)} {glued.group(2).strip()}")
            cues.append([seconds(glued.group(1)), glued.group(2).strip()])
            continue
        if TIMESTAMP.match(line):
            started = True
            if i < len(lines) and SPOKEN_TIME.match(lines[i]):
                i += 1
            words = []
            while i < len(lines) and lines[i] and not TIMESTAMP.match(lines[i]) and not lines[i].startswith(("Chapter ", "Capítulo ")):
                words.append(lines[i])
                i += 1
            cue = " ".join(words)
            md.append(f"{line} {cue}")
            cues.append([seconds(line), cue])
            continue
        if line.startswith(("Chapter ", "Capítulo ")):
            started = True
            md.append(line)
    if not started or not cues:
        sys.exit("no timestamped lines found in the panel text")
    return md, cues


def srt(cues, duration):
    def stamp(s):
        return f"{s // 3600:02}:{s % 3600 // 60:02}:{s % 60:02},000"
    blocks = []
    for n, (start, text) in enumerate(cues):
        end = cues[n + 1][0] if n + 1 < len(cues) else max(duration, start + 1)
        blocks.append(f"{n + 1}\n{stamp(start)} --> {stamp(max(end, start + 1))}\n{text}\n")
    return "\n".join(blocks)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("video")
    parser.add_argument("--out", default="sources/transcripts")
    parser.add_argument("--from-file", help="parse a saved panel text instead of opening the browser")
    args = parser.parse_args()

    vid = video_id(args.video)
    channel, title, date, duration = metadata(vid)
    if args.from_file:
        text = Path(args.from_file).read_text(encoding="utf-8")
        source = "pasted from YouTube's transcript panel"
    else:
        text = panel_text(vid)
        browser("close")
        source = "read from YouTube's transcript panel with agent-browser (scripts/yt_panel_transcript.py)"
    md, cues = parse(text)

    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:52].rstrip("-")
    folder = ROOT / args.out / f"{date}_{slug}_{vid}"
    folder.mkdir(parents=True, exist_ok=True)
    header = (
        f"# {title}\n\n- URL: https://www.youtube.com/watch?v={vid}\n- Channel: {channel}\n"
        f"- Date: {date}\n- Duration: {round(duration / 60)} min\n"
        f"- Captions: YouTube's automatic or uploaded captions, {source} on {time.strftime('%Y-%m-%d')}. "
        "Timestamps are the panel's; `transcript.srt` cues end where the next starts, so cue ends are approximate.\n\n---\n\n"
    )
    (folder / "transcript.md").write_text(header + "\n".join(md) + "\n", encoding="utf-8", newline="\n")
    (folder / "transcript.srt").write_text(srt(cues, duration), encoding="utf-8", newline="\n")
    last = cues[-1][0]
    shown = folder.relative_to(ROOT) if folder.is_relative_to(ROOT) else folder
    print(f"{shown}: {len(cues)} cues, last at {last // 60}:{last % 60:02} of {duration // 60}:{duration % 60:02}")


if __name__ == "__main__":
    main()
