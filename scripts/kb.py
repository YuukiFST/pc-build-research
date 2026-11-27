"""Knowledge-base gate for this repo.

    python scripts/kb.py render   rewrite the generated blocks and index columns
    python scripts/kb.py check    exit 1 when the repo breaks one of its own rules

Builds are data (data/builds.json) priced from data/prices.tsv, so totals,
the budget matrix and the "Cited in" index columns are computed, never typed.
"""

import csv
import datetime
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ANALYSIS_DIR = ROOT / "analysis"
PRICES_TSV = ROOT / "data" / "prices.tsv"
BUILDS_JSON = ROOT / "data" / "builds.json"
PENDING_MD = ROOT / "videos" / "pending-transcripts.md"
NOTE_KINDS = {"video": ROOT / "videos", "sheet": ROOT / "sheets"}
GENERATED_FILES = [ROOT / "README.md", ANALYSIS_DIR / "builds.md"]
LINKED_FILES = [ROOT / "README.md", ROOT / "AGENTS.md"]
SLOTS = ["cpu", "board", "ram", "gpu", "ssd", "cooler", "case", "psu"]
MAX_ANALYSIS_LINES = 500
PRICE_MAX_AGE_DAYS = 30

NUMBER = r"\d+(?:-\d+)?(?!\w)"
LIST_SEP = r",\s+and\s+|,\s+|\s+and\s+"
# "video 12" and "sheet 03" take one number, so "sheet 03, 25 games" cites sheet 03 only;
# "videos 3, 5-7 and 9" takes the whole list.
CITATION_RE = re.compile(
    rf"\b(video|sheet)(?:s\s+({NUMBER}(?:(?:{LIST_SEP}){NUMBER})*)|\s+({NUMBER}))",
    re.IGNORECASE,
)
BLOCK_RE = re.compile(r"(<!-- kb:([\w-]+) -->\n)(.*?)(<!-- /kb:\2 -->)", re.DOTALL)
INDEX_ROW_RE = re.compile(r"^\| (\d+) \|")
LINK_RE = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def read(path):
    return path.read_text(encoding="utf-8")


def write(path, text):
    path.write_text(text, encoding="utf-8", newline="\n")


def money(value):
    return f"{value:,.2f}"


# ---------- data ----------

def load_prices():
    with PRICES_TSV.open(encoding="utf-8", newline="") as handle:
        return {row["id"]: row for row in csv.DictReader(handle, delimiter="\t")}


def load_builds():
    return json.loads(read(BUILDS_JSON))


def build_total(build, prices):
    return sum(float(prices[build[slot]]["brl"]) for slot in SLOTS)


def matrix_pick(use, budget, config, prices):
    """First build in the use's preference order within the budget plus the allowed overshoot."""
    limit = budget * (1 + config["over_budget_pct"] / 100)
    for build_id in use["prefer"]:
        if build_total(config["builds"][build_id], prices) <= limit:
            return build_id
    return None


# ---------- notes and citations ----------

def note_files(kind):
    return {int(p.name.split("-")[0]): p for p in NOTE_KINDS[kind].glob("[0-9]*-*.md")}


def pending_videos():
    return {int(m.group(1)) for line in read(PENDING_MD).splitlines()
            if (m := INDEX_ROW_RE.match(line))}


def citations(text):
    """Yield (kind, number) for every 'video 12', 'videos 3, 5-7 and 9', 'sheet 02'."""
    for match in CITATION_RE.finditer(text):
        kind = match.group(1).lower()
        for part in re.split(LIST_SEP, match.group(2) or match.group(3)):
            first, _, last = part.partition("-")
            for number in range(int(first), int(last or first) + 1):
                yield kind, number


def analysis_files():
    return sorted(ANALYSIS_DIR.glob("*.md"))


def cited_in():
    """Map (kind, number) -> names of the analysis files that cite it."""
    index = {}
    for path in analysis_files():
        for key in set(citations(read(path))):
            index.setdefault(key, []).append(path.stem)
    return index


# ---------- rendering ----------

def part_name(part_id, prices):
    return prices[part_id]["name"]


def render_blocks(config, prices):
    builds = config["builds"]
    budgets = config["budgets"]
    totals = {bid: build_total(b, prices) for bid, b in builds.items()}
    dates = sorted({prices[b[s]]["date"] for b in builds.values() for s in SLOTS})
    rule = "|---|" + "---|" * len(budgets)

    def matrix(with_totals):
        approx = "" if with_totals else "~"
        rows = ["| Use | " + " | ".join(f"Up to {approx}{b:,}" for b in budgets) + " |", rule]
        for use in config["uses"]:
            cells = []
            for budget in budgets:
                pick = matrix_pick(use, budget, config, prices)
                if pick is None:
                    cells.append("—")
                    continue
                if not with_totals:
                    cells.append(pick)
                    continue
                over = totals[pick] / budget - 1
                overshoot = f" (+{over:.1%})" if over > 0 else ""
                cells.append(f"**{pick}**, {money(totals[pick])}{overshoot}")
            rows.append(f"| {use['label']} | " + " | ".join(cells) + " |")
        return "\n".join(rows)

    def table(columns, cell):
        rows = ["| | " + " | ".join(title for title, _ in columns) + " |",
                "|---|" + "---|" * len(columns)]
        for bid, build in builds.items():
            rows.append(f"| {bid} | " + " | ".join(cell(bid, build, key) for _, key in columns) + " |")
        return "\n".join(rows)

    def plain(bid, build, key):
        return money(totals[bid]) if key == "total" else part_name(build[key], prices)

    def priced(bid, build, key):
        if key == "total":
            return f"**{money(totals[bid])}**"
        part = prices[build[key]]
        return f"{part['name']} ({money(float(part['brl']))})"

    main = [("CPU", "cpu"), ("GPU", "gpu"), ("RAM", "ram"), ("Motherboard", "board"), ("Total (BRL)", "total")]
    rest = [("SSD", "ssd"), ("Cooler", "cooler"), ("Case", "case"), ("Power supply", "psu")]
    every = [("CPU", "cpu"), ("Motherboard", "board"), ("RAM", "ram"), ("GPU", "gpu"), ("SSD", "ssd"),
             ("Cooler", "cooler"), ("Case", "case"), ("Power supply", "psu"), ("Total (R$)", "total")]
    grid = config["grid"]
    grid_rows = ["| CPU platform | " + " | ".join(part_name(g, prices) for g in grid["gpus"]) + " |",
                 "|---|" + "---|" * len(grid["gpus"])]
    for label, bid in grid["platforms"].items():
        base = totals[bid] - float(prices[builds[bid]["gpu"]]["brl"])
        cells = [money(base + float(prices[g]["brl"])) for g in grid["gpus"]]
        grid_rows.append(f"| {label} | " + " | ".join(cells) + " |")
    price_date = dates[0] if len(dates) == 1 else f"{dates[0]} to {dates[-1]}"
    return {
        "price-note": f"Prices are in BRL, paid upfront (PIX), read on {price_date}.",
        "sources": sources_line(),
        "grid": "\n".join(grid_rows),
        "matrix": matrix(with_totals=False),
        "matrix-totals": matrix(with_totals=True),
        "builds": table(main, plain),
        "builds-rest": table(rest, plain),
        "builds-priced": table(every, priced),
    }


def sources_line():
    line = (f"Built on {len(note_files('video'))} video notes and {len(note_files('sheet'))} sheet notes"
            " from hardware reviewers")
    pending = len(pending_videos())
    if pending:
        line += f", with {pending} more {'video' if pending == 1 else 'videos'} waiting for a transcript"
    return line + "."


def render_generated(text, blocks, problems, path):
    def fill(match):
        name = match.group(2)
        if name not in blocks:
            problems.append(f"{path.name}: unknown generated block '{name}'")
            return match.group(0)
        return match.group(1) + blocks[name] + "\n" + match.group(4)
    return BLOCK_RE.sub(fill, text)


def render_index(kind, index):
    """Rewrite the last column of each index row with the analysis files citing the note."""
    path = NOTE_KINDS[kind] / "README.md"
    lines = []
    for line in read(path).splitlines():
        match = INDEX_ROW_RE.match(line)
        if match:
            cells = line.strip().strip("|").split("|")
            names = index.get((kind, int(match.group(1))), [])
            cells[-1] = " " + (", ".join(names) if names else "—") + " "
            line = "|" + "|".join(cells) + "|"
        lines.append(line)
    return path, "\n".join(lines) + "\n"


def rendered_files(problems):
    """Return {path: text} for every file render owns."""
    prices, config = load_prices(), load_builds()
    blocks = render_blocks(config, prices)
    out = {path: render_generated(read(path), blocks, problems, path) for path in GENERATED_FILES}
    index = cited_in()
    for kind in NOTE_KINDS:
        path, text = render_index(kind, index)
        out[path] = text
    return out


# ---------- checks ----------

def check_builds(problems):
    prices, config = load_prices(), load_builds()
    for bid, build in config["builds"].items():
        for slot in SLOTS:
            part = prices.get(build.get(slot))
            if part is None:
                problems.append(f"build {bid}: {slot} '{build.get(slot)}' is not in data/prices.tsv")
            elif part["category"] != slot:
                problems.append(f"build {bid}: {slot} '{build[slot]}' is a {part['category']}")
    for use in config["uses"]:
        for bid in use["prefer"]:
            if bid not in config["builds"]:
                problems.append(f"use '{use['label']}': build {bid} does not exist")


def check_citations(problems):
    files = {kind: note_files(kind) for kind in NOTE_KINDS}
    pending = pending_videos()
    index = cited_in()
    for (kind, number), names in sorted(index.items()):
        if number in files[kind] or (kind == "video" and number in pending):
            continue
        problems.append(f"{kind} {number:02d} is cited in {', '.join(names)} but has no note")
    for kind, notes in files.items():
        for number, path in sorted(notes.items()):
            if (kind, number) not in index:
                problems.append(f"{path.relative_to(ROOT).as_posix()} is cited by no analysis file")


def check_index(problems):
    for kind, folder in NOTE_KINDS.items():
        rows = {int(m.group(1)) for line in read(folder / "README.md").splitlines()
                if (m := INDEX_ROW_RE.match(line))}
        notes = set(note_files(kind))
        for number in sorted(notes - rows):
            problems.append(f"{kind} {number:02d} has a note but no row in {folder.name}/README.md")
        for number in sorted(rows - notes):
            problems.append(f"{folder.name}/README.md lists {kind} {number:02d} but the note is missing")


def check_links(problems):
    for path in LINKED_FILES + analysis_files():
        for target in LINK_RE.findall(read(path)):
            if re.match(r"[a-z]+:", target):
                continue
            if not (path.parent / target).exists():
                problems.append(f"{path.relative_to(ROOT).as_posix()}: broken link {target}")


def check_sizes(problems):
    for path in analysis_files():
        count = read(path).count("\n")
        if count > MAX_ANALYSIS_LINES:
            problems.append(f"analysis/{path.name} has {count} lines; split it (limit {MAX_ANALYSIS_LINES})")


def check_fresh(problems):
    for path, text in rendered_files(problems).items():
        if read(path) != text:
            problems.append(f"{path.relative_to(ROOT).as_posix()} is stale; run: python scripts/kb.py render")


def price_warnings():
    prices, config = load_prices(), load_builds()
    today = datetime.date.today()
    used = {build[slot] for build in config["builds"].values() for slot in SLOTS}
    old = sorted({prices[p]["date"] for p in used if p in prices
                  and (today - datetime.date.fromisoformat(prices[p]["date"])).days > PRICE_MAX_AGE_DAYS})
    return [f"build prices from {date} are over {PRICE_MAX_AGE_DAYS} days old; refresh data/prices.tsv" for date in old]


def run_check():
    problems = []
    check_builds(problems)
    if not problems:
        check_fresh(problems)
    check_citations(problems)
    check_index(problems)
    check_links(problems)
    check_sizes(problems)
    for warning in price_warnings() if not problems else []:
        print(f"warning: {warning}")
    for problem in problems:
        print(f"error: {problem}")
    print(f"{len(problems)} problem(s)" if problems else "ok")
    return 1 if problems else 0


def run_render():
    problems = []
    check_builds(problems)
    changed = []
    if not problems:
        for path, text in rendered_files(problems).items():
            if read(path) != text:
                write(path, text)
                changed.append(path.relative_to(ROOT).as_posix())
    for problem in problems:
        print(f"error: {problem}")
    print("rendered: " + (", ".join(changed) if changed else "nothing to change"))
    return 1 if problems else 0


if __name__ == "__main__":
    commands = {"check": run_check, "render": run_render}
    if len(sys.argv) != 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    sys.exit(commands[sys.argv[1]]())
