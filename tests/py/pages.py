"""The projects that promise a number of pages, onepage, twopages,
fourpages or eightpages, for the test_* files that count them: what their
typesetter estimates, and what build/<project>.pdf has.

The estimate checks the typesetting, not Writer: a PDF can still come out a
page longer if the estimate is wrong, which only the PDF test shows.
"""
import importlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
BUILD = ROOT / "build"
sys.path.insert(0, str(SCRIPTS))
PAGES = {"onepage": 1, "twopages": 2, "fourpages": 4, "eightpages": 8}
WORDS = {1: "one page", 2: "two pages", 4: "four pages", 8: "eight pages"}
# what the length scripts pass to typeset() before DOCUMENT
SUBJECTS = ("BUSINESS", "PERSONA", "PROJECT", "SOFTWARE")
# the page tree's own count; LibreOffice writes it as plain text
PAGE_COUNT = re.compile(rb"/Type\s*/Pages\b[^>]*?/Count\s+(\d+)"
                        rb"|/Count\s+(\d+)[^>]*?/Type\s*/Pages\b")


def projects():
    return sorted(folder for folder in SCRIPTS.iterdir()
                  if folder.is_dir()
                  and folder.name.rsplit("-", 1)[-1] in PAGES)


def promised(folder):
    return PAGES[folder.name.rsplit("-", 1)[1]]


def estimate(folder):
    """What the project's fill() returns for the pages it promises."""
    length = folder.name.rsplit("-", 1)[1]
    sys.path.insert(0, str(folder))
    try:
        forget(length)
        script = importlib.import_module(length)
        # the shared typesetter the length script imports typeset() from
        typesetting = sys.modules[script.typeset.__module__]
        subject = next(getattr(script, name) for name in SUBJECTS
                       if hasattr(script, name))
        return typesetting.fill(subject, script.DOCUMENT, script.DESIGN,
                                promised(folder))
    finally:
        sys.path.pop(0)
        forget(length)


def forget(length):
    """Unload the project's modules and the typesetters, so every project
    starts from a fresh import, as it does under project.sh."""
    for name in list(sys.modules):
        if name in ("content", length) or name.startswith("typesetting"):
            del sys.modules[name]


def pdf_pages(path):
    """The page count of a PDF, read from its page tree."""
    counts = [int(a or b) for a, b in PAGE_COUNT.findall(path.read_bytes())]
    if not counts:
        raise ValueError(f"{path.name}: no page tree found")
    # nested page trees each carry a count; the root holds them all
    return max(counts)


def newest_source(folder):
    """When the project's scripts last changed, typesetters included."""
    files = [*folder.glob("*.py"), *(SCRIPTS / "typesetting").glob("*.py")]
    return max(f.stat().st_mtime for f in files)
