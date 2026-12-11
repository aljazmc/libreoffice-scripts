"""Headless card of Python, one page."""
import datetime
import os
import re
import xml.etree.ElementTree as ET

# --- content ------------------------------------------------------------------

# Python in scripts: running it without an IDE, what to watch out for,
# the standard library for headless work and tested recipes, from the
# Python 3.13.5 documentation in ~/Projects/zzz/docs/python3. The
# typesetting keeps what fits into one page, the most important first.

SOFTWARE = {
    "name": "Python",
    "version": "3.13.5",
    "author": "Aljaž Mlinarič",
    "github": "aljazmc",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running Python headless", "chapters": [
    {"title": "Scripts and modules", "weight": 0, "blocks": [
        code("python3 script.py a b",
             "python3 -c 'print(2 ** 10)'",
             "python3 -m package.tool",
             "python3 -m json.tool --compact",
             "python3 -m http.server -d dist"),
        ("text", "`-m` runs a module from `sys.path`, so imports inside "
                 "the package work. The `python3` here is Debian's, "
                 "the one GIMP, Inkscape and LibreOffice use."),
    ]},
    {"title": "Options", "weight": 0.05, "blocks": [
        ("terms", [
            ("-I", "isolated: no user site, no `PYTHON*`, no cwd"),
            ("-X utf8", "UTF-8 for files and pipes, any locale"),
            ("-u", "unbuffered output, for logs and pipes"),
            ("-W error", "turn warnings into errors"),
            ("-X dev", "development mode: more checks"),
            ("-B", "write no `.pyc` files"),
            ("-O", "drop `assert` statements"),
            ("-q", "no banner in the REPL"),
        ]),
    ]},
    {"title": "Environment", "weight": 0.1, "blocks": [
        ("terms", [
            ("PYTHONPATH", "more import folders"),
            ("PYTHONUTF8=1", "the same as `-X utf8`"),
            ("PYTHONUNBUFFERED=1", "the same as `-u`"),
            ("PYTHONDONTWRITEBYTECODE", "like `-B`"),
            ("PYTHONWARNINGS", "`=error` like `-W error`"),
        ]),
    ]},
    {"title": "Exit status", "weight": 0.1, "blocks": [
        ("text", "0 at the end, 1 after an uncaught exception, "
                 "`sys.exit(3)` for 3. `sys.exit(\"boom\")` prints the "
                 "message to stderr and exits with 1. Ctrl-C raises "
                 "`KeyboardInterrupt`."),
    ]},
    {"title": "Packages", "weight": 0.15, "blocks": [
        code("sudo apt install python3-venv \\",
             "  python3-pip",
             "python3 -m venv .venv",
             ". .venv/bin/activate",
             "pip install -r requirements.txt"),
        ("text", "Debian refuses `pip install` into the system "
                 "Python (PEP 668): use a venv, or `apt install "
                 "python3-<name>`. pip and venv are not installed here "
                 "yet."),
    ]},
    {"title": "A script's skeleton", "weight": 0.2, "blocks": [
        code("#!/usr/bin/env python3",
             "\"\"\"What it does.\"\"\"",
             "import sys",
             "",
             "def main(argv=None):",
             "    ...",
             "    return 0",
             "",
             "if __name__ == \"__main__\":",
             "    sys.exit(main())"),
    ]},
    {"title": "Debug", "weight": 0.25, "blocks": [
        ("text", "`python3 -m pdb s.py`, or `breakpoint()` in the code; "
                 "`-X faulthandler` dumps tracebacks on crashes; "
                 "`python3 -m cProfile -s cumtime s.py` shows where "
                 "the time goes."),
    ]},
    {"title": "Help offline", "weight": 0.3, "blocks": [
        ("text", "`python3 -m pydoc pathlib`, `help(str.split)`, "
                 "`python3 -m pydoc -k zip` searches."),
    ]},
    {"title": "Another Python in Docker", "weight": 0.15, "blocks": [
        code("docker run --rm \\",
             "  -v \"$PWD:/w\" -w /w \\",
             "  python:3.14.10-slim-trixie \\",
             "  python s.py"),
        ("text", "Python 3.14 without touching the system one."),
    ]},
    {"title": "Input and signals", "weight": 0.2, "blocks": [
        code("for line in sys.stdin:",
             "    handle(line.rstrip(\"\\n\"))",
             "signal.signal(signal.SIGTERM,",
             "    lambda s, f: sys.exit(0))"),
        ("text", "`sys.exit` in the handler runs `finally` blocks and "
                 "`with` exits; `docker stop` sends TERM."),
    ]},
    {"title": "Tests", "weight": 0.25, "blocks": [
        code("python3 -m unittest discover \\",
             "  -s tests -v",
             "python3 -m doctest -v mod.py"),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "Mutable defaults", "weight": 0, "blocks": [
        code("def add(x, a=[]):",
             "    a.append(x); return a",
             "add(1); add(2)  # [1, 2]"),
        ("text", "The default list is made once, at `def`. Use "
                 "`a=None` and `a = [] if a is None else a`."),
    ]},
    {"title": "Late binding", "weight": 0.05, "blocks": [
        ("text", "`[lambda: i for i in range(3)]` all return 2: they "
                 "look `i` up when called. Bind it: `lambda i=i: i`."),
    ]},
    {"title": "Copies", "weight": 0.05, "blocks": [
        ("text", "`[[0] * 3] * 3` repeats one row: changing one changes "
                 "all. `.copy()` is shallow. Build rows in a "
                 "comprehension, or `copy.deepcopy`."),
    ]},
    {"title": "is and ==", "weight": 0.1, "blocks": [
        ("text", "`is` compares identity: `1000 is int(\"1000\")` is "
                 "False. Use `==` for values, `is` only for `None`."),
    ]},
    {"title": "Numbers", "weight": 0.1, "blocks": [
        ("text", "`0.1 + 0.2 != 0.3`; `round(2.5)` is 2 and "
                 "`round(0.125, 2)` is 0.12. For money:"),
        code("Decimal(\"2.675\").quantize(",
             "  Decimal(\"0.01\"), ROUND_HALF_UP)",
             "# 2.68"),
    ]},
    {"title": "Encodings", "weight": 0.15, "blocks": [
        ("text", "`open()` uses the locale's encoding: a script works "
                 "here and fails elsewhere. Always "
                 "`open(f, encoding=\"utf-8\")`, or `-X utf8`."),
    ]},
    {"title": "Time zones", "weight": 0.15, "blocks": [
        ("text", "Naive and aware datetimes do not compare. Adding a day "
                 "to an aware time keeps the wall clock: across the "
                 "March change in Ljubljana that day has 23 hours. "
                 "Compute durations in UTC."),
    ]},
    {"title": "Quiet failures", "weight": 0.2, "blocks": [
        ("bullets", [
            "A bare `except:` hides typos and Ctrl-C: catch what you "
            "expect.",
            "A generator is empty after one pass: the second `sum()` "
            "is 0.",
            "Changing a list while looping over it skips items.",
            "Assigning a name anywhere in a function makes it local "
            "everywhere: `UnboundLocalError`.",
            "A mutable class attribute is shared by all instances.",
        ]),
    ]},
    {"title": "Threads, processes, asyncio", "weight": 0.25, "blocks": [
        ("text", "Threads do not speed up CPU work (the GIL): use "
                 "processes. A blocking call inside a coroutine freezes "
                 "the loop: `await asyncio.to_thread(f)`."),
    ]},
    {"title": "Shell injection", "weight": 0.25, "blocks": [
        ("text", "`subprocess.run(f\"ls {name}\", shell=True)` runs "
                 "whatever `name` holds. Pass a list: "
                 "`run([\"ls\", name])`."),
    ]},
    {"title": "Good practices", "weight": 0.3, "blocks": [
        ("bullets", [
            "`dataclass(frozen=True, slots=True)` for records; it "
            "hashes, unlike a class with only `__eq__`.",
            "`pathlib` for paths, `with` for files and locks.",
            "`logging` instead of `print`; `raise … from e`.",
            "a virtual environment per project",
        ]),
    ]},
    {"title": "Checklist", "weight": 0.35, "blocks": [
        ("bullets", [
            "`encoding=\"utf-8\"` on every `open`",
            "aware datetimes; UTC for storage and durations",
            "specific exceptions; `logging`, not `print`",
            "argument lists for `subprocess`, `check=True`",
            "a venv, and `python3 -m pip`",
        ]),
    ]},
]}

API = {"title": "Headless standard library", "chapters": [
    {"title": "Files and paths", "weight": 0, "blocks": [
        code("from pathlib import Path",
             "p = Path(\"out\") / \"a.txt\"",
             "p.parent.mkdir(parents=True,",
             "               exist_ok=True)",
             "p.write_text(s, encoding=\"utf-8\")",
             "for f in Path(\".\").rglob(\"*.md\"):",
             "    print(f.stem, f.suffix)"),
    ]},
    {"title": "Commands", "weight": 0.05, "blocks": [
        code("import subprocess",
             "r = subprocess.run(",
             "    [\"git\", \"log\", \"-1\"],",
             "    capture_output=True,",
             "    text=True, check=True)",
             "print(r.stdout)"),
        ("text", "`check=True` raises `CalledProcessError` on a "
                 "non-zero status; `timeout=` too."),
    ]},
    {"title": "Data formats", "weight": 0.1, "blocks": [
        ("terms", [
            ("json", "`loads`, `dumps(o, indent=2, default=str)`"),
            ("csv", "`DictReader(f)`; open with `newline=\"\"`"),
            ("tomllib", "`load(f)` reads TOML (binary file)"),
            ("sqlite3", "a database in one file, `?` parameters"),
            ("xml.etree", "`ElementTree` reads and writes XML"),
            ("zipfile", "and `tarfile`, `gzip`, `shutil`"),
        ]),
    ]},
    {"title": "Command-line tools", "weight": 0.1, "blocks": [
        code("p = argparse.ArgumentParser()",
             "p.add_argument(\"src\", type=Path)",
             "p.add_argument(\"-n\", type=int,",
             "               default=1)",
             "p.add_argument(\"-v\",",
             "    action=\"store_true\")",
             "args = p.parse_args()",
             "logging.basicConfig(",
             "    level=logging.DEBUG if args.v",
             "    else logging.INFO)"),
    ]},
    {"title": "Time", "weight": 0.15, "blocks": [
        code("from zoneinfo import ZoneInfo",
             "now = datetime.now(",
             "    ZoneInfo(\"Europe/Ljubljana\"))",
             "now.isoformat(timespec=\"seconds\")",
             "datetime.fromisoformat(s)",
             "time.monotonic()  # durations"),
    ]},
    {"title": "Collections and tools", "weight": 0.2, "blocks": [
        ("terms", [
            ("Counter", "counts; `.most_common(3)`"),
            ("defaultdict", "`(list)` for grouping"),
            ("deque", "fast at both ends; `maxlen`"),
            ("itertools", "`batched`, `groupby`, `chain`, `pairwise`"),
            ("functools", "`cache`, `partial`, `reduce`"),
            ("dataclasses", "records with `__init__` and `__eq__`"),
        ]),
    ]},
    {"title": "In parallel", "weight": 0.25, "blocks": [
        code("from concurrent.futures import (",
             "    ProcessPoolExecutor)",
             "with ProcessPoolExecutor() as ex:",
             "    out = list(",
             "        ex.map(work, items))"),
        ("text", "`ThreadPoolExecutor` for waiting on I/O."),
    ]},
    {"title": "Logging", "weight": 0.2, "blocks": [
        code("logging.basicConfig(",
             "    format=\"%(asctime)s \"",
             "    \"%(levelname)s %(message)s\",",
             "    level=logging.INFO)",
             "log = logging.getLogger(__name__)",
             "log.info(\"done %d files\", n)"),
        ("text", "Goes to stderr; `%` arguments are formatted only "
                 "when the message is shown."),
    ]},
    {"title": "asyncio", "weight": 0.25, "blocks": [
        code("async def main():",
             "  async with asyncio.timeout(10):",
             "    return await asyncio.gather(",
             "      *(fetch(u) for u in urls))",
             "asyncio.run(main())"),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "Count and group", "weight": 0, "blocks": [
        code("from collections import (",
             "    Counter, defaultdict)",
             "Counter(words).most_common(10)",
             "by_ext = defaultdict(list)",
             "for f in files:",
             "    by_ext[f.suffix].append(f)"),
    ]},
    {"title": "CSV to JSON", "weight": 0.05, "blocks": [
        code("with open(\"in.csv\", newline=\"\",",
             "          encoding=\"utf-8\") as f:",
             "    rows = list(csv.DictReader(f))",
             "Path(\"out.json\").write_text(",
             "    json.dumps(rows, indent=2,",
             "        ensure_ascii=False),",
             "    encoding=\"utf-8\")"),
    ]},
    {"title": "Match a structure", "weight": 0.1, "blocks": [
        code("match msg:",
             "    case {\"cmd\": \"move\",",
             "          \"x\": int(x)}:",
             "        move(x)",
             "    case {\"cmd\": \"quit\"}:",
             "        return",
             "    case _:",
             "        log.warning(\"? %r\", msg)"),
    ]},
    {"title": "SQLite", "weight": 0.15, "blocks": [
        code("db = sqlite3.connect(\"a.db\")",
             "with db:  # commit or roll back",
             "    db.executemany(",
             "        \"insert into t\"",
             "        \" values(?, ?)\", rows)",
             "db.execute(\"select n from t\"",
             "    \" where id = ?\", (2,))",
             "  .fetchone()"),
    ]},
    {"title": "Safe writes", "weight": 0.2, "blocks": [
        code("tmp = p.with_suffix(\".tmp\")",
             "tmp.write_text(data,",
             "               encoding=\"utf-8\")",
             "tmp.replace(p)  # atomic"),
    ]},
    {"title": "Batches and pairs", "weight": 0.25, "blocks": [
        code("from itertools import (",
             "    batched, pairwise)",
             "list(batched(range(5), 2))",
             "# [(0, 1), (2, 3), (4,)]",
             "for a, b in pairwise(points): ..."),
    ]},
    {"title": "Temporary folders", "weight": 0.3, "blocks": [
        code("with tempfile.TemporaryDirectory(",
             "        ) as d:",
             "    work = Path(d) / \"x\""),
        ("text", "removed when the block ends, also on errors."),
    ]},
    {"title": "A quick plot to a file", "weight": 0.35, "blocks": [
        code("import matplotlib",
             "matplotlib.use(\"Agg\")",
             "import matplotlib.pyplot as plt",
             "plt.plot(xs, ys)",
             "plt.savefig(\"plot.png\", dpi=150)"),
        ("text", "`Agg` draws without a display; numpy 2.2 and "
                 "matplotlib 3.10 are installed here."),
    ]},
    {"title": "Retry with back-off", "weight": 0.15, "blocks": [
        code("def retry(f, tries=5):",
             "    for i in range(tries):",
             "        try:",
             "            return f()",
             "        except OSError:",
             "            if i == tries - 1:",
             "                raise",
             "            time.sleep(2 ** i)"),
    ]},
    {"title": "Hash files", "weight": 0.2, "blocks": [
        code("with open(f, \"rb\") as fh:",
             "    h = hashlib.file_digest(",
             "        fh, \"sha256\").hexdigest()"),
        ("text", "reads in chunks: fine for big files."),
    ]},
    {"title": "Settings and tools", "weight": 0.4, "blocks": [
        code("port = int(os.environ.get(",
             "    \"PORT\", \"8080\"))",
             "if not shutil.which(\"ffmpeg\"):",
             "    sys.exit(\"ffmpeg is missing\")"),
    ]},
]}

DOCUMENT = {
    "title": "Python headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}


# --- typesetting --------------------------------------------------------------

# Typeset a one-page card of a program as a flat ODT document: the
# typesetter of the cards.
#
# A card is the SOFTWARE of the content above (its name, version, author, the
# author's GitHub username and, for some, the repository of its scripts) and
# the DOCUMENT: a title and four quarters. A header puts the program and its
# version on the line of the title, and under it the author's GitHub
# username, a link to their profile, and the day the card was made. Below it
# the page is cut in quarters, once across and once down, and every quarter is a
# reference of its own, in two or three columns, as the DESIGN says.
#
# The page is one table of twelve narrow columns, so the quarters can have
# different numbers of columns: a quarter is six of them, a column of a
# quarter three (two columns) or two (three columns). Writer never flows text
# from one cell into the next, so the typesetter puts every paragraph into its
# column itself. Body text is 6 pt and chapter titles 8 pt bold, at fixed line
# heights; line wrapping is estimated from the width of the characters (exact
# for the monospaced code), and every chapter, paragraph, code block and list
# item has a priority: when a quarter holds more than fits, the least
# important items are left out, never shrunk.

NAMESPACES = {
    "office": "urn:oasis:names:tc:opendocument:xmlns:office:1.0",
    "style": "urn:oasis:names:tc:opendocument:xmlns:style:1.0",
    "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0",
    "table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0",
    "fo": "urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0",
    "svg": "urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0",
    "dc": "http://purl.org/dc/elements/1.1/",
    "draw": "urn:oasis:names:tc:opendocument:xmlns:drawing:1.0",
}

# the average advance of a character of English prose, spaces included, in
# ems, of the regular and the bold face
FONTS = {
    "Lato": (0.438, 0.443),
    "Liberation Sans": (0.442, 0.478),
    "Liberation Serif": (0.406, 0.431),
    "TeX Gyre Pagella": (0.443, 0.459),
    "TeX Gyre Heros": (0.441, 0.477),
    "TeX Gyre Termes": (0.404, 0.429),
    "DejaVu Sans": (0.504, 0.571),
    "DejaVu Serif": (0.514, 0.568),
    "Quicksand": (0.457, 0.482),
    "TeX Gyre Adventor": (0.476, 0.477),
    "TeX Gyre Bonum": (0.493, 0.529),
    "TeX Gyre Schola": (0.465, 0.522),
    "TeX Gyre Heros Cn": (0.361, 0.391),
    "Liberation Sans Narrow": (0.362, 0.392),
    "DejaVu Sans Mono": (0.602, 0.602),
    "Liberation Mono": (0.600, 0.600),
    "Noto Sans Mono": (0.600, 0.600),
    "C059": (0.469, 0.526),
    "P052": (0.448, 0.461),
    "Tuffy": (0.426, 0.458),
    "Nimbus Sans": (0.447, 0.482),
    "URW Gothic": (0.490, 0.495),
    "URW Bookman": (0.498, 0.532),
}
MONOSPACED = {"DejaVu Sans Mono", "Liberation Mono", "Noto Sans Mono"}

for prefix, uri in NAMESPACES.items():
    ET.register_namespace(prefix, uri)


def qualified(name):
    prefix, local = name.split(":")
    return f"{{{NAMESPACES[prefix]}}}{local}"


def element(parent, tag, **attributes):
    """Attribute names use "__" for ":" and "_" for "-", e.g.
    fo__font_size="10pt" sets fo:font-size."""
    return ET.SubElement(parent, qualified(tag),
                         {qualified(key.replace("__", ":").replace("_", "-")):
                          str(value) for key, value in attributes.items()})


def pt(value):
    return f"{value:g}pt"


def mix(start, end, t):
    """The color t of the way from start to end."""
    channels = [round(a + (b - a) * t) for a, b in
                zip(bytes.fromhex(start[1:]), bytes.fromhex(end[1:]))]
    return "#" + bytes(channels).hex()


def document_root(title, creator):
    """The root of a flat ODT text document with its title and creator."""
    root = ET.Element(qualified("office:document"))
    root.set(qualified("office:version"), "1.3")
    root.set(qualified("office:mimetype"),
             "application/vnd.oasis.opendocument.text")
    meta = element(root, "office:meta")
    element(meta, "dc:title").text = title
    element(meta, "dc:creator").text = creator
    return root


XLINK = "http://www.w3.org/1999/xlink"
ET.register_namespace("xlink", XLINK)

# A4 in points
PAGE_WIDTH, PAGE_HEIGHT = 595.28, 841.89
MARGIN_X = 22
MARGIN_Y = 20
TEXT_WIDTH = PAGE_WIDTH - 2 * MARGIN_X
TEXT_HEIGHT = PAGE_HEIGHT - 2 * MARGIN_Y

# the grid: twelve columns, six to a quarter
UNITS = 12
UNIT = TEXT_WIDTH / UNITS
SPANS = {2: 3, 3: 2}  # columns of a quarter -> units of a column
PAD = 4  # left and right padding of every cell
RULE = 0.5  # the line between the left and the right quarters

# sizes and fixed line heights, in points
BODY_SIZE, BODY_LINE = 6, 7.2
CODE_LINE = 7
CHAPTER_SIZE, CHAPTER_LINE = 8, 9.6
QUARTER_SIZE, QUARTER_LINE = 9, 11
TITLE_SIZE, TITLE_LINE = 15, 18
SOFTWARE_SIZE = 11  # the program and its version, on the title's line
META_SIZE, META_LINE = 7, 9

# vertical spacing
TITLE_AFTER = 2
META_PAD, META_BORDER = 3, 1
QUARTER_GAP = 6  # above the title of each quarter
QUARTER_PAD = 2  # inside the band of the title
CONTENT_TOP = 3  # between the band and the first chapter
CHAPTER_BEFORE, CHAPTER_AFTER = 3, 1
TEXT_AFTER, ITEM_AFTER = 2, 1
CODE_PAD, CODE_AFTER = 1, 2.5
HANG = 6  # the indent of the lines after the first of an item
# the empty paragraph Writer keeps after the table, and what stays free on
# the page in case the estimate of a line break is wrong
END_LINE = 2
SAFETY = 4
# what stays free at the foot of every column, for the same reason
RESERVE = 3
# proportional text is estimated a little narrower than its cell
NARROW = 0.96

MARKUP = re.compile(r"(\*\*.+?\*\*|`.+?`)")


# text: runs of (text, style), where the style is None, "strong" or "code"

def runs(text):
    """**bold** becomes strong and `code` code."""
    content = []
    for part in MARKUP.split(text):
        if part.startswith("**") and part.endswith("**"):
            content.append((part[2:-2], "strong"))
        elif part.startswith("`") and part.endswith("`"):
            content.append((part[1:-1], "code"))
        elif part:
            content.append((part, None))
    return content


def em(design, style, bold=False, size=BODY_SIZE):
    """The width of a character of the style in points."""
    if style == "code":
        return FONTS[design["code_font"]][0] * size
    regular, heavy = FONTS[design["font"]]
    return (heavy if bold or style == "strong" else regular) * size


def count_lines(content, width, design, hang=0, bold=False, size=BODY_SIZE):
    """How many lines the runs take in the width, the lines after the first
    indented by hang. Words wrap at spaces; a word longer than a line
    breaks where the line ends, as Writer breaks it."""
    lines, x, room = 1, 0.0, width
    for text, style in content:
        char = em(design, style, bold, size)
        scale = 1 if style == "code" or design["font"] in MONOSPACED \
            else 1 / NARROW
        for index, word in enumerate(text.split(" ")):
            space = char * scale if index else 0
            wide = len(word) * char * scale
            if x and x + space + wide > room:
                lines, x, room = lines + 1, 0.0, width - hang
                space = 0
            while wide > room:
                # a word wider than the line breaks at its end
                wide -= room
                lines, room = lines + 1, width - hang
            x += space + wide
    return lines


def code_lines(text, width, design):
    """The lines of a code block: every line of the text, wrapped at its
    spaces where it is wider than the block."""
    chars = max(1, int(width / em(design, "code")))
    total = 0
    for line in text.split("\n"):
        count, used = 1, 0
        for index, word in enumerate(line.split(" ")):
            add = len(word) + (1 if index else 0)
            if used and used + add > chars:
                count, used = count + 1, len(word)
            else:
                used += add
            while used > chars:
                count, used = count + 1, used - chars
        total += count
    return total


# the items of a quarter

class Item:
    """A chapter title, a paragraph, a code block or one entry of a list,
    with its priority (lower is more important) and its height in the
    column."""

    def __init__(self, kind, content, weight, chapter):
        self.kind, self.content = kind, content
        self.weight, self.chapter = weight, chapter
        self.height = 0.0

    def measure(self, width, design):
        if self.kind == "chapter":
            lines = count_lines([(self.content, None)], width, design,
                                bold=True, size=CHAPTER_SIZE)
            self.height = CHAPTER_BEFORE + lines * CHAPTER_LINE \
                + CHAPTER_AFTER
        elif self.kind == "code":
            lines = code_lines(self.content, width - 2 * CODE_PAD - 2,
                               design)
            self.height = 2 * CODE_PAD + lines * CODE_LINE + CODE_AFTER
        elif self.kind == "text":
            lines = count_lines(runs(self.content), width, design)
            self.height = lines * BODY_LINE + TEXT_AFTER
        else:
            lines = count_lines(self.runs(), width, design, HANG)
            self.height = lines * BODY_LINE + ITEM_AFTER
        return self

    def runs(self):
        if self.kind == "term":
            term, text = self.content
            return [(term, "code"), (" ", None), *runs(text)]
        if self.kind == "bullet":
            return [("•", None), (" ", None), *runs(self.content)]
        return runs(self.content)


def quarter_items(quarter):
    """The items of a quarter in reading order. A chapter's items follow
    its title, each step less important than the one before."""
    items = []
    for number, chapter in enumerate(quarter["chapters"]):
        weight = chapter.get("weight", number)
        step = chapter.get("step", 0.1)
        items.append(Item("chapter", chapter["title"], weight, number))
        for index, block in enumerate(chapter["blocks"]):
            kind, value = block
            base = weight + step * (index + 1)
            if kind in ("terms", "bullets"):
                for inner, entry in enumerate(value):
                    items.append(Item(kind[:-1], entry,
                                      base + step / 10 * inner, number))
            else:
                items.append(Item(kind, value, base, number))
    return items


def flow(items, columns, room):
    """Put the items into the columns, top to bottom and left to right; a
    chapter title stays with the item after it. Returns the columns, or
    None when they do not fit."""
    placed = [[] for _ in range(columns)]
    used = [0.0] * columns
    column = 0
    index = 0
    while index < len(items):
        group = [items[index]]
        if items[index].kind == "chapter" and index + 1 < len(items) \
                and items[index + 1].chapter == items[index].chapter:
            group.append(items[index + 1])
        height = sum(item.height for item in group)
        while used[column] + height > room:
            column += 1
            if column == columns:
                return None
        placed[column].extend(group)
        used[column] += height
        index += len(group)
    return placed


def choose(items, columns, room):
    """The most important items that fit into the columns, in their order,
    and the items left out."""
    kept = list(items)
    left_out = []
    while True:
        # a chapter title without any of its items is left out too
        chapters = {item.chapter for item in kept if item.kind != "chapter"}
        orphans = [item for item in kept
                   if item.kind == "chapter" and item.chapter not in chapters]
        for item in orphans:
            kept.remove(item)
            left_out.append(item)
        placed = flow(kept, columns, room)
        if placed is not None:
            break
        drop = max((item for item in kept if item.kind != "chapter"),
                   key=lambda item: item.weight)
        kept.remove(drop)
        left_out.append(drop)
    # leaving out a big item can make room for a smaller one left out
    # before it: take back what fits, the most important first
    for item in sorted(left_out, key=lambda item: item.weight):
        if item.kind == "chapter" or item not in left_out:
            continue
        title = next(other for other in items if other.kind == "chapter"
                     and other.chapter == item.chapter)
        back = {item} | ({title} if title in left_out else set())
        trial = [other for other in items if other in kept or other in back]
        trial_placed = flow(trial, columns, room)
        if trial_placed is not None:
            kept, placed = trial, trial_placed
            left_out = [other for other in left_out if other not in back]
    return placed, left_out


# the page

def header_height(software, document, design):
    # the author and the date share one line, at its two ends
    return TITLE_LINE + TITLE_AFTER + META_LINE + META_PAD + META_BORDER


def created():
    """The day the card is made, e.g. 6 December 2026."""
    today = datetime.date.today()
    return f"{today.day} {today:%B %Y}"


def quarter_band():
    return QUARTER_GAP + 2 * QUARTER_PAD + QUARTER_LINE


def content_height(software, document, design):
    """The height of the content row of a quarter: half of what the header,
    the bands and the end of the page leave."""
    free = (TEXT_HEIGHT - header_height(software, document, design)
            - 2 * quarter_band() - END_LINE - SAFETY)
    return free / 2


def column_width(columns, last):
    """The width of the text of a column of a quarter of the columns; the
    last column of a left quarter has the rule on its right."""
    return SPANS[columns] * UNIT - 2 * PAD - (RULE if last else 0)


def compose(software, document, design):
    """The quarters as their columns of items, the items left out of each
    and the share of the room the items fill."""
    height = content_height(software, document, design)
    room = height - CONTENT_TOP - RESERVE
    layout, missing, used, total = [], [], 0.0, 0.0
    for position, quarter in enumerate(document["quarters"]):
        columns = design["columns"][position]
        left = position % 2 == 0
        items = quarter_items(quarter)
        widths = [column_width(columns, left and index == columns - 1)
                  for index in range(columns)]
        # the narrowest column decides where a paragraph wraps
        for item in items:
            item.measure(min(widths), design)
        placed, left_out = choose(items, columns, room)
        layout.append(placed)
        missing.append(left_out)
        used += sum(item.height for column in placed for item in column)
        total += room * columns
    return layout, missing, used / total, height


def stylesheet(styles, design):
    """The paragraph and text styles of the card."""
    accent = design["accent"]
    ink = design.get("ink", "#1f2328")
    muted = design.get("muted", "#5b6470")
    font, code = design["font"], design["code_font"]

    def paragraph(name, size, line, font_name=font, bold=False, color=ink,
                  **properties):
        style = element(styles, "style:style", style__name=name,
                        style__family="paragraph")
        element(style, "style:paragraph-properties",
                fo__line_height=pt(line), fo__orphans=1, fo__widows=1,
                **{"fo__margin_top": "0pt", "fo__margin_bottom": "0pt",
                   "fo__margin_left": "0pt", "fo__text_indent": "0pt",
                   **properties})
        element(style, "style:text-properties", style__font_name=font_name,
                fo__font_size=pt(size), fo__color=color,
                fo__font_weight="bold" if bold else "normal",
                style__font_weight_complex="bold" if bold else "normal")

    paragraph("title", TITLE_SIZE, TITLE_LINE, bold=True, color=accent,
              fo__margin_bottom=pt(TITLE_AFTER))
    # the program and its version, at the right end of the title's line
    title = styles[-1].find(qualified("style:paragraph-properties"))
    element(element(title, "style:tab-stops"), "style:tab-stop",
            style__type="right", style__position=pt(TEXT_WIDTH))
    paragraph("meta", META_SIZE, META_LINE, color=muted,
              fo__padding_bottom=pt(META_PAD),
              fo__border_bottom=f"{pt(META_BORDER)} solid {accent}")
    # the date at the end of the author's line
    meta = styles[-1].find(qualified("style:paragraph-properties"))
    element(element(meta, "style:tab-stops"), "style:tab-stop",
            style__type="right", style__position=pt(TEXT_WIDTH))

    paragraph("quarter", QUARTER_SIZE, QUARTER_LINE, bold=True,
              color="#ffffff", fo__background_color=accent,
              fo__padding_top=pt(QUARTER_PAD),
              fo__padding_bottom=pt(QUARTER_PAD), fo__padding_left="3pt")
    paragraph("chapter", CHAPTER_SIZE, CHAPTER_LINE, bold=True, color=accent,
              fo__margin_top=pt(CHAPTER_BEFORE),
              fo__margin_bottom=pt(CHAPTER_AFTER))
    paragraph("text", BODY_SIZE, BODY_LINE, fo__margin_bottom=pt(TEXT_AFTER))
    paragraph("item", BODY_SIZE, BODY_LINE, fo__margin_bottom=pt(ITEM_AFTER),
              fo__margin_left=pt(HANG), fo__text_indent=pt(-HANG))
    paragraph("code", BODY_SIZE, CODE_LINE, font_name=code,
              fo__margin_bottom=pt(CODE_AFTER),
              fo__background_color=mix(accent, "#ffffff", 0.92),
              fo__padding_top=pt(CODE_PAD), fo__padding_bottom=pt(CODE_PAD),
              fo__padding_left=pt(CODE_PAD + 1),
              fo__padding_right=pt(CODE_PAD + 1))
    paragraph("end", END_LINE, END_LINE)

    for name, properties in (
            ("strong", {"fo__font_weight": "bold", "fo__color": ink}),
            ("label", {"fo__font_weight": "bold", "fo__color": accent}),
            ("code", {"style__font_name": code,
                      "fo__color": mix(accent, ink, 0.5)}),
            ("link", {"fo__color": accent}),
            ("software", {"fo__font_size": pt(SOFTWARE_SIZE),
                          "fo__color": ink})):
        style = element(styles, "style:style", style__name=name,
                        style__family="text")
        element(style, "style:text-properties", **properties)


def write_runs(paragraph, content):
    last = None
    for text, style in content:
        if style:
            last = element(paragraph, "text:span", text__style_name=style)
            last.text = text
        elif last is None:
            paragraph.text = (paragraph.text or "") + text
        else:
            last.tail = (last.tail or "") + text
    return paragraph


def write_code(cell, text):
    """A code block: its lines, with their spaces kept, in one paragraph."""
    paragraph = element(cell, "text:p", text__style_name="code")
    last = None

    def add(part):
        nonlocal last
        if last is None:
            paragraph.text = (paragraph.text or "") + part
        else:
            last.tail = (last.tail or "") + part

    for number, line in enumerate(text.split("\n")):
        if number:
            last = element(paragraph, "text:line-break")
        for index, piece in enumerate(re.split(r"( {2,})", line)):
            if index % 2:
                # a run of spaces: one space and the rest as text:s
                add(" ")
                last = element(paragraph, "text:s", text__c=len(piece) - 1)
            elif piece:
                add(piece)


def write_item(cell, item):
    if item.kind == "chapter":
        element(cell, "text:p", text__style_name="chapter").text = \
            item.content
    elif item.kind == "code":
        write_code(cell, item.content)
    elif item.kind == "text":
        write_runs(element(cell, "text:p", text__style_name="text"),
                   runs(item.content))
    else:
        write_runs(element(cell, "text:p", text__style_name="item"),
                   item.runs())


def page_styles(root, automatic):
    layout = element(automatic, "style:page-layout", style__name="page")
    element(layout, "style:page-layout-properties",
            fo__page_width=pt(PAGE_WIDTH), fo__page_height=pt(PAGE_HEIGHT),
            fo__margin_top=pt(MARGIN_Y), fo__margin_bottom=pt(MARGIN_Y),
            fo__margin_left=pt(MARGIN_X), fo__margin_right=pt(MARGIN_X),
            style__print_orientation="portrait")
    return element(element(root, "office:master-styles"), "style:master-page",
                   style__name="Standard", style__page_layout_name="page")


def grid_styles(automatic, design, height):
    """The table of the quarters: its twelve columns, the rows of the
    bands and of the content, and the cells."""
    rule = f"{pt(RULE)} solid {mix(design.get('muted', '#5b6470'), '#ffffff', 0.5)}"
    table = element(automatic, "style:style", style__name="Grid",
                    style__family="table")
    element(table, "style:table-properties", style__width=pt(TEXT_WIDTH),
            table__align="margins", fo__margin_top="0pt",
            fo__margin_bottom="0pt", style__may_break_between_rows="false")
    column = element(automatic, "style:style", style__name="Grid.unit",
                     style__family="table-column")
    element(column, "style:table-column-properties",
            style__column_width=pt(UNIT))
    row = element(automatic, "style:style", style__name="Grid.content",
                  style__family="table-row")
    element(row, "style:table-row-properties",
            style__min_row_height=pt(height), fo__keep_together="always")

    def cell(name, top, border=None):
        style = element(automatic, "style:style", style__name=name,
                        style__family="table-cell")
        properties = {"fo__padding_top": pt(top), "fo__padding_bottom": "0pt",
                      "fo__padding_left": pt(PAD),
                      "fo__padding_right": pt(PAD), "fo__border": "none"}
        if border:
            properties["fo__border_right"] = border
        element(style, "style:table-cell-properties",
                style__vertical_align="top", **properties)

    cell("Grid.band", QUARTER_GAP)
    cell("Grid.text", CONTENT_TOP)
    cell("Grid.ruled", CONTENT_TOP, rule)


def write_grid(body, document, design, layout):
    table = element(body, "table:table", table__name="Quarters",
                    table__style_name="Grid")
    element(table, "table:table-column", table__style_name="Grid.unit",
            table__number_columns_repeated=UNITS)
    quarters = document["quarters"]
    for top in (0, 2):
        band = element(table, "table:table-row")
        for position in (top, top + 1):
            cell = element(band, "table:table-cell",
                           table__style_name="Grid.band",
                           table__number_columns_spanned=UNITS // 2,
                           office__value_type="string")
            number = position + 1
            element(cell, "text:p", text__style_name="quarter").text = \
                f"{number}  {quarters[position]['title']}"
            for _ in range(UNITS // 2 - 1):
                element(band, "table:covered-table-cell")
        content = element(table, "table:table-row",
                          table__style_name="Grid.content")
        for position in (top, top + 1):
            columns = layout[position]
            span = SPANS[len(columns)]
            for index, items in enumerate(columns):
                ruled = position % 2 == 0 and index == len(columns) - 1
                cell = element(content, "table:table-cell",
                               table__style_name="Grid.ruled" if ruled
                               else "Grid.text",
                               table__number_columns_spanned=span,
                               office__value_type="string")
                for item in items:
                    write_item(cell, item)
                if not items:
                    element(cell, "text:p", text__style_name="end")
                for _ in range(span - 1):
                    element(content, "table:covered-table-cell")


def typeset(software, document, design, pages=1):
    """The flat ODT document of the card. A card is one page."""
    if pages != 1:
        raise ValueError("a card is one page")
    layout, _, _, height = compose(software, document, design)
    name = f"{software['name']} {software['version']}"
    root = document_root(f"{name} – {document['title']}",
                         software["author"])
    faces = element(root, "office:font-face-decls")
    for font in sorted({design["font"], design["code_font"]}):
        element(faces, "style:font-face", style__name=font,
                svg__font_family=f"'{font}'")
    styles = element(root, "office:styles")
    default = element(styles, "style:default-style",
                      style__family="paragraph")
    element(default, "style:text-properties", style__font_name=design["font"],
            fo__language="en", fo__country="GB", fo__hyphenate="false")
    stylesheet(styles, design)
    automatic = element(root, "office:automatic-styles")
    grid_styles(automatic, design, height)
    page_styles(root, automatic)

    body = element(element(root, "office:body"), "office:text")
    title = element(body, "text:p", text__style_name="title")
    title.text = document["title"]
    element(title, "text:tab")
    element(title, "text:span", text__style_name="software").text = \
        f"{software['name']} {software['version']}"
    meta = element(body, "text:p", text__style_name="meta")
    write_runs(meta, [("Author: ", "label")])
    # the author's GitHub username, a link to their profile
    link = element(meta, "text:a")
    link.set(f"{{{XLINK}}}type", "simple")
    link.set(f"{{{XLINK}}}href", f"https://github.com/{software['github']}")
    element(link, "text:span", text__style_name="link").text = \
        software["github"]
    element(meta, "text:tab")
    write_runs(meta, [("Created: ", "label"), (created(), None)])
    write_grid(body, document, design, layout)
    element(body, "text:p", text__style_name="end")
    return ET.tostring(root, encoding="unicode", xml_declaration=True)


def left_out(software, document, design):
    """What each quarter leaves out, to see what does not fit."""
    _, missing, _, _ = compose(software, document, design)
    return [[(item.kind, item.content) for item in items]
            for items in missing]


# --- design -------------------------------------------------------------------

DESIGN = {"accent": "#305f72",
          "font": "Lato",
          "code_font": "DejaVu Sans Mono",
          # the columns of the quarters: running, practices, API, recipes
          "columns": (2, 2, 2, 2)}


def onepage():
    return typeset(SOFTWARE, DOCUMENT, DESIGN, 1)


def load_project(target):
    """Typeset the document and return it with the output path (without
    extension) inside the root-level target directory, named after the
    project's folder; the exporters and saveodf.py call it."""
    project_dir = os.path.dirname(os.path.abspath(__file__))
    target_dir = os.path.join(os.path.dirname(os.path.dirname(project_dir)), target)
    os.makedirs(target_dir, exist_ok=True)
    return onepage(), os.path.join(target_dir, os.path.basename(project_dir))


if __name__ == "__main__":
    print(onepage())
