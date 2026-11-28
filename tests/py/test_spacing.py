"""The page simulation of report.py, calibrated against Writer.

The typesetter of the accounting and project management documents
simulates the pages to choose what fits: it adds up the lines, the space
before and after paragraphs, table rows and figures. These tests keep that
simulation honest in both directions: too generous and the last pages come
out short, too tight and Writer needs one more page.

- PaginateTest: the rules of the simulation, which need nothing but
  Python. A paragraph or a figure that starts a page has no space before it,
  as in Writer; text keeps WRAP_RESERVE of a page free for a wrong guess of
  its line breaks, and a figure, whose height is exact, may use it.
- CalibrationTest: typesets repeated paragraphs, headings, bullets, entries,
  tags and table rows in one design, converts them with LibreOffice and
  measures in the PDF the distance from one repeat to the next, which must
  be the simulated height of a repeat. And where Writer starts a page with
  a heading, the heading's first line is at the top of the page: Writer
  leaves out its space before, which is why paginate() does too.
  Needs soffice and pdftotext (poppler-utils), and the Liberation fonts;
  skipped without soffice or pdftotext.

Run: python3 -m unittest discover tests/py -p test_spacing.py
"""
import itertools
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

from typesetting import report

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


class PaginateTest(unittest.TestCase):
    """The rules of report.paginate()."""

    def setUp(self):
        self.sheet = report.stylesheet(DESIGN)

    def paragraph(self, role, text="a few words"):
        block = report.Paragraph(role, report.runs(text))
        block.measure(self.sheet)
        return block

    def test_no_space_before_at_the_top_of_a_page(self):
        heading = self.paragraph("heading")
        self.assertGreater(heading.before, 0)
        _, used = report.paginate([heading], self.sheet, 500)
        self.assertAlmostEqual(used, heading.height - heading.before)

    def test_space_before_after_other_text(self):
        body, heading = self.paragraph("body"), self.paragraph("heading")
        _, used = report.paginate([body, heading], self.sheet, 500)
        self.assertAlmostEqual(used, body.height + heading.height)

    def test_a_paragraph_moved_to_a_new_page_loses_its_space_before(self):
        body, heading = self.paragraph("body"), self.paragraph("heading")
        room = body.height + report.WRAP_RESERVE + heading.height - 1
        marks = []
        pages, used = report.paginate([body, heading], self.sheet, room,
                                      marks)
        self.assertEqual(pages, 2)
        self.assertAlmostEqual(used, heading.height - heading.before)
        self.assertEqual(marks[1][0], 2)

    def test_text_leaves_the_wrap_reserve_free(self):
        body = self.paragraph("body")
        room = 3 * body.height + report.WRAP_RESERVE - 1
        pages, _ = report.paginate([body] * 3, self.sheet, room)
        self.assertEqual(pages, 2)
        pages, _ = report.paginate([body] * 3, self.sheet, room + 1)
        self.assertEqual(pages, 1)

    def test_a_figure_may_use_the_wrap_reserve(self):
        body = self.paragraph("body")
        figure = report.Figure("<svg/>", 100, 120)
        figure.measure(self.sheet)
        room = body.height + figure.total
        pages, _ = report.paginate([body, figure], self.sheet, room)
        self.assertEqual(pages, 1)
        pages, _ = report.paginate([body, figure], self.sheet, room - 1)
        self.assertEqual(pages, 2)

    def test_lines_have_their_exact_height(self):
        body = self.paragraph("body", words(120))
        spec = self.sheet["body"]
        self.assertGreater(body.count, 2)
        self.assertAlmostEqual(body.height, spec["before"] + spec["after"]
                               + body.count * spec["line"])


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


@unittest.skipUnless(shutil.which("soffice") and shutil.which("pdftotext"),
                     "needs soffice and pdftotext (poppler-utils)")
class CalibrationTest(unittest.TestCase):

    def test_repeats_are_as_tall_as_simulated(self):
        repeats = 6
        for name, sections in units(repeats).items():
            with self.subTest(unit=name):
                document = {"title": "Calibration", "sections": sections}
                blocks, marks = simulate(document)
                found = positions(document)
                unit = name if name != "heading" else "head"
                keys = [marker(unit, r) for r in range(repeats)]
                self.assertEqual(sorted(found)[:repeats], keys)
                real = [found[b][1] - found[a][1]
                        for a, b in itertools.pairwise(keys)
                        if found[a][0] == found[b][0]]
                # the simulated height of one repeat: from its first block
                # to the next repeat's, or one table row
                header = len(report.header_blocks(PROJECT, document, DESIGN))
                body, starts = blocks[header:], marks[header:]
                if name == "row":
                    simulated = body[0].heights[1:]
                else:
                    size = len(body) // repeats
                    simulated = [starts[(r + 1) * size][1]
                                 - starts[r * size][1]
                                 for r in range(repeats - 1)
                                 if starts[(r + 1) * size][0]
                                 == starts[r * size][0]]
                self.assertTrue(real)
                self.assertAlmostEqual(statistics.median(real),
                                       statistics.median(simulated),
                                       delta=TOLERANCE)

    def test_headings_that_start_a_page_have_no_space_before(self):
        # headings among paragraphs of varying length, until Writer starts
        # a page with a heading
        spec = report.stylesheet(DESIGN)["heading"]
        for extra in range(8):
            sections = [{"heading": f"{marker('head', s)} heading",
                         "kind": "text", "weight": 0.1 + s / 100,
                         "step": 0.001,
                         "paragraphs": [words(40)
                                        for _ in range(2 + (s + extra) % 4)]}
                        for s in range(12)]
            document = {"title": "Calibration", "sections": sections}
            found, tops = positions(document, tops=True)
            starts = [key for key, (page, y) in found.items()
                      if page > 1 and y <= tops[page] + 0.5]
            if starts:
                break
        else:
            self.fail("Writer started no page with a heading")
        for key in starts:
            page, top = found[key]
            # the first line, not the space before, starts the page
            self.assertLess(top - report.MARGIN_TOP, spec["before"] / 2,
                            f"{key} sits below its space before on page "
                            f"{page}")


if __name__ == "__main__":
    unittest.main()
