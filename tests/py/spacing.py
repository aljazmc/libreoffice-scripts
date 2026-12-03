"""The calibration documents of the test_* files about the page simulation
of report.py, which typesets the accounting and project management
documents: repeated units of text, what report.py simulates for them and
where Writer puts them in its PDF."""
import re
import subprocess
import tempfile
from pathlib import Path

from typesetters import report

DESIGN = {"accent": "#2b6cb0", "page": "#ffffff", "font": "Liberation Sans",
          "heading": "rule", "footer": "Calibration · Fictional example"}
PROJECT = {"name": "Calibration"}
# simulated and real distances may differ by rounding in the PDF
TOLERANCE = 0.6
SENTENCE = ("the bridge carries traffic across the harbour every day and the "
            "crews work at night so that lanes stay open for buses cyclists "
            "and people walking to work in the morning while the paint dries")


def words(count):
    vocabulary = SENTENCE.split(" ")
    return " ".join(vocabulary[i % len(vocabulary)] for i in range(count))


def marker(unit, repeat):
    """A word that is found in the PDF: Qx followed by the unit and the
    repeat, e.g. qbodyx03; lowercase, since headings may be capitals."""
    return f"q{unit}x{repeat:02d}"



def units(repeats):
    """name -> the sections of a unit repeated repeats times; the first
    word of every repeat is its marker."""
    def mk(unit, r):
        return marker(unit, r)
    return {
        "body": [{"kind": "text", "weight": 0.1, "step": 0.01,
                  "paragraphs": [f"{mk('body', r)} {words(30)}"
                                 for r in range(repeats)]}],
        "heading": [{"heading": f"{mk('head', r)} heading", "kind": "text",
                     "weight": 0.1 + r / 100,
                     "paragraphs": [words(8)]} for r in range(repeats)],
        "bullet": [{"kind": "bullets", "weight": 0.1, "step": 0.01,
                    "items": [f"{mk('bullet', r)} {words(20)}"
                              for r in range(repeats)]}],
        "entry": [{"kind": "entries", "weight": 0.1, "step": 0.01,
                   "inner": 0.001, "entries": [
                       {"title": f"{mk('entry', r)} entry",
                        "meta": "2027", "text": [words(25)]}
                       for r in range(repeats)]}],
        "tag": [{"kind": "tags", "weight": 0.1, "step": 0.01,
                 "items": [(mk("tag", r), words(9))
                           for r in range(repeats)]}],
        "row": [{"kind": "table", "weight": 0.1, "step": 0.01,
                 "columns": [("Item", 2), ("Amount", 1, "end")],
                 "rows": [[f"{mk('row', r)} {words(3)}", "1,234"]
                          for r in range(repeats)]}],
    }


def simulate(document):
    """The blocks of the document as the typesetter chooses them, and
    their simulated pages and heights above their first lines."""
    sheet, _, blocks, _, _ = report.compose(PROJECT, document, DESIGN, 4)
    marks = []
    report.paginate(blocks, sheet,
                    report.text_height(DESIGN) - report.RESERVE, marks)
    return blocks, marks


def positions(document, tops=False):
    """{marker: (page, top of the marker word)} in Writer's PDF, and with
    tops {page: top of its highest word}."""
    from common import export
    with tempfile.TemporaryDirectory() as tmp:
        pdf = Path(tmp) / "calibration.pdf"
        export(report.typeset(PROJECT, document, DESIGN, 4), str(pdf),
               "writer_pdf_Export")
        text = subprocess.run(["pdftotext", "-bbox", str(pdf), "-"],
                              capture_output=True, text=True,
                              check=True).stdout
    found, page, highest = {}, 0, {}
    for line in text.splitlines():
        if "<page " in line:
            page += 1
        word = re.search(r'yMin="([\d.]+)"', line)
        if word:
            highest[page] = min(highest.get(page, 1e9),
                                float(word.group(1)))
        match = re.search(r'yMin="([\d.]+)".*>(q[a-z]+x\d\d)\W*<', line,
                          re.IGNORECASE)
        if match:
            found[match.group(2).lower()] = (page, float(match.group(1)))
    return (found, highest) if tops else found
