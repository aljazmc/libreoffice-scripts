"""Where Writer starts a page with a heading, the heading's first line is at
the top of the page: Writer leaves out its space before, which is why
report.paginate() does too.

Needs soffice and pdftotext (poppler-utils), and the Liberation fonts;
skipped without soffice or pdftotext.

Run: python3 -m unittest discover tests/py -p test_headings_that_start_a_page_have_no_space_before.py
"""
import shutil
import unittest

from spacing import DESIGN, marker, positions, words
from typesetters import report


@unittest.skipUnless(shutil.which("soffice") and shutil.which("pdftotext"),
                     "needs soffice and pdftotext (poppler-utils)")
class HeadingsThatStartAPageHaveNoSpaceBeforeTest(unittest.TestCase):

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
