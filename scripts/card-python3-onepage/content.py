"""Python in scripts: running it without an IDE, what to watch out for,
the standard library for headless work and tested recipes, from the
Python 3.13.5 documentation in ~/Projects/zzz/docs/python3. The
typesetting keeps what fits into one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "Python",
    "version": "3.13.5",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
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
